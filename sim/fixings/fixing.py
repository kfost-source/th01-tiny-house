# SPDX-License-Identifier: GPL-3.0-or-later
"""One standard fixing for walls, floor and roof: an aluminium plate with threaded bushes, glued between inner skin and foam. How hard may it be pulled? SIMULATED with CalculiX as a round plate of the same area in a round panel held at its rim, everything glued, straight-line material; hand sum beside it.
Allowed: 1/2 of the foam's sheet strength in pull and shear, 1/2 of the skin's 150 MPa, plate at 1/1.5 of yield. Foam in pull taken as in crushing. Needs a pull test.
Run: python sim/fixings/fixing.py"""
import math
import os
import shutil
import subprocess
import tempfile
from pathlib import Path
import numpy as np
CCX = shutil.which("ccx"); ENV = dict(os.environ, OMP_NUM_THREADS="2", PATH=str(Path(CCX or "ccx").parent.parent / "mingw-w64" / "bin") + ";" + os.environ["PATH"])        # the loader leaves that folder out
FOAM = {"xps": (9.6, .2, .30, .20), "pvc": (45., .35, .50, .46)}      # E, Poisson ASSUMED, crush = pull ASSUMED, shear, MPa: sim/wall-core/README.md
PANEL = {"wall, from inside": (.8, 135, 1.2, "xps"), "wall, from outside": (1.2, 135, .8, "xps"), "floor, from above": (3., 135, 1.2, "xps"), "roof, from inside": (.8, 120, 1.2, "pvc")}


