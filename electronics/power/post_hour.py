# SPDX-License-Identifier: GPL-3.0-or-later
"""Highest draw within one hour on a 30 A post: full garden, renewed household list (branch gate2/household-power, column "on a post"), climate hour by hour.
    python electronics/power/post_hour.py      (5 seconds; needs _scratch/weather, unpacked by budget_check.py)
The post gives 24 A for hours: 14 A to the inverter of half A and 10 A to that of half B (12 and 12 until 2026-12-29; climate's cold-evenings.md). What a half needs beyond that comes from its battery by itself; what is left under it charges the battery again. Without sun, so the careful side.
Climate SIMULATED (house of floor plan 5, sim/moisture/air_dryer.py), day's course of cooking, showers and evening ASSUMED."""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[2]; SITES = ["Denver", "Minneapolis", "Seattle", "Phoenix", "Atlanta"]
CHARGE, CONV = .93, .95                    # post to battery, battery to 24 V. A
LIMIT = {"120 V": 1.44, "108 V": 1.296}    # kW that 12 A give, half of the post
SHARE = dict(A=14, B=10)                   # A of each inverter, `shore_limits` in system.yaml; walk() scales LIMIT with it
HALF, START = 11.8 * .8, .95               # kWh of an aged half (80% left); charged to 95%
SHED, BACK = (.45, .35, .25, .12), .02     # software/control/settings.yaml, power; on a post a step ends 2 points higher
# What lets go of a half at each step, as the control program does it today (logic.py): lamps half, then off; the exchanger's fast step with its share of the frost heater; hot water, sockets, cooker; at the last step the inverter, and with it all heat on this half
LETS_GO = {"garden lamps": (.5, 1, 1, 1), "frost heater, fast step": (0, 1, 1, 1), "water heater": (0, 0, 1, 1), "sockets": (0, 0, 1, 1), "cooking": (0, 0, 1, 1)} | dict.fromkeys(("heating", "cooling", "drying", "fans of the units", "frost heater, everyday", "warm trays", "exchanger", "hood"), (0, 0, 0, 1))
HOB, PAUSE, UNIT_A = 1.8, 1 / 3, 1.1       # kW, h, kW; both units rest while the hob is on and for 20 minutes after; the frost heater rests while it is on
# W day and night: (all, share on half A). kWh a day of the list / 24; relays as counted today, 104 W by day
STEADY = {"relays": (104, .8), "alarms and sensors": (34.5, .65), "gas fans": (18, .5), "small fans": (13, 0), "controllers": (18, .7), "server, router, dish": (33.5, .95), "inverters on, units waiting": (32, .5), "battery boxes": (21.4, .5), "converters at rest": (30, .5), "tap valves": (17, 1), "refrigerator": (19, 0), "garden pumps": (55, 0), "dosing machine": (36, 0), "garden fan": (4, 0)}
# kWh in single hours, A: (half, 120 V?, {hour: kWh}); the day's sums are the list's: cooking 1.2, hot water 2.1, lights and devices 1.0, hood 0.09
HOURS = {"cooking": ("B", True, {7: .2, 12: .3, 18: .7}), "water heater": ("A", True, {7: .55, 18: .35, 19: .6, 21: .35, 3: .25}), "lights and devices": ("A", False, {6: .05, 7: .1, 18: .15, 19: .2, 20: .2, 21: .2, 22: .1}), "hood": ("B", True, {18: .09})}
LAMPS = 760                                # W, all garden lamps at full power (garden-lamps.md, E6): strips and bars, half on each battery
SOCKET = .3                                # kW on half A beside the list, 17 to 22 h: a tool, a hair dryer for a while. A


