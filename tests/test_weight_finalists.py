# SPDX-License-Identifier: GPL-3.0-or-later
"""Weights, control sheets and savings plan of the two trailers still compared, DEC-028."""
import csv, sys
from pathlib import Path
import pytest
HERE = Path(__file__).resolve().parent.parent / "sim/weight/finalists"; sys.path.insert(0, str(HERE))
import finalist_weights as F  # noqa: E402


@pytest.mark.parametrize("t", F.T)
def test_sum_by_hand_and_written_sheet(t):
    i = F.T.index(t); R, listed = F.rows(t); old = sum(float(r["kg"]) for r in csv.DictReader((F.ROOT / F.D["trailers"][t]["list"]).open(encoding="utf-8")) if r["budget_line"] == "chassis")
    want = listed - old + F.D["trailers"][t]["chassis"][1] + sum(c[1 + i] for c in F.D["corrections"].values()); assert sum(r["kg"] for r in R) == pytest.approx(want)
    W = list(csv.DictReader((HERE / f"control {t}.csv").open(encoding="utf-8"))); assert sum(float(r["likely_kg"]) for r in W) == pytest.approx(want, abs=1), "run finalist_weights.py again"
    assert all(r["owner"] and r["how_known"] and r["what_settles_it"] and 0 <= float(r["low_kg"]) <= float(r["likely_kg"]) <= float(r["high_kg"]) for r in W)


def test_savings_are_in_order_and_never_touch_safety_parts():
    S = F.D["savings"].values(); assert [s["group"] for s in S] == sorted(s["group"] for s in S)
    assert all(s[t][0] <= s[t][1] <= s[t][2] <= 0 for s in S for t in F.T) and all(s["costs"] and s["why"] and s["owner"] for s in S)
    assert not any(w in k for k in F.D["savings"] for w in ("alarm", "earth", "fire", "dosing", "skylight"))
