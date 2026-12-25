# SPDX-License-Identifier: GPL-3.0-or-later
"""Hand sums for electronics/ground-panels/on_house.py. They do not show that any design is safe."""
import math, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "electronics/ground-panels"))
import on_house as H  # noqa: E402
O = H.C["options"]


def test_house_alone_by_hand():
    """Sides 4.813 x 2.714 x 2.057 + 2.587 x 1.791 x 2.519 = 38.5 m3, x 2.0; roof 17.91 m2 x 1.3 x 0.75; 33.1 kNm holds."""
    assert H.tips(None, "severe", 0, 4500, .75) == pytest.approx(math.sqrt(33.1 / (77.1 + 17.5) / .0006125), abs=.2)


def test_wing_by_hand():
    """40 degrees: 13.47 m2 x 2.1 = 28.3 per kN/m2; 0.766 x (1.997 + 0.75) + 0.643 x 4.07 = 4.72 m."""
    assert H.wing_moment(O["B6"], "severe", 40, .75) == pytest.approx(28.3 * 4.72, rel=.01)


def test_more_tilt_and_more_panels_tip_sooner():
    t = [H.tips(O["B6"], "severe", d, 4500, .75) for d in (0, 20, 40)]; assert t == sorted(t, reverse=True)
    assert H.tips(O["B6"], "severe", 40, 4500, .75) < H.tips(O["B3"], "severe", 40, 4500, .75) < H.tips(None, "severe", 0, 4500, .75)


def test_shade_by_hand():
    """Denver, 21 December: sun 26.9 degrees up; outer edge 1.93 m out at 2.71 m throws its shadow at 1.73 m on the wall."""
    assert H.shade(O["A6"], 39.7, -23.44, 20) == pytest.approx((3.137 - 1.73) / 1.5, abs=.01)
    assert H.shade(O["B6"], 39.7, -23.44, 40) == 0


def test_sun_fit_gives_back_the_table():
    m = H.sun()["Denver"][1]
    assert [H.tilted(m, d) for d in (0, 50, 90)] == pytest.approx([2.65, 4.2, 3.73], abs=.01)


def test_weight_by_hand():
    """Six at 14.24 + 28 + two at 14.49 - 140 = 2.4 kg."""
    assert H.weight(O["B6"])[1][0] == pytest.approx(2.4, abs=.1)