def house(site):
    """kW each half asks of the post, hour by hour, and what it is made of."""
    sys.path[:0] = [str(ROOT / "sim/moisture")]; import air_dryer as G
    way = G.way; G.way = lambda *a, **k: [(x, y.replace("e_heat += mv * CP * max(0.0, -to);", "e_heat += 0.0;")) for x, y in way(*a, **k)]
    f = G.S.forcing(site, "full"); run = lambda: G.simulate(site, d=f.copy(), **(G.P | dict(rooms=True, hush=(.4, .5), watts=110))); r = run(); G.way = way; G._run.clear(); fast = np.clip(run().heat_w.values - r.heat_w.values, 0, None) / 1000      # kW that the climate study gives the frost heater for the extra air; it stands on half B, the rest of heat_w is the units'
    h = r.hour.values; t = r.temp_air.values; z = np.zeros(len(r)); part = {}
    at = lambda q: np.array([q.get(i, 0.) for i in range(24)])[h]
    put = lambda name, half, kw, ac: part.__setitem__((name, half), kw if ac else kw / CONV / CHARGE)
    for n, (w, a) in STEADY.items(): put(n, "A", z + w * a / 1000, False); put(n, "B", z + w * (1 - a) / 1000, False)
    for n, (b, ac, q) in HOURS.items(): put(n, b, at(q), ac)
    put("sockets", "A", np.where((h >= 17) & (h < 22), SOCKET, 0.), True); put("exchanger", "A", z + .016, True)
    lamp = np.minimum(r.lamp + r.lamp_room, LAMPS).values / 1000          # the first and last day of a year have few lamp hours in the model, so it asked up to 1,940 W there; more than is fitted cannot burn
    for b in "AB": put("garden lamps", b, lamp / 2 * CONV, False)
    p_hot = at(HOURS["water heater"][2]); cook = at(HOURS["cooking"][2]); on = cook / HOB; rest = np.where(cook > 0, np.minimum(1, on + PAUSE), 0)
    def later(x, most):                                                                         # what the hob holds back, or what is more than the unit can take, comes in the hours after
        y = x.copy(); wait = 0.
        for i in range(len(y)): want = y[i] + wait; y[i] = min(want, most * (1 - rest[i])); wait = want - y[i]
        return y
    put("heating", "A", later(r.heat_w.values / 1000, UNIT_A), True)
    for b in "AB": put("cooling", b, later(r.cool_w.values / 2000, .9), True)
    put("drying", "B", later(r.dry_w.values / 1000, .9), True); put("fans of the units", "A", r.fan_w.values / 1000, True)
    slow = np.clip(1.2 * 15 * -t, 0, 1000) / 1000; fast = np.minimum(fast, 1 - slow) * (1 - np.minimum(1, p_hot / .75)); put("frost heater, everyday", "B", slow * (1 - on), True); put("frost heater, fast step", "B", fast * (1 - on), True)
    put("warm trays", "B", np.where(t < 3, np.clip(9.4 * (4.5 - t), 0, 184), 0) / 1000, True); put("tank mats", "B", np.clip(4.2 * (6.5 - t), 0, 120) / 2000, False); put("tank mats", "A", np.clip(4.2 * (6.5 - t), 0, 120) / 2000, False)
    return r, part


