# SPDX-License-Identifier: GPL-3.0-or-later
"""Solar leaves at the roof edge against hand sums."""
import math, pathlib, sys
import numpy as np
import pytest

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "electronics/ground-panels"))
import hinged as L
V = L.I["versions"]


def test_no_leaf_fits_flat_on_a_side_wall():
    assert L.width()[0] == pytest.approx(2420 + 2.5 + 10 + 10, abs=.6) and L.width()[0] > 2438


def test_panels_out_and_in():
    assert [(6 + L.panels(v), L.working_in(v)) for v in V.values()] == [(6, 6), (10, 2), (10, 6), (12, 6), (12, 0), (14, 0)]


def test_weight_by_hand():
    assert L.weigh(V["L4"])[0] == pytest.approx(4 * (13.75 + 20 + .49), abs=.1)        # 2 + 3.3 + 5 + 1.2 + 1 + 2.5 + 5 = 20
    assert L.weigh(V["W4"])[0] == pytest.approx(4 * (13.75 + 31 + .49), abs=.1)


def test_no_leaves_is_the_bare_house():
    assert L.tips(V["R6"], 4500) == pytest.approx(L.H.tips(None, "severe", 0, 4500, .75))
    assert L.tips(V["L8"], 4500) < L.tips(V["L6"], 4500) < L.tips(V["L4"], 4500) < L.tips(V["R6"], 4500)


def test_torque_upright_by_hand():
    assert L.hold(10)[2] == pytest.approx(.5 * 1.225 * 100 / 1e3 * 2 * 2.054 * 1.093 * 1.093 / 2, rel=1e-6)


def test_level_leaf_is_the_flat_sum_and_noon_by_hand():
    N = L.D.load("Denver"); assert L.plane(N, 0)[N["up"] > .05] == pytest.approx((N["beam"] * N["up"] + N["sky"])[N["up"] > .05])
    one = {k: np.array([x]) for k, x in dict(up=.5, south=math.sqrt(.75), beam=800., sky=0., g=0., hour=12.).items()}
    assert L.plane(one, 30)[0] == pytest.approx(800 * math.cos(math.radians(30)))             # sun 30 degrees up, leaf 30 down: 60 from square less 30


def test_swing_arms_by_hand():
    r, rest, top, kn = L.swing(22); assert 2 * r * math.cos(math.radians(25)) == pytest.approx(1.093) and rest == pytest.approx(1.093 / 2 * math.tan(math.radians(25)))
    assert kn == pytest.approx((.29645 * 1.2 * 2.245 * 1.12 + 27.75 * 9.81 / 1e3) * .5465 * .625 / (.3 * math.sin(math.radians(25))), rel=2e-3)
