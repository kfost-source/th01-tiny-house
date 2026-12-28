# SPDX-License-Identifier: GPL-3.0-or-later
"""The exchanger's flush slots: string, pressure and frost as the page prints them."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "sim/moisture"))
import outlet_slots as S  # noqa: E402


def test_string_keeps_ours_and_the_makers():
    assert round(S.string()) == 3105 and S.string() > S.ASK["maker"] > S.ASK["ours"] and round(S.string(S.OUT, S.FLAP)) == 3140


def test_first_slots_fail_the_damp_step_and_shells_cuts_pass():
    first, now = S.pressure(45, **S.FIRST), S.pressure(45)
    assert min(first["used"], first["fresh"]) > S.FAN[45] > max(now["used"], now["fresh"]) and round(now["used"]) == 169 and round(now["fresh"]) == 159
    assert max(S.pressure(15)[k] for k in ("used", "fresh")) < 30


def test_frost_falls_with_distance():
    assert S.frost(.31) > 10 * S.frost(1.15) > 0 and S.used_air()["g_m3"] < S.used_air()["full_g_m3"]
