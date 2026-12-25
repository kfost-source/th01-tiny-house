# SPDX-License-Identifier: GPL-3.0-or-later
"""Batteries under the neck: gas layer, shade and hitch keep what the report says."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parents[1] / "sim/battery-box"))
import neck_gas as N  # noqa: E402


def test_layer_is_thinner_when_gas_comes_slower_and_thicker_when_mixed():
    assert N.layer(240, 5) < N.layer(60, 5) < N.layer(10, 5)
    assert N.layer(60, 1) < N.layer(60, 5) < N.layer(60, N.DILUTE)


def test_beams_make_a_pocket_that_holds_over_half_the_gas():
    assert N.LITRES == 684 and .5 < N.BAY * N.LONG * N.BEAM * 1000 / N.LITRES < .6


def test_hitch_is_over_its_share_with_either_shield():
    assert all(N.neck(x)[2] > .25 for x in (130, 190))
    assert N.neck(130)[1] == pytest.approx(1125 + 59.2 + 402 * 3510 / 5670 - 25 * 5320 / 5670, abs=1)


def test_high_sun_stays_off_the_units():
    assert N.shaded_to(60, 710) == 1 and N.shaded_to(30, 710) < .5


def test_arm_reach_is_what_the_page_says():
    import arms as A
    assert A.gap() == pytest.approx(1.0) and A.gap(1.0) == pytest.approx(2.0)
    assert A.arm_kg()[0] < 1 and A.arm_kg(1.0, .1)[0] < 1


def test_less_gas_shrinks_the_distance_only_slowly():
    import less_gas as L
    v = {n: x[1] for n, x in L.rows().items()}; big, small = v["Discover Helios, 16 kWh"], v["EG4 LifePower4 V2, 5 kWh"]
    assert L.reach(big) == pytest.approx(2.4, abs=.05) and L.reach(big, .25) == pytest.approx(3.9, abs=.05)      # the fire thread's own figures
    assert small / big < .2 and L.reach(small) / L.reach(big) > .55


def test_cart_sums():
    import cart as C
    assert sum(C.PARTS.values()) == 410 and C.PLACES[0][1] < C.PLACES[1][0]
    assert C.push(160, "short grass") > 100 > C.push(60, "short grass")      # one person's guide to keep a load moving
    n, tip = C.wind(); assert tip < 1 and n > .4 * C.LOADED * 9.81           # does not tip, may slide
    assert C.cable(8, 125)[2] < .025


def test_small_lead_battery_hours():
    import hookup as K
    small, big = K.bank(4), K.bank(8)
    assert round(small["usable"] * 1000 / K.KEEP["without the refrigerator"]) == 34 and round(big["usable"] * 1000 / K.KEEP["without the refrigerator"]) == 68      # under the 72 h asked, even new
    assert K.hydrogen(24, 35) > 30 * K.gassing(4)


def test_cold_nights():
    import cold_nights as N
    for c in N.ZONE: assert N.nights(c, 0) < N.nights(c, 10) < 300
    assert N.nights("Phoenix", 0) < 10


def test_lead_box():
    import hookup as K
    assert sum(K.BOX[4].values()) == 155 and sum(K.BOX[8].values()) == 300
    assert K.percent_hydrogen(20) < 1 < K.percent_hydrogen(20, 2) < K.percent_hydrogen(35, 2) < 4
    assert K.grid(171, 330) == (3, 3) and K.grid(330, 171) == (1, 7)      # eight fit in three rows of three only
    assert K.cools_to(24) < -6      # an empty one would freeze within a day
