# SPDX-License-Identifier: GPL-3.0-or-later
"""Hand sums behind the first test procedures: they agree with a second way of working them out, and a planted fault shows."""
import csv, math, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "sim/interfaces"))
import safety_first as S  # noqa: E402


def test_everything_shut_against_the_one_room_formula():
    """All fans off and hardly any curtain: C = out + G/q (1 - exp(-q t / V)) for the whole house."""
    q = S.IN["leak_per_h"] * S.IN["house_m3"] / 3.6; t = 8 * 3600; hand = 420 + 10400 / q * (1 - math.exp(-q * t / 34000))
    r = S.night(.0104, (0, 0, 0), 5.0); assert .97 * hand < r["end"] < 1.03 * hand


@pytest.mark.parametrize("flows", S.FLOWS.values())
def test_long_run_reaches_the_steady_state(flows):
    leak = S.IN["leak_per_h"] * S.IN["house_m3"] / 3.6; r = S.night(.007, flows, .01, hours=200)
    assert r["end"] == pytest.approx(S.steady(.007, *flows, S.curtain(.01), leak)[0], rel=.01)


def test_planted_fault_no_duct_and_a_tight_door_fails():
    assert S.night(.007, S.FLOWS["both fans, 10 of 15 L/s to the bed"], .01)["peak"] < 1500 < 2500 < S.night(.007, S.FLOWS["15 L/s to the room only, no duct"], .01)["peak"]


def test_one_vent_is_not_enough_in_still_air():
    v = {k: sum(x) for k, x in S.vents().items()}; assert v["hand vent alone, 10 K warmer inside"] < 7.5 < v["one bed window wide open, 2 K warmer inside"]
    assert v["hand vent, and a bed window open only as wide as the vent, 2 K warmer inside"] < 7.5 and S.pair(.06, 1, 2) == pytest.approx(600 * .06 * math.sqrt(9.81 * 2 / 295))


def test_carbon_monoxide_by_hand():
    assert S.co_end(S.co_source(9, 15), 15) == pytest.approx(9) and S.hours_to_clear(400, 9, 16.9) == pytest.approx(34000 / 16.9 / 3600 * 3.794, rel=.01)
    assert min(S.ALARM) > 7 * 9      # an ordinary alarm may stay silent far above the limit


def test_smoke_wins_and_the_opposite_rule_is_caught():
    n = {k: b for k, (o, b) in S.logic(S.PROPOSED).items()}; assert not any(b for (s, c, f), b in n.items() if f == "none" or s)
    assert {k for k, b in n.items() if b} == {(False, c, f) for c in (False, True) for f in ("all house power lost", "smoke output stuck on")}
    assert S.logic(S.PROPOSED, smoke_wins=False)[(True, True, "none")][1] == ["fans feed a fire"]


def test_as_drawn_six_faults_go_wrong_with_smoke_alone():
    assert sum(bool(b) for (s, c, f), (o, b) in S.logic(S.AS_DRAWN).items() if s and not c) == 6


def test_no_fault_leaves_carbon_monoxide_without_an_alarm_in_the_proposal():
    assert all(o["co_alarm"] and not o["heater"] for (s, c, f), (o, b) in S.logic(S.PROPOSED).items() if c) and not all(o["co_alarm"] for (s, c, f), (o, b) in S.logic(S.AS_DRAWN).items() if c)


def test_the_saved_table_is_the_present_one():
    show = [r for r in csv.DictReader(open(ROOT / "sim/interfaces/safety_first.csv", encoding="utf-8")) if r["table"] == "cool bed"]
    assert [float(r["total"]) for r in show] == [round(r["total"]) for r in S.bed_table()]
