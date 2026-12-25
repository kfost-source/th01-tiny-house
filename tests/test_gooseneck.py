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


def test_neck_frame_balances_and_holds_a_shock_without_the_shell():
    import neck_frame as F
    f, st, P, sup, bal = F.run("shock 3 g", step=200, share=.21, shell=False); assert abs(bal) < 1e-3 and min(v[1] / v[0] for v in st.values()) >= 1.5 and P[2] == pytest.approx(3 * 9.81 * .21 * S.C["cap"] / 1000, rel=.08)


def test_parked_legs_never_pull():
    import neck_frame as F
    f, st, P, sup, bal = F.run("parked, people, one front leg 20 mm low", step=200); assert min(sup) > -1e-3 and abs(bal) < 1e-3


def test_a_wet_road_locks_a_wheel_before_a_dry_one():
    import brakes as B
    a = [B.lock(S.design(*OPT)["full"], .19, m, .4, .5) for m in (.8, .5, .25)]; assert a[0] > a[1] > a[2] and a[1] < .4
