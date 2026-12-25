# SPDX-License-Identifier: GPL-3.0-or-later
"""Battery in the floor: sizes, places, weights and beams a second way, and the stored results are fresh."""
import importlib.util, math
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[1]
_s = importlib.util.spec_from_file_location("floor_pack", ROOT / "sim/floor-pack/pack.py"); K = importlib.util.module_from_spec(_s); _s.loader.exec_module(K)
EPT, ROY, SPLIT, AHEAD = "EPT 48 V", "RoyPow MBmax14.3H", "one between, one behind", "both ahead of the axles"


def test_stored_results_are_fresh(): assert (ROOT / "sim/floor-pack/results.txt").read_text(encoding="utf-8") == K.report()


def test_tray_and_height_by_hand():
    assert K.tray(EPT) == pytest.approx((810 + 48, 425, 250 + 6 + 4)); assert K.lowest(EPT) == pytest.approx(700 - 41 - 20 - 1 - 5 - 250 - 4 - 20 - 20 - 27)
    assert K.between_tubes() == pytest.approx((5670 - 2437 - 150 - 450 + 51 + 14, 5670 - 2437 - 150 + 450 - 51 - 14))


def test_moving_air_ahead_and_behind():
    assert K.layouts(EPT)[SPLIT] and K.layouts(ROY)[SPLIT] and K.layouts("Expion360 Edge")[SPLIT]; long, short, _ = K.body(EPT); assert short == 425 + 40
    for a, b in K.B["places"]["split"].values(): assert a + short <= b
    assert K.air_left(EPT) == pytest.approx((560 - 425) / 2) and K.air_left(ROY) == pytest.approx((560 - 465) / 2) and K.air_left("Expion360 Edge") == pytest.approx(31)
    assert not K.layouts("RoyPow S51150A-A")[SPLIT] and not K.layouts("Victron SuperPack NG")[SPLIT]


def test_flash_hangs_too_low(): assert K.lowest("Flash 51.2 V 210 Ah") < 300 < K.lowest(ROY)


def test_expion_leaves_room_for_the_pipe():
    n = "Expion360 Edge"; assert K.packs(n) == 8 and K.tray(n)[:2] == (558 * 2 + 10 + 44, 450 + 48) and 1823 - 29 - (1073 + K.tray(n)[0] / 2) >= 80


def test_weight_and_hitch_by_moments():
    w = K.weight(EPT, SPLIT); kg = sum(w.values()); assert w["batteries"] == 204 and w["fire floor over both bays"] == pytest.approx(1.45 * 1.408 * 19.1)
    xs = K.middles(EPT, SPLIT); m, h, _ = K.balance(kg, xs); assert m == pytest.approx(5659 - 403 + kg)
    lever = (5659 * 2175 - 403 * 4167 + kg / 2 * sum(xs)) / m; assert h == pytest.approx((5670 - 2437 - lever) / 5670)
    assert K.balance(kg, K.middles(EPT, AHEAD))[1] > h > .188


def test_arms_by_statics():
    q = K.arms(ROY, 170); assert q["reach"] == pytest.approx((1500 - 848) / 2); i = (80 * 60 ** 3 - 76 * 56 ** 3) / 12
    force = 170 * 9.81 * 20 / 4; assert q["along"] == pytest.approx(force * 326 * 30 / i) and q["along"] < 460
    sag = 170 * 9.81 / 4 * 326 ** 3 / 3 / 210000 / i; assert q["hertz along"] == pytest.approx(math.sqrt(9810 / sag) / 2 / math.pi)


@pytest.mark.parametrize("name", [ROY, "EPT 48 V", "Expion360 Edge"])
def test_arms_hold_each_choice_and_one_may_be_missing(name):
    for miss in (0, 1): q = K.arms(name, K.hung(name), miss); assert max(q["along"], q["up"]) < 460 and min(q["hertz along"], q["hertz up"]) > 30


def test_pipes_clear_what_they_pass(): assert min(K.ducts(K.middles(ROY, SPLIT))["gaps"].values()) >= 0 and len(K.ducts([0, 0])["gaps"]) == 6


def test_one_cell_poison(): assert K.poison(ROY) == pytest.approx([.896 * 16, .896 * 36])


def test_pipes_stand_off_doors_and_windows():
    q = K.pipe_to_openings(); assert q["glass door"] == pytest.approx(math.hypot(147, 770) - 65, abs=1) and min(q.values()) == q["glass door"] > 700
    assert K.pipe_to_openings([(4940, 490)])["glass door"] < 200      # the place given up


def test_crash_room(): q = K.crash(EPT); assert q["battery to body"] == 4813 - 3770 - 20 - 425 and q["battery to bar"] == 4890 - 3770 - 20 - 425


def test_jacket_by_its_two_heat_flows():
    t = K.jacket_outside(500); inside = 2 * math.pi * .06 * (500 - t) / math.log(65 / 40); assert inside == pytest.approx(10 * 2 * math.pi * .065 * (t - 35))


def test_rail_loads(): q = K.rail_loads(ROY); assert q["along"] == pytest.approx(K.hung(ROY) * 9.81 * 20 / 4000) and K.rail_loads(ROY, 1)["up"] == pytest.approx(2 * q["up"])


def test_open_frame_replaces_the_closed_tray():
    w, c = K.weight(ROY, SPLIT), K.closed(ROY, SPLIT); assert w["open steel frames"] == 20 and not any(k.startswith(("trays", "steel lids", "ribs")) for k in w) and sum(w.values()) < sum(c.values()) and K.tray(ROY) == (848, 465, 257)


def test_road_parts_are_counted_once():
    w = K.weight(ROY, SPLIT); assert sum(K.B["road"]["kg"].values()) == pytest.approx(79.9) and sum("guard," in k or k.startswith("guard") for k in w) == 1 and not any("tire" in k for k in w)
