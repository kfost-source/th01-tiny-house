# SPDX-License-Identifier: GPL-3.0-or-later
"""Concept water system: separation of the waters, hand sums against the model, sums of the tanks."""
import json, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "water"), str(ROOT / "sim/water")]
pytest.importorskip("networkx")
import check_system as C  # noqa: E402
import water as S  # noqa: E402
R = json.loads((ROOT / "sim/water/results.json").read_text(encoding="utf-8"))


def test_no_pipe_joins_two_kinds_of_water():
    assert C.mixed(C.load()) == []


@pytest.mark.parametrize("i", [i for i, l in enumerate(C.load()["links"]) if len(l) > 2 and l[2].get("gap")  and C.load()["nodes"][l[0]]["kind"] != C.load()["nodes"][l[1]]["kind"]])
def test_closing_any_gap_with_a_pipe_is_caught(i):
    d = C.load(); d["links"][i][2]["gap"] = False; assert C.mixed(d)


def test_network_agrees_with_a_hand_sum():
    pytest.importorskip("wntr"); r = S.network(["kitchen"]); I = S.I; q = r["pump_l_min"]; ls = I["loss_bar_at_8_l_min"]; f = (q / 8) ** 2
    hand = S.pipe_loss_bar(q, 3, 12.3, 8) + f * (ls["filter"] + ls["lamp"] + ls["main_valve_meter"]) + S.pipe_loss_bar(q, 4, 8.9, 8) + f * ls["mixer"] + (I["heights_m"]["kitchen"] - I["heights_m"]["tank_bottom"]) / S.BAR
    assert r["pump_bar"] - r["taps"]["kitchen"]["bar"] == pytest.approx(hand, rel=.08)


def test_one_tap_at_a_time_gets_its_flow_and_the_leak_rule_holds():
    n = R["network"]; assert all(v["l_min"] >= v["wanted"] for k, r in n.items() if " + " not in k for v in r["taps"].values())
    assert R["leak"]["isolated_after_s"] <= 60


def test_heating_the_tank_stays_under_the_relief_and_frost_valves():
    assert R["hot"]["pressure_after_heating_bar"] < 4.0 < 4.5 and R["hot"]["pressure_after_heating_own_vessel_bar"] < 3.5     # SAF-34


def test_every_drinking_pipe_empties_without_power():
    d = C.load(); assert C.undrained(d)[0] == []; d["nodes"]["DV-105"]["drain"] = False; assert C.undrained(d)[0]
    d = C.load(); d["nodes"]["DV-106"]["drain"] = False; assert C.undrained(d)[0]
    for gone in ("DV-103", "VB-101", "DV-104"):       # take one drain or air inlet away: the check must see it
        d = C.load(); d["links"] = [l for l in d["links"] if gone not in l[:2]]; assert C.undrained(d)[0], gone


def test_a_vacuum_breaker_never_guards_drinking_water():
    d = C.load(); i = next(i for i, l in enumerate(d["links"]) if l[1] == "T-402"); d["links"][i][2] = {"breaker": True}; assert C.mixed(d)


def test_second_valve_flush_tank_and_pan_drain():
    s = R["short_leak"]; assert s["pressure_tank_feeds_leak_s"] > 60 > s["with_second_valve_s"] and s["pan_drain_50_mm_l_s"] > s["torn_25_mm_fitting_l_s"]
    assert R["flush"]["store_l"] >= 2.0 and R["waste"]["road_kg_with_it_full"] < 5670


def test_heat_by_hand():
    assert R["hot"]["tank_in_warm_room"]["shower_kwh"] == pytest.approx(24 * 4186 * 22 / 3.6e6, abs=.002)


def test_parts_stay_inside_the_present_weight():
    import yaml
    p = yaml.safe_load((ROOT / "water/parts.yaml").read_text(encoding="utf-8")); total = sum(v for g in p.values() for v in g.values()); assert total <= 156 + 3 + 4 + 3 + 2 + 6 + 3     # line, baffle, tank for caught water in layout/uncounted.csv, 20 L more waste tank, heater safety parts, 5 mm waste tank wall, 750 W heater
