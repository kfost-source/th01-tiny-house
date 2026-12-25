# SPDX-License-Identifier: GPL-3.0-or-later
"""Hand sums and tables of logic for part 2 of the test procedures: refrigerant leak, empty water heater, hot water in every mode.
python sim/interfaces/gas_and_heater.py [--write]     (about 3 seconds, plain Python)
CALCULATED from ASSUMED inputs. Gas is taken as evenly mixed, the kindest case. The tank is a stack of 1 L layers. --write renews gas_and_heater.csv."""
import csv, itertools, math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; G = 9.81

# ---- refrigerant ---------------------------------------------------------------------------------------------------------
CHARGE, GARDEN = 0.49, 4.2                  # kg and m3, reports/gate-1/climate-units.md
LFL = 19.1 * 0.45359 / 28.3168              # kg/m3 for R-32, 19.1 lb per 1,000 cubic feet, SOURCED: Trane VRF-WPR001B, page read by a tool
AIR, GAS = 1.19, 52.0 / 24.1                # kg/m3 at 21 C; R-32 has 52 g/mol
HOLE, RISE = 0.1, 1.8                       # m2 of each of two openings, m between them: climate's answer of 2026-12-24


def leak(minutes, hole=HOLE, volume=GARDEN, charge=CHARGE, warmer=0.0, dt=0.5, hours=1.0):
    """Highest share of LFL, evenly mixed, every fan off. The heavier mixture runs out at the floor and air comes in at the top; the leak itself pushes some out.
    warmer: K by which the garden is warmer than the rooms. Warm air wants to rise, heavy gas to sink: the two work against each other."""
    c = peak = 0.0
    for k in range(int(hours * 3600 / dt)):
        come = charge / (minutes * 60) if k * dt < minutes * 60 else 0.0; heavy = abs(c * (1 - AIR / GAS) - AIR * warmer / 295)
        out = 0.6 * hole * math.sqrt(G * RISE * heavy / (AIR + heavy)); c += (come - (out + come / GAS) * c) * dt / volume; peak = max(peak, c)
    return 100 * peak / LFL


def layer(share, volume=GARDEN): return 100 * CHARGE / (volume * share) / LFL          # % of LFL when the gas lies in the lowest share of the garden
def oxygen(volume=GARDEN): return 20.9 * (1 - CHARGE / GAS / volume)                    # % by volume, evenly mixed


def gas_table():
    r = [dict(table="refrigerant", case=f"garden, no openings, gas fills the lowest {s:.0%}", pct_of_lfl=layer(s), oxygen_pct=oxygen(GARDEN * s)) for s in (1, .5, .25)]
    r += [dict(table="refrigerant", case=f"garden {k} K warmer than the rooms, openings {a}, whole charge in {m} min", pct_of_lfl=leak(m, h, warmer=k)) for k in (0, 4, 6, 10) for a, h in (("free", HOLE), ("half blocked", HOLE / 2)) for m in (1, 4, 10)]
    return r + [dict(table="refrigerant", case=f"the same charge in {n}", pct_of_lfl=100 * CHARGE / v / LFL, oxygen_pct=oxygen(v)) for n, v in (("the bed place, 7.2 m3", 7.2), ("the whole house, 34 m3", 34.0))]


# ---- empty heater ----------------------------------------------------------------------------------------------------------
LEVELS = ("empty", "half full", "full"); DRY_FAULTS = ("none", "probe 1 says wet", "probe 1 says dry", "relay 1 welded", "relay 1 stays open", "thermostat welded", "both probes say wet")      # the last: scale, foam or water in a shared plug, one cause for both


def powered(level, fault, chains):
    """Does the element get power? Each chain is a probe at the top of the tank with a relay of its own, all in a row, without software. The thermostat calls for heat in cold water."""
    ok = [(level == "full" and not (n == 0 and fault == "probe 1 says dry") or (n == 0 and fault == "probe 1 says wet") or fault == "both probes say wet") for n in range(chains)]
    closed = [(o and not (n == 0 and fault == "relay 1 stays open")) or (n == 0 and fault == "relay 1 welded") for n, o in enumerate(ok)]; return all(closed)


