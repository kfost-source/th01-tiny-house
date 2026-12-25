# SPDX-License-Identifier: GPL-3.0-or-later
"""Hand checks of the strap switch and the slide (sim/slide-out/slide.py), and of what the report quotes."""
import csv, importlib.util, math
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[1]; D = ROOT / "sim/slide-out"
spec = importlib.util.spec_from_file_location("slide", D / "slide.py"); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
TEXT = (ROOT / "reports/gate-4/way-out-after-slide.md").read_text(encoding="utf-8")


def test_spring_by_hand():
    assert S.give() == pytest.approx(78000 * 7 ** 4 / (8 * 30 ** 3 * 8) * 1000) and S.travel() == pytest.approx(500 / 108.4, abs=0.05)


def test_lean_by_hand():
    a, z, _, _ = S.N.area(); moment = 0.6125 * 15 ** 2 * 2 * a * z; lean = moment / (4 * 180000 * 1.01 ** 2)
    assert S.slack(15.0, False) == pytest.approx(lean * (0.774 * 0.6428 + 0.615 * 0.766) * 1000, abs=0.1)


def test_no_false_alarm_below_the_wind_alarm():
    assert S.slack(S.ALARM) < S.travel() < S.slack(S.ALARM, False) and S.HOLD > 3


def test_slide_and_tilt_by_hand():
    assert S.along(3.0, 0.4) == pytest.approx(math.sqrt(9.16) - 3, abs=0.005) and S.LOOP["free"] > S.LOOP["slide"]
    deg, wall, steps = S.rear_up(); assert deg == 10 and wall == pytest.approx(0.6 / 3.32 * 1.58, abs=0.01) and steps == pytest.approx(0.6 / 3.32 * 2.58, abs=0.01)
    assert f"by {deg} degrees, and the rear wall rises {100 * wall:.0f} cm, the outer end of the steps {100 * steps:.0f}" in TEXT


def test_reserve():
    assert S.reserve("dry, up to 4 degrees", 18.0) == 1.5 and all(S.reserve(k, 15.0) >= 1.5 and S.reserve(k, 18.0) >= 1.0 for k in S.ONE_LOST)


def test_report_quotes_the_script():
    assert f"**{S.travel()} mm**" in TEXT and f"{S.slack(15.0, False):.0f} mm at 15" in TEXT and f"it is {S.slack(15.0)} mm" in TEXT
    for start, k in (("| Dry, up", "dry, up to 4 degrees"), ("| Wet, level", "wet, level"), ("| Wet, 2", "wet, 2 degrees")):
        line = next(x for x in TEXT.splitlines() if x.startswith(start)); assert all(str(v) in line for v in (S.reserve(k, 15.0), S.reserve(k, 18.0), round(S.ONE_LOST[k] * math.sqrt(1.5), 1)))


def test_results_are_fresh():
    with open(D / "results.csv", encoding="utf-8") as f: assert [tuple(r) for r in csv.reader(f)][1:] == [tuple(str(v) for v in r) for r in S.rows()]
