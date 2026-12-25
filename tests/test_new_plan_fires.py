# SPDX-License-Identifier: GPL-3.0-or-later
"""Fires on the second floor plan. In a process of its own: new_plan.py changes the bed space for everything that is loaded with it."""
import subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_near_door_and_away_from_the_fire():
    code = """
import sys; sys.path[:0] = ['sim/fire']
import new_plan as N
d = N.K.draw(); s = lambda f, w: round(100 * N.leave(d, f, w)['safe'].mean())
print(s(N.HOB, N.S('front')), s(N.HOB, N.S('rear')), s(N.BAY, N.S('front')), s(N.BAY, N.S('rear')))"""
    out = subprocess.run([sys.executable, "-c", code], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
    assert out == ["77", "26", "26", "80"]
    page = (ROOT / "reports/gate-3/new-plan-fires.md").read_text(encoding="utf-8"); text = (ROOT / "sim/fire/new_plan.txt").read_text(encoding="utf-8")
    assert all(f"{v}%" in page and f"{v}%" in text for v in out)
