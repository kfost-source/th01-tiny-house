# SPDX-License-Identifier: GPL-3.0-or-later
"""Places for the battery box (sim/battery-box/places.py): lever sum by hand, and the claims of the report."""
import importlib.util
from pathlib import Path
import pytest
_s = importlib.util.spec_from_file_location("battery_places_sums", Path(__file__).parents[1] / "sim/battery-box/places.py"); P = importlib.util.module_from_spec(_s); _s.loader.exec_module(P)


def test_lever_by_hand():
    now, there = (P.balance(P.PLACES[k])[0] for k in ("B under the floor behind the wheels (now)", "C under the garden, ahead of the axles")); assert there - now == pytest.approx(341 * (4160 - 1834) / 5670, abs=.5)


def test_locker_needs_a_loop_and_a_small_one_does():
    assert P.locker_c(28, 45.4, 18, 0) > 40 > P.locker_c(30, 45.4, 18, 1.5)


def test_light_locker_keeps_its_fire_barrier_and_its_weight():
    v, save = P.versions(); assert v["locker, light"][0] == pytest.approx(370, abs=5) and v["locker, first sum"][0] > v["locker, light"][0]
    assert not any("barrier" in k and "stays" not in k for k in save)


def test_inner_wall_is_weighed_as_strong_as_it_is_summed():
    assert P.wall_n_mm2(10, sheet=1.0)[0] < 235 < P.wall_n_mm2(10, sheet=.73)[0]
