# SPDX-License-Identifier: GPL-3.0-or-later
"""The rear crash hand sum: agrees with a sum by hand, and the report shows its figures. Says nothing about a real crash."""
import sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "sim/safety"))
import rear_crash as R  # noqa: E402


def test_by_hand():
    assert R.work(50, "car") == pytest.approx(.5 * 2000 * 8700 / 10700 * 13.889 ** 2, rel=.001)
    v = R.speed(.3, "car"); assert R.work(v, "car") * .5 == pytest.approx(350000 * .3, rel=.001)


def test_report_and_output():
    text = (ROOT / "reports/gate-3/battery-place.md").read_text(encoding="utf-8"); s = lambda m, k, f=None: f"{R.speed(m, k, f):.0f}"
    assert (ROOT / "sim/safety/rear_crash.txt").read_text(encoding="utf-8") == R.report()
    g = 20 / 350; soft = 350000 * .063 / .125 / 2
    for x in (f"used up at {s(g, 'car')} km/h (car of 2 t), {s(g, 'pickup')} (pickup, 3.5 t) or {s(g, 'truck')} km/h", f"used up at {s(.063, 'car', soft)} to {s(.063, 'car')} km/h by a car, {s(.063, 'pickup', soft)} to {s(.063, 'pickup')} by a pickup",
              f"346 mm would last to {s(.346, 'car')} km/h (car), {s(.346, 'pickup')} (pickup), {s(.346, 'truck')} (truck); 1.14 m to {s(1.14, 'car')}, {s(1.14, 'pickup')} and {s(1.14, 'truck')}"): assert x in text, x
