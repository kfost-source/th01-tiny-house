# SPDX-License-Identifier: GPL-3.0-or-later
"""Living off-grid with about 27 kWh of lithium and six roof panels: days lived normally, days in a saving mode, days that need a hookup. Five cities, 2023 to 2025, hour by hour.
    python offgrid.py [folder of electrical's electronics/power]   writes offgrid.csv, offgrid_loads.csv, offgrid_months.csv, offgrid_levers.csv
Loads and sun are electrical's (table `daily` "saving", size.py) with the house model for heat, cold and damp. SAVING is this file's first guess until electrical's own list is there.
Saving starts when a half falls under LOW and ends when both are over HIGH. Nobody looks at a forecast. Outside power comes only when a half would fall under the reserve, and only as much as is missing.
Heat and damp are run for each mode on its own over the whole time, so the hours of changing over are a little wrong: at most about 6 days (separate review).
A day counts as its worst hour, local time. No snow, and no wear except in the rows called older."""
import csv
import sys
import types
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else str(HERE.parents[1] / "electronics" / "power"))
import size as Z      # noqa: E402

FULL, RESERVE, LOW, HIGH = 13.5, .20, .50, .65      # kWh in each half, S: usable energy of one Powerwall 3; the rest ASSUMED. The reserve keeps alarms, air and controls going
SAVING = {"hot water": 1.1, "cooking": .5, "dish and server": .24, "lights and room devices": .5}      # kWh a day at the machine. Hot water: heated once a day at noon, water study; cooking: one hot meal; dish: 8 to 12 h a day; lights: electrical's saver
VALVES_SAVE = .24      # kWh a day at the valves that they really save (electrical, PR 84); its table still had 0.50
MORE = {"home server, more than thought": .14, "bed fan": .05}      # kWh a day, told by the power savings thread 2026-12-25; the fan ASSUMED
BOARDS = {"eight boards of 2.3 kW that may stay on in the wet": 2.3, "eight boards of 3.0 kW that may stay on in the wet": 3.0}      # kW on the 120 V side in full sun, 0.93 of it reaches the battery, half on each half (PR 87, on paper, not allowed yet). Strong wind and frost, which stop them, are not counted
BOX_W = 15.      # W for the insulated box of each battery outdoors in frost, A (climate study)
CLIMATE = {"heating": ("heat_w", "120 V", 1), "cooling": ("cool_w", "120 V", .5), "drying the air": ("dry_w", "120 V", 0), "frost warmers": ("frost_w", "48 V", .5), "coil fans": ("fan_w", "24 V", .5)}      # as no_garden.py
ROOF = 6 * Z.PV["w"] / 1000; PUMP = .4      # kWh a day for plants without lamps: half of the pumps, A


def house(saving, corner=False, least=12., damp=.65):
    """corner: normal living, only the garden corner as in the saving mode. least: coldest the corner may get, C; damp: humidity from which the saving mode dries. The house model of sim/moisture; in the saving mode rooms at 17 instead of 20.5 C, cooled from 28 instead of 25 C, dried from 65 instead of 53%, garden corner between 12 and 30 instead of 18.5 and 27 C."""
    H, _ = Z.house()
    if not (saving or corner): return H, dict(H.A)
    text = Path(H.__file__).read_text(encoding="utf-8")
    for old, new in (("clip(tr - 25.0, 0.0, 1.0) * qmax", f"clip(tr - {28.0 if saving else 25.0}, 0.0, 1.0) * qmax"), ("if tg < 18.5:", f"if tg < {least}:"), ("clip(18.5 - tg, 0.0, 1.0)", f"clip({least} - tg, 0.0, 1.0)")): assert text.count(old) == 1, old; text = text.replace(old, new)
    m = types.ModuleType("house_saving"); m.__file__ = str(HERE / "house_saving.py"); exec(compile(text.replace("@njit(cache=True)", "@njit").replace("__file__", repr(H.__file__)), "house_saving", "exec"), m.__dict__)
    return m, dict(m.A, garden_max_t=30.0, **(dict(heat_set=17.0, room_rh_set=damp) if saving else {}))


