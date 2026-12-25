# SPDX-License-Identifier: GPL-3.0-or-later
"""Stand for the anchor pull test (SAF-17): hand sums again, and the report quotes the script."""
import csv, math, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "sim/anchor-stand"))
import stand as S
TEXT = (ROOT / "reports/gate-4/anchor-stand.md").read_text(encoding="utf-8")


def test_slanted_stand_slides():
    up, side = S.split(); assert math.hypot(up, side) == pytest.approx(14000) and S.slanted()["missing_n"] == round(side - 0.3 * up) > 5000


def test_two_pulls_do_not_prove_one():
    a, b = S.two_pulls(); assert a / 14000 * (math.sin(math.radians(40)) + 1) == pytest.approx(1, abs=.001) and max(a, b) < 14000


def test_line_gives_both_parts():
    up, side = S.split()
    for a, b, gap, d in S.pairs(): t, lift, total = S.line(d); assert lift >= up and t * 0.95 * math.cos(math.radians(d)) == pytest.approx(side, abs=2) and total < 21000 and gap >= S.LEG["clear"] * 1000


def test_tripod_by_hand():
    t = S.tripod(); p = t["pull_n"]; assert t["leg_n"] == pytest.approx(p / 3 * math.hypot(1.4, .9) / 1.4, abs=1) and t["leg_factor"] >= 2 and t["soil_factor"] >= 1.5 and t["clear_of_wall_mm"] > 0 and t["room_left_mm"] > 100


def test_feet_stay_away_from_the_tested_soil(): assert S.TRI["radius"] >= S.FEET


def test_report_quotes_the_script():
    t, w = S.tripod(), S.weight(); n = lambda v: f"{v / 1000:.1f}"; m, limit, _ = S.shaft()
    for s in (f"about {w['tripod_kg'] + w['tools_kg'] + w['six_plates_kg']:.0f} kg.** Tripod {w['tripod_kg']:.0f} kg in pieces, tools {w['tools_kg']:.0f}, six side plates {w['six_plates_kg']}", f"**About ${w['usd']:,}", f"at about {S.bare_rod() / 1000:.0f} kN sideways", f"{m:,.0f} N m against {limit:.0f}", f"{n(S.slanted()['missing_n'])} kN missing", "only {} to {} kN at a slant".format(*map(n, S.two_pulls())), f"carries {n(t['leg_n'])} kN and would buckle at {t['leg_factor']} times", f"up to {t['pad_kpa']} kPa", f"| **{S.minutes(6)[0]}** | **{S.minutes(10)[0]}** |", f"| **{S.minutes(6)[1]:g}** |"): assert s in TEXT, s
    for *_, d in S.pairs(): pull, _, total = S.line(d); assert f"| {n(pull)} kN, " in TEXT and f"| {n(pull * 0.95)} | {n(total)} kN |" in TEXT


def test_results_are_fresh():
    assert [r for r in csv.reader(open(ROOT / "sim/anchor-stand/results.csv", encoding="utf-8"))][1:] == [[str(c) for c in r] for r in S.rows()] and (ROOT / "sim/anchor-stand/stand.svg").read_text(encoding="utf-8") == S.svg()
