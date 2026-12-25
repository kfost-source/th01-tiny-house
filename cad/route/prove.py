# SPDX-License-Identifier: GPL-3.0-or-later
"""Plant faults in real files and show that the checks catch each one. Load the toolset, then:  python cad/route/prove.py
Every case must FAIL for the reason named beside it; the untouched build must PASS. Writes cad/parity/test-rig/faults.csv."""
import csv, json, sys
from concurrent.futures import ThreadPoolExecutor
import build, check, spec
import plan as PL
OUT = spec.ROOT / "_scratch/cad/prove"
# fault in the saved .blend file -> the check that must speak up
BLEND = {"renamed": "missing or renamed", "missing": "missing or renamed", "duplicated": "extra, duplicated", "scaled 0.3%": "box, mm", "open mesh": "one closed solid", "moved 1 mm": "surface points", "extra piece": "closed pieces", "hole moved, marker right": "surface points", "wrong assembly": "in its assembly", "mirrored": "one closed solid", "wrong mass": "mass stored", "wrong units": "overall box"}
# the same model built with a planted change; its files are then set beside the correct FreeCAD master
VARIANT = {"hole moved 1 mm": (dict(hole_shift=1.0), "interface point"), "brackets sunk 0.5 mm into the wall": (dict(dent=0.5), "clash"), "box in the way of the flap only while it opens": (dict(crate=180), "clash")}
# planted in the plan file of the made-up body, all in one build: what overlaps -> the change
HOUSE = {("INT-LNG-9001", "SHL-WHL"): lambda b: b["bench"]["boxes"][0].__setitem__(0, 1650), ("INT-LNG-9001", "WAT-HOT-9001"): lambda b: b["heater in the bench"].pop("inside"), ("INT-LNG-9002", "INT-KIT-9001"): lambda b: b["table"]["home"].__setitem__(1, 100),
         ("WAT-FRS-9001", "SHL-WIN"): lambda b: b["tank round the wheel"]["boxes"][0].__setitem__(5, 700)}


def main():
    def make(n, o): W = OUT / n; _, job, P = build.make("test_rig", W / "out", W, **o); build.step(W, P, job); return W, job, P
    with ThreadPoolExecutor(2) as ex: made = [f.result() for f in [ex.submit(make, n.replace(" ", "_"), o) for n, o in [("good", {}), *((k, v[0]) for k, v in VARIANT.items())]]]
    W, job, P = made[0]; read = build.read; fc = read(W / "fc.json"); build.blender(W, P["BL"]); hole = made[1][0]; build.blender(hole, made[1][2]["BL"])
    safe = lambda f: f.replace(" ", "_").replace("%", ""); blend = lambda f: build.blender(W, W / f"out/blender/{safe(f)}.blend", f, W / f"bl_{safe(f)}.json")
    with ThreadPoolExecutor(2) as ex: list(ex.map(blend, BLEND))
    cases = [("untouched, STEP", None, check.compare(job, fc, read(W / "step.json"), "cad")), ("untouched, Blender", None, check.compare(job, fc, read(W / "bl.json"), "mesh")), ("untouched, clashes", None, check.clash_rows(job, fc))]
    cases += [(f"Blender: {f}", w, check.compare(job, fc, read(W / f"bl_{safe(f)}.json"), "mesh")) for f, w in BLEND.items()]
    for leg, kind in (("step", "cad"), ("bl", "mesh")):
        x = read(hole / f"{leg}.json"); cases.append((f"{leg}: old file, bracket hole 1 mm off", "same parameters", check.compare(job, fc, x, kind))); cases.append((f"{leg}: same, with the old-file mark forged", "interface point" if kind == "cad" else "surface points", check.compare(job, fc, {**x, "job": job["id"]}, kind)))
    for (n, (_, w)), (F, j, _) in list(zip(VARIANT.items(), made[1:]))[1:]: cases.append((f"clash: {n}", w, check.clash_rows(j, read(F / "fc.json"))))
    pl = PL.load("dummy-step"); by = {q["name"]: q for q in pl["blocks"]}; [change(by) for change in HOUSE.values()]; by["tank round the wheel"]["boxes"][0][2] = -60; W2 = OUT / "house"; _, j, _ = build.make("house", W2 / "out", W2, plan=pl); hits = check.clash_rows(j, read(W2 / "fc.json"))
    cases += [(f"plan file: {a} overlaps {b}", "clash", [x for x in hits if a in x[1] and b in x[1]]) for a, b in HOUSE]
    lost = {**job, "parts": job["parts"][:-1]}; f = OUT / "list.csv"; spec.save_list(job, f); cases.append(("part left out of the script", "parts list", [("parts list", d, 1, 0, False) for d in spec.list_differences(lost, f)]))
    gone = {**fc, "clashes": [c for c in fc["clashes"] if "9004-A#2" not in c["a"] + c["b"]]}; cases.append(("planned screw misses the foam (edited result)", "planned overlaps", check.clash_rows(job, gone)))
    f = spec.ROOT / "cad/parity/test-rig/faults.csv"; f.parent.mkdir(parents=True, exist_ok=True); bad = 0
    with open(f, "w", newline="", encoding="utf-8") as h:
        w = csv.writer(h, lineterminator="\n"); w.writerow(("case", "verdict of the check", "caught by", "as it should be"))
        for n, want, rows in cases:
            hit = [r for r in rows if not r[4]]; ok = not hit if want is None else any(want in r[0] for r in hit); bad += not ok; first = next((r for r in hit if want and want in r[0]), hit[0] if hit else None)
            line = (n, "FAIL" if hit else "PASS", f"{first[0]}: {first[1]} {first[2]:.4g}, limit {first[3]:g}" if first else "", "yes" if ok else "NO"); w.writerow(line); print(" | ".join(line))
    print(f"{len(cases)} cases, {bad} not as they should be"); sys.exit(bool(bad))


if __name__ == "__main__": main()
