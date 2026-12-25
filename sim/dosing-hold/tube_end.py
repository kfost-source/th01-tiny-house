# SPDX-License-Identifier: GPL-3.0-or-later
"""Open end of a base tube of the dosing machine with a steel tongue in it: stress in the tube's wall for three shapes of tongue.
python sim/dosing-hold/tube_end.py          writes results.csv; needs CalculiX (ccx), about a minute

Shell model, linear, 100 mm of tube held at its far end; the wheels' screw sleeves 24 mm behind the end are left out (cautious). The tongue is only its pressure, spread evenly on its contact strips; real contact is worse where the tongue tilts.
"""
import csv, os, shutil, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
WIDE, HIGH, T = 25, 40, 2                 # mm, tube; T ASSUMED from the tube's weight in the machine's model (garden/dosing_base.py)
INTO, LONG = 20, 100                      # mm that a tongue reaches in; tube modelled
E, NU, YIELD = 193000.0, 0.29, 205.0      # stainless 304, book values, ASSUMED: the machine's papers do not name the tube's strength here
LOADS = {"one of four tongues, 3 g": 982.0, "one tongue out": 1310.0, "only two of four carry": 1965.0}      # N, factor 1.5 in it, garden/dosing_base.py (gate3/garden-lamps 214ad29)
SIDE = 1232.0 / 4                         # N on one tongue, sideways, all four carry


def mesh(size):
    """Midline of the tube, S8R elements of about `size` mm. Returns nodes, elements and for each element its wall, place across the wall and along the tube, sizes."""
    w, h = WIDE - T, HIGH - T; walls = [("top", w), ("right", h), ("bottom", w), ("left", h)]; corner = [(0, h), (w, h), (w, 0), (0, 0)]; ring, info = [], []
    for (name, l), a, b in zip(walls, corner, corner[1:] + corner[:1]):
        n = round(l / size)
        for i in range(n):
            info.append((name, (i + .5) * l / n, l / n)); ring += [np.add(np.multiply(a, 1 - k), np.multiply(b, k)) for k in (i / n, (i + .5) / n)]
    m = len(ring); nl = round(LONG / size); node, xyz = {}, []
    def at(j, i):
        i %= m
        if (j, i) not in node: node[j, i] = len(xyz) + 1; xyz.append((j * LONG / nl / 2, *ring[i]))
        return node[j, i]
    el, where = [], []
    for j in range(nl):
        for c, (name, s, ds) in enumerate(info):
            a, b, i, k = 2 * j, 2 * j + 2, 2 * c, 2 * c + 2; el.append([at(a, i), at(a, k), at(b, k), at(b, i), at(a, i + 1), at(a + 1, k), at(b, i + 1), at(a + 1, i)]); where.append((name, s, (j + .5) * LONG / nl, ds * LONG / nl))
    return np.array(xyz), el, where


def patch(where, shape):
    """Elements that a tongue presses. s runs across the midline; the clear width inside the tube starts T / 2 further in."""
    wall, lands = shape; return [i for i, (n, s, x, _) in enumerate(where) if n == wall and x < INTO and any(a <= s - T / 2 <= b for a, b in lands)]


IN, UP = WIDE - 2 * T, HIGH - 2 * T
SHAPES = {"presses only the middle 5 mm": ("top", [(IN / 2 - 2.5, IN / 2 + 2.5)]), "flat, over the whole width": ("top", [(0, IN)]), "two lands of 4 mm beside the side walls": ("top", [(0, 4), (IN - 4, IN)]), "two lands of 3 mm beside the side walls": ("top", [(0, 3), (IN - 3, IN)]),
          "sideways: flat on the side wall's whole height": ("right", [(0, UP)]), "sideways: lands of 8 mm at the side wall's ends": ("right", [(0, 8), (UP - 8, UP)])}


