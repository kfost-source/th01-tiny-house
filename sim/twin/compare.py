# SPDX-License-Identifier: GPL-3.0-or-later
"""The twin with a battery that never runs down, beside the older house model with ideal controls, same body and same week. Writes compare.csv.    python sim/twin/compare.py"""
from concurrent.futures import ProcessPoolExecutor
import pandas as pd
import stories as S
H = S.H; WEEKS = [("floor-plan-b", "Atlanta", "2024-04-15"), ("floor-plan-b", "Denver", "2024-01-20"), ("floor-plan-b", "Phoenix", "2023-07-15"), ("floor-plan-b", "Seattle", "2024-10-10")]


def one(job, days=7):
    body, site, start = job; t0 = pd.Timestamp(start); h = S.T.Twin(body=body, site=site, start=t0 - pd.Timedelta(days=2), health=60, soc=.95, wet="never", people_do=S.household(dict(service=range(9)))); h.missed = h.cold_showers = 0; h.cooked = False
    h.run(2 * 86400, 30); zero = dict(h.sum); h.run(days * 86400, 30); u = {k: (v - zero[k]) / days for k, v in h.sum.items()}; q = h.table(); q = q[q.h > 48]
    S.X.weather_as(site); r = H.simulate(site); r = r[(r.day >= t0) & (r.day < t0 + pd.Timedelta(days=days))]; k = lambda c: r[c].sum() / 1000 / days
    pairs = dict(total_kwh_day=(u["load"], k("total_w")), lamps_kwh_day=(u["lamps"], k("lamp")), climate_machines_kwh_day=(u["room_unit"] + u["garden_side"], k("dry_w") + k("cool_w") + k("heat_w")), plant_vapour_l_day=(u["vapor"], r.vapor.sum() / days), rooms_mean_c=(q.t_room.mean(), r.t_room.mean()), humidity_mean_pct=(100 * q.rh_room.mean(), 100 * r.rh_room.mean()), humidity_ok_pct=(100 * q.rh_room.between(.4, .6).mean(), 100 * r.rh_room.between(.4, .6).mean()))
    return [dict(city=site, week_from=start, what=w, twin=round(float(a), 2), older_model=round(float(b), 2)) for w, (a, b) in pairs.items()]


if __name__ == "__main__":
    with ProcessPoolExecutor(4) as pool: d = pd.DataFrame([x for r in pool.map(one, WEEKS) for x in r])
    d.to_csv(S.HERE / "compare.csv", index=False); print(d.to_string())
