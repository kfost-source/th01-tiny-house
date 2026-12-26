# SPDX-License-Identifier: GPL-3.0-or-later
"""After a change of the program: runs a part of the full fault run again and holds it against matrix.csv, the last full run.
python sim/controls/rerun_failed.py [--workers 4] [--signals wind,ac_ok]     writes rerun_after_mends.csv
Runs every case that broke a rule, every case with nothing broken, every demand and fault that is new since the full run, every fault of the parts and signals named in --signals (or CHANGED below), and a random 2% of the rest, always the same ones.
"Silent" means: at the end of the case nothing sounds, neither siren, sounder, buzzer nor the chirp of a warning, and at no time in it a message has gone to people who are out. A case that chirps counts as heard, also when the chirp tells the wrong thing. That is why "misled" is counted beside it: a rule about people being told, woken or sent out is broken, whatever sounds."""
import csv, random, sys
from pathlib import Path
HERE = Path(__file__).parent; sys.path.insert(0, str(HERE))
import control_faults as R  # noqa: E402
# what the third round of version 3 has touched: wind, battery line and contact, tank level, drying, flash code, test mode
CHANGED = ("wind", "line_wind", "cell_max_a", "cell_max_b", "cell_ok_a", "cell_ok_b", "line_cell_max_a", "line_cell_max_b", "lvl_fresh", "rh_room", "rh_garden", "rh_out", "garden_unit", "gu_ok", "ac_ok", "box_clean_1", "box_clean_2", "box_lamp_a", "code_board", "relay_start", "relay_start_2", "test_press", "test_open", "first_alarm", "box_cool_1", "box_cool_2", "forecast_wind", "line_forecast_wind", "km_h", "heat_quiet", "tilt_ok", "box_quiet_1", "box_quiet_2", "hob_on", "night", "btn_help")


def broken(row): return set(row["broken_rule"].split("; ")) - {""}


def key(row): return row["part"], row["fault"], row["demand"]


def summary(rows):
    """Cases in which the fault breaks a rule that the same demand keeps without it: (all, silent, misled)."""
    alone = {r["demand"]: broken(r) for r in rows if r["part"] == "none"}; more = [(r, broken(r) - alone.get(r["demand"], set())) for r in rows]; more = [(r, b) for r, b in more if b]
    quiet = lambda r: str(r["alarm"]) == "False"
    return len(more), sum(quiet(r) for r, _ in more), sum(not quiet(r) and any(map(R.told, b)) for r, b in more)


def main():
    arg = lambda name, default: sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default
    old = {key(r): r for r in csv.DictReader(open(HERE / "matrix.csv", encoding="utf-8"))}; signals = arg("--signals", ",".join(CHANGED)).split(","); dice = random.Random(3); jobs = R.all_jobs()
    pick = [j for j in jobs if (dice.random() < .02) | ((k := (j[0], j[1], j[3])) not in old or bool(old[k]["broken_rule"]) or j[0] in signals or j[0] == "none")]
    new = sum((j[0], j[1], j[3]) not in old for j in pick); print(f"{len(pick)} of {len(jobs)} cases, {new} of them new since the full run", flush=True); rows = R.saved(pick, "rerun")      # goes on where it was after a stop
    now = {key(r): r for r in rows}; listed = {(j[0], j[1], j[3]) for j in jobs}; gone = {k for k in old if k not in listed}
    with open(HERE / "rerun_after_mends.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n"); w.writerow(["part", "fault", "demand", "before", "heard_before", "now", "heard_now"])
        for k, r in now.items():
            if r["broken_rule"] or old.get(k, {}).get("broken_rule"): w.writerow([*k, old[k]["broken_rule"] if k in old else "new case", old[k]["alarm"] if k in old else "", r["broken_rule"], r["alarm"]])
    print("cases of the full run that no longer exist:", len(gone), sorted({k[0] for k in gone}))
    print("full run: a fault breaks a rule in %d, silent %d, heard but misled %d" % summary(old.values())); print("now: a fault breaks a rule in %d, silent %d, heard but misled %d (cases outside the rerun as they stood)" % summary([now.get(k, r) for k, r in {**{k: r for k, r in old.items() if k not in gone}, **now}.items()]))
    whole = {k: now.get(k, r) for k, r in {**{k: r for k, r in old.items() if k not in gone}, **now}.items()}; fails = {k[2] for k, r in whole.items() if k[0] == "none" and broken(r)}
    print("the same, only demands that the healthy house meets in both runs: full run %d, silent %d, heard but misled %d;" % summary([r for r in old.values() if r["demand"] not in fails]), "now %d, silent %d, heard but misled %d" % summary([r for r in whole.values() if r["demand"] not in fails]))      # a demand that the healthy house itself fails hides the faults in it
    print("without any fault, now:", {r["demand"]: r["broken_rule"] for r in rows if r["part"] == "none" and r["broken_rule"]})
    for k, r in now.items():
        b = broken(r) - (broken(old[k]) if k in old else set())
        if b: print("NEW", *k, "|", "; ".join(sorted(b)), "| heard" if r["alarm"] else "| SILENT")
    alone = {r["demand"]: broken(r) for r in rows if r["part"] == "none"}
    for k, r in now.items():
        if not r["alarm"] and broken(r) - alone[k[2]]: print("SILENT", *k, "|", r["broken_rule"])


if __name__ == "__main__": main()
