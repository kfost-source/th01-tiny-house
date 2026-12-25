# SPDX-License-Identifier: GPL-3.0-or-later
"""Fresh-air exchanger in frost against hand sums."""
import pathlib, sys
import pytest

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "sim/air-exchanger"))
import exchanger as X


def test_preheater_by_hand(): assert X.heat_w(15, -20, -10) == pytest.approx(.015 * 1.2 * 1006 * 10, rel=.001) and X.heat_w(15, 5, -10) == 0


def test_half_supply_by_hand(): assert X.used_air_leaves(-20, 7.5, .95) == pytest.approx(20 - .5 * .95 * 40)


def test_preheating_needs_less_than_the_bypass(): assert all(X.heat_w(15, t, X.PREHEAT) < X.heat_w(7.5, t, 16) for t in (-14, -20, -30, -34))


def test_duct_alone_is_too_loud_at_the_pillow(): assert X.sound_at_pillow(43, 8) > 28.3


def test_table_is_current(): assert X.write() == (X.HERE / "exchanger.md").read_text()
