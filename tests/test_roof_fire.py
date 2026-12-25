# SPDX-License-Identifier: GPL-3.0-or-later
"""The hand formulas about fire at window and roof: right way round, and near their known values."""
import sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "sim/fire"))
import roof_fire as R  # noqa: E402


def test_formulas():
    assert R.flame_top(1.) == pytest.approx(1.57, abs=.02) and R.flame_top(.5) < R.flame_top(1.)
    assert R.flux(1.) == 16 and R.flux(.35) > R.flux(1.) and R.aside(200, 12.5) > R.aside(111, 12.5) and R.grows(323, .0469) < R.grows(323, .0117)


def test_output_is_fresh(): assert (ROOT / "sim/fire/roof_fire.txt").read_text(encoding="utf-8") == R.report()
