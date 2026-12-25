# SPDX-License-Identifier: GPL-3.0-or-later
"""The sum behind the bed door must agree with the fire options study, decide as written, and match its report. Says nothing about whether the inputs are right."""
import sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "sim/fire"))
import bed_door as B  # noqa: E402

N = B.NEVER; D = B.draw(300); a = lambda *q: np.array(q, float)


def test_agrees_with_the_options_study():
    mine, theirs, open_mine, open_theirs = B.check(); assert abs(mine - theirs) < 4 and abs(open_mine - open_theirs) < 4


def test_door_does_as_written():
    bed, rooms = a(20, 40, 28, N, 50), a(30, 20, 20, 30, N); d = dict(sticks=np.ones(5), wrong=np.ones(5)); f = lambda k: list(B.door_shut(k, bed, rooms, d, 0, 0, 10))
    assert f("A") == [30, 30, 30, 40, 60] and f("B") == [N] * 5 and f("D") == [N, 30, 30, 40, N] and f("E") == [N, 30, N, 40, N]
    assert (B.door_shut("A", bed, rooms, dict(sticks=np.zeros(5), wrong=np.ones(5)), .1, 0, 10) == N).all() and B.door_shut("A", a(N), a(N), dict(sticks=np.ones(1), wrong=np.ones(1)), 0, 0, 10)[0] == N


def test_sensors_by_kind():
    ring = np.full(300, 10.); one = lambda r: B.sensors(ring, D, "rooms", False, 0, r)[1]; assert np.allclose(one("both"), one("ion")) and np.allclose(one("scatter"), 10 + D["lag"][3] + 41)


def test_right_way_round():
    r = {k: B.compare(k, D) for k in "ABCD"}; assert r["B"]["bed"] > r["A"]["bed"] and r["A"]["rooms"] > r["C"]["rooms"] > r["B"]["rooms"] and r["D"]["bed"] > r["A"]["bed"]


def test_break_even(): assert B.even(dict(bed=.9, rooms=.9), dict(bed=1., rooms=.8)) == .5 and B.even(dict(bed=1, rooms=1), dict(bed=.9, rooms=.9)) is None


def test_report_matches_output():      # the row of each door, with failures
    txt = (ROOT / "sim/fire/bed_door.txt").read_text(encoding="utf-8").split("3 WITH FAILURES")[1]; rep = (ROOT / "reports/gate-3/bed-door.md").read_text(encoding="utf-8")
    for k in "ABCDE":
        c = next(q for q in txt.splitlines() if q.startswith(f"  {k} ")).split(" | "); r = [x.strip().strip("*") for x in next(q for q in rep.splitlines() if q.replace("*", "").startswith(f"| {k}. ")).strip("|").split("|")]
        assert r[1] == c[1] and r[2] == c[5] and r[3:6] == [f"{float(c[i][:-1]):.0f}%" for i in (8, 10, 11)], (k, r, c)
