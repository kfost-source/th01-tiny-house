# SPDX-License-Identifier: GPL-3.0-or-later
"""The door steps' sums: statics that must hold for any size, and the limits the chosen sizes have to keep. Says nothing about a real flight."""
import importlib, sys
from math import asin, cos, radians, sin, tan
from pathlib import Path
import pytest, yaml
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "sim/door-steps")); M = importlib.import_module("steps"); F, F3 = importlib.import_module("ccx_flight"), importlib.import_module("flight3d"); D = M.D


def test_every_part_keeps_its_factor(): assert [r for r in M.glass() + M.frame()[0] if r[4] and r[3] < r[4]] == []


def test_beam_model_balances_and_agrees_with_the_hand():
    for (th, on, ground), c in zip(M.CASES.values(), M.cases().values()):
        load = len(on) * D["load"]["test"] * (M.BOTH if on[0] == on[1] else M.SIDE) + D["load"]["own_weight"] / 2; up = -sum(-v[1] for v in c["top"].values()) * -1
        assert up + c["ground"] == pytest.approx(load, rel=1e-6); assert sum(v[0] for v in c["top"].values()) == pytest.approx(0, abs=1)
    c = M.cases()["lower end in the air at the slings, treads 2 and 3"]; share = D["load"]["test"] * M.SIDE; arm = lambda i: M.ALONG[i] * cos(M.STOP); own = D["load"]["own_weight"] / 6 * (arm(1) + arm(2) + arm(3))         # virtual work: what the loads give, the sling takes
    assert c["sling"] == pytest.approx((share * (arm(2) + arm(3)) + own) * M.sling_length(M.STOP) / (M.GAP * M.FIRST * sin(M.STOP)), rel=.03)


def test_house_may_sink_rise_and_clear_the_guard_bar():
    m = M.moves(); assert m["house may sink"] >= 100 and m["house may rise before the lower end lifts"] >= 270
    f = yaml.safe_load((ROOT / "chassis/frame-v1.yaml").read_text(encoding="utf-8")); box = f["rear_guard"]["bar"]["box"]; face = box[1] + 9
    for t in [radians(d) for d in range(18, 66)] + [M.stretched()]:             # lower edge of the rear link over the bar's upper outer corner, slings stretched too
        assert (D["plate"]["pivots_z"] - box[5]) * cos(t) - (box[1] - face - M.A0) * sin(t) - D["link"]["high"] / 2 > 8


def test_empty_flight_lets_the_house_sink():
    low = asin((M.ALL * sin(M.LEVEL) + 200) / M.ALL); assert M.press(.6, .4 * D["load"]["own_weight"]) < 1000 and M.press(.2, 1334 + .4 * D["load"]["own_weight"], low) < 1000 and M.press(1 / tan(M.LEVEL) + .01, 1) == float("inf")


def test_folded_flight_fits_its_place():
    p, room = M.packet(), D["packet"]["place"]; assert p["length"] <= room[0] and p["width"] <= room[1] and p["height"] <= room[2]
    t = asin(sin(radians(p["angle"]))); assert M.GAP * sin(t) >= D["link"]["high"]


def test_open_door_misses_the_rail_at_every_angle():
    for door in ("rear", "front"):
        for d in range(18, 68): assert M.door(door, radians(d)) >= D["doors"]["gap"], (door, d)


def test_post_stays_clear_of_the_links_at_every_angle():
    side, stub, inner = D["rail"]["post"]["side"] / 2, D["rail"]["post"]["knee_side"] / 2, D["link"]["v"] - D["link"]["wide"] / 2; assert D["rail"]["v"]["socket"] + stub <= inner - 12
    for d in ("rear", "front"): assert D["rail"]["v"][d] - side >= D["link"]["v"] + D["link"]["wide"] / 2 + D["pivot"]["head"] + 5
    for t in [radians(d) for d in range(18, 66)] + [M.stretched()]: assert M.post_gap(t) >= 12


def test_what_stands_around_the_socket_fits_with_play():
    q, cage = D["rail"]["post"], D["rail"]["cage"]; k, sock, t = q["knee_side"], cage["socket_side"], cage["cheek"][0]; back = cage["rear_cheek"]; assert k + 3 <= sock - 2 * cage["socket_wall"] and k + 3 <= q["side"] - 2 * q["wall"]
    middle = M.GAP / 2 + D["rail"]["post_past_tread_middle"]; half = M.X["side"] / 2; assert half + cage["stands_off"] + back < middle - sock / 2 and middle + sock / 2 <= M.GAP - half - t + 1e-9
    end = D["treads"]["free_between_links"] / 2; near, far = cage["bolts_v"]; washer = 12; assert cage["cheek_v"][1] <= end - 4 and D["rail"]["v"]["socket"] + sock / 2 + cage["web"] <= end - 4
    assert far + cage["bolt"]["d"] / 2 + .5 <= end - D["pivot"]["into_plug"] - 5 and far - cage["bolt"]["d"] / 2 - .5 >= end - 70 + 1                              # bolt in the plug, clear of the pivot's shaft
    assert far - washer >= D["stop"]["v"] + 17.5 + 2 and D["stop"]["v"] - 17.5 >= D["stop"]["v_second"] + 17.5 + 2 and D["stop"]["v_second"] - 17.5 >= near + washer + 2      # washer, two slings, washer
    assert cage["spacer"][0] == cage["stands_off"] and cage["spacer"][2] / 2 <= washer
    assert M.A0 + middle - k / 2 + M.FIRST * cos(M.stretched()) - D["holder"]["arm_u"][1] >= 10                                                             # knee against the holder's arm


