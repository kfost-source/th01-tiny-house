# SPDX-License-Identifier: GPL-3.0-or-later
"""Machine's base tube with a tongue in it, pressed up or down and sideways at once, with the holes and sleeves of the caster screws.      python sim/dosing-hold/tube_pair.py 1.5 [open]          writes tube_pair.csv; needs CalculiX and gmsh; run frame.py first

Shell model, 160 mm of tube held at its far end. The two sleeves (14 mm, 30.5 and 74.5 mm from the end; SOURCED: the machine's v3_model.py) join upper and lower wall; "open" leaves them out and keeps the holes. Each piece of the tongue's length presses once with 1,000 N, and the stresses are added point by point with the forces of every row in tongue_ways.csv.
Two results: the wall, and the wall less 2 mm round the sleeves, where a sharp corner of the model gives a stress that grows with every finer mesh. The weld between sleeve and tube is not judged. SIMULATED, linear, book yield (ASSUMED; the machine's papers say 304 in one place and 316 in another, both 205).
"""
import csv, itertools, os, shutil, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
from tube_end import E, HERE, HIGH, IN, NU, T, UP, WIDE, YIELD
from frame import D, MOUTH, SIDES, STEPS
LONG, HOLES, R = 160, (30.5, 74.5), 7.0; w, h = WIDE - T, HIGH - T; g = D["tongue"]; GAP = (IN - g["across"]) / 2; NEAR = 95


def lands():
    """[(wall, place across the wall, from, to)] in the order of tongue_ways.csv."""
    p, c, a = g["plate"], g["chamfer"], [g["free"] + v for v in (0, *itertools.accumulate(STEPS))]; o = T / 2; up = [(GAP + c + o, GAP + p + o), (IN - GAP - p + o, IN - GAP - c + o)]; q = (UP - g["high"]) / 2 + c + o; side = [(q, q + g["side"]), (h - q - g["side"], h - q)]
    return [("top", up, a[k], a[k + 1]) for k in range(6)] + [("right", side, *MOUTH)] + [("right", side, a[k], a[k + 1]) for k in range(6)]


def mesh(size, sleeves=True):
    import gmsh
    gmsh.initialize(); gmsh.option.setNumber("General.Terminal", 0); gmsh.option.setNumber("General.NumThreads", 2); o = gmsh.model.occ
    walls = []
    for z in (0, h):
        s = o.addRectangle(0, 0, z, LONG, w); cut = [(2, o.addDisk(x, w / 2, z, R, R)) for x in HOLES]; walls += o.cut([(2, s)], cut)[0]
    for y in (0, w):
        s = o.addRectangle(0, 0, 0, LONG, h); o.rotate([(2, s)], 0, 0, 0, 1, 0, 0, np.pi / 2); o.translate([(2, s)], 0, y, 0); walls.append((2, s))
    tools = []
    for wall, L, a, b in lands():
        for p, q in L:
            if wall == "top": s = o.addRectangle(a, p, h, b - a, q - p); d = o.cut([(2, s)], [(2, o.addDisk(x, w / 2, h, R, R)) for x in HOLES])[0]; tools += d
            else: s = o.addRectangle(a, p, 0, b - a, q - p); o.rotate([(2, s)], 0, 0, 0, 1, 0, 0, np.pi / 2); o.translate([(2, s)], 0, w, 0); tools.append((2, s))
    if sleeves:
        for x in HOLES: c = o.addCircle(x, w / 2, 0, R); tools += [q for q in o.extrude([(1, c)], 0, 0, h) if q[0] == 2]
    o.fragment(walls, tools); o.synchronize(); f = gmsh.model.mesh.field; k = f.add("Box"); [f.setNumber(k, n, v) for n, v in dict(VIn=size, VOut=5, XMin=-1, XMax=NEAR, YMin=-1, YMax=w + 1, ZMin=-1, ZMax=h + 1, Thickness=40).items()]; f.setAsBackgroundMesh(k)
    for n in ("MeshSizeExtendFromBoundary", "MeshSizeFromPoints", "MeshSizeFromCurvature"): gmsh.option.setNumber("Mesh." + n, 0)
    gmsh.model.mesh.generate(2); gmsh.model.mesh.setOrder(2); t, x, _ = gmsh.model.mesh.getNodes(); at = dict(zip(t.tolist(), range(len(t)))); xyz = np.array(x).reshape(-1, 3); _, n = gmsh.model.mesh.getElementsByType(9); el = np.array([at[i] for i in n.tolist()]).reshape(-1, 6); gmsh.finalize()
    used, back = np.unique(el, return_inverse=True); return xyz[used], back.reshape(-1, 6)


