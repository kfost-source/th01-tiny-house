# SPDX-License-Identifier: GPL-3.0-or-later
"""The moving-day plan fits its own bed and limits, and the checker notices when it does not. Says nothing about a real truck."""
import importlib.util
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; S = importlib.util.spec_from_file_location("loading", ROOT / "sim/loading/loading.py"); L = importlib.util.module_from_spec(S); S.loader.exec_module(L)


def test_plan_fits(): assert L.truck_faults(L.boxes()) == []


@pytest.mark.parametrize("move, words", [(([-100, 100], [-100, 100], [0, 100]), "way of path"), (([0, 100], [350, 450], [0, 100]), "way of arm"), (([600, 700], [-800, -700], [0, 500]), "allowed"), (([1100, 1300], [350, 450], [0, 100]), "outside"), (([0, 100], [-800, -700], [0, 100]), "way of wheel box"), (([560, 600], [-800, -700], [0, 100]), "meets"), (([560, 1100], [330, 700], [390, 420]), "not carried")])
def test_checker_notices(move, words): assert any(words in f for f in L.truck_faults(L.boxes() | {"test box": [list(m) for m in move]}))


def test_height_limit_by_hand():
    """150 over the side, less 75 air and 20 cover, less 1,000 mm times tan 6 degrees = 105.1."""
    assert L.limit([[0, 600], [0, 800]]) == pytest.approx(536 + 150 - 75 - 20 - 105.1, abs=0.1)


def test_house():
    h = L.house(); assert h["kg"] == 150 and h["rear"] <= L.P["house"]["rear_limit"] and all(v["x"] > 0 for v in L.P["house"]["stay"].values())      # nothing over the truck


def test_belongings(): assert sum(v["kg"] for k, v in L.P["truck_items"].items() if k.startswith("belongings")) == 120


def test_arm_by_hand():
    """0.7 x 3,336 N x 530 mm over 12 x 60 x 60 / 6 mm3 = 172 N/mm2 hanging free, x 180 mm = 58 resting on the wall."""
    assert L.hook()["free"] == pytest.approx(171.9, abs=0.2) and L.hook()["rest"] == pytest.approx(58.4, abs=0.2)


def test_results_are_current():
    for n, t in {"results.txt": L.report(), "truck.svg": L.draw_truck(), "house.svg": L.draw_house()}.items(): assert (ROOT / "sim/loading" / n).read_text(encoding="utf-8") == t, n
