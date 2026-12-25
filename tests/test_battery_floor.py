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


def test_open_frame_loop():
    import floor_loop as L
    size, kg = L.HALVES["EPT 48 V, one"]; hot = np.full(24 * 20, 46.0); cold = np.full(24 * 20, -20.0); last = lambda **k: L.run(hot, size, kg, own=25.0, supply=20.0, **k).high.iloc[-1]
    ua, g, out = L.paths(size, ends=True); link = 1 / (1 / L.TUBES + 1 / L.RADIATOR + 1 / L.FLOW); t = last(ends=True)      # by hand: rest with the pump running
    assert abs(25 + ua * (46 - t) + g * ((g * t + link * 20 + out * 46) / (g + link + out) - t)) < 1
    assert last(ends=True, board=True) < last(ends=True) < last() < last(loop=False)
    low = lambda **k: L.run(cold, size, kg, **k).low.iloc[-1]; assert low(heater=150.0) > low() > low(loop=False)
    assert abs(low(loop=False) - (-20 + L.OWN_W / L.paths(size, plate=False)[0])) < .2
    assert (L.run(cold, size, kg, heater=150.0).electric_w <= 155.1).all()
    assert 2 < L.hours_to(size, kg, 10, -10, -34, ends=True) < 5 and L.hours_to(size, kg, 5, -10, -5) == float("inf")
    assert abs(L.pad_w(np.array([-20.0]), size, 2.0)[0] - ((2 * (.81 * .425 + .81 * .25 + .425 * .25) * 5 + .5) * 22 - 12)) < .1 and L.pad_w(np.array([5.0]), size, 2.0)[0] == 0


def test_heights_in_the_freed_bay():
    import floor_loop as L
    h = {k: L.lowest(k) for k in L.STACKS}; assert h == {"EPT, one bare plate": 320, "EPT, board under it": 310, "Epoch, one bare plate": 296}


def test_mg_own_heat_and_stops():
    import mg_heat as M
    assert abs(M.heat_w(115, 12) - 159) < 1 and abs(M.heat_w(230, 18) - 952) < 1      # the maker's own table
    n = 24 * 15; dark = np.zeros(n); mild = M.run(np.full(n, 25.0), dark, 0.0, 12.0, 5.0); assert abs(mild.high.iloc[-1] - 25 - M.rise_k(M.LOAD_W / M.VOLT, 12.0)) < .1 and mild.no_charge.sum() == 0
    warm = M.run(np.full(n, 46.0), np.full(n, 600.0), 0.0, 18.0, 5.0); assert warm.no_charge.iloc[-1] == 1 and warm.no_power.sum() == 0
    fire = M.run(np.full(n, 56.0), dark, 0.0, 18.0, 5.0); assert fire.no_power.iloc[-1] == 1
    assert abs(M.dew_c(20.0, 50.0) - 9.3) < .1
