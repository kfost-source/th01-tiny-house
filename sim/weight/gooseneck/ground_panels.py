# SPDX-License-Identifier: GPL-3.0-or-later
"""Food against the number of ground panels, with the food study's own model and six roof panels (garden/spare_weight_days.py, DEC-021). CALCULATED from ASSUMED yields.
Run:  python sim/weight/gooseneck/ground_panels.py [folder that holds spare_weight_days.py]      about half a minute, writes ground_panels.csv here"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else str(HERE.parents[2] / "garden"))
import pandas as pd, spare_weight_days as D  # noqa: E402


def main():
    with_, without = dict(D.STEP3, roof=1, add=D.ROOM), dict(D.STEP3, roof=1)
    jobs = [((shelves, n), D.case(**{**b, "panels": n}), s, "damper in use") for shelves, b in (("with 0.95 m2 more shelves", with_), ("without them", without)) for n in (8, 7, 6, 4, 2, 0) for s in D.SITES]
    with ProcessPoolExecutor(8) as ex: T = pd.DataFrame([r for x in ex.map(D.one, jobs) for r in x])
    T[["garden_size", "ground_panels"]] = T["case"].tolist(); A = T.groupby(["garden_size", "ground_panels"])[["grams", "outside_kwh"]].mean().round(1); A["months_of_60_that_run_15_crops"] = T.groupby(["garden_size", "ground_panels"]).runs.sum(); A.to_csv(HERE / "ground_panels.csv", lineterminator="\n"); print(A)


if __name__ == "__main__": main()
