# SPDX-License-Identifier: GPL-3.0-or-later
"""Uprights for the raised outdoor units: the chosen frame stays within its bolts and tubes, and the frame program balances its loads."""
import sys
from pathlib import Path

import numpy as np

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
    for kind, L in (("road", RU.CASES.values()), ("wind", ("away", "against", "to the door side", "to the sun side"))):
        for v in L:
            RU.push(s, kind, v)
            for o in (None, *range(6)) if kind == "road" else (None,):
                _, stress, bolts = s.solve(o)
                assert max(b[0] for b in bolts) < 900                      # N; wall.py passed the plates at 840
                assert max(stress["arm"], stress["upright"], stress["haunch"]) < 110 and stress["post"] < 205


def test_drawn_arms_fail_with_the_raised_units():
    s = RU.build(alone=True, bolts=(20., 80.), haunch=0, y=RU.FEET_Y, arm=dict(RU.tube(30, 40, 3), E=RU.ST), upright=dict(RU.tube(30, 10, 2), E=RU.ST))
    RU.push(s, "road", (0, 0, -4))
    assert max(max(b[0] for b in s.solve(o)[2]) for o in range(8)) > 2600
