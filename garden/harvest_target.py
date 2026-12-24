# SPDX-License-Identifier: GPL-3.0-or-later
"""Three options for the 800 g/day target (SYS-014): keep the plan, about 50 kg more, or what 800 really takes. (DEC-021)

Run:  python garden/harvest_target.py      (after spare_weight.py, about 3 minutes)
Same hour-by-hour model and weights as spare_weight_days.py. No space limit is applied; the report says what has a place. CALCULATED from ASSUMED yields and weights."""
from concurrent.futures import ProcessPoolExecutor
import pandas as pd
import spare_weight_days as D

PLAN = D.STEP4
CASES = {"plan": D.case(**PLAN), "plan, 2 ground panels": D.case(**PLAN, panels=10), "plan, third mushrooms": D.case(**PLAN | dict(mush=2)), "plan, third mushrooms, 2 ground panels": D.case(**PLAN | dict(mush=2), panels=10),
         "plan, 1 m2 of shelves": D.case(**PLAN, add=1.0), "plan, third mushrooms, 1 m2 of shelves": D.case(**PLAN | dict(mush=2), add=1.0)}
for u in (1, 2):
    for a in (2.0, 3.0, 4.0, 6.0):
        for n in (12, 16, 20): CASES[f"{u + 1} batches, {a:g} m2 of shelves, {n} ground panels"] = D.case(swap=.5, mush=u, roof=1, add=a, panels=n)
for a in (1.0, 1.5, 2.5):          # finer steps near the limit
    for n in (10, 12, 14): CASES[f"3 batches, {a:g} m2 of shelves, {n} ground panels"] = D.case(swap=.5, mush=2, roof=1, add=a, panels=n)
CASES["3 batches, 2 m2 of shelves, 13 ground panels"] = D.case(swap=.5, mush=2, roof=1, add=2.0, panels=13); CASES["plan, third and fourth mushrooms"] = D.case(**PLAN | dict(mush=3))          # from the review


def main():
    pd.set_option("display.width", 250, "display.max_columns", 30, "display.max_rows", 200)
    with ProcessPoolExecutor(8) as ex: T = pd.DataFrame([r for x in ex.map(D.one, [(n, c, s, "damper in use") for n, c in CASES.items() for s in D.SITES]) for r in x])
    T["moved"] = T.grams - 4 * D.MOVE * T.mushrooms_g; w = T[T.month.between(3, 10)]; q = T[~T.month.between(3, 10)]; g = lambda t, c: t.groupby("case", sort=False)[c].mean()
    city = lambda t, c: t.groupby(["case", "site"], sort=False)[c].mean().unstack()
    R = pd.DataFrame(dict(kg=g(T, "kg"), kg_over_plan=g(T, "kg") - D.kilos(CASES["plan"]), year=g(T, "grams"), year_four_moves=g(T, "moved"), mar_oct_worst_city=city(w, "grams").min(axis=1), mar_oct_worst_city_four_moves=city(w, "moved").min(axis=1), cities_at_800=(city(w, "grams") >= 800).sum(axis=1),
                          cities_at_800_four_moves=(city(w, "moved") >= 800).sum(axis=1), nov_feb_worst_city=city(q, "grams").min(axis=1), care_min=g(T, "care_min"), care_busiest=T.groupby("case", sort=False).care_min.max(), mushrooms=g(T, "mushrooms_g"), outside_kwh=g(T, "outside_kwh"), total_kwh=g(T, "total_kwh"))).round(1)
    R.to_csv(D.HERE / "harvest_target.csv"); print(R.to_string()); print(city(w, "grams").round(0).to_string())


if __name__ == "__main__": main()
