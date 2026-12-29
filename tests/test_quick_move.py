# SPDX-License-Identifier: GPL-3.0-or-later
"""Trailer's part of the quick move: the file, the sums and the written result agree."""
import re
import sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "sim/gooseneck"))
import quick_move as M


def test_arms_and_guard_bar_hold():
    f, kg, _, life = M.front(); assert all(lim / s >= 1.5 for _, s, lim in f + M.front(M.Q["steps"]["front"]["rail_push"])[0] + M.rear()[0]) and kg < 13.5 and life > 5 * M.Q["steps"]["front"]["strut_on_the_road"]


def test_only_a_bare_rear_face_or_a_thin_cover_passes_the_crash_push():
    c, w = M.crash(); assert [a >= 1 for *_, a, _ in c] == [True, True, True, False] and [b >= 1 for *_, b in c] == [True, True, False, False] and w[0] > w[1]
    assert abs(w[3] / c[0][3] - M.GC.bending(430)[0]) < 1e-9


def test_frame_file_has_the_same_arms():
    import yaml
    F = yaml.safe_load((R / "chassis/frame-v1.yaml").read_text(encoding="utf-8")); e = F["steps_form_e"]; q = M.Q["steps"]; assert e["front_arms"]["x"] == q["front"]["arms_x"] and e["rear"]["pads_on_the_guard_bar"]["y"] == q["rear"]["y"]
    half = q["front"]["arm"]["wide"] / 2 + 5 + 11                                                   # tube, weld, half a bolt head
    for b, x in zip("ab", q["front"]["arms_x"]):
        k = F["brackets_on_webs"]["rails"][b]["x"]; m = e["brackets_moved"][b]; assert all(abs(v - x) >= half for v in m["lower"] + m["upper"]) and all(k[0] + 18 <= v <= k[1] - 18 for v in m["lower"] + m["upper"]) and {x - 55, x + 55} <= set(m["upper"])


def test_chains():
    e = list(M.Q["chains"]["eyes"].values()); a, b = M.chain(e[0]), M.chain(e[3]); assert a[1] == a[2] and b[1] > 1.4 * a[1]
    assert a[1] > (2 * 180 * 130) ** .5                                                    # least run of a chain that allows a right-angle turn, without tilt and play
    assert all(M.soft(e[0], n, d, t)[0] < M.Q["chains"]["room"]["cab"] for n, d in ((1, 100), (2, 238)) for t in (3700, 4700)) and M.Q["chains"]["soft"] < M.Q["chains"]["breaks"]
    loose, lift, pulls, near = M.cable(); assert loose > 0 and near > 90 and lift > 90 and pulls < a[1] - 50      # loose in a turn and while the coupler rises, tight before the chains


def test_result_is_written():
    t = (R / "sim/gooseneck/quick_move.txt").read_text(encoding="utf-8"); assert "asked   MISSES" not in t and t.count("FAILS") == 1 and t.count("REACHES IT") == 2
    s = [float(x) for x in re.findall(r"(\d+\.\d) times; pin", t)]; assert len(s) == 6 and min(s) >= 12
