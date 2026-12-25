# SPDX-License-Identifier: GPL-3.0-or-later
"""VT-17, chemical faults of the dosing machine on TH-01's three loops.   NDM=/path/to/nutrient-dosing-machine/v3/controls python sim/interfaces/dosing_faults.py
Builds and runs dosing_faults.cpp (about 45 minutes on four cores), keeps the worst of the 9 runs of each fault without a helper and of the 9 with one: dosing_faults.csv. Some faults again in harder water, one row for each water: dosing_faults_hard.csv.
--sums prints the hand sums only. Raw outputs of earlier runs can be given as files; a later file replaces the same fault of an earlier one, files after --hard are the harder waters.
Two things the simulator assumes: the day relay cuts by litres, not minutes, and somebody empties the waste tank every midnight.
SIMULATED with the other project's own program and simulator, unchanged. Nothing measured; that machine was never built."""
import csv, io, os, subprocess, sys, tempfile
from math import log10
from pathlib import Path
HERE = Path(__file__).resolve().parent; OUT = HERE / "dosing_faults.csv"; HARD = HERE / "dosing_faults_hard.csv"
LOOP, SMALLEST, STRENGTH = 43.0, 21.0, (1.6, 2.0, 1.8)                         # L full, L just before a refill, mS/cm of plant food in loops 1 to 3 (reports/gate-3/garden-interfaces.md)


def alk(ph, p, ct=None):
    """Alkalinity in meq/L of water at this pH. p: phosphate, mmol/L. The carbonate is in balance with air."""
    h = 10 ** -ph; ct = .014 * (1 + 4.8e-7 / h) if ct is None else ct
    return ct * 4.8e-7 / (h + 4.8e-7) + p / (1 + 10 ** (6.75 - ph)) - 1000 * h


def acid_ml(to, litres=LOOP, strength=1.6, normal=1.0):
    """mL of acid that bring a loop from pH 5.8 down to `to`. CALCULATED, no help from roots or growing medium."""
    p = 1.14 * strength / 1.74; return (alk(5.8, p) - alk(to, p)) * litres / normal


def base_ml(to, litres=LOOP, strength=1.6):
    p = 1.14 * strength / 1.74; return (alk(to, p) - alk(5.8, p)) * litres     # pH up is 1 mol/L of potassium bicarbonate


def extra_a(litres=20.0, strength=1.6):
    """How much too much A can hide from the scale check in one delivery: it allows 8% and 25 g more. Share of A, and rise of the whole strength."""
    each = strength * litres / (.144 + .072 + .132); extra = (.08 * each * 1.1 + 25) / 1.1 / each; return each, extra, extra * .144 / .348


def merge(texts):
    """Rows of several raw outputs. A fault that comes again replaces all its earlier rows."""
    kept = {}
    for t in texts:
        new = {}
        for r in csv.DictReader(io.StringIO(t)):
            if r["fault"] != "fault": new.setdefault((r["group"], r["fault"]), []).append(r)
        kept.update(new)
    return [r for part in kept.values() for r in part]


def reduce(rows):
    keys = []
    for r in rows:
        k = (r["group"], r["fault"], r["helper"])
        if k not in keys: keys.append(k)
    hi = ["deliveries", "sent_l", "drain_worst_day_l", "drawn_worst_day_l", "strength_max_pct", "ph_rise", "too_acid_l", "too_strong_l", "overflow_l", "presses", "forbidden_mix", "acid_ml"]; lo = ["strength_min_pct", "ph_fall", "outlet_ph_min"]; out = []
    for g, f, h in keys:
        part = [r for r in rows if (r["group"], r["fault"], r["helper"]) == (g, f, h)]; alarms = []
        for r in part:
            if r["alarm"] and r["alarm"] not in alarms: alarms.append(r["alarm"])
        late = [float(r["alarm_h"]) for r in part if r["alarm"]]
        out.append(dict(group=g, fault=f, helper=h, runs=len(part), runs_with_alarm=len(late), latest_alarm_h=max(late, default=""), runs_stopped=sum(int(r["stopped_at_end"]) for r in part), alarms="; ".join(alarms), **{k: max(float(r[k]) for r in part) for k in hi}, **{k: min(float(r[k]) for r in part) for k in lo}))
    return out


def save(path, rows):
    with path.open("w", newline="") as f: w = csv.DictWriter(f, rows[0], lineterminator="\n"); w.writeheader(); w.writerows(rows)
    print(len(rows), "rows in", path.name)


def sums():
    for to in (5.0, 4.0, 3.0): print(f"1 N acid that brings a loop from pH 5.8 to {to}: {acid_ml(to):.0f} mL in 43 L, {acid_ml(to, SMALLEST):.0f} mL in 21 L; of 10 N acid {acid_ml(to, SMALLEST, normal=10):.1f} mL")
    print(f"pH up that brings 43 L to pH 7.0: {base_ml(7.0):.0f} mL; the whole 1 L bottle is {1000 / LOOP:.0f} meq/L")
    for l in (20.0, 12.0): e, x, s = extra_a(l); print(f"{l:.0f} L delivery: {e:.0f} mL of each stock; the scale check lets {100 * x:.0f}% too much A pass, {100 * s:.0f}% more strength in all")
    print(f"outlet stop, 1.5 s at 7.5 L/min: {7.5 / 60 * 1.5:.2f} L gets through"); print(f"longest pump run before the hardware timer, 217 s: {217 * 5} mL of A, B or C, {217} mL of acid or EC")


if __name__ == "__main__":
    sums()
    if "--sums" in sys.argv: sys.exit()
    if len(sys.argv) > 1:
        a = sys.argv[1:]; k = a.index("--hard") if "--hard" in a else len(a); normal, hard = [Path(x).read_text() for x in a[:k]], [Path(x).read_text() for x in a[k + 1:]]
    else:
        ndm = os.environ["NDM"]; exe = Path(tempfile.mkdtemp()) / "faults"
        subprocess.run(["g++", "-std=gnu++11", "-O2", "-w", f"-I{ndm}/core", f"-I{ndm}/sim", f"-I{HERE.parent.parent}/garden/level_unit", str(HERE / "dosing_faults.cpp"), "-o", str(exe), "-pthread"], check=True)
        run = lambda *a: subprocess.run([str(exe), *a], capture_output=True, text=True, check=True).stdout
        normal = [run()]; hard = [run(f, "3", "110", "94", "2,2.5,3") for f in ("no fault", "wrong reading", "driver shorted", "stuck off", "pH up bottle, counted")]
    rows = reduce(merge(normal)); save(OUT, rows)
    if hard: raw = merge(hard); save(HARD, [dict(alk_meq_l=w, **r) for w in ("2.0", "2.5", "3.0") for r in reduce([x for x in raw if x["alk_meq_l"] == w])])
