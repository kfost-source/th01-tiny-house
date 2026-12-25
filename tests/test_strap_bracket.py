# SPDX-License-Identifier: GPL-3.0-or-later
"""Strap bracket on the frame rail (SAF-17): hand sums again, and the report quotes the script."""
import csv, math, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "sim/strap-bracket"))
import bracket as B
TEXT = (ROOT / "reports/gate-4/strap-bracket.md").read_text(encoding="utf-8")


def test_forces_by_hand():
    e = B.ears(45); h = 21000 / math.sqrt(2); assert e["line_at_web"] == 615 + 774 - 725 and e["upper_row_n"] == pytest.approx(h * (664 - 443) / (638 - 443), abs=1)
    assert e["bar"] == round(655 / (21000 * 117.9 / 4 / (math.pi * 25.4 ** 3 / 32)), 1) and B.ground(45) == (1389, 179)


def test_everything_holds_21_kn():
    for a in B.ANGLES: assert min(B.ears(a)[k] for k in ("bolt", "leg", "leg_worst", "inner", "bar", "hole")) >= 1.0, a
    assert max(B.others()["clamp_web"], B.others()["fin_rail"]) < 1 and B.tighten()["spring_travel_mm"] < 10      # slack the shell study allows


def test_bracket_fits_between_the_flanges():
    assert B.EAR["high"] < B.RAIL["top"] - B.RAIL["tf"] - B.RAIL["root"] and B.EAR["low"] > B.RAIL["top"] - B.RAIL["d"] + B.RAIL["tf"] + B.RAIL["root"]


def test_places():
    f = B.fits(); ok = lambda s: [n for n, w in f[s].items() if not w]
    assert ok("sun side") == ["ahead of the axles", "between", "rear, moved to 7,100"] and ok("door side") == ["overlap end", "between", "rear, moved to 7,100"] and f["sun side"]["rear"] == "rail ends" and f["sun side"]["one more"] == "backup heater"


def test_strap_across_is_needed():
    assert min(B.slide(m) for m in (4000, B.WEIGHT)) > 0.5      # more than wet grass gives


def test_report_quotes_the_script():
    t, w, o = B.tighten(), B.weight(), B.others(); g = [B.ears(a) for a in B.ANGLES]
    for k in ("bolt", "leg", "leg_worst", "bar"): assert "| " + " | ".join(str(x[k]) for x in g) + " |" in TEXT, k
    for s in (f"about {w['six_house_kg']} kg on the house, {w['six_gear_kg']} in the truck. Price about ${w['six_usd']:,.0f}", f"about ${w['kit_usd']} for hoist", f"| **{w['bracket_kg']}** |", f"| **{w['gear_kg']}** |", f"about {t['polyester_gives_mm']} mm between 1 and 7 kN", f"about {t['hand_at_1kn_n']} N at the end", f"at most {t['spring_travel_mm']} mm of slack", f"About {t['turns_to_open']} turns", f"bout {t['seconds_each']} s each", f"**{o['fin_rail']}:**", f"**{o['clamp_web']}:**", f"about {B.line_left() / 10:.0f} cm are left", f"about {B.slide(B.WEIGHT):.1f} with the house full and {B.slide(4000):.1f} with it light"): assert s in TEXT, s


def test_results_are_fresh():
    assert [r for r in csv.reader(open(ROOT / "sim/strap-bracket/results.csv", encoding="utf-8"))][1:] == [[str(c) for c in r] for r in B.rows()] and (ROOT / "sim/strap-bracket/bracket.svg").read_text(encoding="utf-8") == B.svg()