def loads(H, A, saving, plants, use=None):
    d = Z.daily("saving"); lines, hourly, rooms = {}, {}, {}
    v = d["water valves held open"]; now = Z.daily("now")["water valves held open"]; f = (now["kwh"] - VALVES_SAVE) / v["kwh"]; d["water valves held open"] = {a: b * f for a, b in v.items()}
    for n, k in ((SAVING if saving else {}) | (use or {})).items(): f = k / d[n]["kwh"]; d[n] = {a: b * f for a, b in d[n].items()}
    for n, k in MORE.items(): d[n] = dict(kwh=k, A=k / Z.EFF["24 V"], B=0., room=k)
    if plants: e = PUMP / Z.EFF["24 V"]; d["plants: pumps"] = dict(kwh=PUMP, A=0., B=e, room=PUMP)
    H.PLAN["none"] = [0. * x for x in H.PLAN["full"]]
    for s in H.SITES:
        f = H.forcing(s, "winter" if plants else "none", A)
        lit = plants == "lamps" and not saving; own = f.lamp.values / 1000 * 1.09 if lit else 0.      # the winter plan of the house model: about 2 kWh of lamps a day, put out in the saving mode
        if plants and not lit: lamp = f.lamp * H.MOLKWH / 1000; f["vapor_kg"] = A["vapor_l_mol"] * (f.mol - lamp).clip(lower=0); f["lamp"] = 0.      # the plants drink only what the sun lets them
        r = H.simulate(s, opt="G as F plus an exhaust damper", a=A, d=f, base_w=1000 / 24 * sum(x["room"] for x in d.values())); kw = {n: r[c].values / 1000 / Z.EFF[b] for n, (c, b, a) in CLIMATE.items()}
        lines[s] = {n: x["A"] + x["B"] for n, x in d.items()} | {n: float(x.mean() * 24) for n, x in kw.items()} | ({"garden lamps": float(np.mean(own) * 24)} if plants == "lamps" else {}); rooms[s] = r
        hourly[s] = np.array([sum(x[h] for x in d.values()) / 24 + sum(kw[n] * (a if h == "A" else 1 - a) for n, (c, b, a) in CLIMATE.items()) + BOX_W / 1000 * (r.temp_air.values < 0) + own * (.4 if h == "A" else .6) for h in "AB"]) / .98
    return lines, hourly, rooms


SHELF = {"shoots only": dict(leaves=0, shoots=1, pumps=.02, climate=.10), "smallest with food": dict(leaves=1, shoots=1, pumps=.06, climate=.28), "small": dict(leaves=2, shoots=2, pumps=.10, climate=.56)}      # garden/smallest-garden.md (branch gate3/garden-lamps): 54 W a lit shelf at the battery, leaves 12.3 h, shoots 7.4 h, 33 and 51 g on a lit day after 15% loss; extra climate work a winter average
ALIVE_W = .02 * 1000 / 24 + (.22 + .06) * 1000 / 24      # leaves kept alive, pumps in pulses, spread evenly


def shelves(hr, g):
    """W for a lit day on the two halves together, hour by hour, lamps round noon."""
    lit = lambda h: np.clip(1 - np.maximum(0, np.abs(hr + .5 - 12.5) - h / 2 + .5), 0, 1); a, b = lit(12.3), lit(7.4)
    return 54 * (g["leaves"] * a + g["shoots"] * b) + g["pumps"] * 1000 / 24 + g["climate"] * 1000 / (12.3 if g["leaves"] else 7.4) * (a if g["leaves"] else b)


def food(state, g, dim, hardy=4):
    """g a day over the years. A shelf lives through four dark days (shoots through `hardy`); after more it starts again: shoots feed after 10 lit days, leaves after 49 (all ASSUMED there)."""
    total = 0.; dark = {"leaves": 0, "shoots": 0}; grown = {"leaves": 49, "shoots": 10}
    for x in state:
        lit = x < 1 or (x < 2 and dim)
        if not lit:
            for k, most in (("leaves", 4), ("shoots", hardy)):
                dark[k] += 1
                if dark[k] > most: grown[k] = 0
            continue
        dark = dict.fromkeys(dark, 0)
        for k, wait, grams in (("leaves", 49, 33 * g["leaves"]), ("shoots", 10, 51 * g["shoots"])):
            grown[k] += 1; total += grams * (grown[k] > wait)
    return total / len(state)