def solve(shape, size, force=1000.0):
    """Largest von Mises stress on the wall's faces in N/mm2 and the largest movement in mm."""
    xyz, el, where = mesh(size); hit = patch(where, shape); p = force / sum(where[i][3] for i in hit); end = [i + 1 for i, q in enumerate(xyz) if q[0] > LONG - 1e-6]; w, h = WIDE - T, HIGH - T
    mid = np.array([w / 2, h / 2]); n1 = np.cross(xyz[el[hit[0]][1] - 1] - xyz[el[hit[0]][0] - 1], xyz[el[hit[0]][3] - 1] - xyz[el[hit[0]][0] - 1]); out = np.dot(n1[1:], xyz[el[hit[0]][0] - 1][1:] - mid) > 0; sign = 1 if out else -1      # pressure pushes from the inside outwards; positive P acts along the element's normal
    t = ["*NODE, NSET=ALL"] + [f"{i + 1},{a:.6f},{b:.6f},{c:.6f}" for i, (a, b, c) in enumerate(xyz)] + ["*ELEMENT, TYPE=S8R, ELSET=TUBE"] + [f"{i + 1}," + ",".join(map(str, e)) for i, e in enumerate(el)]
    t += ["*NSET, NSET=END"] + [f"{i}," for i in end] + ["*ELSET, ELSET=HIT"] + [f"{i + 1}," for i in hit] + ["*MATERIAL, NAME=S", "*ELASTIC", f"{E},{NU}", "*SHELL SECTION, ELSET=TUBE, MATERIAL=S", f"{T}", "*STEP", "*STATIC", "*BOUNDARY", "END,1,6", "*DLOAD", f"HIT,P,{sign * p}", "*EL PRINT, ELSET=TUBE", "S", "*NODE PRINT, NSET=ALL", "U", "*NODE PRINT, NSET=END, TOTALS=ONLY", "RF", "*END STEP"]
    d = Path(tempfile.mkdtemp(prefix="tongue_")); (d / "p.inp").write_text("\n".join(t) + "\n"); ccx = shutil.which("ccx")
    if not ccx: raise SystemExit("no CalculiX: load the toolset first")
    env = dict(os.environ, OMP_NUM_THREADS="2"); env["PATH"] = str(Path(ccx).parent.parent / "mingw-w64" / "bin") + ";" + env["PATH"]; r = subprocess.run([ccx, "-i", "p"], cwd=d, env=env, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    S, U, F, now = {}, [], None, ""
    for l in (d / "p.dat").read_text().splitlines():
        q = l.split()
        if not q: continue
        if q[0] in ("stresses", "displacements", "forces", "total"): now = q[0]; continue
        if now == "stresses": S[int(q[0]), int(q[1])] = [float(v) for v in q[2:8]]
        elif now == "displacements": U.append([float(v) for v in q[1:4]])
        elif now == "total": F = [float(v) for v in q[:3]]
    if F is None: raise SystemExit(f"no force at the held end in {d}\n{r.stdout[-900:]}")
    shutil.rmtree(d); got = float(np.linalg.norm(F))
    if abs(got - force) > .01 * force: raise SystemExit(f"the held end feels {got:.0f} N, the tongue presses with {force:.0f} N\n{r.stdout[-600:]}")
    worst = 0.0
    for i in range(1, len(el) + 1):
        for k in range(1, 5):
            a, b = np.array(S[i, k]), np.array(S[i, k + 4]); m, d2 = (a + b) / 2, (b - a) / 2 * 3 ** .5      # from the two points inside the wall to its faces
            for s in (m - d2, m + d2): worst = max(worst, float(np.sqrt(.5 * ((s[0] - s[1]) ** 2 + (s[1] - s[2]) ** 2 + (s[2] - s[0]) ** 2) + 3 * (s[3] ** 2 + s[4] ** 2 + s[5] ** 2))))
    return worst, float(np.abs(U).max())


def hand(force):
    """Strip of the top wall, INTO long, pressed in its middle, half held at the side walls: the sum of garden/dosing_base.py."""
    return force * IN / 8 / (INTO * T ** 2 / 6)


if __name__ == "__main__":
    rows = [("tongue", "load", "N", "element mm", "stress N/mm2", "times to yield", "moves mm")]
    for n, shape in SHAPES.items():
        for size in (2.0, 1.0):
            s, u = solve(shape, size)
            for l, f in ({"sideways, four carry": SIDE} if n.startswith("sideways") else LOADS).items(): rows.append((n, l, round(f), size, round(s * f / 1000), round(YIELD / (s * f / 1000), 1), round(u * f / 1000, 3)))
    for l, f in LOADS.items(): rows.append(("hand sum, middle only", l, round(f), "", round(hand(f)), round(YIELD / hand(f), 1), ""))
    with open(HERE / "results.csv", "w", newline="", encoding="utf-8") as f: csv.writer(f, lineterminator="\n").writerows(rows)
    for r in rows: print(*r, sep=" | ")
