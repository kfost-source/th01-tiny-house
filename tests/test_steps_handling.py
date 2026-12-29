# SPDX-License-Identifier: GPL-3.0-or-later
"""Taking a flight off with the stand: it holds the flight on both sides of its middle, hands lift little, it passes what stands around, the page's figures (DEC-092)."""
import sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[1]; sys.path[:0] = [str(ROOT / "sim/door-steps"), str(ROOT / "sim/loading")]
import front_steps as F  # noqa: E402
import handling as H  # noqa: E402


def test_the_middle_lies_between_the_hooks():
    q = H.study(); assert q["hook_2_u"] + 30 < q["middle"] < q["hook_1_u"] - 30
    assert q["hook_1_u"] == pytest.approx(-10 + 623.87 * .9522, abs=1) and q["hook_1_z"] == pytest.approx(729 - 623.87 * .3056, abs=1)


def test_no_hand_carries_through_the_door():
    q = H.study(); assert q["inner_block_inside"] > 150 and q["shoes_down_after"] < q["shoes_on_sill_after"] < q["rollers_until"] - 50      # inner blocks indoors; outer ones down before the sill and standing on it before the last rollers let go
    assert q["middle_inside_then"] > 100 and H.STAND["rollers"] >= 50      # two pairs of rollers, the middle between them
    assert H.SILL["inner"] < 0 < H.SILL["outer"] and min(H.tip()) > 20


def test_room():
    """Known clash since 2026-12-29: the outdoor units now begin at y 1,500, 35 into the stand. Stand and rear flight stay out of use and are replaced (reports/gate-2/quick-steps.md)."""
    r = H.clear(); assert r["units"] == -35 and min(r["board"], r["heads"]) > 0 and H.STAND["bar_u"] > -9 + H.STAND["tube"] / 2      # uprights stay outside the guard bar


def test_way_into_the_truck():
    assert not F.way_in(); n = F.FIRST; F.FIRST = (*n, "closed box E, on prop and cord")
    try: assert F.way_in()
    finally: F.FIRST = n


def test_door_stay_clears_the_gas_pipes():
    q = H.stay(); assert q["leaf_to_pipes"] > 100 and H.STAY["wide"] < q["touches_at"] and H.STAY["wall"] < H.STAY["pipe"][0][0] - 45 - 20      # 45: bolts beside the eye


def test_kept_results(): assert (ROOT / "sim/door-steps/handling.txt").read_text(encoding="utf-8") == H.report()
