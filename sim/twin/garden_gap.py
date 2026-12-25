# SPDX-License-Identifier: GPL-3.0-or-later
"""Why food's sums give 335 g a day with fourteen panels and offgrid.py at most 91 (79 since the 15% loss counts for shoots too): food's garden put through the twin's battery, one step at a time.
    python garden_gap.py <electronics/power> <garden folder of branch gate1/food-choices, with _scratch/weather beside it>   writes garden_gap.csv
Food's code runs first in a process of its own, because both use a module called house. ASSUMED: a dark day gives under half of the planned light; more than 4 in a row kill; shoots feed again after 10 days with light, leaves after 49, the rest after 70. Sunlight counts for the crops at the window and on the root trays, not for the shelves. The lamps go fully on or off, hour by hour, or dim. A separate reader corrected the first version."""
import json, pickle, subprocess, sys, tempfile
from pathlib import Path
import numpy as np, pandas as pd
CITIES = ["Denver", "Minneapolis", "Seattle", "Phoenix", "Atlanta"]


def food(folder, site, to):
    """Food's own run, 14 panels, no extra power for the garden: harvest by month, and the hourly books of the full garden."""
    sys.path.insert(0, folder); import shore_power_food as F
    books, old = [], F.dispatch
    def spy(r, winter, *b, **k): o = old(r, winter, *b, **k); books.append((r.copy(), o)); return o
    def leaves(q):
        m = json.loads(q["mix"]) if q["mix"] else {}; pick = lambda names, i: sum(x[i] for c, x in m.items() if F.W.C.C.group[c] in names); part.append((pick(("microgreens",), 1), pick(("leaves", "herbs", "microgreens"), 2), sum(x[2] for x in m.values()))); return share(q)
    part, share = [], F.leaf_share; F.leaf_share = leaves; F.dispatch = spy; t = pd.DataFrame(F.one(("14 panels", 0, "none", 2.8, 2.0, 2.28, site))); t[["shoots", "leaf_mol", "all_mol"]] = part; r, o = books[0]      # the first of the three books is the full garden
    pickle.dump((t, r[["lamp", "total_w", "dry_w", "cool_w", "heat_w", "fan_w"]], o[0]), open(to, "wb"))


