# SPDX-License-Identifier: GPL-3.0-or-later
"""Uprights for the raised outdoor units: the chosen frame stays within its bolts and tubes, and the frame program balances its loads."""
import re
import shutil
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sim/rear-units"))
import unit_arms as RU  # noqa: E402


def test_bolts_carry_the_whole_load():
    s = RU.build(**RU.CHOSEN)
    for kind, v in (("road", (0, 0, -4)), ("road", (-.8, 0, -1)), ("wind", "away")):
        RU.push(s, kind, v)
        for o in (None, 2):
            total, load = sum(s.solve(o)[2]), sum(f[:3] for _, f in s.f)
            assert np.allclose(total, load, atol=1), (kind, v, o, total, load)


def test_chosen_frame_holds_three_g_with_any_bolt_open_and_the_storm():
    s = RU.build(**RU.CHOSEN)
    for kind, L in (("road", RU.CASES.values()), ("wind", RU.WINDS)):
        for v in L:
            RU.push(s, kind, v)
            for o in (None, *range(6)) if kind == "road" else (None,):
                _, stress, bolts = s.solve(o)
                assert max(b[0] for b in bolts) < (950 if kind == "road" else 1200)          # N; wall.py passed the plates at 910 and 1,160
                assert max(stress["arm"], stress["upright"], stress["haunch"]) < 110 and stress["post"] < 205


def test_drawn_arms_fail_with_the_raised_units():
    s = RU.build(alone=True, bolts=(20., 80.), haunch=0, y=RU.FEET_Y, arm=dict(RU.tube(30, 40, 3), E=RU.ST), upright=dict(RU.tube(30, 10, 2), E=RU.ST))
    RU.push(s, "road", (0, 0, -4))
    assert max(max(b[0] for b in s.solve(o)[2]) for o in range(8)) > 2600


def test_posts_stay_under_yield_with_any_one_post_open():
    for lost in ((1, 0, 0), (1, 0, 1), (1, 1, 0), (1, 1, 1)):
        for soft in (False, True):
            s = RU.build(**RU.CHOSEN, lost=lost, hinged=soft)
            for kind, L in (("road", RU.CASES.values()), ("wind", RU.WINDS)):
                for v in L:
                    RU.push(s, kind, v)
                    assert s.solve(None)[1]["post"] < 205


def test_small_parts_hold_what_the_page_says():
    import small_parts as SP
    f = SP.foot(1100, 700)
    assert f["nut_share"] < .5 and f["stud_share"] < .9
    assert max(SP.garden().values()) < 450 and SP.bag(495) < 1550 and SP.rings()["stiff_body_n"] < 4050
    for h in SP.HOLES.values():
        q = SP.sleeve(*h)
        assert q["skin_share"] < .85 and q["foam_share_bare"] < .85 and q["stiffness_against_foam"] > 10


SOLVER = pytest.mark.skipif(not shutil.which("ccx"), reason="CalculiX is missing here; GitHub's checks install it")


def test_stored_result_of_the_posts_belongs_to_the_frame_of_today_and_stays_under_yield():
    import unit_posts as UP
    t = (Path(UP.__file__).with_name("results-posts.txt")).read_text(encoding="utf-8").split("\nWalls of 2 mm")[0].split("\nAll posts in place")[1].split("\nAny one post")[0]
    up = down = 0
    for soft in (False, True):
        for kind, _, _, f in UP.loads(RU.build(**RU.CHOSEN, hinged=soft)):
            if kind == "road": up, down = max(up, *(q[2] for q in f)), max(down, *(-q[2] for q in f))
    said = [int(x) for x in re.search(r"road, hardest on one post, N: pull up (\d+), push down (\d+)", t).groups()]; mpa = {p: max(map(int, re.findall(rf"{p}: (\d+) MPa", t))) for p in UP.PIECES}
    assert abs(said[0] - up) < 2 and abs(said[1] - down) < 2 and mpa["arm"] < 180 and mpa["stub"] < 150, (said, up, down, mpa)


