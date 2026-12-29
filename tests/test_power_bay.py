# SPDX-License-Identifier: GPL-3.0-or-later
"""Everything in the power bay has its place, reachable, with its free space; small devices stand where they work. Data: electronics/power/bay.yaml"""
import math
import sys
from itertools import combinations
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "electronics/power"))
import lock_walk as K  # noqa: E402
import wiring as W  # noqa: E402
import three_days as D  # noqa: E402

load = lambda p: yaml.safe_load((ROOT / p).read_text(encoding="utf-8"))
Q = load("electronics/power/bay.yaml"); BAY = Q["bay"]; ALL = {n: v for side in Q["boxes"].values() for n, v in side.items()}; LEAF = Q["relay_leaves"]
hit = lambda a, b: all(a[i] < b[i + 1] and b[i] < a[i + 1] for i in (0, 2, 4))


def test_nothing_overlaps_and_all_lies_in_the_bay():
    o = {**{n: v["box"] for n, v in ALL.items()}, "plate": Q["plate"], **{f"leaf {i}": b for i, b in enumerate(LEAF["boxes"])}, "fixed relays": LEAF["fixed"]["box"]}
    for n, b in o.items(): assert all(BAY[i] <= b[i] < b[i + 1] <= BAY[i + 1] for i in (0, 2, 4)), n
    for (n, a), (m, b) in combinations(o.items(), 2): assert not hit(a, b), (n, m)


def test_free_space_over_under_and_beside_what_gets_hot():
    for n, v in ALL.items():
        if "free" not in v: continue
        x0, x1, y0, y1, z0, z1 = v["box"]; f = v["free"]; assert z0 - f >= BAY[4] and z1 + f <= BAY[5], n
        for m, w in ALL.items():
            if m != n: assert not hit([x0, x1, y0, y1, z0 - f, z1 + f], w["box"]), (n, m)
    a, b = (ALL[f"inverter {h}"]["box"] for h in "AB"); assert b[0] - a[1] >= 100 and a[0] - BAY[0] >= 100 and Q["boxes"]["hatch side"]["bus bars, large fuses, charge meters' shunts"]["box"][0] - b[1] >= 100
    s = load("electronics/power/system.yaml")["locker"]["inverter"]; assert sorted((a[1] - a[0], a[5] - a[4], a[3] - a[2])) == sorted(s)


def test_every_contactor_and_relay_of_the_sheets_has_its_width():
    T = W.tally()
    for n, v in ALL.items():
        if "coils" in v: assert (sum(T[c]["n"] for c in v["coils"]) - v.get("less", 0)) * v["each"] <= v["box"][1] - v["box"][0], n
    r = LEAF["rails"]; need = sum((T[k]["n"] - [x for c in LEAF["garden_box"] for x in W.relays_for(c)].count(k)) * w for k, w in LEAF["width"].items()) + sum(n * w for n, w in LEAF["more"].values()); f = LEAF["fixed"]; have = 2 * r["rows"] * r["long"] + f["rows"] * f["long"]
    assert set(T) == set(LEAF["width"]) | set(LEAF["elsewhere"]) | {"ac", "pair", "dc", "box"}      # every kind of part has a place
    assert need <= .85 * have and f["long"] < f["box"][1] - f["box"][0] and r["rows"] * r["pitch"] <= LEAF["boxes"][0][5] - LEAF["boxes"][0][4] and r["long"] < LEAF["boxes"][0][1] - LEAF["boxes"][0][0]


def test_a_hand_reaches_it():
    h, p = Q["hatch"], Q["panels"]
    for n in ("inverter A", "inverter B"): b = ALL[n]["box"]; assert h["x"][0] <= b[0] and b[1] <= h["x"][1] and h["z"][0] <= b[4] and b[5] <= h["z"][1]
    for b in LEAF["boxes"]: assert p["x"][0] <= b[0] and b[1] <= p["x"][1]
    v = Q["devices"]; a, b = v["fill_and_rinse_buttons"]["box"], load("water/plumbing/plumbing.yaml")["heater_bay"]["heater_side"]["HV-102"]
    assert math.dist(((a[0] + a[1]) / 2, (a[2] + a[3]) / 2, (a[4] + a[5]) / 2), (b[0], b[1], 610)) < 400