NEED = ([0, 2, 5, 7, 10, 15, 16], [12., 11., 9., 8., 6.5, 6.5, 6.], [6.] * 7)      # forecast low, C, and usable kWh above empty that the half with the rooms' unit and the other one must hold at bedtime; climate study, 2026-12-25 05:10, PROVISIONAL. Between the steps a straight line; below 0 C nobody sleeps without a hookup
HOT_A, STOP = 10., .8      # the same for the rooms' half when the low is over 24 C; and what comes on top in each half because the battery stops at 20% of its label
AGED = dict(cold=.9, limit=7)      # an aged half holds 10.3 of its 11.4 kWh in the cold; no promise for it under +7 C (climate study)


def nights(w, bed, out, joined=False, aged=False):
    """Nights a year without outside power: enough in both halves at 22 h (more in heat) and no outside power from 22 to 7 h. One joined battery needs the sum. The low is what came, not a forecast."""
    t = w.temp_air.values; i = np.flatnonzero(w.hour.values == 22); i = i[(i > 0) & (i + 9 < len(t))]; low = np.array([t[k:k + 10].min() for k in i]); own = np.array([not out[k:k + 9].any() for k in i]); y = len(t) / 8766; m = w.month.values[i]; n = lambda q: round(q.sum() / y); near = np.abs(low) <= 2
    c = bed[i - 1] * np.where(aged & (low < 10), AGED["cold"], 1.)[:, None]; least = AGED["limit"] if aged else 0
    def fits(rule):
        a = np.where(low > 24, HOT_A, np.interp(low, rule[0], rule[1])) + STOP; b = np.interp(low, rule[0], rule[2]) + STOP; return own & ((c.sum(axis=1) >= a + b) if joined else (c[:, 0] >= a) & (c[:, 1] >= b))
    o = fits(NEED); share = lambda q: round(100 * q[near].mean()) if near.any() else ""
    return dict(nights_off_grid=n(o & (low >= least)), nights_at_10_or_warmer=n(o & (low >= 10)), nights_0_or_warmer=n(low >= 0), nights_7_or_warmer=n(low >= 7), nights_10_or_warmer=n(low >= 10), nights_near_0=n(near), near_0_enough_pct=share(o), january_nights_empty_pct=round(100 * (~own)[m == 1].mean()))


def bridge(load, w, full, joined=False, reserve=RESERVE):
    """Hours that a full battery lasts without any sun in the saving mode, until the first half (or the one joined battery) is at the reserve: starting every midnight in January; median and bad tenth."""
    i = np.flatnonzero((w.hour.values == 0) & (w.month.values == 1)); i = i[i + 240 < len(w)]; use = [load.sum(axis=0) / 2] if joined else load; h = [min(np.searchsorted(np.cumsum(x[k:k + 240]), full * (1 - reserve)) for x in use) for k in i]
    return dict(january_no_sun_h=round(float(np.median(h))), january_no_sun_bad_tenth_h=round(float(np.quantile(h, .1))))


def tilted(s, tilt=30, turn=180):
    """Sun on a panel facing south, W/m2, from the same file and sky model as the other faces."""
    import pandas as pd, pvlib
    H = Z.house()[0]; w = H.weather(s); mid = w.index + pd.Timedelta("30min"); p = pvlib.solarposition.get_solarposition(mid, *H.SITES[s]); p.index = w.index
    return pvlib.irradiance.get_total_irradiance(tilt, turn, p.apparent_zenith, p.azimuth, w.dni, w.ghi, w.dhi, albedo=.2, model="isotropic").poa_global.fillna(0).clip(lower=0).values


