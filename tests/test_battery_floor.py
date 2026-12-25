# SPDX-License-Identifier: GPL-3.0-or-later
"""Sums behind battery-flat-packs.md and battery-floor-heat.md."""
import sys
from pathlib import Path
import numpy as np, pytest
sys.path.insert(0, str(Path(__file__).parents[1] / "sim/battery-box"))
import flat_packs as P, floor_heat as F

TRAY = (.025, .050, .020)


def test_two_halves_of_the_working_module():
    s = P.sums("RoyPow MBmax14.3H"); assert s["pieces"] == 2 and s["kg"] == 224 and s["kwh"] == pytest.approx(28.7, abs=.05)


@pytest.mark.parametrize("name", P.PACKS)
def test_pack_figures_are_plausible(name):
    s = P.sums(name); assert 20 < s["kwh"] < 33 and 6 < s["kg_kwh"] < 11 and s["share"] < 1


def test_more_foam_loses_less():
    a, b, c = (F.out_w_k(*F.WAYS[k][:3]) for k in ("tray as first drawn", "25 below, 50 sides, 20 above", "45 below, 80 sides, 40 above")); assert a > b > c > F.BRIDGES


def test_steady_state_is_the_hand_sum():
    n = 24 * 60; ua = F.out_w_k(*TRAY); r = F.run(np.full(n, 43.0), np.zeros(n), ua, .1, True, own=25.0, add_k=8.0)
    hand = (ua * 51 + (.1 + F.LOOP["w_k"]) * F.ROOM_HOT + 25) / (ua + .1 + F.LOOP["w_k"]); assert r.t.iloc[-1] == pytest.approx(hand, abs=.05)


def test_no_night_heat_when_told_so():
    air = np.full(240, -30.0); sun = np.where(np.arange(240) % 24 < 6, 400.0, 0.0); r = F.run(air, sun, F.out_w_k(*TRAY), .1, False, night_w=0.0)
    assert r.w[sun == 0].max() == 0 and r.w[sun > 0].max() > 100


def test_fit_in_the_half_bay():
    assert P.fits("Expion360 Edge 60")[0] == 4 and P.fits("Epoch 48 V 150 Ah") == (2, 1, 0) and P.fits("RoyPow S51105L-Z")[0] == 3
    assert P.fits("US Battery 48V105")[0] == 0 and P.fits("RoyPow MBmax14.3H")[0] == 0      # 12 mm too high; 2 mm too wide


def test_fire_shield_as_only_insulation():
    for size, _ in F.HALVES.values(): assert 1.8 < F.shielded_w_k(size) < 2.8


def test_tubes_belong_inside_the_fire_board():
    assert F.loop_w_k(1.0, 5) > 2.5 > F.loop_w_k(.26, 5) > 1.5 and F.loop_w_k(1.0, 5, True) < 1