def walk(site, t, r, lost):
    import offgrid as O
    Z = O.Z; w = Z.house()[0].weather(site); assert len(w) == len(r); hr = w.hour.values; days = w.day.values; day = ((days - days.min()) / np.timedelta64(1, "D")).astype(int); nd = day[-1] + 1; mon = w.groupby("day").month.first().values
    lamp = r.lamp.values / 1000; plan = np.bincount(day, lamp); given = np.bincount(day, lamp - lost) / plan; per_day = lambda x: round(float(np.sum(x)) / nd, 2)
    lit_g = t.grams.values / [np.average(given[mon == m], weights=plan[mon == m]) for m in range(1, 13)]; leafy = (t.leafy / t.grams).values; shoots = (t.shoots / t.grams).fillna(0).values; green = np.where(t.shoots > 0, leafy - shoots, leafy)      # g on a day with all lamps, by month, and the shares of the crops
    lamp_mol = np.bincount(mon, plan)[1:] / np.bincount(mon)[1:] * 2.8 * .85 * 3.6; other = (t.all_mol - t.leaf_mol).values; sun = np.where(other > 0, np.clip((t.all_mol.values - lamp_mol) / np.maximum(other, 1e-9), 0, 1), 0.)      # part of the window and tray crops' light that is sun
    def grams(share, spells, least=.5, most=4, wait=(10, 49, 70)):
        total = 0.; dark = [0] * 3; age = list(wait)
        for i, x in enumerate(share):
            m = mon[i] - 1; x3 = sun[m] + (1 - sun[m]) * x
            for q, (y, part) in enumerate(((x, .85 * shoots[m]), (x, .85 * green[m]), (x3, 1 - shoots[m] - green[m]))):
                dark[q] = dark[q] + 1 if y < least else 0; age[q] = 0 if dark[q] > most else age[q] + (y >= least)
                total += lit_g[m] * y * part * (age[q] > wait[q] or not spells)
        return round(total / len(share))
    normal, saving = O.house(False), O.house(True); ln, hn, rn = O.loads(*normal, False, None); hs = O.loads(*saving, True, None)[1][site]; hn = hn[site]
    heat = lambda q: (q.dry_w + q.cool_w + q.heat_w + q.fan_w).values / 1000; more = np.maximum(0, heat(r) - heat(rn[site])) / .9; part = np.array([.4, .6]); L = part[:, None] * lamp / .94 / .98; pumps = .3 / 24 * part
    eff = Z.P["power"]["solar_efficiency"]["value"] * .98 / 1000; roof = eff * O.ROOF * w.flat.values; t30 = O.tilted(site)
    def dim(boards, keep, switch=False, full=O.FULL):
        """The twin's two halves and saving rule; the lamps of a half take only what it holds above `keep`."""
        soc = [.8 * full] * 2; pair = mode = 0; state = np.zeros(nd, int); got = np.zeros(len(hr))
        for i in range(len(hr)):
            if hr[i] in (6, 14): pair = 0 if soc[0] < soc[1] else 1
            m = min(soc) / full; mode = 1 if m < O.LOW else 0 if m >= O.HIGH else mode; k = mode; house = hs if mode else hn
            for h in (0, 1):
                free = roof[i] * (2 / 3 if h == pair else 1 / 3) + boards[i] / 2 - house[h][i] - pumps[h]; q = min(L[h][i], max(0., soc[h] + min(free, 0.) - keep * full)); q = q if not switch or q >= L[h][i] else 0.; soc[h] += free - q - more[i] * part[h] * (q / L[h][i] if L[h][i] else 0.); got[i] += q * .94 * .98
                if soc[h] < O.RESERVE * full: soc[h] = O.RESERVE * full; k = 2
                soc[h] = min(soc[h], full)
            state[day[i]] = max(state[day[i]], k)
        return np.bincount(day, got) / plan, [round((state == j).sum() / len(hr) * 8766) for j in range(3)]
    boards = 2.3 * .93 * t30 / 1000; bigger = eff * 8 * Z.PV["w"] / 1000 * w.tilt50.values; none = O.year(roof, boards, hr, day, hn, hs)[0]
    out = dict(city=site, food_page=round((t.grams - .15 * t.leafy).mean()), food_all_lamps=grams(np.ones(nd), False), lamps_planned=per_day(lamp), lamps_given=per_day(lamp - lost), house_load_food=per_day(r.total_w.values / 1000 - lamp), house_load_twin_with_foods_climate=per_day(hn.sum(axis=0) + more), wasted_without_garden=float(none["wasted_kwh_day"]), food_with_spells=grams(given, True), food_spells_quarter=grams(given, True, .25), food_spells_three_quarters=grams(given, True, .75), food_dies_after_2=grams(given, True, .5, 2), food_dies_after_7=grams(given, True, .5, 7),
               no_garden_normal_days=none["normal_days"], no_garden_hookup_days=none["hookup_days"])
    for name, sun_, keep, switch in [(f"lamps_stop_at_{k}", boards, k / 100, False) for k in (50, 65, 70, 80)] + [("stop_at_50_on_or_off", boards, .5, True), ("stop_at_70_on_or_off", boards, .7, True), ("stop_at_50_foods_panels", bigger, .5, False)]:
        got, n = dim(sun_, keep, switch); out |= {f"{name}_g": grams(got, True), f"{name}_normal": n[0], f"{name}_hookup": n[2]}
    return out

if __name__ == "__main__":
    if sys.argv[1] == "food": food(*sys.argv[2:]); sys.exit()
    power, garden = sys.argv[1:3]; rows = []
    with tempfile.TemporaryDirectory() as tmp:
        jobs = [subprocess.Popen([sys.executable, __file__, "food", garden, s, f"{tmp}/{s}"]) for s in CITIES]; assert not any(j.wait() for j in jobs)
        for s in CITIES: rows.append(walk(s, *pickle.load(open(f"{tmp}/{s}", "rb"))))
    r = pd.DataFrame(rows).set_index("city"); r.to_csv(Path(__file__).parent / "garden_gap.csv", lineterminator="\n"); r.loc["mean"] = r.mean(); print(r.round(2).T.to_string())