def test_frame_in_space_keeps_its_factors_and_balances():
    for name in F.RUNS:
        r = F3.settle(name); assert abs(r["balance"]) < 1, name; assert all(v > -1 for v in [*r["feet"].values(), *r["slings"].values()]), name; assert r["shut"] * 1.5 <= F3.PULL, name
        for part, (f, ask, *_ ) in F3.factors(name, r).items(): assert f >= ask, (name, part, f)
        assert max(r["slings"].values(), default=0) < D["stop"]["working_kg"] * 9.81 and -min(r["rests"].values()) <= D["stop"]["fault_lift"]


def test_frame_in_space_agrees_with_statics():
    r = F3.settle("air_push_out"); knee = next(v for k, v in F3.factors("air_push_out", r).items() if k == "KNEE")[2]; lever = D["rail"]["over_edge"] + M.X["under_top"]; q = D["rail"]["post"]
    post = M.A0 + M.GAP / 2 + D["rail"]["post_past_tread_middle"] + M.FIRST * cos(M.LEVEL); share = 1 + (post - D["rail"]["starts_u"]) / (2 * M.L * cos(M.STOP)); assert knee == pytest.approx(890 * share * lever / M.tube(q["knee_side"], q["knee_side"], q["knee_wall"]), rel=.12)


def test_foot_carries_all_of_a_side_and_has_room():
    k, f, w = D["link"], D["foot"], D["foot"]["wheel"]; assert max(v for n in F.RUNS for v in F3.settle(n)["feet"].values()) <= f["on_one"]
    assert k["v"] + k["wide"] / 2 + D["pivot"]["head"] <= f["panel_v"][0] and f["panel_v"][1] - f["panel_v"][0] == f["panel"][2] and w["u"] == [0, M.GAP] and w["v"] + w["wide"] / 2 <= f["panel_v"][0] - 3
    cage = D["rail"]["cage"]; assert w["v"] - w["wide"] / 2 >= D["rail"]["v"]["socket"] + cage["socket_side"] / 2 + cage["collar"][0] + 10 and w["v"] - w["wide"] / 2 >= D["treads"]["free_between_links"] / 2 + 5
    pivot = D["treads"]["first_top"] - 2 * D["treads"]["rise"] - M.X["under_top"]; assert all(pivot - k["past_pivot"] * sin(t) - k["high"] / 2 * cos(t) >= w["d"] + 10 for t in [radians(d) for d in range(18, 66)] + [M.stretched()])      # link's end over the wheel
    assert 2 * f["panel_v"][1] + 2 * 10 <= f["board"][1] - 60
    assert D["packet"]["tubes_under"] >= D["rail"]["post"]["side"] + 2 * D["rail"]["post"]["band"][1] and M.packet()["height"] <= D["packet"]["place"][2]


def test_slings_rise_through_their_notch_with_air():
    n, s = D["grating"]["notch"], D["stop"]; cage = D["rail"]["cage"]
    for t in (M.STOP, M.stretched()):
        assert n["clear_deep"] - M.OVER - M.strand(t, M.X["under_top"]) >= 10 and M.X["side"] / 2 + cage["stands_off"] - M.strand(t, M.X["side"] / 2) >= 5
    assert n["v"][0] + 5 <= s["v_second"] - s["wide"] / 2 and s["v"] + s["wide"] / 2 <= n["v"][1] - 4 and n["v"][1] - n["v"][0] == n["wide"] and s["thick"] + 1 <= D["plate"]["packer"]
    assert n["clear_deep"] + n["frame"] - M.OVER + 10 <= M.GAP / 2 + D["rail"]["post_past_tread_middle"] - 25                       # to the knee's opening


def test_cage_bolts_hold_clamped_and_loose():
    b = D["rail"]["cage"]["bolt"]; need = max(F3.settle(n)["shut"] for n in F.RUNS); assert need * 1.5 <= b["pull"][0] and b["yield"] >= 1.5 * M.bolt_stress(need)
    for k, pull in zip((.16, .11), b["pull"]): assert b["torque"] * 1000 / (k * b["d"]) == pytest.approx(pull, rel=.02)
    assert b["head"][1] + b["washer"][2] + 4 <= M.OVER - M.X["side"] / 2                                          # head stays under the tread's overhang