def test_a_leaf_tips_forward_past_rail_channel_and_garden_doors():
    """Every point of the leaf's outline on its way down from upright to the straps' stop, and 5 degrees more. By hand: corner at the back 125 and 850 from the hinge, so 859, under 2,249; the channel starts at 2,272."""
    hy, hz = LEAF["hinge"]
    for b in LEAF["boxes"]:
        assert b[2] == hy and b[4] == hz
        rim = [(y, z) for y in range(0, b[3] - hy + 1, 5) for z in (0, b[5] - hz)] + [(y, z) for z in range(0, b[5] - hz + 1, 10) for y in (0, b[3] - hy)]
        for a in range(0, LEAF["tips"] + 6):
            c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
            for y, z in rim:
                q = hy + y * c - z * s, hz + y * s + z * c
                for n, (y0, y1, z0, z1) in LEAF["in_the_way"].items(): assert not (y0 - 10 < q[0] < y1 + 10 and z0 - 10 < q[1] < z1), (n, a)
    assert LEAF["boxes"][1][0] - LEAF["boxes"][0][1] >= 5      # both turn round the same line, so they pass each other


def test_buttons_stand_in_the_valve_space():
    b = Q["devices"]["fill_and_rinse_buttons"]["box"]; h = load("water/plumbing/plumbing.yaml")["heater_bay"]; assert 238 < b[0] and b[1] < 473 and b[5] < 669      # between both step fronts, under the second tread
    v, c = h["vessel_AC_104"], h["coil"]; assert b[0] > v["at"][0] + v["across"] / 2 and b[4] > c["z"][1] + 20 and h["parts_space"][2] <= b[2]


def test_a_lock_without_the_proof_fails():
    way = K.well("no-proof")[1]; assert way and len(way) == 6


def test_drawn_devices_and_the_moved_thermostat():
    e, v = load("cad/route/electric_places.yaml"), Q["devices"]; assert v["hob_buttons"]["box"] == e["hob_buttons"]["box"]
    t = e["outdoor_thermostats"]["under the house"]; b = v["outdoor_thermostat_1"]["box"]; assert [b[0], b[2], b[4]] == t
    s, k = v["kitchen_frost_sensor"]["box"], e["kitchen_frost_sensor"]["at"]; assert all(s[2 * i] <= k[i] <= s[2 * i + 1] for i in range(3))
    n = v["outdoor_thermostat_2"]["box"]; assert n[5] <= 1081.6 and n[3] < 2283 - 200 and n[2] > 1929      # under the deck's outside skin, in from the edge, beside the brackets


def test_alarm_wires_that_stop_both_units_are_twin():
    """Every line whose broken wire stops both climate units has a second conductor, in the field or in the bay; no other list may drift away from the sheets."""
    both = {l["key"] for l in W.LINES if not W.UNITS & W.running().fault(cut=[l["key"]]).run}; assert len(both) == 26 and both == {str(k) for v in W.C["twin"].values() for k in v}


def test_draw_at_rest_of_battery_box_and_converter():
    """Box 8.7 W (S), cells' boards 2 (A); converter at 158 W: 15 W fixed and the rest with the load (A), 38 W at full load from 92.6% (S). 32 W is what 95% at bedtime can bear."""
    r = D.rest_w(); assert r["converter"] == pytest.approx(15 + 23.2 * (158 / 480) ** 2, abs=.3) and 27 < sum(r.values()) < D.REST_BEARS and D.REST_BEARS == 32
    more = (D.bed_has(.97) - D.bed_has(.95)) * .92 / D.NIGHT_H * 1000; assert more == pytest.approx(15.5, abs=.2)
