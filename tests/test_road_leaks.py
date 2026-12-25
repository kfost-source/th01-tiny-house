# SPDX-License-Identifier: GPL-3.0-or-later
"""Checks of sim/road-and-leaks: sums done another way, and planted faults that must show."""
import importlib.util
import math
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("road_leaks", ROOT / "sim/road-and-leaks/road_leaks.py")
rl = importlib.util.module_from_spec(spec); spec.loader.exec_module(rl)


def test_results_are_up_to_date():
    assert (ROOT / "sim/road-and-leaks/results.txt").read_text(encoding="utf-8") == rl.report()


def test_nothing_heavy_is_left_out():
    names = {r["name"] for r in rl.loose()}
    assert {"outdoor units", "shelf over the window", "battery box", "drinking water"} <= names and not {"door", "skylight"} & names


def test_bolts_by_hand():
    assert rl.bolts(100, 1) == math.ceil(100 * 9.81 * 3 * 1.5 / 2000) and rl.bolts(200, 1) >= 2 * rl.bolts(100, 1) - 1
    assert rl.tips(2.0, 0.5, 0.5) and not rl.tips(0.5, 0.5, 0.8)                # a tall cabinet falls, a low box does not


def test_burst_balances_about_the_pin():
    b = rl.D["burst"]; share, k, drag = 0.2, 5.0, 0.3; each = b["mass"] * 0.8 * 9.81 / 4
    angle = rl.burst(share, k, drag, 1.0) / b["swing"] / b["rear"]
    assert angle * k * 3 * each * b["axles"] == pytest.approx(drag * each * b["wheel_y"])


def test_tank_empties_in_the_textbook_time():
    f = rl.D["flood"]; a = rl.tank()[3]; hole = math.pi * f["hole"] ** 2 / 4
    whole = a / (f["cd"] * hole) * math.sqrt(2 * 0.2 / a / 9.81)
    assert rl.flood(0.2)[2] == pytest.approx(whole, rel=0.1)
    assert rl.flood(0.012)[0] > rl.flood(0.05)[0]                              # planted: a drain that is too small floods
    level = 0.2 / (a + f["pan"]["area"]); assert rl.flood(0)[0] == pytest.approx(level, abs=0.01)     # blocked drain: tank and tray stand level, volume kept


def test_water_on_the_floor_keeps_its_volume():
    f = rl.D["flood"]; d = rl.on_the_floor()[0]["off level towards an end"]
    assert d / f["tilt"] * d / 2 * f["house"]["width"] == pytest.approx(0.2)


def test_heater():
    assert rl.density(8) == pytest.approx(999.85, abs=0.05) and rl.density(65) == pytest.approx(980.5, abs=0.2)      # tables
    assert rl.pressure(5, 65) == pytest.approx(3.1, abs=0.05) and rl.pressure(0.3, 65) == math.inf                 # the procedure's figure; planted: no room
    assert rl.dead_parts("empty, house valve shut", {"no water at the top (LS-103)"}) == "dry or too hot at the element (LS-104)"      # one dead part is covered
    assert rl.dead_parts("empty, house valve shut", set(rl.D["heater"]["stops"]["empty, house valve shut"])) is None      # planted: both dead
