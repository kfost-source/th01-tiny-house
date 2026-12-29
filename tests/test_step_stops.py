# SPDX-License-Identifier: GPL-3.0-or-later
"""Stops of the folded steps: hand sums beside the script, corners clear of the drawn pivots, the page's figures (DEC-084)."""
import sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "sim/loading"))
import step_stops as S  # noqa: E402


def test_by_hand():
    f, r = S.bar(S.FRONT), S.bar(S.REAR); assert f["load"] == pytest.approx(706, abs=1) and r["pull_one_foot"] == pytest.approx(441.45 * 138 / 80, rel=.001)
    assert min(f["factor"], r["factor"]) > 1.5 and f["foot"] == pytest.approx(706.3 * 84 / 4267, rel=.01)


def test_corners_clear_of_links_and_pivots():
    assert S.REAR["ends"][0] + 5 < 870 and S.REAR["ends"][1] - 5 > 1535 and 3834 - 30 > 3801 and S.REAR["ends"][0] > 849 and S.REAR["ends"][1] < 1556      # links' faces, heads of the last pivot, garden's foot, refrigerator


def test_page():
    page = (ROOT / "reports/gate-2/plan-5-places.md").read_text(encoding="utf-8"); f, r = S.bar(S.FRONT), S.bar(S.REAR)
    w = S.weight(); assert f"{sum(w.values()):.1f}" == "13.4" and f"{f['pull_one_foot'] / 1000:.2f} kN in front, {r['pull_one_foot'] / 1000:.2f} at the rear" in page and f"{f['factor']:.1f} times to yield" in page


def test_crates_and_straps():
    bars = [S.bar(b) for b in (S.CRATE_FRONT, S.CRATE_REAR)]; assert min(b["factor"] for b in bars) > 1.4      # 1.5 is in the load already
    assert S.straps(S.CRATES) == pytest.approx(59 * 9.81 * 4.5 / 2) and S.straps(S.CRATES) + S.TIGHT < S.STRAP and S.ring() < 4050


def test_landing_blow_stays_in_the_mat_and_the_floor():
    for lift in (26, 49):
        _, crush, force, edge = S.landing(lift); assert crush < 7 and edge < .6 / 3 and force < 25000      # mat 10 thick; floor's foam 0.6 N/mm2, from memory