def run(panel, a, b, tp, R=450.):
    """Pull per kN: worst foam pull and shear, skin and plate stress, movement. a, b, tp: plate, mm."""
    ts, c, tb, foam = PANEL[panel]; r0 = math.sqrt(a * b / math.pi); rb = 8.
    r = np.unique(np.concatenate([np.linspace(0, rb, 3), np.linspace(rb, r0, 13), r0 + np.geomspace(1, 60, 14), np.linspace(r0 + 60, R, 22)])); z = np.unique(np.round(np.concatenate([np.linspace(0, tb, 2), tb + np.linspace(0, c - 40, 10), tb + c - tp - np.geomspace(40 - tp, 1.5, 9), [tb + c - tp], np.linspace(tb + c - tp, tb + c, 3), np.linspace(tb + c, tb + c + ts, 3)]), 5))
    rr = np.unique(np.concatenate([r, (r[1:] + r[:-1]) / 2])); zz = np.unique(np.concatenate([z, (z[1:] + z[:-1]) / 2])); N = lambda i, j: 1 + i * len(zz) + j; L = ["*NODE,NSET=ALL"]; used = set(); E = {"PLATE": [], "FOAM": [], "TOP": [], "BOT": []}; e = 0
    for i in range(len(r) - 1):
        for j in range(len(z) - 1):
            e += 1; zm, rm = (z[j] + z[j + 1]) / 2, (r[i] + r[i + 1]) / 2; I, J = 2 * i, 2 * j; n = [N(I, J), N(I + 2, J), N(I + 2, J + 2), N(I, J + 2), N(I + 1, J), N(I + 2, J + 1), N(I + 1, J + 2), N(I, J + 1)]; used |= set(n)
            E["TOP" if zm > tb + c else "BOT" if zm < tb else "PLATE" if zm > tb + c - tp and rm < r0 else "FOAM"].append((e, n, rm, zm))
    L += [f"{N(i, j)},{x:.5f},{y:.5f}" for i, x in enumerate(rr) for j, y in enumerate(zz) if N(i, j) in used]
    mats = {"PLATE": (69000, .33), "FOAM": FOAM[foam][:2], "TOP": (18000, .13), "BOT": (18000, .13)}
    for k, v in E.items(): L += [f"*ELEMENT,TYPE=CAX8R,ELSET={k}"] + [f"{q[0]}," + ",".join(map(str, q[1])) for q in v] + [f"*MATERIAL,NAME=M{k}", "*ELASTIC", f"{mats[k][0]},{mats[k][1]}", f"*SOLID SECTION,ELSET={k},MATERIAL=M{k}"]
    rim = [N(len(rr) - 1, j) for j in range(len(zz)) if N(len(rr) - 1, j) in used]; axis = [N(0, j) for j in range(len(zz)) if N(0, j) in used]; jt = int(np.argmin(abs(zz - (tb + c)))); load = [N(i, jt) for i, x in enumerate(rr) if x <= rb + .01 and N(i, jt) in used]
    L += ["*BOUNDARY"] + [f"{n},2,2" for n in rim] + [f"{n},1,1" for n in axis] + [f"*NSET,NSET=LOAD"] + [f"{n}," for n in load] + ["*EQUATION"] + [x for n in load[1:] for x in ("2", f"{n},2,1,{load[0]},2,-1")] + ["*STEP", "*STATIC", "*CLOAD", f"{load[0]},2,1000", "*NODE PRINT,NSET=LOAD", "U"] + [x for k in E for x in (f"*EL PRINT,ELSET={k}", "S")] + ["*END STEP"]
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
        (Path(d) / "a.inp").write_text("\n".join(L)); p = subprocess.run([CCX, "a"], cwd=d, env=ENV, capture_output=True, text=True); assert (Path(d) / "a.dat").exists(), p.stdout[-900:] + p.stderr[-300:]; t = (Path(d) / "a.dat").read_text()
    out, key = {k: [] for k in E}, None; pos = {q[0]: (k, q[2], q[3]) for k, v in E.items() for q in v}; u = None
    for l in t.splitlines():
        w = l.split()
        if "stresses" in l: key = "s"
        elif "displacements" in l: key = "u"
        elif w and w[0].isdigit():
            if key == "u" and u is None: u = float(w[2])
            if key == "s": out[pos[int(w[0])][0]].append((pos[int(w[0])][1:], [float(x) for x in w[2:8]]))
    keep = lambda k, near=0.: np.array([s for (rm, zm), s in out[k] if rm > near]); f, t_, pl = keep("FOAM"), keep("TOP", 12), keep("PLATE", 12)      # the first 12 mm hold the bush
    vm = lambda s: np.sqrt(.5 * ((s[:, 0] - s[:, 1]) ** 2 + (s[:, 1] - s[:, 2]) ** 2 + (s[:, 2] - s[:, 0]) ** 2) + 3 * (s[:, 3:] ** 2).sum(1))
    return dict(pull=np.percentile(f[:, 1], 99.7), shear=np.percentile(abs(f[:, 3]), 99.7), skin=abs(t_[:, [0, 2]]).max(), plate=vm(pl).max(), move=u, kg=a * b * tp * 2.7e-6)


def allowed(panel, a, b, tp):
    q = run(panel, a, b, tp); f = FOAM[PANEL[panel][3]]; L = {"foam in pull": f[2] / 2 / q["pull"], "foam in shear": f[3] / 2 / q["shear"], "skin": 75 / q["skin"], "plate": 240 / 1.5 / q["plate"]}; k = min(L, key=L.get); return L[k], k, q, a * b * f[2] / 2 / 1000


if __name__ == "__main__":
    for panel, sizes in {"wall, from inside": [(80, 80, 4), (120, 120, 4), (120, 120, 5), (160, 160, 5)], "wall, from outside": [(120, 120, 5), (160, 160, 5), (120, 250, 5)], "floor, from above": [(120, 120, 5), (160, 160, 6), (200, 300, 8), (250, 350, 8), (250, 350, 10)], "roof, from inside": [(80, 80, 4), (120, 120, 4)]}.items():
        for s in sizes: v, k, q, hand = allowed(panel, *s); print(f"{panel}, plate {s[0]} x {s[1]} x {s[2]} mm, {q['kg'] * 1000:.0f} g: {v:.1f} kN allowed ({k}); by hand {hand:.1f}; moves {q['move']:.2f} mm per kN", flush=True)
