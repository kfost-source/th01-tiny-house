# SPDX-License-Identifier: GPL-3.0-or-later
"""The hand sums for a battery unit in open air: a second way to the same figure, and the report shows them. Says nothing about a real fire."""
import math, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "sim/fire"))
import open_unit as U, blast as X  # noqa: E402
TEXT = (ROOT / "reports/gate-3/open-unit.md").read_text(encoding="utf-8")


def test_gas_against_a_plain_sum():
    r, v = U.reach(4, 1, .25); assert v == pytest.approx(881 / 1000 / .058, rel=.01) and v == pytest.approx(math.pi * r ** 3 / 3)
    assert U.reach(16, 1, .25)[1] == pytest.approx(4 * v) and U.reach(4, .25, .25)[1] == pytest.approx(4 * v)
    assert 5 < U.limit() < 8      # reviews of iron phosphate gas give about 6 to 10 %


def test_flame_grows_with_power():
    a, b = U.flame(4, 300), U.flame(2, 30); assert a[0] == pytest.approx(U.energy() * 1000 / 300) and all(x < y for x, y in zip(a, b))


def test_a_more_open_hood_has_less_pressure():
    p = [X.pressure(x, "high", True) for x in U.hood().values()]; assert p[-1] == min(p) and p[2] < p[0]


def test_report_and_output():
    assert (ROOT / "sim/fire/open_unit.txt").read_text(encoding="utf-8") == U.report()
    for c in (1, 4, 16): assert f"{U.reach(c, 1, .25)[1]:.1f} m³" in TEXT
    s = U.I["shield"]; kg = [s["wide"] * h * s["builds"]["G"] for h in s["heights"].values()]; assert "{:.0f} to {:.0f} kg".format(*kg) in TEXT


def test_distance_for_any_product_agrees_with_the_unit_and_grows_with_its_gas():
    whole = U.burnable() + U.G["co2"]
    for cells, s in ((4, 300), (1, 30)): assert U.distances(whole * cells / 4, s)[1] == pytest.approx(U.at_least(cells, s, U.limit() / 4))
    assert U.distances(whole, 300)[0] == pytest.approx(U.reach(4, .25, .5)[0])
    a, b = U.distances(100, 30), U.distances(400, 30); assert b[1] == pytest.approx(2 * a[1]) and b[2] == pytest.approx(2 * a[2])
    assert U.distances(100, 120)[1] == pytest.approx(a[1] / 2)


def test_report_shows_the_distances_for_units_that_come_out():
    for v in (50, 100, 220, 880, 3520):
        s, w, _ = U.distances(v, 30); assert f"| {s:.1f} m | {w:.1f} m | {U.distances(v, 300)[1]:.1f} m |" in TEXT
    heat = [U.pulled_out(g) for g in (1.0, 2.0)]; assert all(f"{h[1]:.1f} kW/m² upright" in TEXT for h in heat) and heat[0][2] > -.2 > heat[1][2]
