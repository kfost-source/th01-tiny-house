# SPDX-License-Identifier: GPL-3.0-or-later
"""Outside screens: what they cost vines and trays in sun, by city and month, and how long people have when cooling is lost and the screens stay as they are. python sim/moisture/garden_screens.py
Needs the hourly crop light of sim/daylight/crop_by_window.py. The screens' wind limit is left out, so the loss is a little too high."""
import numpy as np, pandas as pd
import house as H
import three_days as D
import unit_lost as U
from house import A, glass, val, SKY_M2
DENSE, OPEN = .15, .30       # share of sun and light passed: maker's 0.05 and 0.11 behind double glass, visible 0.28 for the open white fabric; edges and gaps added. ASSUMED
M2 = H.zone("sun_wall")[0], H.zone("root_trays")[0]
def hot(d): return d.temp_air.rolling(168, min_periods=1).max() > 25      # the control system's hot season: over 25 C outdoors in the last 7 days
AUTO = lambda d: (d.temp_air > 18) & (d.south > 200)
above = lambda t: (lambda d: hot(d) & (d.temp_air > t)); never = lambda d: d.temp_air > 99
# garden window, skylight, other glass, what they pass when down
RULES = {"plan until now: inside shades, 18 C and sun on the glass": (AUTO, AUTO, never, .25, .25, 1.0),
         "all glass above 22 C": (above(22),) * 3 + (DENSE,) * 3, "all glass above 25 C": (above(25),) * 3 + (DENSE,) * 3, "all glass above 28 C": (above(28),) * 3 + (DENSE,) * 3, "all glass above 30 C": (above(30),) * 3 + (DENSE,) * 3,
         "above 22 C, garden window above 28 C": (above(28), above(22), above(22)) + (DENSE,) * 3, "above 22 C, garden window above 30 C": (above(30), above(22), above(22)) + (DENSE,) * 3,
         "above 22 C, garden window with open fabric": (above(22),) * 3 + (OPEN, DENSE, DENSE), "above 22 C, garden window always open": (never, above(22), above(22)) + (1.0, DENSE, DENSE), "above 22 C, garden window and skylight always open": (never, never, above(22)) + (1.0, 1.0, DENSE)}


def light(site):
    d = H.weather(site); q = pd.read_csv(H.ROOT / f"_scratch/daylight/crop_by_window/{site}.csv.gz"); q.index = pd.DatetimeIndex(pd.to_datetime(q.pop("time"), utc=True)); assert q.index.isin(d.index).all(); return d, q.reindex(d.index).fillna(0.0)      # hours without sun are left out of that file


def passes(d, rule):
    g, s, r, pg, ps, pr = RULES[rule]; f = lambda on, p: np.where(on(d), p, 1.0); return dict(garden=f(g, pg), sky=f(s, ps), south=f(s if rule.startswith("plan") else r, ps if rule.startswith("plan") else pr), other=f(r, pr))


def sun(site, w, s, r):      # hard case of three_days.py, light outside colour, screens fixed as they are
    v = H.forcing(site, "full"); wet = v.vapor_kg.values * .4 * np.where(v.flat > 20, .5, .25); d = H.forcing(site, "full", A | dict(shade_pass=1.0)); k = val("sun", "shgc_south") * A["glass_angle_dirt"]
    garden = d.south * k * glass("south", True) * w; rest = d.south * k * (glass("south") - glass("south", True)) * r; sky = d.flat * k * SKY_M2 * s
    d["sun_garden"] = garden * A["stay_window"] + sky * A["stay_sky"]; d["sun_room"] = garden + rest + sky - d.sun_garden + r * k * (d.east * glass("rear") + d.north * glass("far")) + D.skin(d) * .25 / .6
    d["vapor_kg"] = wet; d["lamp"] = 0.0; d["src"] = D.SRC[0] + np.where(d.hour == 18, D.SRC[1], 0.0) + 2.5 / 24; return d


