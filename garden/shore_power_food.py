# SPDX-License-Identifier: GPL-3.0-or-later
"""Food with and without outside power, with 2, 1 or 0 batches of mushrooms.   python garden/shore_power_food.py   (about 5 minutes)
Basis: six panels fixed on the roof, and none, four or eight more on hinges at the house, tilted 50 degrees to the south and never in: the best case, because shade, wind, moves and a side that faces elsewhere are not counted.
Outside power "none": lamps run on sun and battery only, in winter mode too; outside_kwh_year is then what the house itself lacks for everything else. "up to N": the crop program may plan N kWh a day more than the sun gives, and lamps never have to stop.
Care time: 34 minutes a day in every case, as in the plan; mushrooms take 4 of them per batch. A month that cannot run the full garden of 15 kinds takes the better of winter mode and a part garden (at least 5 kinds, no food groups asked, no crop over 20%). CALCULATED."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import json
import numpy as np, pandas as pd
import solar_places as S
import spare_weight as W
import spare_weight_days as D
from harvest_target import PLAN, RESTART

PLACES = {"6 panels": 0, "10 panels": 4, "14 panels": 8}
SHORE = {"none": 0} | {f"up to {n} kWh a day": n for n in (4, 12)}; MUSH = {3: 2, 2: 1, 1: 0, 0: -1}; LAMP = {2.8: "expected", 2.65: "low", 3.05: "high"}; W.LAMPS.update({k: e for e, k in LAMP.items()})
# umol of light per joule from the battery, whole garden, from the garden lamp study (on paper): shelves 2.7 (2.5 to 2.9), root trays and vines 2.9 (2.8 to 3.25); their mix here 2.8, 2.65 and 3.05
SHELVES = 2.79 - 0.5; SKY = {2.0: "as chosen", 1.74: "as drawn"}      # m2: 2.79 of leaf area (1.39 high, 1.0 low, 0.4 tray), 0.5 of it microgreens; skylight glass. A smaller one takes light from the crops and heat from the garden; its smaller heat loss is not counted
JOBS = [(p, u, k, 2.8, 2.0, s) for p in PLACES for u in MUSH for k in SHORE for s in D.SITES if u < 3 or not PLACES[p]] + [(p, 1, k, l, q, s) for l, q in ((2.8, 1.74), (2.65, 1.74), (3.05, 2.0)) for p in PLACES for k in SHORE for s in D.SITES if SHORE[k] != 4]; dispatch = D.dispatch


def one(a):
    place, batches, shore, lamp, sky, site = a; S.dark = 1 - sky / S.H.SKY_M2; m2 = W.C.BASE["area"] | dict(shelves=SHELVES, root_trays=1.0); ground = PLACES[place]; S.H.crop_sun, S.H.forcing = S.crop_sun, S.forcing; u = MUSH[batches]; kwh = SHORE[shore]
    D.dispatch = lambda r, winter, *b, **k: dispatch(r, np.full(len(r), kwh > 0), *b, **k)
    c = D.case(**(PLAN | dict(mush=u, lamp=LAMP[lamp], roof=S.SIX_ROOF)), panels=ground, area=m2, labor=34.0, energy_extra=-0.2 * u - (W.HOT - W.HOT_C) + kwh); part = D.case(**(PLAN | dict(mush=u, lamp=LAMP[lamp], roof=S.SIX_ROOF)), panels=ground, guard=False, area=m2, labor=34.0, energy_extra=c["relax"]["energy_extra"], min_crops=5, groups=[])
    full, winter = S.months((a, c, site, "damper in use")), S.months((a, c, site, "damper in use"), range(1, 13)); out = []
    for f, w, p in zip(full, winter, S.months((a, part, site, "damper in use"))):
        r = f if f["runs"] and f["grams"] >= w["grams"] else max(w, p, key=lambda z: z["grams"])
        out.append(dict(place=place, mushroom_batches=batches, outside_power=shore, lamp_umol_j=lamp, skylight_m2=sky, light=(r["lamp_kwh"] - r["lamp_lost_kwh"]) * S.H.MOLKWH, site=site, month=r["month"], grams=r["grams"], mushrooms=r["mushrooms_g"], runs=r is f, mode="full" if r is f else "winter" if r is w else "part", outside=r["outside_kwh"], lamps=r["lamp_kwh"] - r["lamp_lost_kwh"], kinds=len(json.loads(r["mix"])) + (batches > 0) if r["mix"] else 3 + (batches > 0)))
    return out


def main():
    with ProcessPoolExecutor(3) as ex: T = pd.DataFrame([r for x in ex.map(one, JOBS) for r in x])
    k = ["place", "mushroom_batches", "outside_power", "lamp_umol_j", "skylight_m2", "site"]; g = T.groupby(k, sort=False)
    R = pd.DataFrame(dict(year=g.grams.mean(), year_four_moves=g.grams.mean() - 4 * RESTART * g.mushrooms.mean(), plants=g.grams.mean() - g.mushrooms.mean(), months_with_the_full_garden=g.runs.sum(), months_in_winter_mode=g["mode"].agg(lambda x: (x == "winter").sum()), kinds_of_food=g.kinds.mean(), lamps_kwh_day=g.lamps.mean(), light_pct=100 * g.light.mean() / sum(S.H.PLAN["full"]), outside_kwh_year=g.outside.mean() * 365, outside_kwh_day_worst_month=g.outside.max())).round(1).reset_index()
    R.to_csv(Path(__file__).parent / "shore_power_food.csv", index=False, lineterminator="\n")
    for v in ("year", "plants", "outside_kwh_year", "outside_kwh_day_worst_month", "light_pct", "months_with_the_full_garden", "kinds_of_food"): p = R.pivot_table(index=k[:5], columns="site", values=v, sort=False); p["mean"] = p.mean(axis=1); print(v); print(p.round(0).to_string())


if __name__ == "__main__": main()
