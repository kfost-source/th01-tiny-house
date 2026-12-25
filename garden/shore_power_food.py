# SPDX-License-Identifier: GPL-3.0-or-later
"""Food with and without outside power, with 2, 1 or 0 batches of mushrooms.   python garden/shore_power_food.py   (about 5 minutes)
Basis: six panels fixed on the roof and eight loose ones that lie out only on dry ground (losses per month from the electrical study, wet = 85% humidity overnight: ground_dry_share.csv); also with the loose ones left at home.
Outside power "none": lamps run on sun and battery only, in winter mode too; outside_kwh_year is then what the house itself lacks for everything else. "up to N": the crop program may plan N kWh a day more than the sun gives, and lamps never have to stop.
Care time: 34 minutes a day in every case, as in the plan; mushrooms take 4 of them per batch. A month that cannot run the full garden of 15 kinds takes the better of winter mode and a part garden (at least 5 kinds, no food groups asked, no crop over 20%). CALCULATED."""
from concurrent.futures import ProcessPoolExecutor
import json
import numpy as np, pandas as pd
import solar_places as S
import spare_weight as W
import spare_weight_days as D
from harvest_target import PLAN, RESTART

PLACES = {"eight loose panels aboard": 8, "loose panels at home": 0}; DRY = 1 - pd.read_csv(D.HERE / "ground_dry_share.csv").set_index(["city", "month"]).ground_lost_pct_85 / 100
SHORE = {"none": 0} | {f"up to {n} kWh a day": n for n in (4, 12)}; MUSH = {2: 1, 1: 0, 0: -1}
JOBS = [(p, u, k, s) for p in PLACES for u in MUSH for k in SHORE for s in D.SITES]; dispatch = D.dispatch


def one(a):
    place, batches, shore, site = a; ground = PLACES[place]; keep = {m: DRY[site, m] for m in range(1, 13)}; S.H.crop_sun, S.H.forcing = S.crop_sun, S.forcing; u = MUSH[batches]; kwh = SHORE[shore]
    D.dispatch = lambda r, winter, *b, **k: dispatch(r.assign(tilt50=r.tilt50 * r.month.map(keep)), np.full(len(r), kwh > 0), *b, **k)
    c = D.case(**(PLAN | dict(mush=u, roof=S.SIX_ROOF)), panels=ground, labor=34.0, energy_extra=-0.2 * u - (W.HOT - W.HOT_C) + kwh); part = D.case(**(PLAN | dict(mush=u, roof=S.SIX_ROOF)), panels=ground, guard=False, labor=34.0, energy_extra=c["relax"]["energy_extra"], min_crops=5, groups=[])
    full, winter = S.months((a, c, site, "damper in use"), keep=keep), S.months((a, c, site, "damper in use"), range(1, 13), keep); out = []
    for f, w, p in zip(full, winter, S.months((a, part, site, "damper in use"), keep=keep)):
        r = f if f["runs"] and f["grams"] >= w["grams"] else max(w, p, key=lambda z: z["grams"])
        out.append(dict(place=place, mushroom_batches=batches, outside_power=shore, site=site, month=r["month"], grams=r["grams"], mushrooms=r["mushrooms_g"], runs=r is f, mode="full" if r is f else "winter" if r is w else "part", outside=r["outside_kwh"], lamps=r["lamp_kwh"] - r["lamp_lost_kwh"], kinds=len(json.loads(r["mix"])) + (batches > 0) if r["mix"] else 3 + (batches > 0)))
    return out


def main():
    with ProcessPoolExecutor(3) as ex: T = pd.DataFrame([r for x in ex.map(one, JOBS) for r in x])
    k = ["place", "mushroom_batches", "outside_power", "site"]; g = T.groupby(k, sort=False)
    R = pd.DataFrame(dict(year=g.grams.mean(), year_four_moves=g.grams.mean() - 4 * RESTART * g.mushrooms.mean(), plants=g.grams.mean() - g.mushrooms.mean(), months_with_the_full_garden=g.runs.sum(), months_in_winter_mode=g["mode"].agg(lambda x: (x == "winter").sum()), kinds_of_food=g.kinds.mean(), lamps_kwh_day=g.lamps.mean(), outside_kwh_year=g.outside.mean() * 365, outside_kwh_day_worst_month=g.outside.max())).round(1).reset_index()
    R.to_csv(D.HERE / "shore_power_food.csv", index=False, lineterminator="\n")
    for v in ("year", "plants", "outside_kwh_year", "outside_kwh_day_worst_month", "months_with_the_full_garden", "kinds_of_food"): p = R.pivot_table(index=k[:3], columns="site", values=v, sort=False); p["mean"] = p.mean(axis=1); print(v); print(p.round(0).to_string())


if __name__ == "__main__": main()
