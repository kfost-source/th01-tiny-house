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