def dry_table(): return [dict(table="empty heater", design=f"{c} probe and relay in a row", case=f, level=l, powered=powered(l, f, c), dangerous=(l != "full" and powered(l, f, c)) or (f == "thermostat welded" and l == "full")) for c in (1, 2) for f in DRY_FAULTS for l in LEVELS]


def pressure(gas_ok=True, cold=8.0, hot=65.0, litres=15.0, tank=5.0, pre=1.2, start=2.7, left=None):
    """bar after heating with every tap shut, no relief valve. gas_ok False: the pressure tank's filling has fallen to 0 bar. left: litres of gas at the start, for a waterlogged tank. Infinite when the water has nowhere to go."""
    rho = lambda t: 1000 * (1 - (t + 288.9414) / (508929.2 * (t + 68.12963)) * (t - 3.9863) ** 2); grow = litres * (rho(cold) / rho(hot) - 1); p0 = (pre if gas_ok else 0) + 1.013; gas = tank * p0 / (start + 1.013) if left is None else left
    return gas * (start + 1.013) / (gas - grow) - 1.013 if gas > grow else math.inf


# ---- hot water through a week ----------------------------------------------------------------------------------------------
UA = 35 / (60 - 21); LAYERS = 15; ROOM = 21.0       # W/K from 35 W of standing loss, ASSUMED in sim/water/inputs.yaml; layers of 1 L
SHOWERS = [(7.0, 12.0, 40.0), (7.25, 12.0, 40.0)]; SINKS = [(h + .5, 1.0, 38.0) for h in range(7, 21)]      # hour, litres at the tap, C


def week(watts, allowed=lambda h: True, showers=SHOWERS, sinks=SINKS, sensor=0, setting=62.0, band=3.0, cold=18.0, start=62.0, days=7, dt=20.0, rule=True, hold_min=60.0, target=60.0, shut_sinks=False, boost=True, ua=UA):
    """allowed(h): hours of the week in which the heater may run. sensor: layer of the thermostat, 0 is the bottom, 5 a third of the way up.
    The rule of SAF-12 as on branch gate3/safety-review: coldest point below 55 C for more than 2 h, then no shower until ALL of it was at target or more for hold_min. shut_sinks: no hot water at the sinks either while blocked.
    boost: while blocked the heater runs until all is above target, whatever the thermostat says. No design has that yet."""
    T = [start] * LAYERS; heat = blocked = False; low = held = 0.0; o = dict(refused=0, cool=0, taken=0, blocked_h=0.0, blocks=0, longest_low_h=0.0, kwh=0.0, lowest_c=start); j = 0
    draws = sorted((d * 24 + h, l, t) for d in range(math.ceil(days)) for h, l, t in showers + sinks)
    for k in range(int(days * 86400 / dt)):
        h = k * dt / 3600
        while j < len(draws) and draws[j][0] <= h:
            _, l, t = draws[j]; j += 1; is_shower = l > 5
            if blocked and (is_shower or shut_sinks): o["refused"] += is_shower; continue
            hot = 0.0; need = l
            while need > 1e-9:           # in slices of the tank's top layer
                f = min(1.0, (t - cold) / max(T[-1] - cold, 1e-6)); take = min(need, .5); q = take * f; need -= take; hot += q
                T = [T[0] + (cold - T[0]) * q] + [T[i] + (T[i - 1] - T[i]) * q for i in range(1, LAYERS)]
                if T[-1] < t - 1 and is_shower: o["cool"] += 1; is_shower = False      # the shower has turned cool
            o["taken"] += l > 5
        if not allowed(h): heat = False
        elif T[sensor] < setting - band: heat = True
        elif T[sensor] >= setting: heat = False
        if boost and blocked and allowed(h) and min(T) < target + .5: heat = True
        if heat:
            for i in range(3): T[i] += watts * dt / 3 / 4186
            o["kwh"] += watts * dt / 3.6e6
        T = [x - ua * (x - ROOM) * dt / LAYERS / 4186 for x in T]
        for n in range(2, LAYERS + 1):   # warm water rises: mix every lower group that is warmer than what lies on it
            m = sum(T[:n]) / n
            if T[n - 1] < m - 1e-9 and (n == LAYERS or T[n] >= m - 1e-9): T[:n] = [m] * n; break
        c = min(T); o["lowest_c"] = min(o["lowest_c"], c); low = low + dt / 3600 if c < 55 else 0.0; o["longest_low_h"] = max(o["longest_low_h"], low)
        if rule and low > 2 and not blocked: blocked = True; o["blocks"] += 1; held = 0.0
        if blocked:
            o["blocked_h"] += dt / 3600; held = held + dt / 60 if c >= target else 0.0
            if held >= hold_min: blocked = False
    o["kwh_day"] = o.pop("kwh") / days; return o