def walk(site_parts, limit, help=False, levels=False, share=SHARE, full=START):
    """Both halves together, hour by hour, with the steps of the control program. help: while half A is 10 points under half B, the garden's unit on B takes half of the heating, except in hours in which it dries. levels: also give the level of each half, hour by hour. limit: kW at 12 A; share: A of each inverter; full: the level the post charges to."""
    r, p = site_parts; h = r.hour.values; N = len(h); lived = r.temp_air.values > 3; heat = p["heating", "A"]; dries = p["drying", "B"] > .005; zero = np.zeros(N); need, light, other = {}, {}, {}
    for b in "AB":
        k = {n: v for (n, c), v in p.items() if c == b}; need[b] = sum(k.values()); pick = lambda s, lamps: sum((v * LETS_GO[n][s] for n, v in k.items() if n in LETS_GO and (n in ("garden lamps", "frost heater, fast step")) == lamps), zero)
        light[b] = [zero] + [pick(s, True) for s in range(4)]; other[b] = [zero] + [pick(s, False) for s in range(4)]
    top = {b: limit * share[b] / 12 for b in "AB"}; x, off, tr = dict(A=full, B=full), dict(A=0, B=0), {b: np.empty(N) for b in "AB"}; lost = {b: dict(lamps_fast_air=0., hot_water_sockets_cooker=0., all_heat=0.) for b in "AB"}; helped = 0
    hot, drying = p["water heater", "A"], p["drying", "B"]; strict_h = 0
    for i in range(N):
        moved = heat[i] / 2 if help and x["A"] < x["B"] - .1 and not dries[i] and off["B"] < 4 else 0.; helped += moved > 0
        for b in "AB":
            while off[b] < 4 and x[b] < SHED[off[b]]: off[b] += 1
            while off[b] and x[b] > SHED[off[b] - 1] + BACK: off[b] -= 1
            o = off[b]; strict = max(off.values()) >= 3; strict_h += strict and b == "A"; dark = light[b][max(o, 3) if strict else o][i]      # one half at 25%: the strict saver rests all lamps, hot water and drying
            mine = moved if b == "B" else -moved; rest = other[b][o][i] + (mine if o == 4 else 0.) + ((hot[i] if b == "A" and o < 3 else drying[i] if b == "B" and o < 4 else 0.) if strict else 0.); n = need[b][i] + mine - dark - rest; lost[b]["lamps_fast_air"] += dark; lost[b]["all_heat" if o == 4 else "hot_water_sockets_cooker"] += rest
            x[b] = min(full, x[b] + ((top[b] - n) * CHARGE if n < top[b] else (top[b] - n) / CHARGE) / HALF); tr[b][i] = x[b]
    both = np.minimum(tr["A"], tr["B"]); at_night = (h >= 21) | (h < 7); frost = r.temp_air.values < 0; night = (np.arange(N) + 12) // 24; nights = lambda m: round(len(set(night[at_night & frost & (both <= m)])) / 3)
    found = {b: dict(lowest_percent=round(tr[b].min() * 100), lowest_over_3C=round(tr[b][lived].min() * 100)) | {f"{n}_kwh_a_year": round(v / 3) for n, v in lost[b].items()} | dict(evenings_under_80_a_year=round(int((tr[b][h == 21] < .8).sum()) / 3)) for b in "AB"} | dict(hours_helped_a_year=round(helped / 3), strict_saver_hours=round(strict_h / 3), frost_nights_wake=nights(.8), frost_nights_all_out=nights(.2))
    return (found, tr) if levels else found


def one(site):
    r, p = house(site); need = {b: sum(v for (n, k), v in p.items() if k == b) for b in "AB"}; both = need["A"] + need["B"]; warm = r.temp_air.values > 3; out = dict(site=site); names = lambda i: ", ".join(f"{n} {v:.2f}" for n, v in sorted({n: sum(q[i] for (m, _), q in p.items() if m == n) for n in {m for m, _ in p}}.items(), key=lambda x: -x[1])[:6])
    for word, on in (("all", warm | True), ("lived in", warm)):
        i = int(np.argmax(np.where(on, both, 0))); out[word] = dict(kw=round(float(both[i]), 2), amps=round(float(both[i]) / .12, 1), A=round(float(need["A"][i]), 2), B=round(float(need["B"][i]), 2), hour=int(r.hour.values[i]), month=int(r.month.values[i]), outdoors=round(float(r.temp_air.values[i]), 1), made_of=names(i)) | {f"most_{b}": round(float(np.where(on, need[b], 0).max()), 2) for b in "AB"}
    out["hours_over_24A_a_year"] = round(int((both > 2.88).sum()) / 3); out["hours_over_own_share_a_year"] = {b: round(int((need[b] > 1.44 * SHARE[b] / 12).sum()) / 3) for b in "AB"}; out["day_kwh_most"] = round(float(pd.Series(both).groupby(np.arange(len(both)) // 24).sum().max()), 1)
    q = both - p["frost heater, everyday", "B"] - p["frost heater, fast step", "B"]; out["worst_month_kwh_a_day"] = [round(float(pd.Series(x).groupby(r.month.values).mean().max() * 24), 1) for x in (both, q)]       # with and without that heater
    for v, l in LIMIT.items():
        for word, on in (("rooms' unit alone", False), ("garden unit helps", True)): out[f"walk, {v}, {word}"] = walk((r, p), l, on)
    return out


if __name__ == "__main__":
    with ProcessPoolExecutor(4) as e: R = list(e.map(one, SITES))
    (Path(__file__).parent / "post_hour.json").write_text(json.dumps(R, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(R, indent=1))
