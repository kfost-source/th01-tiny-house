# SPDX-License-Identifier: GPL-3.0-or-later
"""The door steps' sums: statics that must hold for any size, and the limits the chosen sizes have to keep. Says nothing about a real flight."""
import importlib.util
from math import asin, cos, radians, sin, tan
from pathlib import Path
import pytest, yaml
ROOT = Path(__file__).resolve().parent.parent; S = importlib.util.spec_from_file_location("door_steps_sums", ROOT / "sim/door-steps/steps.py"); M = importlib.util.module_from_spec(S); S.loader.exec_module(M); D = M.D


def test_every_part_keeps_its_factor(): assert [r for r in M.glass() + M.frame()[0] if r[3] < r[4]] == []


def test_beam_model_balances_and_agrees_with_the_hand():
    for (th, on, ground), c in zip(M.CASES.values(), M.cases().values()):
        load = len(on) * D["load"]["test"] * (M.BOTH if on[0] == on[1] else M.SIDE); up = -sum(-v[1] for v in c["top"].values()) * -1
        assert up + c["ground"] == pytest.approx(load, rel=1e-6); assert sum(v[0] for v in c["top"].values()) == pytest.approx(0, abs=1)
    c = M.cases()["lower end in the air at the slings, treads 2 and 3"]; share = D["load"]["test"] * M.SIDE; arm = lambda i: M.ALONG[i] * cos(M.STOP)         # virtual work: what the loads give, the sling takes
    assert c["sling"] == pytest.approx(share * (arm(2) + arm(3)) * M.sling_length(M.STOP) / (M.GAP * M.FIRST * sin(M.STOP)), rel=.03)


def test_house_may_sink_rise_and_clear_the_guard_bar():
    m = M.moves(); assert m["house may sink"] >= 100 and m["house may rise before the lower end lifts"] >= 270
    f = yaml.safe_load((ROOT / "chassis/frame-v1.yaml").read_text(encoding="utf-8")); box = f["rear_guard"]["bar"]["box"]; face = box[1] + 9
    for t in [radians(d) for d in range(18, 66)] + [M.stretched()]:             # lower edge of the rear link over the bar's upper outer corner, slings stretched too
        assert (D["plate"]["pivots_z"] - box[5]) * cos(t) - (box[1] - face - M.A0) * sin(t) - D["link"]["high"] / 2 > 8


def test_empty_flight_lets_the_house_sink():
    low = asin((M.ALL * sin(M.LEVEL) + 200) / M.ALL); assert M.press(.6, 130) < 1000 and M.press(.2, 1464, low) < 1000 and M.press(1 / tan(M.LEVEL) + .01, 1) == float("inf")


def test_folded_flight_fits_its_place():
    p, room = M.packet(), D["packet"]["place"]; assert p["length"] <= room[0] and p["width"] <= room[1] and p["height"] <= room[2]
    t = asin(sin(radians(p["angle"]))); assert M.GAP * sin(t) >= D["link"]["high"]


def test_open_door_misses_the_rail_at_every_angle():
    for door in ("rear", "front"):
        for d in range(18, 68): assert M.door(door, radians(d)) >= D["doors"]["gap"], (door, d)


def test_post_stays_clear_of_the_links_at_every_angle():
    side, inner = D["rail"]["post"]["side"] / 2, D["link"]["v"] - D["link"]["wide"] / 2; assert D["rail"]["v"]["socket"] + side <= inner - 5
    for d in ("rear", "front"): assert D["rail"]["v"][d] - side >= D["link"]["v"] + D["link"]["wide"] / 2 + D["pivot"]["head"] + 5
    for t in [radians(d) for d in range(18, 66)] + [M.stretched()]: assert M.post_gap(t) >= 5


def test_nothing_shares_a_place_on_a_crossbar():
    """From the middle outward: sling, holder's jaw, link."""
    sling, jaw, link = D["stop"]["v"] + 20, D["holder"]["v"], D["link"]["v"] - D["link"]["wide"] / 2; assert sling < jaw - 20 and jaw + 20 < link; assert D["treads"]["free_between_links"] / 2 == link - D["pivot"]["tie"]


def test_treads_match_the_floor():
    t = D["treads"]; assert D["plate"]["top"] == pytest.approx((t["n"] + 1) * t["rise"]); assert D["plate"]["top"] - t["rise"] == t["first_top"]; rear_edge = M.A0 + M.FIRST * cos(M.LEVEL) - M.OVER; assert D["plate"]["u"][1] == pytest.approx(rear_edge, abs=1)      # first going as long as the others
