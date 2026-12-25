# SPDX-License-Identifier: GPL-3.0-or-later
"""Battery in the floor: sizes, places, weights and beams a second way, and the stored results are fresh."""
import importlib.util, math
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[1]
_s = importlib.util.spec_from_file_location("floor_pack", ROOT / "sim/floor-pack/pack.py"); K = importlib.util.module_from_spec(_s); _s.loader.exec_module(K)
ROY, SPLIT, AHEAD = "RoyPow MBmax14.3H", "one between, one behind", "both ahead of the axles"


def test_stored_results_are_fresh(): assert (ROOT / "sim/floor-pack/results.txt").read_text(encoding="utf-8") == K.report()


def test_tray_and_height_by_hand():
    assert K.tray(ROY) == pytest.approx((800 + 48, 465 + 44, 247 + 6 + 2.5)); assert K.lowest(ROY) == pytest.approx(697 - 41 - 20 - 1 - 5 - 247 - 2.5 - 25 - 20 - 25)
    assert K.between_tubes() == pytest.approx((5670 - 2437 - 150 - 450 + 51 + 14, 5670 - 2437 - 150 + 450 - 51 - 14))


def test_only_one_of_roypows_batteries_fits_each_split_bay():
    f = K.layouts(ROY); assert f[SPLIT] and not f["both between the tubes"]; long, short, _ = K.body(ROY)
    for a, b in K.B["places"]["split"].values(): assert a + short <= b
    assert not K.layouts("RoyPow S51150A-A")[SPLIT] and not K.layouts("Victron SuperPack NG")[SPLIT]


def test_flash_hangs_too_low(): assert K.lowest("Flash 51.2 V 210 Ah") < 300 < K.lowest(ROY)


def test_the_place_takes_either_choice():
    n = "Expion360 Edge"; assert K.layouts(n)[SPLIT] and K.packs(n) == 8 and K.tray(n)[:2] == (558 * 2 + 10 + 44, 450 + 48)
    assert 1823 - 25 - (1073 + K.body(n)[0] / 2) >= 100      # the gas pipe beside the rear half
    assert K.layouts("EPT 48 V")[SPLIT]


def test_weight_and_hitch_by_moments():
    w = K.weight(ROY, SPLIT); kg = sum(w.values()); assert w["batteries"] == 224 and w["fire floor E under the house floor"] == pytest.approx(2 * 1.45 * .609 * 22.6)
    xs = K.middles(ROY, SPLIT); m, h, _ = K.balance(kg, xs); assert m == pytest.approx(5659 - 403 + kg)
    lever = (5659 * 2175 - 403 * 4167 + kg / 2 * sum(xs)) / m; assert h == pytest.approx((5670 - 2437 - lever) / 5670)
    assert K.balance(kg, K.middles(ROY, AHEAD))[1] > h > .188


def test_arms_by_statics():
    q = K.arms(ROY, 170); assert q["reach"] == pytest.approx((1500 - 848) / 2); i = (80 * 60 ** 3 - 70 * 50 ** 3) / 12
    force = 170 * 9.81 * 20 / 4; assert q["along"] == pytest.approx(force * 326 * 30 / i) and q["along"] < 240
    sag = 170 * 9.81 / 4 * 326 ** 3 / 3 / 70000 / i; assert q["hertz along"] == pytest.approx(math.sqrt(9810 / sag) / 2 / math.pi)


@pytest.mark.parametrize("name", [ROY, "EPT 48 V", "Expion360 Edge"])
def test_arms_hold_each_choice_and_one_may_be_missing(name):
    for miss in (0, 1): q = K.arms(name, K.hung(name), miss); assert max(q["along"], q["up"]) < 240 and min(q["hertz along"], q["hertz up"]) > 30


def test_pipes_clear_what_they_pass(): assert min(K.ducts(K.middles(ROY, SPLIT))["gaps"].values()) >= 0 and len(K.ducts([0, 0])["gaps"]) == 7


def test_one_cell_poison(): assert K.poison(ROY) == pytest.approx([.896 * 16, .896 * 36])


def test_pipes_stand_off_doors_and_windows():
    q = K.pipe_to_openings(); assert q["glass door"] == pytest.approx(math.hypot(147, 770) - 65, abs=1) and min(q.values()) == q["glass door"] > 700
    assert K.pipe_to_openings([(4940, 490)])["glass door"] < 200      # the place given up


def test_jacket_by_its_two_heat_flows():
    t = K.jacket_outside(500); inside = 2 * math.pi * .06 * (500 - t) / math.log(65 / 40); assert inside == pytest.approx(10 * 2 * math.pi * .065 * (t - 35))


def test_rail_loads(): q = K.rail_loads(ROY); assert q["along"] == pytest.approx(K.hung(ROY) * 9.81 * 20 / 4000) and K.rail_loads(ROY, 1)["up"] == pytest.approx(2 * q["up"])
