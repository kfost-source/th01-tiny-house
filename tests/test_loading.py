# SPDX-License-Identifier: GPL-3.0-or-later
"""The moving-day plan fits its own bed and limits, and the checker notices when it does not. Says nothing about a real truck."""
import importlib.util
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; S = importlib.util.spec_from_file_location("loading", ROOT / "sim/loading/loading.py"); L = importlib.util.module_from_spec(S); S.loader.exec_module(L)


def test_plan_fits(): assert L.truck_faults(L.boxes()) == []


@pytest.mark.parametrize("move, words", [(([-100, 100], [-100, 100], [0, 100]), "way of path"), (([0, 100], [350, 450], [0, 100]), "way of arm"), (([600, 700], [-800, -700], [0, 500]), "allowed"), (([1100, 1300], [350, 450], [0, 100]), "outside"), (([0, 100], [-800, -700], [0, 100]), "way of wheel box"), (([660, 700], [-800, -700], [0, 100]), "meets"), (([560, 1100], [330, 700], [390, 420]), "not carried")])
def test_checker_notices(move, words): assert any(words in f for f in L.truck_faults(L.boxes() | {"test box": [list(m) for m in move]}))


def test_upright_wheel_is_hit():
    """Its near corner lies 1,075 mm ahead and 392 aside of the ball: 1,144 mm at 20 degrees; the nose reaches it at acos(350 / 1,144) - 20 = 52."""
    near, touch = L.upright(); assert touch == pytest.approx(52.3, abs=1) and near < touch < L.full_lock(55)


def test_height_limit_by_hand():
    """150 over the side, less 75 air and 20 cover, less 1,000 mm times tan 6 degrees = 105.1."""
    assert L.limit([[0, 600], [0, 800]]) == pytest.approx(536 + 150 - 75 - 20 - 105.1, abs=0.1)


def test_house():
    h = L.house(); assert h["kg"] == 150 and h["rear"] <= L.P["house"]["rear_limit"] and all(v["x"] > 0 for v in L.P["house"]["stay"].values())      # nothing over the truck


def test_belongings():
    """The owner's 120 kg, boxes, water and seats taken off."""
    T = L.P["truck_items"]; assert sum(v["kg"] - v["own"] - v.get("water", 0) for v in T.values() if "own" in v) + T["six soft bags, clothes and bedding"]["kg"] == 120


def test_only_soft_bags_behind_people(): assert [k for k, v in L.P["truck_items"].items() if v.get("place") == "cab"] == ["six soft bags, clothes and bedding", "sealed drinking water in soft pouches"]


def test_arm_by_hand():
    """0.7 x 3,336 N x 530 mm over 15 x 60 x 60 / 6 mm3 = 137.5 N/mm2 hanging free, x 180 mm = 46.7 on the wall; wind 0.8 kN x 1,100 / 483 mm more on one arm."""
    k = L.hook(); assert k["free"] == pytest.approx(137.5, abs=0.2) and k["rest"] == pytest.approx(46.7, abs=0.2) and k["windy"] - k["one"] == pytest.approx(1822, abs=1)


def test_needed_first_lies_free():
    """What arrival needs while still hitched lies ahead of the house, within 0.75 m of the bed's outer side, with only the first of them on top."""
    b = L.boxes(); f = {k: q for k, q in b.items() if k.startswith(("four chocks", "two levelling", "four pads", "six house anchors"))}; assert len(f) == 4
    for k, q in f.items(): assert q[0][1] <= -350 and 1016 - sum(q[1]) / 2 < 750, k
    assert {o for k, q in f.items() for o, z in b.items() if o != k and z[2][0] >= q[2][1] and L.meet(q[:2], z[:2])} <= set(f)


def test_results_are_current():
    for n, t in {"results.txt": L.report(), "truck.svg": L.draw_truck(), "house.svg": L.draw_house()}.items(): assert (ROOT / "sim/loading" / n).read_text(encoding="utf-8") == t, n


def test_rear_axle_by_hand():
    """Whole load on the axle: 1,225 x 0.989 + 150 x 0.385 + 496 + 60 kg = 1,825 kg = 4,024 lb; a bare gas Ford has 7,230 - 2,880 = 4,350."""
    a = L.axle(); assert a["full"] == pytest.approx(4024, abs=6) and a["left"]["Ford F-350 gas"][2] == pytest.approx(326, abs=6) and a["placed"] < a["full"]
    short = {k for k, v in a["left"].items() if v[1] <= 0}; assert short == {"Ram 3500 diesel"}        # bare, if the published weight left the fuel out: with the heavier test gear this one is over, and the pages must say so
    assert "falls 22 lb short" in (ROOT / "reports/gate-4/loading-plan.md").read_text(encoding="utf-8")
