# SPDX-License-Identifier: GPL-3.0-or-later
"""Options for the 800 g/day target (SYS-014): keep the plan, a third batch of mushrooms, about 50 kg more, or what 800 really takes. (DEC-021)

Run:  python garden/harvest_target.py      (after spare_weight.py, about 5 minutes)
Same hour-by-hour model and weights as spare_weight_days.py, but with screens outside the glass (outside_screens.py). No space limit is applied; the report says what has a place. CALCULATED from ASSUMED yields and weights."""
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd
import outside_screens as O  # noqa: F401  (changes the sun in the house model, also in the worker processes)
import spare_weight as W
import spare_weight_days as D

PLAN = D.STEP4
RESTART = 6.4 * 7 / 365          # share of a year without mushrooms after each move: about 40 days on straw to the first harvest, then a week to full (ASSUMED, from the calendar work). The older study used four weeks (D.MOVE)
CASES = {"plan": D.case(**PLAN), "plan, 2 ground panels": D.case(**PLAN, panels=10), "plan, third mushrooms": D.case(**PLAN | dict(mush=2)), "plan, third mushrooms, 2 ground panels": D.case(**PLAN | dict(mush=2), panels=10),
         "plan, 1 m2 of shelves": D.case(**PLAN, add=1.0), "plan, third mushrooms, 1 m2 of shelves": D.case(**PLAN | dict(mush=2), add=1.0)}
for u in (1, 2):
    for a in (2.0, 3.0, 4.0, 6.0):
        for n in (12, 16, 20): CASES[f"{u + 1} batches, {a:g} m2 of shelves, {n} ground panels"] = D.case(swap=.5, mush=u, roof=1, add=a, panels=n)
for a in (1.0, 1.5, 2.5):          # finer steps near the limit
    for n in (10, 12, 14): CASES[f"3 batches, {a:g} m2 of shelves, {n} ground panels"] = D.case(swap=.5, mush=2, roof=1, add=a, panels=n)
for a, n in ((3.0, 14), (3.0, 15), (2.5, 16), (4.0, 13), (4.0, 14)): CASES[f"3 batches, {a:g} m2 of shelves, {n} ground panels"] = D.case(swap=.5, mush=2, roof=1, add=a, panels=n)
CASES["3 batches, 2 m2 of shelves, 13 ground panels"] = D.case(swap=.5, mush=2, roof=1, add=2.0, panels=13); CASES["plan, third and fourth mushrooms"] = D.case(**PLAN | dict(mush=3))          # from the review
for p, r in (("five", 0), ("four", -1)):
    for u, t in ((1, ""), (2, ", third mushrooms")): CASES[f"{p} roof panels{t}"] = D.case(**D.STEP3 | dict(mush=u, roof=r))
CASES["today"] = D.CASES["today"]


def low(s):
    """The plan with low yields in one city: month averages, scaled by the hour-by-hour loss."""
    cl = W.climate((s, D.B, "damper in use", False))[1]; f = {r["month"]: r for r in D.one(("plan", CASES["plan"], s, "damper in use"))}; out = {}
    for m in range(1, 13): r = W.run(cl[m], D.B, 0, 8, 34, case="low", roof=PLAN["roof"], mush=PLAN["mush"], swap=PLAN["swap"]); out[m] = (r["grams"] if r else 213 + 80) * f[m]["grams"] / f[m]["grams_month_average"]
    return s, float(np.mean(list(out.values()))), float(np.mean([out[m] for m in range(3, 11)]))


def main():
    pd.set_option("display.width", 250, "display.max_columns", 30, "display.max_rows", 200)
    with ProcessPoolExecutor(8) as ex: T = pd.DataFrame([r for x in ex.map(D.one, [(n, c, s, "damper in use") for n, c in CASES.items() for s in D.SITES]) for r in x])
    T["moved"] = T.grams - 4 * RESTART * T.mushrooms_g; T["moved4"] = T.grams - 4 * D.MOVE * T.mushrooms_g; w = T[T.month.between(3, 10)]; q = T[~T.month.between(3, 10)]; g = lambda t, c: t.groupby("case", sort=False)[c].mean()
    city = lambda t, c: t.groupby(["case", "site"], sort=False)[c].mean().unstack()
    R = pd.DataFrame(dict(kg=g(T, "kg"), kg_over_plan=g(T, "kg") - D.kilos(CASES["plan"]), year=g(T, "grams"), year_four_moves=g(T, "moved"), mar_oct_worst_city=city(w, "grams").min(axis=1), mar_oct_worst_city_four_moves=city(w, "moved").min(axis=1), mar_oct_worst_city_if_only_four_weeks=city(w, "moved4").min(axis=1), full_garden_months=T.groupby("case", sort=False).runs.sum(), cities_at_800=(city(w, "grams") >= 800).sum(axis=1),
                          cities_at_800_four_moves=(city(w, "moved") >= 800).sum(axis=1), nov_feb_worst_city=city(q, "grams").min(axis=1), care_min=g(T, "care_min"), care_busiest=T.groupby("case", sort=False).care_min.max(), mushrooms=g(T, "mushrooms_g"), outside_kwh=g(T, "outside_kwh"), total_kwh=g(T, "total_kwh"))).round(1)
    R.to_csv(D.HERE / "harvest_target.csv"); print(R.to_string()); print(city(w, "grams").round(0).to_string()); city(w, "grams").round(1).to_csv(D.HERE / "harvest_target_cities.csv")
    with ProcessPoolExecutor(5) as ex: print("low yields, plan: city, year, March to October", [(s, round(a), round(b)) for s, a, b in ex.map(low, D.SITES)])
    p = T[T["case"] == "plan"]; print(p.pivot_table(index="site", columns="month", values="grams").round(0).to_string()); print(p.groupby("site")[["lamp_kwh", "lamp_lost_kwh", "outside_kwh", "total_kwh", "over26_pct", "plant_vapor_l"]].mean().round(2).to_string())


if __name__ == "__main__": main()
