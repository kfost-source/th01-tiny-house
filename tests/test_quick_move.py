# SPDX-License-Identifier: GPL-3.0-or-later
"""Trailer's part of the quick move: the file, the sums and the written result agree."""
import re
import sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "sim/gooseneck"))
import quick_move as M


def test_arms_and_hooks_hold():
    f, kg, *_ = M.front(); r, F, slip, *_ = M.rear(); assert all(lim / s >= 1.5 for _, s, lim in f + r) and slip < 22 / 1.5 and kg < 23.1


def test_only_the_bare_rear_face_passes_the_crash_push():
    c, tread, w = M.crash(); assert [a >= 1 for *_, a, _ in c] == [True, True, False] and [b >= 1 for *_, b in c] == [True, False, False] and w[0] > w[1] and 10 < tread < 25
    assert abs(w[3] / c[0][3] - M.GC.bending(430)[0]) < 1e-9


def test_chains():
    e = list(M.Q["chains"]["eyes"].values()); a, b = M.chain(e[0]), M.chain(e[3]); assert a[1] == a[2] and b[1] > 1.4 * a[1]
    assert a[1] > (2 * 180 * 130) ** .5                                                    # least run of a chain that allows a right-angle turn, without tilt and play
    assert all(M.soft(e[0], n, d, t)[0] < M.Q["chains"]["room"]["cab"] for n, d in ((1, 100), (2, 238)) for t in (3700, 4700)) and M.Q["chains"]["soft"] < M.Q["chains"]["breaks"]
    loose, lift, pulls = M.cable(); assert loose > 0 and lift > 90 and pulls < a[1] - 50      # loose in a turn and while the coupler rises, tight before the chains


def test_result_is_written():
    t = (R / "sim/gooseneck/quick_move.txt").read_text(encoding="utf-8"); assert "asked   MISSES" not in t and t.count("FAILS") == 1 and t.count("REACHES IT") == 2
    s = [float(x) for x in re.findall(r"(\d+\.\d) times; pin", t)]; assert len(s) == 6 and min(s) >= 12
