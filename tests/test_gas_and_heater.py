# SPDX-License-Identifier: GPL-3.0-or-later
"""Part 2 of the test procedures: the sums agree with a second way of working them out, and a planted fault shows."""
import math, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "sim/interfaces"))
import gas_and_heater as S  # noqa: E402


def test_closed_garden_by_hand():
    assert S.layer(1) == pytest.approx(100 * .49 / 4.2 / .306, rel=.01) and S.layer(1) > 25 and 19.5 < S.oxygen() < 20
    assert S.leak(1, hole=0) == pytest.approx(S.layer(1), rel=.07)      # the leak itself pushes a little gas out


def test_slow_leak_ends_where_inflow_and_outflow_meet():
    """Steady: charge/time = c * 0.6 A sqrt(g h drho/rho)."""
    c = S.leak(10) / 100 * S.LFL; d = c * (1 - S.AIR / S.GAS); assert c * .6 * S.HOLE * math.sqrt(9.81 * S.RISE * d / (S.AIR + d)) == pytest.approx(.49 / 600, rel=.05)


def test_climates_openings_hold_a_slow_leak_and_not_a_fast_one(): assert S.leak(4) < 25 < S.leak(1)


def test_one_stuck_part_heats_an_empty_tank_and_two_in_a_row_do_not():
    bad = {(r["design"][0], r["case"]) for r in S.dry_table() if r["dangerous"]}; assert bad == {("1", "probe 1 says wet"), ("1", "relay 1 welded")} | {(n, f) for n in "12" for f in ("thermostat welded", "both probes say wet")}
    assert all(S.powered("full", "none", n) for n in (1, 2))


def test_pressure_by_hand():
    assert S.pressure() == pytest.approx(3.11, abs=.03) and S.pressure() < 3.5 < S.pressure(gas_ok=False) < 4 < S.pressure(left=1.0) and S.pressure(left=0.0) == math.inf


def test_standing_tank_cools_like_the_formula():
    r = S.week(750, allowed=lambda h: False, showers=[], sinks=[], start=60.0, days=.25); assert r["lowest_c"] == pytest.approx(21 + 39 * math.exp(-S.UA * 6 * 3600 / (15 * 4186)), abs=.1)


def test_energy_of_a_day_by_hand():
    """Two showers of 12 L and 14 L at the sinks from 18 C, and 35 W of loss: 0.61 + 0.33 + 0.84 kWh."""
    assert S.week(750)["kwh_day"] == pytest.approx(1.78, rel=.05)


def test_hourly_sinks_can_keep_the_block_alive_and_shutting_them_ends_it():
    """Only with a draw at least every hour of the heating; use at meals releases it."""
    a = S.MODES["Energy saver, heater 11 to 15 h, showers at 16"]; assert S.week(750, **a)["refused"] == 14 and S.week(750, shut_sinks=True, **a)["refused"] == 0 == S.week(750, **{**a, "sinks": S.MEALS})["refused"]


def test_planted_fault_without_the_rule():
    r = S.week(750, rule=False, **S.MODES["Energy saver, heater 11 to 15 h, showers at 7"]); assert r["taken"] == 14 and r["longest_low_h"] > 2


def test_second_shower_at_home_does_not_block(): assert all(S.week(w)["blocks"] == 0 for w in (750, 1440))


def test_a_warm_garden_works_against_the_openings(): assert S.leak(4, S.HOLE / 2) < 25 < S.leak(4, S.HOLE / 2, warmer=6)
