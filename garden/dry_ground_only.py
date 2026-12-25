# SPDX-License-Identifier: GPL-3.0-or-later
"""What the harvest loses if ground panels may lie out only on dry ground.   python garden/dry_ground_only.py   (about 1 minute)
First estimate: the ground panels are cut by the share of their yearly sun that electrical expects to lose (ESTIMATE, 2026-12-25), the same in every month. Damp winters lose more than that and dry summers less. "none at all" is the floor. CALCULATED."""
from concurrent.futures import ProcessPoolExecutor
import pandas as pd
import outside_screens as O  # noqa: F401
import spare_weight_days as D
from harvest_target import PLAN, RESTART

LOST = dict(Denver=.14, Minneapolis=.79, Seattle=.95, Phoenix=.06, Atlanta=.86)
GROUND = {"every day, as in the plan": lambda s: 8.0, "dry ground only": lambda s: 8 * (1 - LOST[s]), "none at all": lambda s: 0.0}


def main():
    jobs = [(n, D.case(**PLAN, panels=f(s)), s, "damper in use") for n, f in GROUND.items() for s in D.SITES]
    with ProcessPoolExecutor(3) as ex: T = pd.DataFrame([r for x in ex.map(D.one, jobs) for r in x])
    rows = []
    for (c, s), t in T.groupby(["case", "site"], sort=False):
        w = t[t.month.between(3, 10)]; m = t.mushrooms_g.mean(); rows.append(dict(ground_panels=c, site=s, year=t.grams.mean(), year_four_moves=t.grams.mean() - 4 * RESTART * m, mar_oct=w.grams.mean(), mar_oct_four_moves=w.grams.mean() - 4 * RESTART * m, no_mushrooms=t.grams.mean() - m, mar_oct_no_mushrooms=w.grams.mean() - m, full_garden_months=int(t.runs.sum()), outside_kwh_day=t.outside_kwh.mean(), outside_kwh_day_worst_month=t.outside_kwh.max()))
    R = pd.DataFrame(rows).round(1); R.to_csv(D.HERE / "dry_ground_only.csv", index=False, lineterminator="\n"); print(R.to_string(index=False)); print(R.groupby("ground_panels", sort=False)[["year", "year_four_moves", "no_mushrooms"]].mean().round(0).to_string())


if __name__ == "__main__": main()
