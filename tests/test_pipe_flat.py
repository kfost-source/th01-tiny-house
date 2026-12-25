# SPDX-License-Identifier: GPL-3.0-or-later
"""The figures that reports/gate-3/gas-pipe-decision.md rests on."""
import math, sys
from pathlib import Path

FIRE = Path(__file__).resolve().parents[1] / "sim/fire"; sys.path.insert(0, str(FIRE))
import pipe_flat as P  # noqa: E402


def test_same_area_as_the_round_pipe():
    s, w, _ = P.flat(); assert abs(s * 50 + math.pi * 25 ** 2 - math.pi * 40 ** 2) < 1e-9 and round(w) == 111


def test_window_by_hand():
    assert P.window(80, 436) == (436 + 5 + 15 + 41, 558 - 13 - 41) and P.window(50, 436) == (482, 519)


def test_play_with_the_water_running_away():
    assert abs(P.play(507, 436) - (507 - 15 - 3 - 482)) < 1e-9


def test_a_round_ring_does_not_bend(monkeypatch):
    monkeypatch.setattr(P, "HIGH", 80.); assert P.bending(10) < 1e-9


def test_two_cells_push_four_times_as_hard():
    one, two = P.friction(1, 8.4), P.friction(2, 8.4); assert all(abs(b / a - 4) < 1e-9 for a, b in zip(one, two)) and one[1] > one[0]


def test_saved_text_is_the_script_s_own():
    assert (FIRE / "pipe_flat.txt").read_text(encoding="utf-8") == P.report()


def test_settled_place_by_hand():
    a, u, t, f = P.settled(); assert (a, t) == (500 - 41 - 441, 547 - 431 - 41 - 25) and abs(u - (558 - 41 - 500 + 69 * 108 / 231)) < 1e-9
    assert all(x < 0 for x in f[:3]) and f[3] > 0      # one low point only, at the drain cap
