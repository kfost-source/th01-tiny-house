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
