# SPDX-License-Identifier: GPL-3.0-or-later
"""The barrier sum: agrees with a sum by hand, and the report shows its figures. Says nothing about a real fire."""
import sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "sim/fire"))
import barrier as B  # noqa: E402
TEXT = (ROOT / "reports/gate-3/fire-barrier.md").read_text(encoding="utf-8"); OUT = (ROOT / "sim/fire/barrier.txt").read_text(encoding="utf-8")
F = next(b for b in B.I["builds"] if b[0] == "F")


def test_settles_where_a_hand_sum_says():
    """Steady heat through 40 mm of board: the same flow leaves the top as crosses the board."""
    top, peak = B.heat(F, "tested", 400)
    flow = 8 * (top[-1] - 40); hot = peak[0] - flow * .00125 / .22          # surface to surface, the first slice is 2.5 mm
    assert flow == pytest.approx((hot + 2 * flow * .00125 / .22 - top[-1]) * .22 / .04, rel=.03)
    assert B.fire(B.I["exposures"]["furnace"], 1800) == pytest.approx(842, abs=1)


def test_weights_and_gas_by_hand():
    assert B.mass(F) == pytest.approx(2 * .02 * 880 + .0005 * 7850)
    g = B.gas(); assert g["maker"] == pytest.approx(818, abs=1); assert g["co_leak"][0] == pytest.approx(2 / .12)
    assert g["free"] == pytest.approx(228.6 - 198.5, abs=.2); assert g["hf"] == pytest.approx(1229, abs=1); assert g["tight"] == pytest.approx(.12 / 1229, rel=.01)


def test_report_shows_the_sums():
    for b in B.I["builds"]:
        cells = B.row(b).split(" | "); line = next(x for x in TEXT.splitlines() if x.replace("*", "").startswith(f"| {b[0]}: ")).replace("*", "").strip("| ").split(" | ")
        assert B.row(b) in OUT and line[1:4] == cells[1:4] and line[5:] == cells[5:10], b[0]


def test_what_the_recommendation_rests_on():
    """Without a gap: G holds more than 15 minutes with margin, E 30, D barely 15."""
    d, e, g, h, b = (B.holds(next(x for x in B.I["builds"] if x[0] == k), "furnace", False) for k in "DEGHB")
    assert (d, e, g, b) == (15, 42, 26, 18) and h < 15
    assert [B.holds(next(x for x in B.I["builds"] if x[0] == k), "tested", False) for k in "GE"] == [51, 74]