def solve(size, sleeves):
    xyz, el = mesh(size, sleeves); c = xyz[el[:, :3]].mean(1); n = np.cross(xyz[el[:, 1]] - xyz[el[:, 0]], xyz[el[:, 2]] - xyz[el[:, 0]]); area = np.linalg.norm(n, axis=1) / 2; e_ = 1e-6; P = lambda k, v: abs(xyz[el][:, :, k] - v).max(1) < e_
    wall = dict(top=P(2, h), bottom=P(2, 0), right=P(1, w), left=P(1, 0)); tube = wall["top"] | wall["bottom"] | wall["right"] | wall["left"]; hits = []
    for name, L, a, b in lands():
        s = c[:, 1] if name == "top" else c[:, 2]; hits.append(wall[name] & (c[:, 0] > a) & (c[:, 0] < b) & np.any([(s > p) & (s < q) for p, q in L], 0))
    rows = lambda I: [",".join(str(i + 1) for i in I[k:k + 8]) + "," for k in range(0, len(I), 8)]
    t = ["*NODE, NSET=ALL"] + [f"{i + 1},{a:.6f},{b:.6f},{q:.6f}" for i, (a, b, q) in enumerate(xyz)]
    for name, I in (("TUBE", tube), ("SLEEVE", ~tube)):
        if I.any(): t += [f"*ELEMENT, TYPE=S6, ELSET={name}"] + [f"{i + 1}," + ",".join(str(k + 1) for k in el[i]) for i in np.nonzero(I)[0]]
    t += ["*NSET, NSET=END"] + rows(np.nonzero(xyz[:, 0] > LONG - e_)[0]) + ["*MATERIAL, NAME=S", "*ELASTIC", f"{E},{NU}", "*SHELL SECTION, ELSET=TUBE, MATERIAL=S", f"{T}"] + (["*SHELL SECTION, ELSET=SLEEVE, MATERIAL=S", "3.1"] if (~tube).any() else []) + ["*BOUNDARY", "END,1,6"]
    out = dict(top=np.array([0, 0, 1.]), right=np.array([0, 1., 0]))
    for (name, *_), I in zip(lands(), hits): p = 1000 / area[I].sum(); t += ["*STEP", "*STATIC", "*DLOAD, OP=NEW"] + [f"{i + 1},P,{p if n[i] @ out[name] > 0 else -p:.8g}" for i in np.nonzero(I)[0]] + ["*EL PRINT, ELSET=TUBE", "S", "*NODE PRINT, NSET=END, TOTALS=ONLY", "RF", "*END STEP"]
    d = Path(tempfile.mkdtemp(prefix="tongue_")); (d / "p.inp").write_text("\n".join(t) + "\n"); ccx = shutil.which("ccx")
    if not ccx: raise SystemExit("no CalculiX: load the toolset first")
    env = dict(os.environ, OMP_NUM_THREADS="4"); env["PATH"] = str(Path(ccx).parent.parent / "mingw-w64" / "bin") + ";" + env["PATH"]; r = subprocess.run([ccx, "-i", "p"], cwd=d, env=env, capture_output=True, text=True, stdin=subprocess.DEVNULL); U, F, now = [], [], ""
    for l in open(d / "p.dat"):
        q = l.split()
        if not q: continue
        if q[0] in ("stresses", "total", "forces"):
            if q[0] == "stresses": U.append({})
            now = q[0]
        elif now == "stresses": U[-1].setdefault(int(q[0]) - 1, []).append(q[2:8])
        elif now == "total": F.append(np.linalg.norm([float(v) for v in q[:3]])); now = ""
    shutil.rmtree(d); assert len(U) == len(F) == len(hits) and all(abs(f - 1000) < 10 for f in F), (len(U), F, r.stdout[-800:])
    I = np.nonzero(tube)[0]; S = np.array([[u[i] for i in I] for u in U], "f8"); k = S.shape[2] // 3; a, b = S[:, :, :k], S[:, :, -k:]; m, q = (a + b) / 2, (b - a) / 2 / .6 ** .5
    rim = np.min([np.hypot(c[I, 0] - x, c[I, 1] - w / 2) for x in HOLES], 0); flat = wall["top"][I] | wall["bottom"][I]; return np.stack([m - q, m + q], 3), ~(flat & (rim < R + 2)), c[I], len(el)


def mises(s): return np.sqrt(.5 * ((s[..., 0] - s[..., 1]) ** 2 + (s[..., 1] - s[..., 2]) ** 2 + (s[..., 2] - s[..., 0]) ** 2) + 3 * (s[..., 3:] ** 2).sum(-1))


if __name__ == "__main__":
    ways = [([float(v) for v in r[:13]], r[13], r[14]) for r in list(csv.reader(open(HERE / "tongue_ways.csv", encoding="utf-8")))[1:]]; size = float(sys.argv[1]) if len(sys.argv) > 1 else 1.5; sleeves = "open" not in sys.argv
    U, far, c, n = solve(size, sleeves); got = []
    for v, l, o in ways:
        s = mises(np.tensordot(np.array(v) / 1000, U, 1)).max((1, 2)); i = np.where(far, s, 0).argmax(); got.append((s[i], s.max(), l, o, tuple(c[i].round(1).tolist()), v))
    print(n, "elements; alone, N/mm2 per 1,000 N, less the rims:", [round(float(mises(u).max((1, 2))[far].max())) for u in U])
    A = max(got, key=lambda q: q[0]); B = max((q for q in got if q[3] == "all in place"), key=lambda q: q[0]); C = max(got, key=lambda q: q[1]); print("worst way", A)
    head = ["element mm", "caster sleeves", "case", "stress N/mm2", "of yield", "with the rims of the holes", "load", "open or lost"]; k = "welded in" if sleeves else "left out"; rows = [[str(size), k, m, str(round(q[0])), f"{q[0] / YIELD:.0%}", str(round(q[1])), q[2], q[3]] for m, q in (("worst", A), ("worst with the rims", C), ("everything in place", B))]
    f = HERE / "tube_pair.csv"; old = [r for r in csv.reader(open(f, encoding="utf-8"))] if f.exists() else [head]; old = [r for r in old[1:] if r[:2] != [str(size), k]] if old[0] == head else []
    with open(f, "w", newline="", encoding="utf-8") as F: csv.writer(F, lineterminator="\n").writerows([head] + sorted(old + rows))
    for r in rows: print(*r, sep=" | ")