def year(roof, more, hr, day, normal, saving, full=FULL, reserve=RESERVE, low=LOW, high=HIGH, charge=False, joined=False, dark=None):
    """roof: its third pair goes to the emptier half; more: shared evenly. low 0: always normal; low 1.1: always saving. charge: plugged in under the reserve, 1 kW into each half, until both are at 90%. joined: both halves are one battery. dark: load with the garden lamps out, from the reserve until both are over 50%."""
    n = len(roof); soc = [.8 * full] * 2; floor = reserve * full; pair = mode = plug = out_ = 0; state = np.zeros(int(day[-1]) + 1, int); bought = wasted = kwh = 0.; hours = np.zeros(3); bed = np.zeros((n, 2)); out = np.zeros(n, bool)
    for i in range(n):
        if hr[i] in (6, 14): pair = 0 if soc[0] < soc[1] else 1
        m = min(soc) / full; mode = 1 if low > 1 or m < low else 0 if m >= high else mode; load = saving if mode else normal; k = mode; out_ = int(dark is not None and (min(soc) <= floor + 1e-9 or out_ and m < .5)); load = dark if out_ else load
        if plug and min(soc) >= .9 * full: plug = 0
        for h in (0, 1):
            use = (load[0][i] + load[1][i]) / 2 if joined else load[h][i]; soc[h] += roof[i] * (.5 if joined else 2 / 3 if h == pair else 1 / 3) + more[i] / 2 - use; kwh += use
            if plug: x = min(1., max(0., full - soc[h])); soc[h] += x; bought += x; k = 2
            if soc[h] > full: wasted += soc[h] - full; soc[h] = full
            if soc[h] < floor: bought += floor - soc[h]; soc[h] = floor; k = 2; plug = int(charge)
        state[day[i]] = max(state[day[i]], k); hours[k] += 1; bed[i] = soc; out[i] = k == 2
    y = n / 8766; run = best = 0
    for x in state: run = run + 1 if x < 2 else 0; best = max(best, run)
    return dict(normal_days=round((state == 0).sum() / y), saving_days=round((state == 1).sum() / y), hookup_days=round((state == 2).sum() / y), hookup_kwh=round(bought / y), saving_hours=round(hours[1] / y), hookup_hours=round(hours[2] / y), use_kwh_day=round(kwh / n * 24, 1), wasted_kwh_day=round(wasted / n * 24, 1), longest_stretch_days=best), state, bed, out


CASES = {"six roof panels": {}, "plugged in to charge up": dict(charge=True), "always normal": dict(low=0.), "always saving": dict(low=1.1), "saving below 35%": dict(low=.35, high=.5), "saving below 70%": dict(low=.7, high=.85), "40 kWh of battery": dict(full=20.), "two modules of 14.3 kWh": dict(full=14.3), "two modules of 14.3 kWh, older: 10% less sun, battery at 80%": dict(full=.8 * 14.3), "one pack of 24.6 kWh in two halves": dict(full=12.3), "one pack of 24.6 kWh in two halves, older: 10% less sun, battery at 80%": dict(full=.8 * 12.3), "two units of 16 kWh": dict(full=16.), "two units of 16 kWh, older: 10% less sun, battery at 80%": dict(full=.8 * 16.), "one battery of 15 kWh for the whole house": dict(full=7.5, joined=True), "one battery of 15 kWh for the whole house, older: 10% less sun, battery at 80%": dict(full=6., joined=True), "and eight on the ground, 30 degrees, one battery of 15 kWh for the whole house": dict(full=7.5, joined=True),
         "older: 10% less sun, battery at 80%": dict(full=.8 * FULL), "loads 20% higher": {}, "loads 20% lower": {}, **{f"and {n}": {} for n in BOARDS}, **{f"and {n}, two modules of 14.3 kWh": dict(full=14.3) for n in list(BOARDS)[:1]}, **{f"and {n}, {m}": dict(full=v) for n in list(BOARDS)[:1] for m, v in (("two modules of 14.3 kWh, older: 10% less sun, battery at 80%", .8 * 14.3), ("one pack of 24.6 kWh in two halves", 12.3), ("one pack of 24.6 kWh in two halves, older: 10% less sun, battery at 80%", .8 * 12.3))}, **{f"and {n}, one battery of 15 kWh for the whole house": dict(full=7.5, joined=True) for n in list(BOARDS)[:1]}, **{f"and {n}, older: 10% less sun, battery at 80%": dict(full=.8 * FULL) for n in list(BOARDS)[:1]}, "and eight on the ground, 30 degrees": {}, "and eight on the ground, flat": {}, "and eight on the ground, 30 degrees, dry days only": {}, "and eight on the ground, 30 degrees, plugged in to charge up": dict(charge=True), "and eight on the ground, 30 degrees, older: 10% less sun, battery at 80%": dict(full=.8 * FULL)}


