# SPDX-License-Identifier: GPL-3.0-or-later
"""A glass door down to the floor in the rear wall instead of the rear window, shorter gooseneck: twist stiffness of the bare shell, stress under the trailer study's twists, and all road and parked cases. SIMULATED.
Run: python sim/deck-shell/rear_door.py [mesh in mm]"""
import sys
import shell_house as H
h = float(next((a for a in sys.argv[1:] if a.isdigit()), 90)); H.use("short"); O, Q = H.C["openings"], H.C["patches"]; win = O["rear window"]
# a door's lower corners are the floor's edge: only the two top corners are inside the wall. The feet of the rails keep their patches.
DOOR = ["rear", 690, 1450, 0, 1930]
for tag, op, pt in (("rear window", win, "all"), ("rear door, plain edge", DOOR, []), ("rear door, top corners strengthened", DOOR, ["front top", "rear top"])):
    O["rear window"], Q["rear window"] = op, pt; k = H.lean(); st = H.shell_stiffness(h, **k); print(f"\n{tag}: patches and foam {H.added_weight(**k)['patches_and_foam_kg']:.1f} kg; twist: " + "; ".join(f"{a} shear stiffness times thickness {v['Gt_N_per_mm']:.0f} N/mm, {v['GJ_Nmm2'] / 1e12:.1f} MN m2" for a, v in st.items()), flush=True)
    for T, part in ((13., "lower"), (5., "raised")):
        R, a, b = H.twisted(h, T, **k); L = [(v[0], n, v[1]) for n, v in R.items()]; print(f"  {T:.0f} kNm through the shell: glue at the neck {1 / a:.1f}, at the rails {1 / b:.1f}; " + "; ".join(f"{n[0]} {n[1]} {v:.1f} at {p}" for v, n, p in sorted(L, key=lambda q: q[0])[:4]), flush=True)
    out, info = H.study(h, tag, parkedtoo=True, say=lambda *a: None, slots=True, **k)
    print("  all cases: moves %.1f mm; " % info["side"]["shift"] + "; ".join(f"{a} {b} {v[0]:.2f} ({v[1]})" for (a, b), v in sorted(out.items(), key=lambda q: q[1][0]) if b != "glue" and (v[0] < 2.3 or a.startswith("rear") and v[0] < 6)), flush=True)
