# SPDX-License-Identifier: GPL-3.0-or-later
"""The hydrogen sums for a lead battery box: a second way to the same figures, and the report shows them. Says nothing about a real box."""
import re, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "sim/fire"))
import lead_box as L  # noqa: E402
TEXT = (ROOT / "reports/gate-3/lead-box-hydrogen.md").read_text(encoding="utf-8"); A = L.SLOT * L.FREE


def test_the_gas_that_leaves_equals_the_gas_that_is_made():
    for q in L.CASES.values():
        x = L.low_and_high(q, A) / 100; air = L.CD * A * (9.81 * .93 * x * L.HEIGHT) ** .5      # m3/s driven by the light mix
        assert air * x * 3.6e6 == pytest.approx(q, rel=1e-6)
        assert L.low_and_high(q, L.area_for(q, 1)) == pytest.approx(1)


def test_less_opening_means_more_hydrogen():
    for q in L.CASES.values(): assert L.low_and_high(q, A) < L.low_and_high(q, A / 2) < L.high_only(q, A / 2)


def test_the_report_shows_the_sums():
    for q in L.CASES.values():
        row = next(r for r in TEXT.splitlines() if r.startswith("| ") and f"| {q:.0f} |" in r)
        assert [float(n) for n in re.findall(r"([\d.]+)%", row)] == [round(L.low_and_high(q, A), 1), round(L.low_and_high(q, A / 2), 1), round(L.high_only(q, A / 2), 1)]
        assert [float(n) for n in re.findall(r"([\d.]+) min", row)] == [round(L.minutes_shut(q, 1), 1), round(L.minutes_shut(q, 4), 1)]
    assert (ROOT / "sim/fire/lead_box.txt").read_text(encoding="utf-8") == L.report()


def test_days_without_the_hob_are_in_the_table():
    sys.path.insert(0, str(ROOT / "sim/interfaces")); import cooking_days as D
    page = (ROOT / "interfaces/disagreements-status.md").read_text(encoding="utf-8")
    for c in D.ZONES:
        row = next(r for r in page.splitlines() if r.startswith(f"| {c} |")); assert [float(x) for x in row.split("|")[2:-1]] == pytest.approx(D.days(c), abs=.51), c


def test_wall_units_show_their_sums():
    import math, open_unit as O
    page = (ROOT / "reports/gate-3/wall-units.md").read_text(encoding="utf-8"); whole = O.burnable() + O.G["co2"]; cell = whole / 4 * .52      # L, carbon dioxide included
    for x in (3, 3.7, 6, 10):
        row = next(r for r in page.splitlines() if r.startswith(f"| {x} m |")); got = [100 * cell * n / 1000 / s / (math.pi * .08 * .06 * x * x) for n, s in ((2, 30), (2, 300), (4, 30))]
        assert [float(n) for n in re.findall(r"([\d.]+)%", row)] == [round(p, 1) for p in got]
        assert [float(n.replace(",", "")) for n in re.findall(r"([\d,]+) ppm", row)] == pytest.approx([p * 1e4 * O.G["co"] / whole for p in got], abs=5.1)
    for n in (2, 4, 8): assert f"{cell * n:.0f} L | {max(O.distances(cell * n, 30)):.1f} m" in page


def test_gas_in_wind_shows_its_sums():
    import wind_outlets as W
    page = (ROOT / "reports/gate-3/gas-in-wind.md").read_text(encoding="utf-8"); assert (ROOT / "sim/fire/wind_outlets.txt").read_text(encoding="utf-8") == W.report()
    for title, q in zip(("**One fast cell", "**Four fast cells"), W.GAS.values()):
        part = page.split(title)[1].split("\n\n")[1]
        for k in W.OPEN:
            row = next(r for r in part.splitlines() if r.lower().startswith(f"| {k} |")); want = [f(q, W.string(o, k)) for o in ("low", "roof") for f in (lambda q, s: W.share(q, s, "building rule"), lambda q, s: W.share(q, s, "older rule"))] + [W.raised(q, k)]
            assert [float(x) for x in re.findall(r"\d+\.\d+", row.split("|", 2)[2])] == pytest.approx(want, abs=.051), k