@SOLVER
def test_holes_for_the_posts_stay_under_yield():
    import unit_posts as UP
    R = {k: UP.solve(k, 6) for k in UP.PIECES}
    s = RU.build(**RU.CHOSEN); who = UP.feet(s); top = {}
    for kind, case, o, f in UP.loads(s, wall_bolts=False):
        for u in (0, 1):
            a = [next(q for q, w in zip(f, who) if w == (u, 0, k)) for k in (0, 1)]
            for piece, c in [("arm", np.concatenate([UP.share(q) for q in a]))] + [("stub", UP.share(UP.TURN @ q)) for q, w in zip(f, who) if w[:2] == (u, 1)]:
                S, P = R[piece]; m = UP.mises(np.tensordot(c, S, 1)).max(1)[P[:, 0] > 5].max(); top[piece] = max(top.get(piece, 0), m)
    assert top["arm"] < 180 and top["stub"] < 150          # MPa at one edge of a hole, coarse mesh; 240 is yield away from a weld


@SOLVER
def test_unit_step_at_the_cross_bolt_bends_the_arm_as_a_cantilever():
    import unit_posts as UP
    S, P = UP.solve("arm", 6); near = (abs(P[:, 0] - 12) < 7) & (P[:, 2] > UP.B / 2 - 1e-6)          # 1 kN up at 244 from the clamp
    assert abs(S[7][near][:, :, :].mean(1)[:, :3]).max() < 1.35 * 1000 * 232 / (RU.tube(40, 40, 3)["Iy"] / 20)


def test_rings_in_the_aisle_carry_steps_crates_and_stops():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sim/fixings"))
    import aisle_rings as AR
    front, both, new = AR.lift()
    assert both + AR.STOP["rear"][0] + 2 * .7 < 4.05 and front + AR.STOP["front"][0] + .7 < 4.05 and new + .7 < 2.5          # kN, straps tightened to 0.7; 4.05 from fixing_points.py
    assert all(x1 <= 4636 for x0, x1, y0, y1 in AR.plates(AR.FAR)) and AR.shear()["glue"] < 1          # clear of the wall's inside angle


def test_garden_wall_plates_clear_each_other_and_the_wheel_cover():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sim/fixings"))
    import garden_wall as GW
    P = [GW.RACK, GW.TRAYS, *GW.SHOES]; apart = lambda a, b: max(a[0] - b[1], b[0] - a[1], a[2] - b[3], b[2] - a[3])
    assert min(apart(a, b) for i, a in enumerate(P) for b in P[i + 1:]) >= 5 and all(p[2] >= GW.COVER[2] + 15 for p in GW.SHOES) and GW.RACK[3] <= GW.HOLE[2] - 10


def test_steps_and_crates_tied_down_stay_inside_their_ring_plates():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sim/fixings"))
    import aisle_loads as AL
    r, p, u, _ = AL.solve(AL.CRATES, AL.ties(AL.CRATES, 3884, 4575, True), (0, 0, -1)); down = p["floor"] + sum(-v[2] for v in r.values())
    assert abs(down - 1.5 * 9.81 * 66.5) < 1 or abs(p["floor"] - sum(v[2] for v in r.values()) - 1.5 * 9.81 * 66.5) < 1          # floor carries the weight and the straps' pull
    w = AL.worst(); assert not [n for n in w if "come to rest" in n]
    assert max(v for n, (v, _) in w.items() if n.startswith("ring x 3884")) < 4050 > 1000 and max(v for n, (v, _) in w.items() if n.startswith("ring x 4575")) < 2500
    assert max(v for n, (v, _) in w.items() if "corner lifts" in n) < 95          # height of the stops' corners


def test_third_strap_keeps_crates_and_steps_down_when_one_is_lost():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sim/fixings"))
    import aisle_loads as AL
    w = AL.worst(third=True, ea=AL.EA / 2); assert all(v < .5 for n, (v, _) in w.items() if "strap or loop lost" in n) and max(v for n, (v, _) in w.items() if n.startswith("ring x 3884")) < 3100
    assert AL.worst()["crates: a corner lifts with a strap or loop lost, mm, one at a time"][0] > 5
