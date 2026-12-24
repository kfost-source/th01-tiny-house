# SPDX-License-Identifier: GPL-3.0-or-later
"""How much more garden would reach 800 g/day? Adds shelves with 4 more minutes of care each. Run after crop_optimizer.py."""
import pandas as pd
from crop_optimizer import BASE, HERE, climate, solve

CL = climate(); rows = []
for city, m in (("Denver", 4), ("Phoenix", 4), ("Seattle", 6), ("Atlanta", 6)):
    for add in (0, 1, 2, 3, 4):
        o = BASE | dict(area=BASE["area"] | {"shelves": 2.0 + add}, labor=30 + 4 * add); r = solve(CL[city, m], "exp", o, goal="grams"); q = solve(CL[city, m], "exp", o | dict(drying=60, energy_extra=30), goal="grams")
        rows.append(dict(site=city, month=m, extra_shelves_m2=add, care_min=o["labor"], grams=r["grams"], grams_if_drying_and_power_grow=q["grams"], vapor_l=q["vapor"], electricity_kwh=q["lamp_kwh"] + q["dry_kwh"] + q["heat_cool_kwh"], electricity_left_kwh=q["left_kwh"], stops=r["full"]))
T = pd.DataFrame(rows).round(1); T.to_csv(HERE / "reach_target.csv", index=False); print(T.to_string(index=False))
