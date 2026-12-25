# SPDX-License-Identifier: GPL-3.0-or-later
"""Arm that pulls ground anchors straight up: hand sums against simple checks, and the report quotes the script."""
import csv, importlib.util
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("reuse", ROOT / "sim/reusable-anchors/reuse.py"); R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
TEXT = (ROOT / "reports/gate-4/reusable-anchors.md").read_text(encoding="utf-8"); n = lambda v: f"{v / 1000:.1f}"


def test_arm_balances():
    a = R.arm(R.TEST); assert a["hanger_n"] == pytest.approx(R.TEST + a["inner_n"], abs=1) and a["inner_n"] * (R.RAIL - R.INNER) == pytest.approx(R.TEST * (R.OUT - R.RAIL), rel=1e-3)
    assert R.arm(R.FAIL)["factor"] >= 1


def test_shaft_stays_straight(): b, limit, pull = R.shaft(); assert b * 3 < limit and pull * 5 < R.SHAFT["fy"] and R.fold() > R.FAIL


def test_open_problems_are_real():
    assert 8 * R.pin() * R.GROUP < max(R.push_side()); assert R.cone(True) <= 1.01 * R.pull_up() < R.TEST < R.cone(); assert R.near_leg(R.TEST)[1] > 2 * R.near_leg(R.TEST)[0]


def test_supports_share_everything(): assert sum(R.N.split(4.0)) == pytest.approx(1) and R.N.split(R.N.LEG["x"])[1] == pytest.approx(1) and R.N.split(R.N.WHEEL["x"])[0] == pytest.approx(1)


def test_report_quotes_the_script():
    w = R.weight(); a, f = R.arm(R.TEST), R.arm(R.FAIL); b, limit, _ = R.shaft(); own, leg = R.near_leg(R.TEST, "people")
    for s in (f"**{R.minutes()[0]} minutes for six", f"about {w['six_all']} kg", f"about {w['slanted_all']} kg", f"asleep | {n(R.pull_up('people'))} kN", f"lightest | **{n(R.pull_up())} kN**", f"about {n(R.cone())} kN, soaked only {n(R.cone(True))}", f"with {b} N m; it bears {limit}", f"{n(R.push_side('people')[1])} to {n(R.push_side()[1])} kN are missing", f"hold about {n(8 * R.pin() * R.GROUP)} at", f"{a['factor']} to yield at 7 kN, {f['factor']} at 10.5", f"Carries {n(a['hanger_n'])} kN at the test, {n(f['hanger_n'])}", f"with {n(a['inner_n'])} kN at the test", f"about {own / 1000:.0f} to {leg / 1000:.0f} kN", f"({leg / R.PAD['side'] ** 2 / 1000:.0f} kPa)", f"hold about {R.pull_up(gust=45.0) / 1000:.0f} kN", f"| {R.minutes()[1]:.0f} for each"): assert s in TEXT, s


def test_results_are_fresh():
    with open(ROOT / "sim/reusable-anchors/results.csv", encoding="utf-8") as f: assert [tuple(r) for r in list(csv.reader(f))[1:]] == [tuple(map(str, r)) for r in R.rows()]
