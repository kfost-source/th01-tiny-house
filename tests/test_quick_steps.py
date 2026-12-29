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
    u = S.under(); assert min(u[f"frame_{i}"] for i in (1, 2, 3)) >= 1.5 and S.under_mount()["strap_room"] > 50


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
    E = turnover(); F, R = (sum(E.weights(d).values()) for d in ("front", "rear")); assert f"| {F:.1f}; 11.1 |" in TEXT and f"| {R:.1f} | |" in TEXT and f"**{F + R + 20.1:.1f}**" in TEXT
    assert (S.HERE / "results.txt").read_text(encoding="utf-8") == S.report() and (S.HERE / "turnover.txt").read_text(encoding="utf-8") == E.report()


def turnover():
    sp = importlib.util.spec_from_file_location("turnover", ROOT / "sim/quick-steps/turnover.py"); E = importlib.util.module_from_spec(sp); sp.loader.exec_module(E); return E


def test_flight_that_turns_over():
    """By hand, front: 4,000 x (657 + 207) / 425 = 8.13 kN on both arms. Lies on the floor, passes everything, holds, stays down and lying, and one hand turns it."""
    E = turnover(); assert E.forces("front")["seat_all"] == pytest.approx(8.13, abs=.01)
    for d in ("front", "rear"):
        f, s, (a, room) = E.forces(d), E.springs(d), E.lying(d); assert min(E.passing(d).values()) > -.5 and E.passing(d)["floor"] > 15 and room[2] >= 8 and room[3] < 400 and f["lowest"] > 135
        assert min(f["beam"], f["bearing"], f["tread_tube"]) >= 2.5 and min(f["plate_over_sill"], f["plate_down"]) >= 2.5 and s and s[5] <= 89 and s[6] >= 15 and s[7] >= 20
    assert E.passing("rear")["guard_bar"] >= 5 and E.passing("rear")["one_side"] >= 5 and E.thin_tread()[0] >= 2.5 and E.thin_tread()[1] < 5
    assert all(E.bolts_inside(d) >= 25 and E.springs(d)[1][0] <= -280 and min(E.forces(d)[k] for k in ("pin_bearing", "pin_tears_out")) > 2.5 for d in ("front", "rear"))      # bolts in the plate, springs 150 inside the wall


def test_treads_that_fold_away_swing_and_stay_above_the_lowest_parts():
    sp = importlib.util.spec_from_file_location("under", ROOT / "sim/quick-steps/under.py"); U = importlib.util.module_from_spec(sp); sp.loader.exec_module(U)
    for side, ls in (("front", U.FRONT), ("rear", U.REAR)):
        d = [U.level(l) for l in ls]; assert all(x["pin_folded"] > U.LOW[side] for x in d) and all(x["lean"] < 0 for x in d[1:]) and 0 < d[0]["catch"] < 1
        for l, x in zip(ls, d): dx = (l[2][0] - l[4][0]) - (l[1][0] - l[3][0]); dz = (l[2][1] - l[4][1]) - (l[1][1] - l[3][1]); assert math.hypot(x["lean"] - dx, l[5] + dz) == pytest.approx(x["link"])      # the same length folded and in use
    assert (U.HERE / "under.txt").read_text(encoding="utf-8") == U.report()


def test_doors_and_truck():
    """By hand, bar's slide at 93 degrees: root of s² - 2 x 280 x sin 3 s = 448² - 280², 365. The leaf keeps room in a gust; nothing overlaps in the truck, its axle stays under the buying rule."""
    import subprocess, sys; E = turnover()
    sp = importlib.util.spec_from_file_location("rest", ROOT / "sim/quick-steps/rest.py"); Q = importlib.util.module_from_spec(sp); sp.loader.exec_module(Q)
    for d in ("front", "rear"): r = Q.door(d); assert r["slide_locks_at"] == pytest.approx(365, abs=1) and r["left"] > 20 and r["room_at_the_hinge"] > 5 and r["touches_at"] < 90
    out = subprocess.run([sys.executable, "turning_steps.py"], cwd=ROOT / "sim/loading", capture_output=True, text=True).stdout; assert "faults: none" in out and "all of it 3858" in out
    for d in ("front", "rear"):
        assert min(Q.pedestal(d)[k] for k in ("cheeks", "bolts", "base", "pin")) >= 1.5 and min(Q.handrail(d)[k] for k in ("post", "tube", "two_tubes_under_its_foot")) >= 2.5 and Q.sideways(d)["with_two_people"] >= 2.5
        c = Q.catches(d); assert c["child_against_one_pin"] > 1.4 and c["both_break_at_edge_n"] < 1000 and Q.stuck(d)["strap_while_pushed_n"] < 110; assert min(Q.post(d)["post"], Q.post(d)["base"]) > 1.3 and Q.one_side_off(d)["hand_n"] < 120; a, b = E.sweep(d); assert a - b > 8
    assert (S.HERE / "rest.txt").read_text(encoding="utf-8") == Q.report()


def test_weight_toward_the_rear_for_the_drive():
    """By hand, books: 8 kg from x 1,388 to 4,456 over 5,610 from ball to axles take 4.4 kg off the hitch. Kitchen and pull-out hold what they get."""
    sp = importlib.util.spec_from_file_location("rear_load", ROOT / "sim/loading/rear_load.py"); L = importlib.util.module_from_spec(sp); sp.loader.exec_module(L); r = L.study()
    assert r["off"]["books"] == pytest.approx(4.4, abs=.05) and all(r[k][0] <= r[k][1] and r[k][2] <= r[k][3] + .01 for k in ("kitchen", "pull_out")) and f"**{r['together']:.0f} kg off the hitch" in (ROOT / "reports/gate-4/loading-plan.md").read_text(encoding="utf-8")
