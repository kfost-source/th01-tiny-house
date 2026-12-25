# SPDX-License-Identifier: GPL-3.0-or-later
"""The sum about sensors must behave the right way round, and its report must show its figures. Says nothing about whether the inputs are right."""
import sys
from pathlib import Path
import numpy as np
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "sim/fire"))
import alarm_choice as A  # noqa: E402


def test_false_alarms():
    assert A.share("ion", 1.5) == pytest.approx(.087) and A.share("photo", 6.1) == pytest.approx(.009) and A.share("ion", 5) < A.share("ion", 2.4)
    assert A.month([("ion", "rooms")], True) < A.month([("ion", "rooms")], False) < A.month([("ion", "rooms"), ("photo", "rooms")], False) and A.month([("heat", "near")], False) == 0


def test_heat_sensor():      # a big fire warms it, sooner than a middling one; a small one never does
    d = A.K.draw(300); at = {}
    for kw in (10, 200, 1000): at[kw] = np.median(A.warm(d | dict(peak=np.full(300, float(kw))), np.random.default_rng(1)))
    assert at[1000] < at[200] < 120 and at[10] == A.K.NEVER


def test_report_matches_output():
    txt = (ROOT / "sim/fire/alarm_choice.txt").read_text(encoding="utf-8"); rep = (ROOT / "reports/gate-3/alarms-and-extinguishers.md").read_text(encoding="utf-8"); rows = set(); n = 0
    for q in txt.splitlines():
        c = [x.strip() for x in q.split(" | ")]
        if len(c) == 8 and c[1] in ("on", "off"): rows.add((c[1], f"{c[2]} or {c[3]}", *c[5:]))
    for q in rep.splitlines():
        c = [x.strip().strip("*") for x in q.strip("|").split("|")]
        if len(c) == 6 and c[1] in ("on", "off"): assert tuple(c[1:]) in rows, q; n += 1
    assert n == 8
