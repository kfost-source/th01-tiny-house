# SPDX-License-Identifier: GPL-3.0-or-later
"""Frame version 1: the drawing data and the model say the same, and nothing stands where it cannot."""
import math, re, sys
from pathlib import Path
import pytest, yaml
pytest.importorskip("scipy")
R = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(R / "sim/gooseneck"))
D = yaml.safe_load((R / "chassis/frame-v1.yaml").read_text(encoding="utf-8")); Q = yaml.safe_load((R / "sim/gooseneck/neck.yaml").read_text(encoding="utf-8"))


def test_places_agree_with_the_model():
    import compare_trailers as K
    assert sorted([*D["cross_members"]["x"], *D["battery_tubes"]["x"]]) == sorted(K.CROSS.values()); assert D["axles"]["middle"] == 1000 * K.BOX["gooseneck, 1 m shorter"][2]
    a, t = Q["axle"], D["axles"]["tubes"]; assert t["z"] == [a["tube_z"] - a["tall"] / 2, a["tube_z"] + a["tall"] / 2] and t["x_middle"] == [h - a["arm"] for h in D["axles"]["hubs"]]
    f = Q["foot_brace"]; b = D["foot_tube"]["box"]; assert (b[0] + b[1]) / 2 == f["x"] and (b[4] + b[5]) / 2 == f["z"]


def test_axle_tubes_pass_under_the_rails_and_the_floor_lies_on_them():
    assert D["axles"]["tubes"]["z"][1] + 10 <= D["rails"]["z"][0] and D["rails"]["z"][1] <= D["heights"]["floor_underside"]


def test_foot_tube_lies_on_the_foot_plate_and_under_the_outdoor_unit():
    x0, x1, _, _, z0, z1 = D["foot_tube"]["box"]; assert z1 <= 547
    for x, z in ((x0, z0), (x0, z1)): assert 200 + 9 < math.hypot(2240 - x, 865 - z) < 436 - 9      # between the two flanges of the curve


def test_battery_clears_axle_tubes_and_members():
    x0, x1 = 2744 + 2437, 3397 + 2437; half = D["axles"]["tubes"]["box_x"] / 2                         # DEC-055, house to pin
    front, rear = D["axles"]["tubes"]["x_middle"]; assert front + half < x0 and x1 < rear - half and all(not x0 - 51 < x < x1 + 51 for x in D["cross_members"]["x"])


def test_hanger_bolts_fit_the_hanger_and_miss_the_battery_tubes():
    b = D["hanger_bolts"]
    for n, (h0, h1), tube in zip(("front", "rear"), D["axles"]["hangers"]["x"], D["battery_tubes"]["x"]):
        x = sorted({*b[n]["hanger"], *b[n]["tube"]}); assert all(q - p >= 48 for p, q in zip(x, x[1:]))
        assert all(h0 + 25 <= q <= h1 - 25 for q in b[n]["hanger"]) and all(abs(q - tube) >= 40 + 15 for q in b[n]["tube"])


def test_new_bolts_miss_sleeves_and_member_angles():
    b, f = D["brackets_on_webs"]["rails"], D["steps_at_the_doors"]["front"]; low, high = b["web_bolts"]["z"]
    for q in (b[k] for k in "abcd"):
        assert all(q["x"][0] + 18 <= x <= q["x"][1] - 18 for r in q["web_x"].values() for x in r) and len(q["floor_bolts"]["x"]) * len(q["floor_bolts"]["y"]) == q["floor_bolts"]["count"]
        assert all(abs(m - x) >= 127 for m in D["cross_members"]["x"] for x in q["x"])                       # angles of 76 beside a member 102 wide
        assert all(abs(x - h) >= 37.5 + 20 for h in f["holder_x"] for x in q["web_x"]["lower"])                 # the sleeve reaches z 584
    assert high == f["base_bolts"]["z"][1] and {h + d for h in f["holder_x"] for d in f["base_bolts"]["dx"]} <= {*b["a"]["web_x"]["upper"], *b["b"]["web_x"]["upper"]}


def test_tube_behind_the_neck_fits_between_the_flanges():
    r = D["neck"]["cross_members"]["rear"]; dx, dz = r["x"] - 1545, r["z"] - 1464.7; m = math.hypot(dx, dz); out = 448.6 + (500 - 448.6) * (1 - math.degrees(math.atan2(dz, dx)) / 90)
    assert m - r["d"] / 2 - 258 > 25 and out - 8 - m - r["d"] / 2 > 25


