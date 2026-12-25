# SPDX-License-Identifier: GPL-3.0-or-later
"""The hydrogen sums for a lead battery box: a second way to the same figures, and the report shows them. Says nothing about a real box."""
import re, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "sim/fire"))
import lead_box as L  # noqa: E402
TEXT = (ROOT / "reports/gate-3/lead-box-hydrogen.md").read_text(encoding="utf-8"); A = L.SLOT * L.FREE


def test_the_gas_that_leaves_equals_the_gas_that_is_made():
    for q in L.CASES.values():
        x = L.low_and_high(q, A) / 100; air = L.CD * A * (9.81 * .93 * x * L.HEIGHT) ** .5      # m3/s driven by the light mix
        assert air * x * 3.6e6 == pytest.approx(q, rel=1e-6)
        assert L.low_and_high(q, L.area_for(q, 1)) == pytest.approx(1)


def test_less_opening_means_more_hydrogen():
    for q in L.CASES.values(): assert L.low_and_high(q, A) < L.low_and_high(q, A / 2) < L.high_only(q, A / 2)


def test_the_report_shows_the_sums():
    for q in L.CASES.values():
        row = next(r for r in TEXT.splitlines() if r.startswith("| ") and f"| {q:.0f} |" in r)
        assert [float(n) for n in re.findall(r"([\d.]+)%", row)] == [round(L.low_and_high(q, A), 1), round(L.low_and_high(q, A / 2), 1), round(L.high_only(q, A / 2), 1)]
        assert [float(n) for n in re.findall(r"([\d.]+) min", row)] == [round(L.minutes_shut(q, 1), 1), round(L.minutes_shut(q, 4), 1)]
    assert (ROOT / "sim/fire/lead_box.txt").read_text(encoding="utf-8") == L.report()


def test_days_without_the_hob_are_in_the_table():
    sys.path.insert(0, str(ROOT / "sim/interfaces")); import cooking_days as D
    page = (ROOT / "interfaces/disagreements-status.md").read_text(encoding="utf-8")
    for c in D.ZONES:
        row = next(r for r in page.splitlines() if r.startswith(f"| {c} |")); assert [float(x) for x in row.split("|")[2:-1]] == pytest.approx(D.days(c), abs=.51), c