MODES = {"Home": dict(), "Energy saver, heater 11 to 15 h, showers at 7": dict(allowed=lambda h: 11 <= h % 24 < 15), "Energy saver, heater 11 to 15 h, showers at 16": dict(allowed=lambda h: 11 <= h % 24 < 15, showers=[(16.0, 12.0, 40.0), (16.25, 12.0, 40.0)]),
         "load shedding, heater off 18 to 6 h, showers at 7": dict(allowed=lambda h: 6 <= h % 24 < 18), "strict saver, no heater for days 2 to 4": dict(allowed=lambda h: not 24 <= h < 96)}


MEALS = [(m + n * .1, 1.0, 38.0) for m in (7.5, 12.5, 18.5) for n in range(5)]      # the same use at three meals


def hot_table():
    r = [dict(table="hot water", case=m, watts=w, sinks="hourly", hot_side_while_blocked="shut" if s else "sinks open", **week(w, shut_sinks=s, **a)) for m, a in MODES.items() for w in (750, 1440) for s in ((False, True) if a else (False,))]
    r += [dict(table="hot water", case=m, watts=w, sinks="at meals", hot_side_while_blocked="sinks open", **week(w, sinks=MEALS, **a)) for m, a in MODES.items() for w in (750, 1440)]
    r += [dict(table="hot water", case=f"Energy saver, heater 11 to 15 h, showers at {h:g}", watts=w, sinks="hourly", hot_side_while_blocked="shut", **week(w, shut_sinks=True, allowed=lambda x: 11 <= x % 24 < 15, showers=[(h, 12.0, 40.0), (h + .25, 12.0, 40.0)])) for h in (17.0, 17.5, 18.0) for w in (750, 1440)]
    r += [dict(table="hot water", case="Energy saver, showers at 16, thermostat alone, tank loses 20% more", watts=w, sinks="hourly", hot_side_while_blocked="shut", **week(w, shut_sinks=True, boost=False, ua=1.2 * UA, **MODES["Energy saver, heater 11 to 15 h, showers at 16"])) for w in (750, 1440)]
    return r + [dict(table="hot water", case="Home, thermostat a third of the way up", watts=w, sinks="hourly", hot_side_while_blocked="sinks open", **week(w, sensor=5)) for w in (750, 1440)]


if __name__ == "__main__":
    rows = gas_table() + dry_table() + hot_table() + [dict(table="heater pressure", case=n, bar=pressure(**g)) for n, g in (("pressure tank in order", {}), ("its filling fallen to 0 bar", dict(gas_ok=False)), ("waterlogged, 1 L of gas left", dict(left=1.0)), ("cut off from the pressure tank", dict(left=0.0)))]
    show = lambda v: "" if v is None else f"{v:.3g}" if isinstance(v, float) and abs(v) < 100 else f"{v:.0f}" if isinstance(v, float) else v; out = [{k: show(v) for k, v in r.items()} for r in rows]
    for r in out:
        if r.get("table") != "empty heater" or r["dangerous"]: print(" | ".join(f"{k}={v}" for k, v in r.items() if k != "table"))
    if "--write" in sys.argv:
        with open(HERE / "gas_and_heater.csv", "w", newline="\n", encoding="utf-8") as h: w = csv.DictWriter(h, list(dict.fromkeys(k for r in rows for k in r)), lineterminator="\n"); w.writeheader(); w.writerows(out)
