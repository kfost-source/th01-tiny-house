# SPDX-License-Identifier: GPL-3.0-or-later
"""Wind alarm against forecast limit: margins by hand, and the page quotes the script."""
import csv, importlib.util
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[1]
_s = importlib.util.spec_from_file_location("alarm", ROOT / "sim/wind-alarm/alarm.py"); A = importlib.util.module_from_spec(_s); _s.loader.exec_module(A)
PART = (ROOT / "reports/gate-4/anchors-or-not.md").read_text(encoding="utf-8").split("## Would an alarm allow more?")[1].split("\n## ")[0]
with open(ROOT / "sim/wind-alarm/results.csv", encoding="utf-8") as f: STORED = [tuple(r.values()) for r in csv.DictReader(f)]


def test_margins():
    assert A.margin(1.0) == pytest.approx(7.0, abs=0.01)      # an alarm that never helps gives today's 7 m/s back
    assert A.margin(0.3) == pytest.approx(5.0, abs=0.05) and A.margin(0.3, 5.0) > 7      # with a worse forecast the alarm is used up
    assert A.wakes(8, 8) == pytest.approx(0.5)


def test_page_quotes_the_stored_run():
    assert [x for x in A.rows()] == STORED
    v = {(a, b): c for a, b, c in STORED}; c = "no straps, wet, alarm 8, limit 10"
    for n in A.RISE: assert f"| {v[c, f'{n}, out in 3 minutes: over the limit too early']} | {v[c, f'{n}, out in 7 minutes: over the limit too early']} |" in PART, n
    assert "| 30% | 5.0 | 5 / 8 | 13 / 15 |" in PART and "7.2 m/s" in PART