def levers(houses):
    """One change at a time against six roof panels without a garden, and against six and eight: days won."""
    (Hn, An), (Hs, As) = houses; base = [loads(H, A, k, None) for k, (H, A) in enumerate(((Hn, An), (Hs, As)))]; rows = []; states = {}; flat = Z.EFF["120 V"] * 24 * .98
    hot = lambda q: {s: x + np.array([[1.], [0.]]) * (1.1 / 4 * 24 * np.isin(Z.house()[0].weather(s).hour.values, (11, 12, 13, 14)) - 1.1) / flat for s, x in q.items()}
    sets = {"as it is": (base[0][1], base[1][1]), "rooms 18 C in winter, not 20.5": (loads(Hn, dict(An, heat_set=18.0), False, None)[1], base[1][1]),
            "one hot meal a day": (loads(Hn, An, False, None, {"cooking": .5})[1], base[1][1]),
            "a shower every second day": (loads(Hn, An, False, None, {"hot water": 1.2})[1], loads(Hs, As, True, None, {"hot water": .7})[1]),      # showers take about 0.8 of the 1.6 kWh, A
            "water heated once a day at noon, warm until about 17:30": (hot(loads(Hn, An, False, None, {"hot water": 1.1})[1]), hot(base[1][1]))}
    even = hot({s: x for s, x in base[0][1].items()}); sets["the same hot water, only heated at noon"] = ({s: base[0][1][s] + 1.6 / 1.1 * (even[s] - base[0][1][s]) for s in even}, hot(base[1][1]))
    both = (loads(Hn, dict(An, heat_set=18.0), False, None, {"cooking": .5, "hot water": .7})[1], loads(Hs, As, True, None, {"hot water": .7})[1]); shift = {s: hot(base[1][1])[s] - base[1][1][s] for s in both[0]}; sets["all four together"] = tuple({s: q[s] + .7 / 1.1 * shift[s] for s in q} for q in both)
    for s in Hn.SITES:
        w = Z.house()[0].weather(s); hr = w.hour.values; days = w.day.values; day = ((days - days.min()) / np.timedelta64(1, "D")).astype(int); mon = w.groupby("day").month.first().values; eff = Z.P["power"]["solar_efficiency"]["value"] * .98 / 1000; roof = eff * ROOF * w.flat.values
        t30 = tilted(s); turned = np.where(hr < 10, tilted(s, 40, 105), np.where(hr < 14, tilted(s, 30, 180), tilted(s, 40, 255)))      # east until 10 h, south until 14 h, then west
        for panels, more in (("six", 0. * roof), ("six and eight boards", 2.3 * .93 * t30 / 1000)):
            for name, (n, v) in sets.items():
                o, state, _, _ = year(roof, more, hr, day, n[s], v[s]); rows.append(dict(panels=panels, change=name, city=s, **o)); states[panels, name, s] = (state, mon)
        for name, sun in (("the eight fixed at 60 degrees", tilted(s, 60)), ("the eight turned by hand: east, south, west", turned)): rows.append(dict(panels="six and eight boards", change=name, city=s, **year(roof, 2.3 * .93 * sun / 1000, hr, day, base[0][1][s], base[1][1][s])[0]))
    for panels in ("six", "six and eight boards"):      # each month is taken from the place where the house stands then; the battery's state at the moves is not carried over
        for s, winter in [(s, q) for s in Hn.SITES for q in ((11, 12, 1, 2), (10, 11, 12, 1, 2, 3))]:
            away, there = ((6, 7, 8, 9), "Seattle") if s == "Phoenix" else (winter, "Phoenix"); a, m = states[panels, "as it is", s]; b, mb = states[panels, "as it is", there]; y = len(m) / 365.25; c = [round(((a == k) & ~np.isin(m, away)).sum() / y + ((b == k) & np.isin(mb, away)).sum() / y) for k in range(3)]
            rows.append(dict(panels=panels, change="moving with the season, " + ("four" if len(winter) == 4 else "six") + " months away", city=s, normal_days=c[0], saving_days=c[1], hookup_days=c[2]))
    was = {(r["panels"], r["city"]): r for r in rows if r["change"] == "as it is"}
    for r in rows: b = was[r["panels"], r["city"]]; r["normal_days_won"] = r["normal_days"] - b["normal_days"]; r["hookup_days_saved"] = b["hookup_days"] - r["hookup_days"]
    return rows


