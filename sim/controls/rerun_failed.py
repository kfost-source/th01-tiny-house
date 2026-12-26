# SPDX-License-Identifier: GPL-3.0-or-later
"""After a change of the program: runs a part of the fault cases again and holds it against the last run: matrix.csv, and over it rerun_after_mends.csv.
python sim/controls/rerun_failed.py [--workers 4] [--signals wind,ac_ok]     writes rerun_after_mends.csv
Runs every case that broke a rule, every case with nothing broken, every demand in DEMANDS, every fault of the parts and signals named in --signals (or CHANGED below), and a random 2% of the rest, always the same ones. --only leaves out the failed ones and the 2%: for a small mend whose reach is known. --demands names others, with | between them. --count only tells how many.
"Silent" means: at the end of the case nothing sounds, neither siren, sounder, buzzer nor the chirp of a warning, and at no time in it a message has gone to people who are out. A case that chirps counts as heard, also when the chirp tells the wrong thing. That is why "misled" is counted beside it: a rule about people being told, woken or sent out is broken, whatever sounds."""
import csv, random, sys
from pathlib import Path
HERE = Path(__file__).parent; sys.path.insert(0, str(HERE))
import control_faults as R  # noqa: E402
LAST = HERE / "rerun_after_mends.csv"
# what this round has touched: garden unit, water lamp and taps, 24 V supplies, hob timers, home server at night, city water, and the demands that are new
CHANGED = ("CLM", "PWR", "WTR", "GDN", "heatpump", "garden_unit", "remote_garden", "garden_unit_runs", "gu_ok", "ac_ok", "btn_seen", "btn_water", "btn_long", "uv_ok", "uv_lamp", "uv_sensor", "water_wanted", "tap_switch", "tap", "supply_a", "supply_b", "psu_a", "psu_b", "hob_on", "hob_shared", "hob_may", "hob_pause", "hob_button", "hob_timers", "hob_start", "relay_hob", "relay_hob_2", "relay_khd", "night", "forecast_low", "forecast_high", "forecast_gust", "shore_ok", "house_empty", "flow_fill", "flow_main", "lvl_fresh", "can_cut", "server", "half_a", "half_b", "inverter_b", "feed_A", "feed_B")
DEMANDS = ("the rooms unit rests, the garden unit is dead behind a wire that says fine", "a hose at the inlet, the tank a third full", "a gust of 16 m/s is forecast at night", "smoke at night while a gust of 16 m/s is forecast")


def broken(row): return set(row["broken_rule"].split("; ")) - {""}


def key(row): return row["part"], row["fault"], row["demand"]


def summary(rows):
    """Cases in which the fault breaks a rule that the same demand keeps without it: (all, silent, misled)."""
    alone = {r["demand"]: broken(r) for r in rows if r["part"] == "none"}; more = [(r, broken(r) - alone.get(r["demand"], set())) for r in rows]; more = [(r, b) for r, b in more if b]
    quiet = lambda r: str(r["alarm"]) == "False"
    return len(more), sum(quiet(r) for r, _ in more), sum(not quiet(r) and any(map(R.told, b)) for r, b in more)


def full(): return {key(r): r for r in csv.DictReader(open(HERE / "matrix.csv", encoding="utf-8"))}


def before():
    """The cases as the last run left them: matrix.csv, and over it what rerun_after_mends.csv has seen since."""
    old = full()
    if LAST.exists(): old.update({key(r): {**r, "broken_rule": r["now"], "alarm": r["heard_now"]} for r in csv.DictReader(open(LAST, encoding="utf-8"))})
    return old


def main():
    if "--help" in sys.argv: print(__doc__); return
    arg = lambda name, default: sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default
    old = before(); signals = arg("--signals", ",".join(CHANGED)).split(","); demands = arg("--demands", "|".join(DEMANDS)).split("|"); only = "--only" in sys.argv; dice = random.Random(3); jobs = R.all_jobs()
    pick = [j for j in jobs if not only and dice.random() < .02 or not only and bool(old.get((j[0], j[1], j[3]), {}).get("broken_rule")) or j[0] in signals or j[3] in demands or j[0] == "none"]
    if "--count" in sys.argv: print(f"{len(pick)} of {len(jobs)} cases, {sum((R.DEMANDS[j[3]][0] / R.DEMANDS[j[3]][1]) if j[3] in R.DEMANDS else 60 for j in pick) / 1e6:.1f} million steps"); return
    print(f"{len(pick)} of {len(jobs)} cases", flush=True); rows = R.saved(pick, "rerun")      # goes on where it was after a stop
    now = {key(r): r for r in rows}; listed = {(j[0], j[1], j[3]) for j in jobs}; gone = {k for k in old if k not in listed}; whole = {**{k: r for k, r in old.items() if k not in gone}, **now}
    with open(LAST, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n"); w.writerow(["part", "fault", "demand", "before", "heard_before", "now", "heard_now", "run_again"])
        first = full()      # a case mended rounds ago stays in the list, or matrix.csv would bring its old failure back
        for k, r in whole.items():
            if r["broken_rule"] or any(x.get(k, {}).get("broken_rule") for x in (old, first)): w.writerow([*k, old[k]["broken_rule"] if k in old else "new case, or fine before", old[k]["alarm"] if k in old else "", r["broken_rule"], r["alarm"], k in now])
    print("cases of the last run that no longer exist:", len(gone), sorted({k[0] for k in gone}))
    kept = [r for k, r in old.items() if k not in gone]; print("last run: a fault breaks a rule in %d, silent %d, heard but misled %d" % summary(kept)); print("now: a fault breaks a rule in %d, silent %d, heard but misled %d (cases outside the rerun as they stood)" % summary(whole.values()))
    fails = {k[2] for x in (old, whole) for k, r in x.items() if k[0] == "none" and broken(r)}
    print("the same, only demands that the healthy house meets in both runs: last run %d, silent %d, heard but misled %d;" % summary([r for r in kept if r["demand"] not in fails]), "now %d, silent %d, heard but misled %d" % summary([r for r in whole.values() if r["demand"] not in fails]))      # a demand that the healthy house itself fails hides the faults in it
    print("without any fault, now:", {r["demand"]: r["broken_rule"] for r in rows if r["part"] == "none" and r["broken_rule"]})
    for k, r in now.items():
        b = broken(r) - (broken(old[k]) if k in old else set())
        if b: print("NEW" if k[2] not in fails else "NEW, in a demand that fails by itself", *k, "|", "; ".join(sorted(b)), "| heard" if r["alarm"] else "| SILENT")
    for k in old:
        if k in now and broken(old[k]) and not broken(now[k]) and k[2] not in fails: print("MENDED", *k, "|", old[k]["broken_rule"])


if __name__ == "__main__": main()
