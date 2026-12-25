# SPDX-License-Identifier: GPL-3.0-or-later
import importlib.util
from pathlib import Path
import pytest
P = Path(__file__).resolve().parent.parent / "sim/bed-door/door.py"; s = importlib.util.spec_from_file_location("bed_smoke_door", P); d = importlib.util.module_from_spec(s); s.loader.exec_module(d)


def test_forces_by_hand():
    assert d.seal(5) == pytest.approx(5 * .485 * 1.311 + 2 * 5 * .485 ** 2 / 2, abs=.01)      # free edge at its full arm, top and bottom at half
    assert d.spare(30) > 1 and d.spare(50) < 0 and d.holds(43)[2] < 30 and d.handle() <= d.D["allowed_n"] and d.hold() < d.D["magnet"]["n"] / 2


def test_leak_hole_and_drops():
    assert d.flow(10, 25) == pytest.approx(4.2, abs=.05) and d.published() < d.D["leak"]["asked_cm2"] and d.drops(.03) == 99


def test_page_is_fresh():
    assert (P.parent / "door.md").read_text(encoding="utf-8") == d.text()
