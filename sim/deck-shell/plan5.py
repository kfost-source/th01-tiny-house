# SPDX-License-Identifier: GPL-3.0-or-later
"""Floor plan 5 with the battery under the floor on frame version 1 (bodies.yaml: plan5, frame1): every road and wind load again, the skin at 18 and 11 GPa, glue whole and gone, and what the hood opening costs. SIMULATED.
Run: python sim/deck-shell/plan5.py [loads | hood | hatch | fine | gone | whole] [processes]"""
import sys
from multiprocessing import Pool
import shell_house as H

OLD = {"kg": 361, "x": [6440, 7050]}; ROAD = ("3 g on the road", "0.5 g sideways", "0.5 g sideways and braking 0.4 g", "all of SAF-08 at 60%", "0.5 g rearward", "braking 0.8 g")
RECT = [360, 860, 2075, 2295]          # hood: 500 x 220 flap
hole = lambda x, z, d=280: [x - d / 2, x + d / 2, z - d / 2, z + d / 2]; UP = hole(610, 2185)
LOADS = {"18 GPa, glue whole": {}, "18 GPa, all glue gone": dict(gone=True), "11 GPa, glue whole": dict(E=11000), "11 GPa, all glue gone": dict(E=11000, gone=True),
         "18 GPa, glue whole, battery as before: 361 kg at the rear, 17.3% on the hitch": dict(battery=OLD, share=.173), "18 GPa, glue whole, 22.2% on the hitch": dict(share=.222), "18 GPa, all glue gone, 22.2% on the hitch": dict(share=.222, gone=True)}
HOOD = {"no hood opening": dict(hood=None), "wide flap's opening, nothing added": dict(hood=RECT), "wide flap's opening, 4 mm, 600 wide, all its corners and the door's front top": dict(hood=RECT, corners="all", add={"hood": 4., "door": 4.}, size={"hood": 600}, door=["front top", "rear top"]),
        "opening as drawn in frozen plan 5, x 508 to 860, z 2,075 to 2,400, nothing added": dict(hood=[508, 860, 2075, 2400]), "round 280 at the plan's height, nothing added": dict(hood=UP, round=True), "round 280 at the plan's height, 4 mm round it, 600 x 500": dict(hood=UP, round=True, ring=(600, 500, 4))}
LF = "power bay, front low"
HATCH = {"hatch corners as before, 400, 2 mm": dict(hood=None), "front low corner 600, 2 mm": dict(hood=None, size={LF: 600}), "front low corner 600, 4 mm": dict(hood=None, size={LF: 600}, add={LF: 4.}), "front low corner 400, 4 mm": dict(hood=None, add={LF: 4.}),
         "door corner 400 x 400, 2 mm": dict(size={"door": 400}), "door corner without a patch": dict(door=[]), "11 GPa, door corner 600 x 600, 2 mm": dict(E=11000), "11 GPa, door corner 400 x 400, 2 mm": dict(E=11000, size={"door": 400})}
FINE = {"80 mm mesh, 18 GPa, all glue gone": dict(h=80, gone=True)}

GONE = {k: v for k, v in LOADS.items() if v.get("gone")}; WHOLE = {k: v for k, v in LOADS.items() if not v.get("gone") and "battery" not in v}


NEAR = HOOD | HATCH          # judged on the door-side wall only, road loads only


def one(job):
    tag, q = job; H.use("short"); H.use("plan5"); H.use("frame1"); C = H.C; O = C["openings"]; h = q.get("h", 100)
    if "E" in q: C["skin"]["E"] = q["E"]
    if "battery" in q: C["mass"]["battery"] = q["battery"]
    if "share" in q: C["road"]["hitch_share"][1] = q["share"]
    if "hood" in q:
        O.pop("hood", None)
        for n in ("hood", "hood2"): O.update({n: ["far", *q[n]]} if q.get(n) else {})
    if q.get("round"): C["round_holes"] = ["hood", "hood2"]
    C.setdefault("patch_size", {}).update(q.get("size", {})); C.setdefault("patch_add", {}).update(q.get("add", {}))
    if q.get("corners"): C["patches"]["hood"] = q["corners"]
    if "door" in q: C["patches"]["door"] = q["door"]
    k = H.lean()
    if q.get("ring"): ex = k["extra"]; w, a, b, c, d = H.openings()["hood"]; k["extra"] = lambda w, s, t: (q["ring"][2],) * 2 if w == "far" and abs(s - (a + b) / 2) < q["ring"][0] / 2 and abs(t - (c + d) / 2) < q["ring"][1] / 2 else ex(w, s, t)
    twist = H.shell_stiffness(h, slots=True, **k)["lower part"]["Gt_N_per_mm"]; R, info = H.study(h, tag, which=ROAD if tag in NEAR else None, parkedtoo=tag not in NEAR, say=lambda *a: None, slots=True, fail=H.ALL_GLUE if q.get("gone") else (), **k)
    kg = H.added_weight(h, **k)["patches_and_foam_kg"]; near = lambda a: a.startswith("far") if tag in NEAR else True
    rows = sorted(((a, b, v) for (a, b), v in R.items() if near(a) and not (b == "glue" and v[0] > 4)), key=lambda r: r[2][0])[:7 if tag in NEAR else 16]
    return f"{tag}: twist stiffness {twist:.0f} N/mm, patches and foam {kg:.1f} kg, neck corner at 3 g {info['3 g on the road']['neck corner']:.1f} kNm a side\n" + "\n".join(f"    {a:34} {b:14} {v[0]:5.2f}  {v[1]}, at {v[2]}" for a, b, v in rows)


if __name__ == "__main__":
    jobs = {"loads": LOADS, "hood": HOOD, "hatch": HATCH, "fine": FINE, "gone": GONE, "whole": WHOLE}[next((a for a in sys.argv[1:] if a in ("loads", "hood", "hatch", "fine", "gone", "whole")), "loads")]
    # a fresh process for every job, because use() changes the inputs in place
    with Pool(int(next((a for a in sys.argv[1:] if a.isdigit()), 3)), maxtasksperchild=1) as p:
        for r in p.imap(one, jobs.items(), chunksize=1): print(r, flush=True)
