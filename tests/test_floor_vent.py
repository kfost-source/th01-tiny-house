# SPDX-License-Identifier: GPL-3.0-or-later
"""The figures that reports/gate-3/floor-battery-vent.md rests on."""
import math, sys
from pathlib import Path

FIRE = Path(__file__).resolve().parents[1] / "sim/fire"; sys.path.insert(0, str(FIRE))
import floor_vent as F  # noqa: E402


def test_rear_edge_limit_by_hand():
    x = math.dist((4.823, 1.073), (1.946, 2.283)); g = 95e-6 * math.pi * .08 * .06 * x * x * 30 * 1000 / 24 * 20
    assert abs(g / 36 - F.poison_kwh(F.cases()["low at the rear edge"][0][1], 0)) < 1e-6 and round(g / 36, 2) == .01


def test_raised_pipe_passes_one_100_ah_cell_and_not_one_314():
    flat = F.poison_kwh(F.cases()["raised pipe, 1.5 m above the panels"][0][1], 0)
    assert .32 < flat < 1.0 and abs(flat / 2 - .30) < .01


def test_pressure_with_100_mm():
    assert [round(F.duct(a, c, .1)[2], 1) for a, c in ((100, 1), (314, 1), (314, 2))] == [.2, 1.7, 6.1]


def test_saved_text_is_the_script_s_own():
    assert (FIRE / "floor_vent.txt").read_text(encoding="utf-8") == F.report()