def test_battery_tubes_stand_where_the_battery_puts_them():
    low = (R / "sim/floor-pack-road/lower_frame.yaml").read_text(encoding="utf-8"); z = D["battery_tubes"]["z"]; assert z == [550, 630] and D["axles"]["hangers"]["z"][0] < z[0] and z[1] < D["axles"]["hangers"]["z"][1] and "590" in low
    assert all(str(sum(z) // 2) in (R / "sim/gooseneck" / n).read_text(encoding="utf-8") for n in ("neck_frame.py", "hanger_bolts.py"))


def test_guard_and_clamps_show_what_holds_and_what_fails():
    import guard_and_clamps as C
    bad = [r[0] for r in C.guard() if r[3] < r[4]]; assert len(bad) == 2 and bad[0].startswith("AS DRAWN") and bad[1].startswith("without a first fold")
    assert (R / "sim/gooseneck/guard_and_clamps.txt").read_text(encoding="utf-8") == C.report(); b, x = C.G["bar"], D["rear_guard"]["bar"]["box"]; assert [x[1] - x[0], x[5] - x[4], x[3] - x[2]] == [b["along"], b["high"], b["length"]] and x[0] - 7230 - C.G["end_plates"]["at_rail"][2] - C.G["end_plates"]["at_bar"][2] == C.G["crush"]["long"]


def test_axle_hanger_file_frame_and_result_agree():
    H = yaml.safe_load((R / "sim/gooseneck/axle_hanger.yaml").read_text(encoding="utf-8")); t = (R / "sim/gooseneck/axle_hanger.txt").read_text(encoding="utf-8"); h, p, u = D["axles"]["hangers"], H["plate"], H["tube"]
    assert h["z"] == [p["outline"][-1][1], p["outline"][0][1]] and all(b - a == 2 * p["outline"][0][0] for a, b in h["x"]) and u["z"] == D["axles"]["tubes"]["z"] and D["axles"]["tubes"]["wall"] == u["wall"] == pytest.approx({"front": 3 / 8 * 25.4, "rear": 3 / 8 * 25.4}, abs=.01) and all(h["plate"][k] == f"450 x {v}" and D["hanger_bolts"]["plate"][k] == [450, v] for k, v in p["t"].items())
    for n, mid in zip(("front", "rear"), D["axles"]["tubes"]["x_middle"]): assert p["bolts"][n] == [x - mid for x in D["hanger_bolts"][n]["hanger"]]
    assert p["bolt_z"] == D["hanger_bolts"]["z"] and p["outline"][-1][1] < u["z"][0] - 30 and all(x > u["half"] + 60 for x, _ in p["outline"])      # the plate closes round the tube with room for the weld
    life = t.split("\nLIFE,")[1].split("\nKNEE, bar")[0]; rows = {k: [float(x) for x in re.findall(r" (\d\.\d\d) and \d\.\d\d \(", life.split(f"  {k}: ")[1].split("\n")[0])] for k in ("front", "rear", "front, WITHOUT ITS KNEES, for comparison", "check with 148306 tetrahedra, rear")}
    assert all(len(v) == 8 for v in rows.values()) and max(rows["front"] + rows["rear"] + rows["check with 148306 tetrahedra, rear"]) < 1 < max(rows["front, WITHOUT ITS KNEES, for comparison"]) and "UNDER 1.5" not in t
    assert all(float(x) < 1 for x in re.findall(r"use (\d\.\d\d)", t.split("\nKNEE, bar")[1].split("STRENGTH")[0]))
    import axle_hanger as A
    k, q = H["knee"], D["axles"]["knees"]["bar"]; assert q["size"] == "{} x {}".format(*k["bar"])
    for n, (e, m) in enumerate(zip(("front", "rear"), D["axles"]["tubes"]["x_middle"])):
        a, b = A.ends_of_knee(e); f = k["foot"]["x"][e]; assert [m, *k["low"]] == [q["low_bolt"]["x"][n], q["low_bolt"]["y"], q["low_bolt"]["z"]] and q["high_bolt"]["x"][n] == pytest.approx(m + b[0], abs=.1) and [q["high_bolt"]["y"], q["high_bolt"]["z"]] == k["high"]
        assert sum(f[0] + 20 <= c <= f[1] - 20 for c in p["bolts"][e]) == 2 and abs(b[2] + (A.Y0 - 4 - b[1]) * (b - a)[2] / (b - a)[1] - sum(p["bolt_z"]) / 2) < 2      # each bracket under two columns, the bar aims between the bolt rows
    kg = [next(q["kg"][1] for q in D["parts"] if q["part"].startswith(n)) for n in ("axle hangers", "two 7000 lb axles")]; a, b, c = (float(re.search(n + r" (\d+\.\d)", t)[1]) for n in ("of weld", "thicker wall of both axle tubes", "four knees")); assert kg == pytest.approx([a + c, 291 + b], abs=.11)


def test_a_clamp_with_a_strong_pull_bends_the_tube_past_yield():
    import axle_hanger as A
    assert max(A.fold()) > A.D["tube"]["yield"]


def test_floor_holes_miss_the_frame():
    f = D["floor_holes"]; web = D["rails"]["web"][0]; x, y = f["heater_drain"]["frame_at"]; r = f["heater_drain"]["hole"] / 2
    assert [x - 2437, y + 1073] == f["heater_drain"]["house_at"] and y + r < 685 and D["foot_tube"]["box"][1] < x - r and x + r < min(D["cross_members"]["x"]) - 51 and x + r - 2437 < 120
    v = f["rear_tank_overflow"]; r = v["hole"] / 2; way = yaml.safe_load((R / "water/plumbing/plumbing.yaml").read_text(encoding="utf-8"))["rear_tank_overflow"]["way"]
    assert "rear_tank_vent" not in f and v["up_house_at"] == way[0][:2] and v["down_house_at"] == way[4][:2]      # plumbing's places win
    for k in ("up", "down"):
        (x, y), at = v[k + "_frame_at"], v[k + "_house_at"]; assert [x - 2437, y + 1073] == at and all(abs(x - c) > 51 + r for c in D["cross_members"]["x"])
    x, y = v["up_house_at"]; assert 3775 + 34 < x - r and x + r < 4435 - 34 and y - 16 > 465 and math.hypot(x - 4352, y - 590) > r + 30 + 30 and abs(v["down_frame_at"][1]) - r > 823      # over the tank, beside the can's funnel; outside the rail's flange
    assert abs(v["up_frame_at"][1]) + r < min(b["leg_to_y"] for b in D["brackets_on_webs"]["rails"].values() if isinstance(b, dict) and "leg_to_y" in b and b["x"][0] > 6000)
