# SPDX-License-Identifier: GPL-3.0-or-later
"""The first sums for IT-27 to IT-30 agree with sums done another way, and their saved page is up to date."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent / "sim/safety"
spec = importlib.util.spec_from_file_location("safety_first_limits", HERE / "first_limits.py")
lim = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lim)


def test_bar_balances():
    b = lim.bar(); w = 350e3 / 2.22; span = 2.22 - 2 * b["over"]
    assert abs(b["moment"] - (w * span ** 2 / 8 - w * b["over"] ** 2 / 2)) < 1      # same moment in the middle as over the posts
    assert abs(b["mean"] * 0.125 - 20000) < 1e-6
    t = b["wall"]; assert abs(b["kg"] - 4 * t * (0.1 - t) * 2.22 * 7850) < 0.01      # four plates
    assert lim.bar({**lim.D["bar"], "point_n": 150e3})["kg"] > b["kg"]                # a planted fault is seen


def test_fire_falls_with_distance():
    c = lim.cans(); lo, hi = c["at_1m"]
    assert abs(lo / c["safe"][0] ** 2 - 2500) < 1e-6 and abs(hi / c["safe"][1] ** 2 - 2500) < 1e-6 and lo > 2500


def test_tank_and_lamp():
    t = lim.tank(120); assert abs(t["room"] - 12) < 1e-9 and abs(120 * (1 - t["stop"]) - 25) < 1e-9 and lim.tank(260)["room"] >= 25
    assert abs(lim.uv()[254] - 0.208) < 0.001 and abs(lim.uv()[270] * 28.8 - 3) < 1e-9


def test_page_is_up_to_date():
    assert (HERE / "first_limits.txt").read_text(encoding="utf-8") == lim.report()
