# SPDX-License-Identifier: GPL-3.0-or-later
"""What does keeping the plants' water cost in food, and can a closed garden reach 800 g/day? Run after crop_optimizer.py.

Climate electricity comes from the house model (sim/moisture), damper shut or in use.
A month under winter level counts as 298 g, the winter mode harvest, partly on outside power."""
import pandas as pd
import crop_optimizer as C

FLOOR = 298; rows = []
for closed in (False, True):
    for (s, m), cl in C.climate(closed).items():
        for add in (0, 2, 4):
            r = C.solve(cl, "exp", C.BASE | dict(area=C.BASE["area"] | {"shelves": 2.0 + add}, labor=30 + 4 * add), goal="grams")
            rows.append(dict(garden="damper shut" if closed else "damper in use", site=s, month=m, extra_shelves_m2=add, grams=round(r["grams"], 1) if r else None))
T = pd.DataFrame(rows); T.to_csv(C.HERE / "closed_or_vented.csv", index=False)
T["counted"] = T.grams.fillna(0).clip(lower=FLOOR); K = ["extra_shelves_m2", "garden"]
y = T.groupby(K + ["site"]).counted.mean().unstack("garden"); y["cost"] = y["damper in use"] - y["damper shut"]; print(y.unstack("site").round(0).to_string())
print(T.groupby(K).grams.agg(best_month="max", months_at_800=lambda g: int((g >= 800).sum())).to_string())
