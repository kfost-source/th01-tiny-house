# SPDX-License-Identifier: GPL-3.0-or-later
"""The figures that reports/gate-3/battery-on-board.md rests on."""
import math, subprocess, sys
from pathlib import Path

FIRE = Path(__file__).resolve().parents[1] / "sim/fire"; sys.path.insert(0, str(FIRE))
import battery_spec as S  # noqa: E402
import on_board as B  # noqa: E402


def nearest(place, way): return min(math.dist(p, B.EXITS[way]) for p in B.PLACES[place])


def test_distances_and_gas_of_the_first_two_places():
    notch, rear = "notch each side behind the wheels", "rear wall, both, no door there"
    assert [round(nearest(notch, w), 1) for w in ("bed window sun side", "bed window door side", "front door")] == [5.6, 5.3, 2.5]
    assert [round(nearest(rear, w), 1) for w in ("bed window sun side", "bed window door side", "front door")] == [5.9, 5.7, 2.9]
    assert round(B.gas(nearest(notch, "bed window door side"), 1, 30)[0], 1) == 1.7


def test_poison_from_grams_and_by_the_script():
    litres = 16 * 4 / 20 * 24                    # 16 g a kWh, four cells of 1 kWh; 20 g a mole, 24 L a mole
    by_hand = litres / 1000 / 300 / (math.pi * .08 * .06 * 5.3 ** 2) * 1e6
    assert abs(by_hand - B.O.hf_ppm(5.3, 16)) < 1 and 600 < by_hand < 610


def test_saved_text_is_the_script_s_own():
    assert (FIRE / "on_board.txt").read_text(encoding="utf-8") == B.report()


def test_what_a_battery_may_let_out():
    assert (FIRE / "battery_spec.txt").read_text(encoding="utf-8") == S.report()
    assert round(S.grams(2.5, S.mark(95, 30), 30), 1) == 1.0 and round(S.grams(5.3, S.mark(95, 30), 30), 1) == 4.5
    assert abs(S.grams(5.3, B.O.hf_ppm(5.3, 16), 300) - 64) < 1      # the way back gives the 64 g of four cells of 1 kWh


def test_side_door():
    out = subprocess.run([sys.executable, "-c", "import side_door as s; print(s.report(), end='')"], cwd=FIRE, capture_output=True, text=True, timeout=300, check=True).stdout
    assert out == (FIRE / "side_door.txt").read_text(encoding="utf-8")
