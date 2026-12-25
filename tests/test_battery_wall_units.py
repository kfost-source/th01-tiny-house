# SPDX-License-Identifier: GPL-3.0-or-later
"""Wall batteries: places and weights keep what the report says."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "sim/battery-box"))
import wall_units as W  # noqa: E402


def test_rear_wall_holds_two_units_only_one_above_the_other():
    assert all(W.rear_width(u) > W.WALL > W.rear_width(u, False) for u in W.UNITS)


def test_truck_fits_only_when_things_move_to_the_house():
    house, least, most = W.truck()
    assert house < W.LIMIT and least < most < W.MOST
    assert W.STICKER - W.LOAD - sum(W.IN_BED.values()) < W.LEAST * (W.BARE + W.ON_HOUSE)


def test_hose_pressure_rises_with_speed_and_falls_with_bore():
    assert W.hose_pa(70, 5, 20, 1) > W.hose_pa(70, 30, 20, 1) > W.hose_pa(70, 30, 50, 1)
    assert round(W.hose_pa(70, 5, 20, 1) / W.hose_pa(70, 10, 20, 1), 6) == 4


def test_rear_wall_is_heavy_and_light_on_the_hitch():
    import units_on_board as B
    kg, house, share, back = B.rear("Discover", "whole wall")
    assert B.length("Discover") < B.LONGEST and kg > B.TARGET + 80 and house < 5670
    assert share < B.LEAST and share < back


def test_niches_keep_the_hitch_share():
    import units_on_board as B
    assert all(B.niche(u)[2] > B.LEAST and B.UNITS[u][1] < 690 for u in B.UNITS)


def test_lean_notch_saves_and_eg4_does_not_fit():
    import units_on_board as B
    assert B.notch()[0] < B.notch(count=0)[0] and B.notch()[2] > B.LEAST
    assert B.needs_mm("Discover") < B.clear_mm() < B.needs_mm("EG4") and B.three_packs_mm() < B.clear_mm()


def test_full_notches_break_the_limit_and_one_notch_does_not():
    import low_notch as N
    houses = {n: N.BARE + N.weight(n) for n in N.PRODUCTS}
    assert houses["Discover, two"] > 5670 < houses["Victron SuperPack NG, six"] and houses["MG RS230, two, on end"] < 5670
    assert all(280 < N.weight(n, None, 1) < 335 for n in N.PRODUCTS)
    assert N.spare_mm("Victron SuperPack NG, six")[2] < 0
