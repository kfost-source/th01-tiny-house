# SPDX-License-Identifier: GPL-3.0-or-later
"""Hand checks of the lost strap (sim/strap-lost/lost.py), and of what the report quotes."""
import csv, importlib.util, math
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[1]; D = ROOT / "sim/strap-lost"
spec = importlib.util.spec_from_file_location("lost", D / "lost.py"); L = importlib.util.module_from_spec(spec); spec.loader.exec_module(L)
TEXT = (ROOT / "reports/gate-4/way-out-after-slide.md").read_text(encoding="utf-8")


def test_line_goes_through_both_points():
    for c, (one, more, *_) in L.SHELL.items():
        assert L.left(c, one) == pytest.approx(1) and L.left(c, more) == pytest.approx(1.5) and L.gust(c, more) == pytest.approx(22)


def test_nine_and_fourteen_by_hand():
    assert L.worst(9) == pytest.approx((9 + 6.8) / 15.2) and L.worst(14) == pytest.approx((14 + 21.6) / 26.4)
    assert L.limit(9) == pytest.approx(22 * math.sqrt(1.0395 / 1.5), abs=0.02) and L.limit(14) == pytest.approx(20.86, abs=0.02)


def test_older_table_and_jerk():
    assert [round(1.5 * (v / 22) ** 2, 2) for v in L.OLDER.values()] == [1.0, 0.79, 0.7] and "11 m/s dry, 9 wet, 8 wet at 2 degrees" in TEXT
    assert L.jerk() == pytest.approx(3.9 + 9.0) and f"up to {L.jerk()} kN" in TEXT and L.slide(0.4)[2] == pytest.approx(346, abs=1)
    assert 1000 * 0.4 * (7.10 + 0.16 + 1.0 - 2.7) / 4.4 == pytest.approx(505, abs=1)      # outer end of steps that reach 1 m behind the wall


def test_fourth_pair():
    assert L.past_tyre(4.97)["tyre_top"] > max(L.past_tyre(4.97)["strap"]) and L.past_tyre(4.70)["tyre_top"] is None and L.slanted(4.97) == (0.93, 52)
    for c, v in L.fourth(4.56).items():
        line = next(x for x in TEXT.split("### A fourth pair")[1].splitlines() if x.lower().startswith("| " + c)); assert all(f"{x:g}" in line for x in v) and max(v[1:]) < 14
    t, a, b = L.fourth(4.56)["rear, door side"]; assert a * 1.295 + b * 2.59 == pytest.approx(t * 1.295, abs=0.2)      # same turning moment as the one strap


def test_nothing_is_read_beyond_the_last_point():
    assert all(L.left(c, 99) == 1.5 and L.gust(c, 99) == 22 for c in L.SHELL)


def test_slide_by_hand():
    slack, turn, tyres, wall = L.slide(0.31); assert slack == pytest.approx(1000 * (math.hypot(0.733, 0.615) - math.hypot(0.423, 0.615)), abs=1)
    assert turn == 4.0 and tyres == pytest.approx(310 * 3.81 / 4.4, abs=1) and tyres > 1000 * L.TYRE and wall == 13
    assert math.hypot(0.31, 1.21 * math.sin(math.radians(turn))) == pytest.approx(0.32, abs=0.005) and 0.32 < L.FREE


def test_report_quotes_the_script():
    for c in L.SHELL:
        line = next(x for x in TEXT.splitlines() if x.lower().startswith("| " + c)).replace("**", "")
        for v in (L.left(c, 9), min(L.left(c, 14), 1.5)): assert f"{v:.2f}" in line, line
        for v in (L.gust(c, 9), L.gust(c, 14)): assert f"{v:.1f}" in line, line


def test_results_are_fresh():
    with open(D / "results.csv", encoding="utf-8") as f: assert [tuple(r) for r in csv.reader(f)][1:] == [tuple(str(v) for v in r) for r in L.rows()]
