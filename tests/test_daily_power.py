# SPDX-License-Identifier: GPL-3.0-or-later
"""Daily electricity without the garden, against hand sums."""
import pathlib, sys
import pytest

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "electronics/daily-power"))
import daily as D


def test_sum_by_hand():
    v120, v24, v48 = 1.7 + 1.2 + .72, .696 + .12 + .13 + .672 + 1.08 + .5 + .528 + .612 + .12, (16 + 15 + 22) * .024
    assert sum(D.lines().values()) == pytest.approx(v120 / .93 + v24 / .89 + v48, abs=.01)


def test_savings_by_hand():
    assert D.saved("Water valves that hold with little power") == pytest.approx((28 - 7.3) * .024 / .89, abs=.005)
    assert D.saved("Inverter B off when nothing needs it") == pytest.approx(11 * 18 / 1000, abs=.001)
    assert D.saved("Dish off for 8 hours at night") == pytest.approx(25 * .008 / .89, abs=.005)
    assert D.saved("Pressure cooker beside the hob") == pytest.approx(.2 / .93, abs=.005)


def test_nothing_is_saved_twice_or_on_a_safety_machine():
    names = [c["line"] for c in D.I["changes"].values()]; assert len(set(names)) == len(names)
    assert not any(D.I["loads"][k].get("keep") for k in names)


def test_exchanger_by_hand(): assert D.saved("Air exchanger RenewAire EV Premium S") == pytest.approx(14 * .024 / .93, abs=.001)


def test_no_city_closes_over_the_year(): assert all(D.total(c, True, D.counted()) > D.roof(c) for c in D.I["cities"])


def test_table_is_current(): assert D.write(None).strip() in (D.HERE / "daily.md").read_text()
