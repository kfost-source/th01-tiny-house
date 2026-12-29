# SPDX-License-Identifier: GPL-3.0-or-later
"""Six roof panels are three pairs, and the house has two halves: which half gets the third pair?   python electronics/power/roof_split.py   writes roof_split.csv (about 3 minutes)
SIMULATED with electronics/household/household.py, three years hour by hour, 23.6 kWh, without a garden and with its pumps, dosing machine and fan. "changes over" is what that study counts: at 6 and at 14 h the third pair goes to the emptier half."""
import csv, re, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent / "household"), str(HERE.parent.parent / "sim/twin"), str(HERE)]
import household as K  # noqa: E402
import inspect  # noqa: E402

WAYS = {"third pair changes over": None, "third pair fixed on half A": (2 / 3, 1 / 3), "third pair fixed on half B": (1 / 3, 2 / 3), "three panels on each half": (.5, .5)}


def books(share):
    """The study's own count with the roof shared in fixed parts: one expression changes, and the sum stops if it cannot be found."""
    src, old = inspect.getsource(K.books), "roof[i] * (2 / 3 if h == pair else 1 / 3)"; assert src.count(old) == 1
    room = dict(vars(K)); exec(src.replace(old, f"roof[i] * {share!r}[h]"), room); return room["books"]


def main():
    fun = {n: books(s) if s else K.books for n, s in WAYS.items()}; rows = []; import final_table as F
    F.O.BOX_W = 0.
    for s in F.O.Z.house()[0].SITES:
        p, _ = K.place(s); N, V = (K.load(s, m)[0] for m in ("normal", "saving")); gn, gs = (K.halves(q, garden=True) - K.halves(q) for q in ("normal", "saving"))
        for case, a, b, aged in (("no garden", N, V, False), ("no garden", N, V, True), ("with the garden's machines", N + gn, V + gs, False)):
            for n, f in fun.items():
                K.books = f; st, short, _ = K.count(p, a, b, aged); y = len(st) / 365.25
                rows.append(dict(way=n, case=case, worn=aged, city=s, **K.days(st), outside_kwh_year=round(short.sum() / y), use_a_kwh_day=round(float(a[0].sum()) / len(st), 1), use_b_kwh_day=round(float(a[1].sum()) / len(st), 1))); print(rows[-1], flush=True)
        K.books = fun["third pair changes over"]
    with open(HERE / "roof_split.csv", "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, rows[0], lineterminator="\n"); w.writeheader(); w.writerows(rows)


if __name__ == "__main__": main()
