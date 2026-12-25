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
    assert 1073 - K.body(n)[0] / 2 >= 460 and 1450 - K.body(n)[0] >= 100      # garden drain beside the front half, gas pipe beside the rear one


def test_weight_and_hitch_by_moments():
    w = K.weight(ROY, SPLIT); kg = sum(w.values()); assert w["batteries"] == 224 and w["fire floor E under the house floor"] == pytest.approx(2 * 1.45 * .609 * 22.6)
    xs = K.middles(ROY, SPLIT); m, h, _ = K.balance(kg, xs); assert m == pytest.approx(5659 - 403 + kg)
    lever = (5659 * 2175 - 403 * 4167 + kg / 2 * sum(xs)) / m; assert h == pytest.approx((5670 - 2437 - lever) / 5670)
    assert K.balance(kg, K.middles(ROY, AHEAD))[1] > h > .188


def test_beam_by_statics():
    b = K.beams(155); i = (60 * 140 ** 3 - 54 * 134 ** 3) / 12; assert b["up"] == pytest.approx(155 * 9.81 * 4.5 / 4 * (725 - 270) * 70 / i)
    q = 155 / 2 * 9.81; a = 455; sag = q / 2 * a * (3 * 1450 ** 2 - 4 * a ** 2) / 24 / 70000 / i; assert b["hertz"] == pytest.approx(math.sqrt(9810 / sag) / 2 / math.pi, rel=.01)


def test_pipes_clear_everything(): assert min(K.ducts(K.middles(ROY, SPLIT))["gaps"].values()) > 20


def test_one_cell_poison(): assert K.poison(ROY) == pytest.approx([.896 * 16, .896 * 36])
