# SPDX-License-Identifier: GPL-3.0-or-later
"""Hand sums and planted errors for electronics/ground-panels/touch.py. They do not show that any design is safe."""
import copy, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "electronics/ground-panels"))
import touch as T  # noqa: E402


def test_voltages_by_hand():
    """49.8 x (1 + 0.0028 x 59) = 58.0; 23.9 x 1.1652 x 1.05 = 29.2."""
    assert T.voc("today") == pytest.approx(58.0, abs=.1); assert T.voc("small", True) == pytest.approx(29.2, abs=.1)


def test_currents_and_bands():
    assert T.ma(122) == pytest.approx(244); assert T.band(244) == "electrocution"; assert T.band(T.ma(29.2, "salt_wet_hands")) == "felt"; assert T.band(T.ma(29.2)) == "cannot let go"


def test_a_bared_part_stays_under_30_volts_only_with_small_panels():
    """Checks the voltages behind the hand-judged table, not whether the table names every fault."""
    ok = {n for n, f, k, e, x, act, left in T.faults() if "bared" in f and k == 1 and max(e, x) <= T.LIM}; assert ok == {"6a. Small panels, booster not isolated", "6b. Small panels, isolated converter at the house"}


def test_the_booster_design_does_not_pass_every_single_fault(): assert any(n[:2] == "6a" and k == 1 and left > T.LIM for n, f, k, e, x, act, left in T.faults())


def test_alternating_current_gets_no_direct_current_band(): assert "deadly (AC)" in T.report()


def test_two_small_panels_in_a_row_would_break_the_limit(): assert 2 * T.voc("small") > T.LIM


def test_a_panel_with_more_voltage_is_caught(monkeypatch):
    c = copy.deepcopy(T.I); c["panels"]["small"]["voc"] = 31.7; monkeypatch.setattr(T, "I", c); assert T.voc("small") > T.LIM


def test_lead_loss_by_hand():
    """8.98 A x 30 m x 4.95 milliohm = 1.33 V of 19.5."""
    assert T.cable("small", "mm2_4", 1, 1, 16)["loss"] == pytest.approx(6.8, abs=.1)


def test_page_is_up_to_date(): assert (ROOT / "electronics/ground-panels/results.md").read_text() == T.report()
