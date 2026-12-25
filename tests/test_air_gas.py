# SPDX-License-Identifier: GPL-3.0-or-later
"""Checks of sim/air-and-gas and of the page before-people.md: sums done another way, and nothing left out."""
import importlib.util
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("air_gas", ROOT / "sim/air-and-gas/air_gas.py")
ag = importlib.util.module_from_spec(spec); spec.loader.exec_module(ag)
PAGE = (ROOT / "reports/gate-4/before-people.md").read_text(encoding="utf-8")
LINES = re.findall(r"^\| .+ \| ((?:SAF|SYS|LEG)-\d+|new) \| \*\*(Fails|Still to be shown|Partly)", PAGE, re.M)


def test_results_are_up_to_date():
    assert (ROOT / "sim/air-and-gas/results.txt").read_text(encoding="utf-8") == ag.report()


def test_bed_settles_where_the_balance_says():
    a = ag.D["air"]; gen = a["sleepers"] * a["each"] * 1e6
    assert ag.night(10, 0, 0, 5.0, 0.0)[0] == pytest.approx(a["outdoors"] + gen / 10, rel=0.01)             # one room, 10 L/s
    assert ag.night(0, 0, 15.0, 5.0, 0.0)[0] > ag.LIM["IT-56"]["never_ppm"]                                  # planted: a sealed house


def test_gas_goes_down_with_wind_and_distance():
    assert ag.wake(1, 2) == pytest.approx(ag.wake(1, 1) / 2) and ag.way_out(1, 1, 3) > ag.way_out(1, 1, 5)
    assert ag.indoors(1, True) > ag.indoors(1, False) and ag.under_house(0.5) > ag.under_house(0.5, 0.3)
    assert ag.source()[2][1] * 3600 == pytest.approx(5.12 * 200 * 1000)                                       # mg in one pack


def test_a_bursting_cell_is_counted():
    assert ag.burst_hf()[1] == pytest.approx(0.32 * 200 * 1000 / 10) and ag.from_below(None)[1] > ag.from_below(1.0)[1] > 3


def test_page_names_every_safety_rule_once():
    rules = re.findall(r"^UID: ((?:SAF|LEG)-\d+)", (ROOT / "requirements/safety-and-legal.sdoc").read_text(encoding="utf-8"), re.M)
    named = [r for r, _ in LINES]; assert len(named) == len(set(named)) and set(rules) <= set(named)


def test_page_counts_its_lines():
    n = [sum(s == w for _, s in LINES) for w in ("Fails", "Still to be shown", "Partly")]
    assert f"of the {len(LINES)} lines below **{n[0]} fail on paper, {n[1]} are still to be shown and {n[2]} hold in part.**" in PAGE
