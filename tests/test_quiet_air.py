# SPDX-License-Identifier: GPL-3.0-or-later
"""Sound sums against hand sums, stale air against a steady balance, spare fan."""
import importlib.util, math, pathlib

F = pathlib.Path(__file__).parents[1] / "sim/air-exchanger/quiet.py"
s = importlib.util.spec_from_file_location("quiet_air", F); Q = importlib.util.module_from_spec(s); s.loader.exec_module(Q)


def test_makers_own_sums_come_back():
    for spectrum, printed in ((Q.CASE, 46), (Q.SUPPLY, 43), (Q.RETURN, 50)): assert abs(Q.total(spectrum) - printed) < .6


def test_soft_silencers_keep_the_limit_and_none_does_not():
    assert Q.pillow(cap=15, skin=15)["all"] < Q.LIMIT < Q.pillow(cap=10, skin=15)["all"]          # good only if the sheets are nearly right
    assert Q.pillow()["all"] < Q.LIMIT - 3 < Q.LIMIT < Q.pillow("none", "none")["all"]
    assert Q.pillow(flex=False)["all"] > Q.LIMIT                       # the insulated flexible duct is part of the plan
    assert Q.pillow(to_bed=2 / 3, branch=False)["all"] > Q.LIMIT       # no outlet ahead of the silencer


def test_ways_add_up_by_hand():
    a = Q.pillow(); hand = 10 * math.log10(sum(10 ** (a[k] / 10) for k in ("rooms", "used_air", "box_bed_wall", "box_bath"))); assert abs(a["all"] - hand) < 1e-9


def test_mixing_room_air_makes_fog():
    f, m = Q.fog(-20); assert abs(f - .25) < 1e-9 and 1.0 < m < 1.3 and Q.fog(-15)[1] > .95


def test_bare_core_only_to_minus_seven():
    assert Q.used_air(-7, .5)[0] > -.05 and Q.used_air(-10, .4)[1] > 1 and Q.used_air(-15, .5, moisture=.74)[1] > 1


def test_parts_list():
    P = Q.parts(); assert all(r["low"] <= r["kg"] <= r["high"] and r["source"] and r["weight_line"] for r in P)
    line = Q.kg([r for r in P if r["keep"] == "yes" and r["weight_line"].startswith("ducts, fans, air")]); assert 67 <= line <= 96      # the weight list's own range


def test_bed_fan_carries_the_shut_bed():
    assert Q.stale(0, 15, 24) < 1500 < 1800 < Q.stale(0, 15, 4)


def test_carbon_dioxide_by_hand():
    # all 10 L/s to the bed, no leak, no exchange with the rooms: 420 + 7,200 / 10
    assert abs(Q.stale(10, 0, 0, (0,)) - 1140) < 5
    # spare fan into the rooms: rooms end at 420 + 7,200 / 7.5, the bed 7,200 / 45 above; 8 hours come near it
    assert 0 <= 420 + 7200 / 7.5 + 7200 / 45 - Q.stale(0, 7.5, 45, (0,)) < 60
    assert Q.stale(0, 10, 15, (0,)) < 1800 < Q.stale(0, 7.5, 15, (0,))


def test_heat_and_pressure_by_hand():
    assert abs(Q.warm(10, -15) - 10 * 1.207 * 35) < 1
    v = .010 / (math.pi * .0625 ** 2); assert abs(Q.loss_pa(10, 125, 8) - 8 * .6 * v * v) < 1e-9


def test_table_is_fresh(): assert (F.parent / "quiet.md").read_text() == Q.write()
