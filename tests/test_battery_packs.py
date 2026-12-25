# SPDX-License-Identifier: GPL-3.0-or-later
"""Fire tests of real packs (sim/battery-box/packs.py): the claims of the report."""
import importlib.util, sys
from pathlib import Path
import pytest
_d = Path(__file__).parents[1] / "sim/battery-box"; sys.path.insert(0, str(_d))
_s = importlib.util.spec_from_file_location("battery_packs_sums", _d / "packs.py"); K = importlib.util.module_from_spec(_s); _s.loader.exec_module(K); sys.path.remove(str(_d))


def test_one_cell_is_enough_to_make_the_locker_burnable():
    air = K.free_air_l(); assert 60 < air < 150 and min(K.cells_l(1)) > 2 * air * K.BURNABLE


def test_most_that_can_be_saved_by_hand():
    assert K.most_saved_kg() == pytest.approx(2.2 * 5.6 + .7 * 2.4, abs=1)


def test_bare_unit_cannot_hold_its_warmth_in_deep_cold_but_a_jacketed_one_can():
    assert K.cold_w() == pytest.approx(28 * 15.1, abs=2) and K.cold_w() > 250 > K.cold_w(w_k=K.JACKET_W_K) * 4


def test_phoenix_shade_breaks_our_limit_not_the_makers_stop():
    air, cells, _ = K.outdoors("Phoenix", add_k=3); assert 45 < cells.max() < 55 and cells.max() < air.max() and cells.mean() < 30


def test_weight_with_everything_is_not_91_kg_lower():
    assert 340 < sum(K.NEW.values()) < 362


def test_jacket_must_come_off_in_heat_and_needs_a_live_warmer_in_cold():
    assert K.outdoors("Phoenix", w_k=K.JACKET_W_K, heat_w=20, add_k=3)[1].max() > 55
    assert K.outdoors("Phoenix", heat_w=40, add_k=3)[1].max() < 55
    assert K.outdoors("Minneapolis", w_k=K.JACKET_W_K)[1].min() < -15
