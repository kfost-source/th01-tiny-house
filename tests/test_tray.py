# SPDX-License-Identifier: GPL-3.0-or-later
"""Hand sums for electronics/ground-panels/tray.py. No internet needed. They do not show that any design is safe."""
import sys
from pathlib import Path
import numpy as np
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "electronics/ground-panels"))
import tray as T  # noqa: E402
V, K = T.T["versions"], T.T["trays"]


def test_roof_only_weight():
    """Two at 14.49 less 140 = -111 kg."""
    assert T.weigh(V["R6"])[0] == pytest.approx(-111, abs=.1)


def test_short_tray_by_hand():
    """22 m/s: 0.2965 x 1.2 x 4.49 m2 = 1.60 kN, own (27.5 + 5.4) kg = 0.32; 0.625 x (1.60 x 1.12 + 0.32) x 0.547 = 0.72 kNm; 143 MPa needs 5.1 cm3."""
    assert T.moment(K["S2"], 22) == pytest.approx(.72, abs=.01); assert T.tube(K["S2"])[0] == (50, 40, 2.5)


def test_tipping_order():
    t = [T.tips(V[k], 4500) for k in ("R6", "T2", "T4", "S6")]; assert t == sorted(t, reverse=True) and t[0] == pytest.approx(23.9, abs=.1)


def test_kept_in():
    """7 m/s x 1.5 = 10.5 m/s: in. Monday noon: in for errands. Sunday, calm: out."""
    W = dict(wind=np.array([7., 2., 2.]), weekday=np.array([6, 0, 6]), hour=np.array([12, 12, 12]))
    assert list(T.kept_in(W, "errands")) == [True, True, False] and list(T.kept_in(W, "home", 15)) == [False] * 3


def test_skylight_lies_on_the_sun_half():
    """The layout's 40 to 1,110 mm from the sun wall, centre line at 1,073: a short door-side tray (0.12 to 1.21 m) leaves it clear, a sun-side one ends before it."""
    y, x = T.H.C["skylight"]["y"], T.H.C["skylight"]["x"]
    assert y == [pytest.approx(.04 - 1.073), pytest.approx(1.11 - 1.073)] and 1.21 - K["R2"]["over"] > y[1] and K["S2"]["x"][1] < x[0]