if __name__ == "__main__":
    rows = []
    for site in H.SITES:
        d, q = light(site); mo = d.month.values; days = d.groupby("month").day.nunique(); m = lambda x: pd.Series(np.asarray(x)).groupby(mo).sum() / days; full = {z: m(sum(q[f"{z}_{g}"] for g in ("garden", "south", "sky", "other"))) for z in ("vines", "trays")}; managed = None
        for rule in RULES:
            p = passes(d, rule); got = {z: m(sum(q[f"{z}_{g}"].values * p[g] for g in p)) for z in full}; managed = managed or got; down = pd.Series(np.minimum(p["sky"], p["other"]) < 1)[d.flat.values > 50].groupby(mo[d.flat.values > 50]).mean() * 100
            for k in range(1, 13): rows.append(dict(site=site, rule=rule, month=k, vines_open=full["vines"][k], vines=got["vines"][k], vines_lost_share=1 - got["vines"][k] / full["vines"][k], vines_against_plan=got["vines"][k] / managed["vines"][k] - 1, trays_open=full["trays"][k], trays=got["trays"][k], trays_lost_share=1 - got["trays"][k] / full["trays"][k], trays_against_plan=got["trays"][k] / managed["trays"][k] - 1, screens_down_pct_of_daylight=down[k]))
    T = pd.DataFrame(rows).round(3); T.to_csv(H.HERE / "garden_screens.csv", index=False, lineterminator="\n")
    for z in ("vines", "trays"): print(z, "share of open-glass sun lost, %"); print((T.pivot_table(index=["rule", "site"], columns="month", values=f"{z}_lost_share", sort=False) * 100).round(0).astype(int).to_string())
    T["mol"] = T.vines * M2[0] + T.trays * M2[1]; print((T.pivot_table(index="rule", columns="site", values="mol", sort=False)).round(1).to_string(), "\nJuly\n", T[T.month == 7].pivot_table(index="rule", columns="site", values="mol", sort=False).round(1).to_string())
    print("mol per kWh", H.MOLKWH); rows = []; H.run = U.patched(*(D.SHUT + D.CROSS + D.START(28.0, 29.0, .55))); a = A | D.OFF | D.HARD | dict(hp_heat_w=0.0)
    for site in ("Phoenix", "Atlanta", "Denver"):      # cooling lost at any daylight hour, April to October; nobody touches the screens
        d = H.weather(site).reset_index(drop=True); states = {}; at = [i for i in d.index[d.month.between(4, 10) & d.hour.between(6, 18)] if i + 12 <= len(d) and d.year[i] == d.year[i + 11]]
        for rule in RULES:
            if rule.startswith("plan"): continue
            p = passes(d, rule); x = []
            for i in at:
                key = (round(p["garden"][i], 2), round(p["sky"][i], 2), round(p["other"][i], 2))
                if key not in states: states[key] = (sun(site, *key).reset_index(drop=True), {})
                f, done = states[key]
                if i not in done: done[i] = D.crossed(H.simulate(site, opt=D.B, a=a, d=f.iloc[i:i + 12], base_w=D.STRICT_W), 32)
                x.append(done[i])
            x = np.array(x); j = int(np.argmin(x)); rows.append(dict(site=site, rule=rule, shortest_h_to_32C=x[j], at_hour=d.hour[at[j]], at_month=d.month[at[j]], outdoors_then=d.temp_air[at[j]], one_in_100_h=np.quantile(x, .01), under_1h_pct=100 * (x < 1).mean(), under_1h_hours_a_year=(x < 1).sum() / 3))
        up = states[(1.0, 1.0, 1.0)][1] if (1.0, 1.0, 1.0) in states else {}
        if up: s = pd.DataFrame(dict(t=[d.temp_air[i] for i in up], h=list(up.values()))); print(site, "no screens down, shortest hours to 32 C by outdoor temperature:", s.groupby(pd.cut(s.t, [-20, 16, 18, 20, 22, 24, 26, 28, 30]), observed=True).h.min().round(2).to_dict())
    R = pd.DataFrame(rows).round(2); R.to_csv(H.HERE / "garden_screens_time.csv", index=False, lineterminator="\n"); print(R.to_string(index=False))
