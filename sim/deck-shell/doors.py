# SPDX-License-Identifier: GPL-3.0-or-later
"""Shorter gooseneck with the larger front door (906 x 2,050 mm) and the rear glass door (760 x 1,930): corners, twist stiffness, hinge loads at 3 g, and how much twist really runs through the shell and the rail glue in every road case. SIMULATED.
Run: python sim/deck-shell/doors.py [mesh in mm]"""
import sys
import numpy as np
import shell_house as H
h = float(next((a for a in sys.argv[1:] if a.isdigit()), 90)); H.use("short"); O, Q, P = H.C["openings"], H.C["patches"], H.P
for q in ("deck", "wall_foot"): P[q] += 86
H.F["neck"]["z"] += 86; H.F["riser"]["z"] = [H.F["riser"]["z"][0], H.F["riser"]["z"][1] + 86]; H.C["ball_z"] += 86      # neck and raised floor 86 mm higher, 2026-12-25
O["rear window"] = ["rear", 690, 1450, 0, 1930]; O["door"] = ["far", 889, 1795, 0, 2050]
Q["door"], Q["rear window"] = ["rear top"], ["front top", "rear top"]
for tag, _ in (("both doors, 2 mm more glass fibre at the front door's rear top corner and the rear door's two top corners", ["garden window"]), ("the same, 1,000 mm high beside the rear door", ["garden window"])):
    H.C["tall_patches"] = {"rear window": 1000 if "1,000" in tag else 400}; k = H.lean(); print(f"\n{tag}: {H.added_weight(**k)['patches_and_foam_kg']:.1f} kg in all; twist stiffness", {a: round(v["Gt_N_per_mm"]) for a, v in H.shell_stiffness(h, **k).items()}, flush=True)
    out, _ = H.study(h, tag, parkedtoo=True, say=lambda *a: None, slots=True, **k); print("  " + "; ".join(f"{a} {b} {v[0]:.2f} ({v[1]})" for (a, b), v in sorted(out.items(), key=lambda q: q[1][0]) if b != "glue" and (v[0] < 2.2 or "door" in a or "rear window" in a)), flush=True)
k = H.lean(); m = H.build(h, slots=True, **k); print("\ntwist through the shell and rail glue, road cases, glue whole")
for n, (f, l) in H.cases(m)[0].items():
    u = m.solve(f, l); R = H.judge(m, u); print(f"  {n}: twist kNm " + ", ".join(f"{x / 1e3:.1f} m {H.shell_twist(m, u, x)[0]:.1f}" for x in (500, 1500, 3000, 4500, 6500)) + "; rail glue " + ", ".join(f"{v[0]:.2f}" for (a, b), v in R.items() if b == "glue" and a.startswith("rail")), flush=True)
for name, (w, a, b, c, d), kg in (("rear glass door", O["rear window"], 43), ("front door", O["door"], 31)):
    W, V = b - a, d - c; Hz = kg * H.G9 * (W / 2) / (V * .8)       # hinges at a tenth from each end
    print(f"{name}, {kg} kg, hinges on one side: at 3 g down {3 * kg * H.G9 / 1e3:.2f} kN on the hinge edge and {3 * Hz / 1e3:.2f} kN pull at the top hinge in the wall's plane; 0.5 g sideways {.5 * kg * H.G9 / 2 / 1e3:.2f} kN out of the wall a hinge", flush=True)
