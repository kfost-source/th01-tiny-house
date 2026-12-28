# SPDX-License-Identifier: GPL-3.0-or-later
"""The exchanger's flush slots: string, pressure and frost as the page prints them."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "sim/moisture"))
import outlet_slots as S  # noqa: E402


def test_string_keeps_ours_and_barely_the_makers():
    assert round(S.string()) == 3055 and S.ASK["maker"] < S.string() < S.ASK["maker"] + 10
    low = lambda s: dict(x=s["x"], z=(s["z"][0], s["z"][1] - 25)); assert round(S.string(low(S.OUT), low(S.IN))) == 3105


def test_drawn_slots_fail_the_damp_step_and_larger_ones_pass():
    drawn, large = S.pressure(45), S.pressure(45, out=(140, 130), into=(220, 110))
    assert min(drawn["used"], drawn["fresh"]) > S.FAN[45] > max(large["used"], large["fresh"]) and S.most() == 43
    assert max(S.pressure(15)[k] for k in ("used", "fresh")) < 30


def test_frost_falls_with_distance():
    assert S.frost(.31) > 10 * S.frost(1.15) > 0 and S.used_air()["g_m3"] < S.used_air()["full_g_m3"]
