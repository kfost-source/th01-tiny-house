# SPDX-License-Identifier: GPL-3.0-or-later
"""Hand sums for electronics/ground-panels/cut_lead.py. They do not show that any design is safe."""
import sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "electronics/ground-panels"))
import cut_lead as C  # noqa: E402


def test_voltages():
    """49.8 x 1.1652 x 1.05 = 60.9; 40.1 x 1.1475 x 1.05 = 48.3."""
    assert C.cold("today") == pytest.approx(60.9, abs=.1) and C.cold("fold") == pytest.approx(48.3, abs=.1)


def test_dry_grass_is_no_protection():
    """122 V over 500 + 1.5 x 1,000 ohm = 61 mA, above the 40 mA at which a hand may lock on."""
    assert C.ma(121.9, 1000) == pytest.approx(61, abs=.5)


def test_sensor_steps():
    """187 mA is over five times 30: 70 + 10 + 12 ms. 61 mA is over twice 30: 180 + 22. 20 mA is not seen at 30."""
    assert C.cut_ms(187, 30) == 92 and C.cut_ms(61, 30) == 202 and C.cut_ms(20, 30) is None


def test_disc_reading():
    """122 V at 20 mA is 6,095 ohm, less 500, over 1.5 = 3,730 ohm-metre, x 6.2 = 23 kilo-ohm."""
    assert C.dry_ohm(121.9) == pytest.approx(23100, abs=200)


def test_weight():
    """Eight at 11.2 instead of 13.75 = -20.4; controller set 9.5, leads 6.0 instead of 7, two controllers of 2.5 kg gone: -14.4."""
    assert C.system_kg("F", "fold") == pytest.approx(-14.4, abs=.1)


def test_floating_does_not_help_when_both_ends_are_bare():
    """48.3 V over 500 + 14.5 x 10 ohm = 75 mA, over the lock-on band."""
    assert C.cut_through(C.cold("fold"), 10) == pytest.approx(75, abs=1)
