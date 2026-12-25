# SPDX-License-Identifier: GPL-3.0-or-later
"""What do weaker lamps cost? The plan of DEC-021 with 3.2, 2.9 and 2.9 umol/J behind an inverter.   python garden/lamp_choice.py   (about 1 minute)
Same hour-by-hour model as harvest_target.py: the mix is chosen again for each lamp. CALCULATED from ASSUMED yields. 2.9: lamps found for the parts list. An inverter from 48 V to 120 V loses about 8% (ASSUMED), on top of the lamp's own driver."""
from concurrent.futures import ProcessPoolExecutor
import pandas as pd
import outside_screens as O  # noqa: F401
import spare_weight_days as D
from harvest_target import PLAN, RESTART
from spare_weight import LAMPS

NEW = {"2.9 umol/J": 2.9, "2.9 umol/J on 120 V": 2.9 * .92, "2.9 umol/J on 120 V, third mushrooms": 2.9 * .92}; LAMPS.update(NEW)
CASES = {"3.2 umol/J (plan)": D.case(**PLAN)} | {k: D.case(k, **(PLAN | dict(mush=2) if "third" in k else PLAN)) for k in NEW}


def main():
    with ProcessPoolExecutor(8) as ex: T = pd.DataFrame([r for x in ex.map(D.one, [(n, c, s, "damper in use") for n, c in CASES.items() for s in D.SITES]) for r in x])
    T["moved"] = T.grams - 4 * RESTART * T.mushrooms_g; w = T[T.month.between(3, 10)]; g = lambda t, c: t.groupby("case", sort=False)[c].mean(); city = lambda c: w.groupby(["case", "site"], sort=False)[c].mean().unstack().min(axis=1)
    R = pd.DataFrame(dict(year=g(T, "grams"), year_four_moves=g(T, "moved"), mar_oct_worst_city=city("grams"), mar_oct_worst_city_four_moves=city("moved"), without_mushrooms=g(T, "grams") - g(T, "mushrooms_g"), lamp_kwh=g(T, "lamp_kwh"), total_kwh=g(T, "total_kwh"), full_garden_months=T.groupby("case", sort=False).runs.sum()))
    R["more_lamp_kwh_for_the_same_light"] = [R.lamp_kwh.iloc[0] * (3.2 / ({"3.2 umol/J (plan)": 3.2} | NEW)[k] - 1) for k in R.index]
    R.round(2).to_csv(D.HERE / "lamp_choice.csv", lineterminator="\n"); print(R.round(2).T.to_string())


if __name__ == "__main__": main()
