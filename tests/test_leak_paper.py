# SPDX-License-Identifier: GPL-3.0-or-later
"""Holds reports/gate-3/rear-wall-leak.md to its sums (sim/moisture/leak_paper.py)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "sim/moisture"))
import leak_paper as L  # noqa: E402

PAGE = (ROOT / "reports/gate-3/rear-wall-leak.md").read_text(encoding="utf-8")


def test_every_fan_off_still_fails():
    r = lambda f, g: round(100 * L.dead(L.FALL[f], g))
    assert (r("face at the screen", 490), r("lid of the garden's tank", 490), r("pump and lamp", 490), r("floor", 490)) == (375, 429, 101, 31)
    assert "SAF-25 stays UNMET" in PAGE and "375 / 525%" in PAGE


def test_valves_help_the_pump_and_leave_the_face_over():
    left = [1000 * v for v in list(L.LEFT.values())[2:]]
    assert max(L.dead(L.FALL["pump and lamp"], g) * L.MIDDLE for g in left) < .125 and max(L.dead(L.FALL["face at the screen"], g) for g in left) > .25


def test_fans_running_and_landing():
    assert [round(100 * L.blowing(490, n)) for n in (4, 3)] == [33, 41]
    q = L.landing(); assert round(100 * q["joint_at_head_height"][490.0]) == 279 and q["beside_the_units_mm"] == 65 and q["pans_over_the_doorway_mm"] == (109, 123) and round(100 * q["ground_calm"]["lower"]["one minute"]) == 63


def test_vents_keep_their_distance_from_the_air_we_draw_in():
    q = L.intakes(); assert all(v["rear tank's vent"] >= 3.048 for v in q.values())
    assert max(v["front tank's vent from x, at y 60 / 1,073 / 2,080"][0] for v in q.values()) == 2946 and "2,946" in PAGE


def test_one_place_counts_for_the_tank_and_an_uneven_share_can_burn():
    r = lambda h, n: round(100 * L.dead(h, 490, n))
    assert (r(.257, 1), r(.287, 1), r(.257, 4), r(.287, 4)) == (429, 391, 246, 215) and "391 / 547%" in PAGE
    assert abs(L.uneven(share=.25)[1] - L.blowing(490)) < 1e-9 and [round(100 * v) for v in L.uneven(share=1.)] == [86, 118]
