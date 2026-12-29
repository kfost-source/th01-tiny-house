# SPDX-License-Identifier: GPL-3.0-or-later
"""The two steps that stay on the house: hand sums against the script, room when folded, and the page quotes the results."""
import importlib.util, math
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent
sp = importlib.util.spec_from_file_location("quick_steps", ROOT / "sim/quick-steps/steps.py"); S = importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
TEXT = (ROOT / "reports/gate-2/quick-steps.md").read_text(encoding="utf-8")


def test_folding_is_a_turn():
    q = S.P["front"]; p = (2500, -400); assert math.dist(S.turn(q, p, 70), q["pivot"]) == pytest.approx(math.dist(p, q["pivot"]))
    a, b = (S.turn(q, (q["first"] + i * q["go"], q["tops"][i]), S.full(q) + q["lean"]) for i in (0, 2)); assert a[0] == pytest.approx(b[0], abs=1) and b[1] > a[1]      # the line of the treads stands upright


def test_folded_steps_fit():
    f, r = S.P["front"], S.P["rear"]; y = S.folded(f); x = S.folded(r); R = S.rail()
    assert y[1] < f["door"]["inner_face"] and R["folded_y"] > f["room"]["y"][0] and R["folded_x"] > f["door"]["clear_x"][0] and min(R["folded_z"]) >= 5 and min(S.swing()[k] for k in ("flap", "leaf_at_fold")) > 40 and min(S.swing()[k] for k in ("floor", "sill")) >= 15
    assert r["room"]["x"][0] <= x[0] and x[1] <= r["room"]["x"][1] and x[2] > r["fixed_tread"]["top"] and r["fixed_tread"]["y"][0] > r["stringer_x"][0] + 20


def test_front_forces_by_hand():
    """4,000 N at y 3,180, pivot y 2,076, z -25, seat z -300: 4 x 1,104 / 275 = 16.06 kN, 0.748 of it on one side."""
    d = S.front(); assert d["seat_all"] == pytest.approx(16.06, abs=.02) and d["seat_one"] == pytest.approx(16.06 * (.5 + 165 / 666), abs=.02)


def test_enough_everywhere():
    a, b, t = S.front(), S.rear(), S.treads_and_rail()
    assert min(a["beam"], b["beam"], a["bearing"], b["bearing"], t["light_tube"], t["light_tube_rear"], t["rail_on_strong_tubes"]) >= 2.5
    assert min(a["plate_over_sill"], a["plate_down"], a["plate_arm"], a["cross_bar"], b["root"], b["crush_tube"], b["rail_post"], t["front_post"]) >= 1.5


def test_form_under_the_floor_first_sums():
    u = S.under(); assert min(u[f"frame_{i}"] for i in (1, 2, 3)) >= 1.5 and f"about {u['weight']:.0f}**" in TEXT


def test_nothing_reaches_the_ground():
    """Every corner, beam ends too, stays over 100 of sinking and the lowest tread's own sag."""
    assert S.lowest(S.F) - S.front()["sinks"] > 130 and S.lowest(S.R) - S.rear()["sinks"] > 140


def test_bolts_sit_in_the_beams():
    for q in (S.F, S.R): assert min(S.bolts(q)[1]) >= 2.5 * S.P["joint"]["bolt"]


def test_spring_rail_and_beam_pass_each_other():
    d = S.spring_and_rail(); assert min(d.values()) >= 5 and d["spring_to_foot"] >= 10 and min(y for y, _ in S.F["plate"]["inner"][:2]) >= S.F["wall_face"] + 15


def test_as_good_as_todays_flight():
    """Today: a landing 60 under the floor and rises of 196; the rail from the door frame on, free of the leaf."""
    t = S.F["tops"]; assert t[0] == -60 and all(a - b == 196 for a, b in zip(t, t[1:])) and S.P["floor_over_ground"] + t[-1] <= 197 and S.rail_end()[1] >= 15 and S.rail_end()[0] < S.F["rail"]["from_to"][1]


def test_springs_leave_the_step_down():
    s = S.front_springs(); assert s and s[5] <= 89 and s[6] >= 20 and s[7] >= 10 and S.rear_drop()["least"] > 0


def test_page_and_results_are_current():
    F, H, R = (sum(w.values()) for w in S.weights()); assert f"| {F:.1f}; {H:.1f} |" in TEXT and f"| {R:.1f} | |" in TEXT and f"**{F + H + R:.1f}**" in TEXT
    assert (S.HERE / "results.txt").read_text(encoding="utf-8") == S.report()
