# SPDX-License-Identifier: GPL-3.0-or-later
"""Frame version 1: the drawing data and the model say the same, and nothing stands where it cannot."""
import math, sys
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
    bad = [r[0] for r in C.guard() + C.clamp() if r[3] < r[4]]; assert len(bad) == 4 and bad[0].startswith("AS DRAWN") and bad[1].startswith("without a first fold") and all("1 g" in b for b in bad[2:])
    assert (R / "sim/gooseneck/guard_and_clamps.txt").read_text(encoding="utf-8") == C.report(); b, x = C.G["bar"], D["rear_guard"]["bar"]["box"]; assert [x[1] - x[0], x[5] - x[4], x[3] - x[2]] == [b["along"], b["high"], b["length"]] and x[0] - 7230 - C.G["end_plates"]["at_rail"][2] - C.G["end_plates"]["at_bar"][2] == C.G["crush"]["long"]
    assert "LONG LIFE FAILS" in " ".join(D["open"])
