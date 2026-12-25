# SPDX-License-Identifier: GPL-3.0-or-later
"""Food with and without outside power, without mushrooms, for three growing areas.   python garden/shore_power_food.py   (about 5 minutes)
Basis: six panels fixed on the roof, and none or eight more on the ground, tilted 50 degrees to the south, out every day: only if ground panels are allowed one day, and the best case.
Outside power "none": lamps run on sun and battery only, in winter mode too; outside_kwh_year is then what the house itself lacks for everything else. "up to N": the crop program may plan N kWh a day more than the sun gives, and lamps never have to stop.
Care time: 34 minutes a day in every case, as in the plan. A month that cannot run the full garden of 15 kinds takes the better of winter mode and a part garden (at least 5 kinds, no food groups asked, no crop over 20%). CALCULATED."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import json
import numpy as np, pandas as pd
import solar_places as S
import spare_weight as W
import spare_weight_days as D
from harvest_target import PLAN, RESTART

PLACES = {"6 panels": 0, "14 panels": 8}
SHORE = {"none": 0} | {f"up to {n} kWh a day": n for n in (4, 12)}; MUSH = {1: 0, 0: -1}; LAMP = {2.8: "expected", 2.65: "low", 3.05: "high"}; W.LAMPS.update({k: e for e, k in LAMP.items()})
# umol of light per joule from the battery, whole garden, from the garden lamp study (on paper): shelves 2.7 (2.5 to 2.9), root trays and vines 2.9 (2.8 to 3.25); their mix here 2.8, 2.65 and 3.05
SKY = {2.0: "as chosen", 1.74: "as drawn"}; MICRO = 0.5      # m2: skylight glass; microgreens, part of the leaf area. Leaf areas: 2.28 without the top shelf nobody can reach (provisional), 2.56 with loose trays, 2.79 before. A smaller skylight takes light from the crops and heat from the garden; its smaller heat loss is not counted
JOBS = [(p, 0, k, l, q, m, s) for l, q, m in ((2.8, 2.0, 2.28), (2.8, 2.0, 2.56), (2.8, 2.0, 2.79), (2.65, 2.0, 2.28), (3.05, 2.0, 2.28), (2.8, 1.74, 2.28)) for p in PLACES for k in SHORE for s in D.SITES if SHORE[k] != 4 or (l, q, m) == (2.8, 2.0, 2.28)]; dispatch = D.dispatch
ROOTS, CARE, MORE = 1.0, 34.0, {}      # m2 of root trays, minutes of care a day, further limits of the crop program; another floor plan sets its own (plan5_food.py)

LEAF_LOSS = 0.15      # of leaves, herbs and shoots: trimmed, wilted or spoiled, ASSUMED, the same in the garden studies. The yields of fruit, tubers and beans hold their own losses already (crops.csv)


def leaf_share(r):
    """Part of the plants' weight that is leaves, herbs and shoots; winter mode grows nothing else."""
    m = json.loads(r["mix"]) if r["mix"] else {}; g = {c: x[1] for c, x in m.items()}
    return sum(v for c, v in g.items() if W.C.C.group[c] in ("leaves", "herbs", "microgreens")) / sum(g.values()) if g else 1.0


def one(a):
    place, batches, shore, lamp, sky, leaf, site = a; S.dark = 1 - sky / S.H.SKY_M2; m2 = W.C.BASE["area"] | dict(shelves=leaf - MICRO, root_trays=ROOTS); ground = PLACES[place]; S.H.crop_sun, S.H.forcing = S.crop_sun, S.forcing; u = MUSH[batches]; kwh = SHORE[shore]
    D.dispatch = lambda r, winter, *b, **k: dispatch(r, np.full(len(r), kwh > 0), *b, battery_first=True, **k)
    c = D.case(**(PLAN | dict(mush=u, lamp=LAMP[lamp], roof=S.SIX_ROOF)), panels=ground, area=m2, labor=CARE, energy_extra=-0.2 * u - (W.HOT - W.HOT_C) + kwh, **MORE); part = D.case(**(PLAN | dict(mush=u, lamp=LAMP[lamp], roof=S.SIX_ROOF)), panels=ground, guard=False, area=m2, labor=CARE, energy_extra=c["relax"]["energy_extra"], **(MORE | dict(min_crops=5, groups=[])))
    full, winter = S.months((a, c, site, "damper in use")), S.months((a, c, site, "damper in use"), range(1, 13)); out = []
    for f, w, p in zip(full, winter, S.months((a, part, site, "damper in use"))):
        r = f if f["runs"] and f["grams"] >= w["grams"] else max(w, p, key=lambda z: z["grams"])
        out.append(dict(place=place, mushroom_batches=batches, outside_power=shore, lamp_umol_j=lamp, skylight_m2=sky, leaf_m2=leaf, light=(r["lamp_kwh"] - r["lamp_lost_kwh"]) * S.H.MOLKWH, site=site, month=r["month"], grams=r["grams"], mushrooms=r["mushrooms_g"], leafy=leaf_share(r) * (r["grams"] - r["mushrooms_g"]), runs=r is f, mode="full" if r is f else "winter" if r is w else "part", limits=r["full"], mix=r["mix"], outside=r["outside_kwh"], lamps=r["lamp_kwh"] - r["lamp_lost_kwh"], kinds=len(json.loads(r["mix"])) + (batches > 0) if r["mix"] else 3 + (batches > 0)))
    return out


def main():
    with ProcessPoolExecutor(3) as ex: T = pd.DataFrame([r for x in ex.map(one, JOBS) for r in x])
    k = ["place", "mushroom_batches", "outside_power", "lamp_umol_j", "skylight_m2", "leaf_m2", "site"]; g = T.groupby(k, sort=False)
    R = pd.DataFrame(dict(year=g.grams.mean(), leafy=g.leafy.mean(), year_after_losses=g.grams.mean() - LEAF_LOSS * g.leafy.mean(), year_four_moves=g.grams.mean() - 4 * RESTART * g.mushrooms.mean(), plants=g.grams.mean() - g.mushrooms.mean(), months_with_the_full_garden=g.runs.sum(), months_in_winter_mode=g["mode"].agg(lambda x: (x == "winter").sum()), kinds_of_food=g.kinds.mean(), lamps_kwh_day=g.lamps.mean(), light_pct=100 * g.light.mean() / sum(S.H.PLAN["full"]), outside_kwh_year=g.outside.mean() * 365, outside_kwh_day_worst_month=g.outside.max())).round(1).reset_index()
    R.to_csv(Path(__file__).parent / "shore_power_food.csv", index=False, lineterminator="\n")
    for v in ("year", "leafy", "year_after_losses", "outside_kwh_year", "outside_kwh_day_worst_month", "light_pct", "months_with_the_full_garden", "kinds_of_food"): p = R.pivot_table(index=k[:6], columns="site", values=v, sort=False); p["mean"] = p.mean(axis=1); print(v); print(p.round(0).to_string())


if __name__ == "__main__": main()
