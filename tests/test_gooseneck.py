# SPDX-License-Identifier: GPL-3.0-or-later
"""The gooseneck study: clearances, hinge balance and the chosen trailer's weight and strength."""
import sys
from pathlib import Path
import pytest
pytest.importorskip("scipy")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "sim/gooseneck"))
import study as S  # noqa: E402
OPT = next((n, o) for n, o in S.C["options"].items() if n.startswith("C "))


def test_chosen_trailer_clears_the_truck_only_with_a_long_bed():
    assert S.turn(OPT[1], "long")["angle"] == 90 and S.turn(OPT[1], "long")["corner_gap"] >= S.C["bed"]["gap"]
    assert S.turn(OPT[1], "short")["angle"] < 45


def test_chosen_trailer_stays_under_the_cap_and_keeps_its_hitch_share():
    d = S.design(*OPT); assert d["mass"] * 1.05 <= S.C["cap"] and min(d["rail"][3], d["neck"][3]) >= 1.5
    a = S.axle_for(d["full"], OPT[1]["share"]); p = S.props(d["full"], a); assert p["m"] == pytest.approx(S.C["cap"], abs=1) and p["tongue"] / p["m"] == pytest.approx(OPT[1]["share"], abs=.002)


def test_bending_is_zero_at_the_free_end():
    d = S.design(*OPT); a = S.axle_for(d["full"], .19); X, M, t = S.moments([i for i in d["full"] if i[1] != "axle"], a, .5, None); assert abs(M[-1]) < 1e-6 * abs(M).max() and t == pytest.approx(.19 * S.C["cap"], rel=.01)
