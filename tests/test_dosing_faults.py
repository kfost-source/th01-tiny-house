# SPDX-License-Identifier: GPL-3.0-or-later
"""The VT-17 report agrees with the stored simulator results. Does not run the simulator."""
import csv
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; REPORT = (ROOT / "reports/gate-3/vt-17-dosing-faults.md").read_text(encoding="utf-8")
ROWS = list(csv.DictReader((ROOT / "sim/interfaces/dosing_faults.csv").open(encoding="utf-8")))


def worst(rows, key): return max(float(r[key]) for r in rows)


def test_every_fault_ran_with_and_without_a_helper(): assert len(ROWS) == 120 and all(r["runs"] == "9" for r in ROWS) and len({(r["group"], r["fault"], r["helper"]) for r in ROWS}) == 120


def test_single_faults_without_a_helper():
    one = [r for r in ROWS if r["helper"] == "0" and r["group"] != "two at once"]; assert worst(one, "too_acid_l") < .35 and worst(one, "forbidden_mix") == worst(one, "overflow_l") == 0
    assert worst(one, "ph_rise") < .65 and min(float(r["ph_fall"]) for r in one) > -.2
    odd = [r for r in one if float(r["strength_max_pct"]) > 109]; assert [r["fault"] for r in odd] == ["all stocks mixed 1.2 times too strong and both salt probes 15% low"]


def test_silent_faults_are_named():
    silent = {r["fault"] for r in ROWS if r["helper"] == "0" and r["runs_with_alarm"] == "0"}; assert "packs A and C both in the other tank" in silent and "pH up pump, at its fastest when it has power" in silent and "Packs A and C swapped" in REPORT


def test_day_limit():
    assert worst(ROWS, "drawn_worst_day_l") < 110 and worst([r for r in ROWS if r["group"] == "none"], "drawn_worst_day_l") < 50 and "1,265 L" in REPORT
    acid = [r for r in ROWS if r["fault"] == "fine acid pump" and r["helper"] == "1"]; assert worst(acid, "acid_ml") == 1000 and 94 < worst(acid, "drain_worst_day_l") < 96
