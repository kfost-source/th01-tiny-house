# SPDX-License-Identifier: GPL-3.0-or-later
"""The VT-17 report agrees with the stored simulator results. Does not run the simulator."""
import csv
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; REPORT = (ROOT / "reports/gate-3/vt-17-dosing-faults.md").read_text(encoding="utf-8")
ROWS = list(csv.DictReader((ROOT / "sim/interfaces/dosing_faults.csv").open(encoding="utf-8")))
HARD = list(csv.DictReader((ROOT / "sim/interfaces/dosing_faults_hard.csv").open(encoding="utf-8")))


def worst(rows, key): return max(float(r[key]) for r in rows)


def test_every_fault_ran_with_and_without_a_helper(): assert len(ROWS) == 132 and all(r["runs"] == "9" for r in ROWS) and len({(r["group"], r["fault"], r["helper"]) for r in ROWS}) == 132 and "65 faults (57 single, 8 pairs)" in REPORT


def test_single_faults_without_a_helper():
    one = [r for r in ROWS if r["helper"] == "0" and r["group"] != "two at once"]; assert worst(one, "too_acid_l") < .35 and worst(one, "forbidden_mix") == worst(one, "overflow_l") == 0
    assert worst(one, "ph_rise") < .65 and min(float(r["ph_fall"]) for r in one) > -.2
    odd = [r for r in one if float(r["strength_max_pct"]) > 109]; assert [r["fault"] for r in odd] == ["all stocks mixed 1.2 times too strong and both salt probes 15% low"]


def test_silent_faults_are_named():
    silent = {r["fault"] for r in ROWS if r["helper"] == "0" and r["runs_with_alarm"] == "0"}; assert "packs A and C both in the other tank" in silent and "pH up pump, at its fastest when it has power" in silent and "pack A in tank C" in silent and "**Same pack in tanks A and C**" in REPORT


def test_day_limit():
    assert worst(ROWS, "drawn_worst_day_l") < 110 and worst([r for r in ROWS if r["group"] == "none"], "drawn_worst_day_l") < 50 and "1,265 L" in REPORT
    acid = [r for r in ROWS if r["fault"] == "fine acid pump" and r["helper"] == "1"]; assert worst(acid, "acid_ml") == 1000 and 94 < worst(acid, "drain_worst_day_l") < 96


def test_alarm_counts_in_the_report():
    n = {r["fault"]: int(r["runs_with_alarm"]) for r in ROWS if r["helper"] == "0"}
    assert n["pump A gives 1.25 times"] == 5 and n["acid pump gives 1.25 times"] == n["all stocks mixed 1.1 times too strong"] == n["pH up pump"] == n["all pH probes read 0.3 too high"] == 6 and n["all stocks mixed 1.2 times too strong and both salt probes 15% low"] == 2 and n["acid of 2 N in place of 1 N"] == 4 and n["EC pump"] == n["fine acid pump"] == 0
    dead = next(r for r in ROWS if r["fault"] == "acid pump" and r["group"] == "stuck on, driver shorted" and r["helper"] == "0"); assert float(dead["acid_ml"]) == 1000                                  # nobody pressed anything


def test_harder_water():
    """All probes 0.3 high sour the water, and so does the outlet probe alone; the blend probes alone, or an error of 0.1, do not."""
    sour = lambda fault, water: max(float(r["too_acid_l"]) for r in HARD if r["fault"] == fault and r["alk_meq_l"] == water and r["helper"] == "0")
    assert 14 < sour("all pH probes read 0.3 too high", "2.0") < 15 and 16 < sour("all pH probes read 0.3 too high", "2.5") < 17 and 15 < sour("outlet pH probe alone reads 0.3 too high", "2.5") < 16 and 4 < sour("all pH probes read 0.25 too high", "2.5") < 5 and "14 to 16 L" in REPORT
    assert all(sour(f, w) == 0 for f in ("no fault", "both blend pH probes read 0.3 too high, outlet probe right", "all pH probes read 0.1 too high") for w in ("2.0", "2.5", "3.0"))
    assert all(float(r["sent_l"]) == 0 for r in HARD if r["alk_meq_l"] == "3.0") and len(HARD) == 132