def test_twist_counts():
    """Hand check of a full strip and of a square tube, and that a twist lowers the factor."""
    w, h = F.SEC["REAR"][:2]; assert F.twisted("REAR", 0, 1e5) == pytest.approx(3 ** .5 * 1e5 * (3 + 1.8 * w / h) / (h * w * w) / M.THIN); assert F.twisted("KNEE", 30, 0) == pytest.approx(30); assert F.twisted("KNEE", 30, 1e5) > 30


def test_nothing_shares_a_place_on_a_crossbar():
    """From the middle outward: sling, holder's jaw, link."""
    sling, jaw, link = D["stop"]["v"] + 20, D["holder"]["v"], D["link"]["v"] - D["link"]["wide"] / 2; assert sling < jaw - 20 and jaw + 20 < link; assert D["treads"]["free_between_links"] / 2 == link - D["pivot"]["tie"]


def test_treads_match_the_floor():
    t = D["treads"]; assert D["plate"]["top"] == pytest.approx((t["n"] + 1) * t["rise"]); assert D["plate"]["top"] - t["rise"] == t["first_top"]; rear_edge = M.A0 + M.FIRST * cos(M.LEVEL) - M.OVER; assert D["plate"]["u"][1] == pytest.approx(rear_edge, abs=1)      # first going as long as the others


def test_two_people_squeezed_to_one_side_stay_among_the_runs():
    names = [n for n in F.RUNS if "squeezed" in n or n.startswith("one_away")]; assert len(names) == 5 and len(F.RUNS) == 28
    low = min(F3.factors(n, F3.settle(n))["LINK"][0] for n in names); assert 2.5 <= low < 3 and f"**{low:.1f} to breaking, 2.5 asked" in (ROOT / "reports/gate-2/door-steps.md").read_text(encoding="utf-8")


def test_links_hold_with_a_worn_and_with_a_cold_sleeve():
    keep = F.SEC["PIN"]
    try:
        for e in D["pivot"]["sleeve_range"]:
            F.SEC["PIN"] = F.pin(e)
            for n in ("both_squeezed_away_from_the_rail_its_sling_gone", "both_squeezed_to_the_rails_side_sling_gone"): assert all(f >= ask for f, ask, *_ in F3.factors(n, F3.settle(n)).values()), (e, n)
    finally: F.SEC["PIN"] = keep


def test_filler_stays_inside_the_link_and_off_the_plate():
    k, q = D["link"], D["link"]["filler"]; assert q["size"][0] + 1 <= k["high"] - 2 * k["wall"] and q["size"][1] + 1 <= k["wide"] - 2 * k["wall"] and D["pivot"]["sleeve"] < q["size"][0] - 8 and M.FIRST - q["up"] - D["pivot"]["sleeve"] / 2 >= 60


def test_handrail_stands_where_us_stairs_ask():
    """Straight up from the line through the treads' front edges to the rail's top, IRC R311.7.8.1: 864 to 965."""
    back = M.GAP + M.OVER - (M.GAP / 2 + D["rail"]["post_past_tread_middle"]); top = D["rail"]["over_edge"] - back * D["treads"]["rise"] / D["treads"]["go"] + D["rail"]["d"] / 2 / cos(M.LEVEL); assert top == pytest.approx(869, abs=1) and 864 <= top <= 965


def test_landing_rail_holds_and_fits():
    g = D["landing"]; assert [r for d in ("rear", "front") for r in M.landing(d)[0] if r[3] < r[4]] == [] and [r for r in M.with_landing_push() if r[3] < r[4]] == []
    r = g["rail"]; assert r["u"][0] + 10 <= r["clamps_u"][0] < g["post"]["u"] < r["clamps_u"][1] <= r["u"][1] - 10
    assert g["rail"]["over_plate"] + g["rail"]["d"] / 2 >= 914; b, q, c, s = g["beam"], g["sleeve"], g["clear"], g["socket"]
    assert q["z"][0] > c["gas_pipe_top"] + 25 and q["z"][1] < c["third_bar_under"] - 25 and (q["z"][0] + q["z"][1]) / 2 == b["z"] and g["arm_end"]["z"][1] < c["third_bar_under"]
    assert g["post"]["u"] + s["side"] / 2 <= c["leg_u"] and g["post"]["u"] - s["side"] / 2 > c["floor_u"] and b["side"] < q["side"] - 2 * q["wall"] + .1 and g["post"]["side"] <= s["side"] - 2 * s["wall"]
    assert all(v > D["link"]["v"] + 60 for v in g["rail"]["v"].values()) and g["rail"]["v"]["rear"] + g["rail"]["d"] / 2 - c["unit_v"] == 19      # known clash since 2026-12-29: the outdoor units moved into the rear landing's rail; this flight stays out of use and is replaced (reports/gate-2/quick-steps.md)


def test_folded_steps_can_be_handled_in_the_aisle(): assert D["packet"]["place"][1] - M.packet()["width"] >= 50
