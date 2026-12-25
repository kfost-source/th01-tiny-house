# SPDX-License-Identifier: GPL-3.0-or-later
"""The whole shell with a softer skin than the 18 GPa assumed, because skins with a published fire class have 5 to 11 GPa. Strength kept at 150 MPa. SIMULATED, 100 mm mesh.
Run: python sim/deck-shell/soft_skin.py"""
import shell_house as H

if __name__ == "__main__":
    H.use("short"); skin = H.C["skin"]
    for E in (18000, 15000, 11000):
        skin["E"] = E; t = H.shell_stiffness(100, slots=True, **H.lean()); print("skin", E, "MPa; twist stiffness N/mm,", {a: round(float(q["Gt_N_per_mm"])) for a, q in t.items()}, flush=True)
        for tag, kw in (("glue whole", {}), ("all glue gone", {"fail": H.ALL_GLUE})):
            R, info = H.study(100, tag, parkedtoo=True, say=lambda *a: None, slots=True, **H.lean(), **kw); print(f"  {tag}: " + "; ".join(f"{a} {b} {v[0]:.2f} ({v[1]})" for (a, b), v in sorted(R.items(), key=lambda q: q[1][0])[:14]), flush=True)