if __name__ == "__main__":
    rows, months, table = [], [], []
    houses = [house(False), house(True)]
    for plants, name in ((None, "no garden"), ("sun", "a few plants, no lamps"), ("lamps", "small garden, 2 kWh of lamps while living normally")):
        (ln, hn, rn), (ls, hs, rs) = (loads(H, A, k == 1, plants) for k, (H, A) in enumerate(houses))
        for s in ln:
            w = Z.house()[0].weather(s); hr = w.hour.values; days = w.day.values; first = days.min(); day = ((days - first) / np.timedelta64(1, "D")).astype(int); mon = w.groupby("day").month.first().values; eff = Z.P["power"]["solar_efficiency"]["value"] * .98 / 1000; roof = eff * ROOF * w.flat.values; dry = w.day.map(Z.dry_days(s)).fillna(False).values.astype(float); t30 = tilted(s)
            for n in ln[s]: table.append(dict(garden=name, city=s, line=n, normal_kwh_day=round(ln[s][n], 2), saving_kwh_day=round(ls[s].get(n, 0), 2)))
            table.append(dict(garden=name, city=s, line="TOTAL", normal_kwh_day=round(sum(ln[s].values()), 1), saving_kwh_day=round(sum(ls[s].values()), 1)))
            for case, k in CASES.items():
                f = 1.2 if "20% higher" in case else .8 if "20% lower" in case else 1.; sun = .9 if "older" in case else 1.; more = np.zeros(len(w)) if "ground" not in case else eff * 8 * Z.PV["w"] / 1000 * (w.flat.values if "flat" in case else t30) * (dry if "dry" in case else 1.)
                for n, kw in BOARDS.items(): more = kw * .93 * t30 / 1000 if n in case else more
                o, state, bed, out = year(roof * sun, more * sun, hr, day, hn[s] * f, hs[s] * f, **k); rows.append(dict(garden=name, city=s, case=case, **o, **nights(w, bed, out, k.get("joined", False), "older" in case), **bridge(hs[s] * f, w, k.get("full", FULL), k.get("joined", False))))
                if plants is None and case in ("six roof panels", "and eight boards of 2.3 kW that may stay on in the wet", "and eight on the ground, 30 degrees", "and eight on the ground, 30 degrees, dry days only"):
                    for size, g in SHELF.items():
                        for dim in (False, True):
                            watts = shelves(hr, g) / 1000 / .98; still = (ALIVE_W * g["leaves"] if g["leaves"] else g["pumps"] * 1000 / 24) / 1000 / .98; part = np.array([.4, .6]); a = hn[s] + part[:, None] * watts; off = hs[s] + part[:, None] * still; b = hs[s] + part[:, None] * watts if dim else off
                            o, lived, bed2, out2 = year(roof * sun, more * sun, hr, day, a, b, dark=off if dim else None, **k); rows.append(dict(garden=f"{size} garden, lit " + ("until the battery is nearly empty" if dim else "while living normally"), city=s, case=case, **o, **nights(w, bed2, out2), food_g_day=round(food(lived, g, dim)), food_low_g_day=round(food(lived, g, dim, 1))))
                if case in ("six roof panels", "and eight boards of 2.3 kW that may stay on in the wet", "and eight on the ground, 30 degrees"):
                    for q in range(1, 13): months.append(dict(garden=name, panels=case, city=s, month=q, **{t: round((state[mon == q] == v).sum() / (mon == q).sum() * 100) for v, t in enumerate(("normal_pct", "saving_pct", "hookup_pct"))}))
            r = rs[s]; print(name, s, "saving mode rooms: low %.1f, high %.1f C, hours a year over 65%%: %d, over 70%%: %d" % (r.t_room.min(), r.t_max.max(), (r.rh_room > .65).sum() / 3, (r.rh_room > .70).sum() / 3), flush=True)
    won = levers(houses); keys = list(dict.fromkeys(k for x in rows for k in x)); rows = [{k: x.get(k, "") for k in keys} for x in rows]; won = [{k: x.get(k, "") for k in won[0]} for x in won]
    for f, x in (("offgrid.csv", rows), ("offgrid_loads.csv", table), ("offgrid_months.csv", months), ("offgrid_levers.csv", won)):
        with open(HERE / f, "w", newline="", encoding="utf-8") as o: w = csv.DictWriter(o, x[0], lineterminator="\n"); w.writeheader(); w.writerows(x)
