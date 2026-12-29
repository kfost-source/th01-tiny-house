# SPDX-License-Identifier: GPL-3.0-or-later
"""Axle hanger: cures for its long life by hand, then the chosen one, a plate welded round the axle tube, as one solid with a piece of tube in CalculiX. Forces from the frame model.
Run with the toolset loaded and ccx on the path:  python sim/gooseneck/axle_hanger.py     writes axle_hanger.txt
Left out: the push of the axle's rubber on the tube from inside, stress left by welding, the pinch of the bolts themselves, the axle's rubber."""
import os, shutil, subprocess, tempfile
from pathlib import Path
import numpy as np, yaml
import neck_frame as N, savings as V, rail_local as R
HERE = Path(__file__).resolve().parent; D = yaml.safe_load((HERE / "axle_hanger.yaml").read_text(encoding="utf-8")); ES = 210000.; TL = 150.; Y0 = 715.; ZT = sum(D["tube"]["z"]) / 2
BOTH = {k: dict(D[g][k]) for g, k in (("plate", "t"), ("tube", "wall"), ("tube", "corner"))}; NOW = {k: dict(BOTH[k]) for k in ("t", "wall")}; SAFE = D["safety"]
def use(end): D["plate"]["t"], D["tube"]["wall"], D["tube"]["corner"] = (BOTH[k][end] for k in ("t", "wall", "corner"))      # which axle the solid is drawn for
def end_of(x): return "front" if x < 5500 else "rear"
CASES = ("one g", "one g and 0.1 g sideways", "shock 3 g", "braking 0.8 g, all wheels", "side 0.5 g", R.SB, "one wheel 100 mm up"); FREE, KNEE = [0.], [True]; ONE, SIDE = "one g", "one g and 0.1 g sideways"
def limit(cls): return V.W80 * cls / 80 / 1.2                               # 1.2: 60% on one axle
def move(w, a, b): return np.r_[w[:3], w[3:] + np.cross(np.array(a) - np.array(b), w[:3])]      # the same load, told at b


def ends_of_knee(end):
    """Both bolts of a knee's bar, x from the tube's middle, y outward from the trailer's middle, z."""
    q = D["knee"]; (y1, z1), (y2, z2) = q["low"], q["high"]; return np.array([0., y1, z1]), np.array([q["meets"][end] * (y2 - y1) / (Y0 - 4 - y1), y2, z2])
def along_knee(end): a, b = ends_of_knee(end); return (b - a) / np.linalg.norm(b - a)


_build = N.build
def lean_build(*a, **k):
    f = _build(*a, **k); I = lambda w, b, h: (b * h ** 3 - (b - 2 * w) * (h - 2 * w) ** 3) / 12; u, h = 2 * D["tube"]["half"], D["tube"]["z"][1] - D["tube"]["z"][0]
    for m, (n, i, j, q) in enumerate(f.bars):                             # both axles have a plate and a tube of their own; the frame file knows one of each
        e = end_of(f.n[i][0]); r = NOW["t"][e] / N.Q["axle"]["plate"][1]; w, w0 = NOW["wall"][e], N.Q["axle"]["wall"]
        if n == "hanger": f.bars[m] = (n, i, j, {**q, **{c: q[c] * r for c in ("A", "Iz", "Aw", "zy")}, "Iy": q["Iy"] * r ** 3, "J": q["J"] * r ** 3, "Wt": q["Wt"] * r * r})
        if n == "axle tube": f.bars[m] = (n, i, j, {**q, "A": q["A"] * w / w0, "J": q["J"] * w / w0, "Iy": q["Iy"] * I(w, u, h) / I(w0, u, h), "Iz": q["Iz"] * I(w, h, u) / I(w0, h, u)})
    if KNEE[0]:
        q = D["knee"]; E_ = N.MT["steel"]["E"] / N.E; at = lambda nm, x, y, z: min({i for n, *ij, _ in f.bars if n == nm for i in ij}, key=lambda i: 9 * abs(f.n[i][0] - x) + abs(f.n[i][1] - y) + abs(f.n[i][2] - z))
        for x in sorted({f.n[i][0] for n, i, *_ in f.bars if n == "axle tube"}):
            for s in (1, -1): p1, p2 = ends_of_knee(end_of(x)); a, b = (f.node(x + p[0], s * p[1], p[2], new=True) for p in (p1, p2)); l = np.linalg.norm(p2 - p1); A_ = 1 / (1 / (q["bar"][0] * q["bar"][1]) + ES / l / 1000 / q["give"][end_of(x)]); f.links += [(at("axle tube", x, s * p1[1], ZT), a), (at("hanger", x, s * Y0, 578), b)]; f.bars.append(("arm", a, b, dict(A=E_ * A_, Iy=3e2, Iz=3e2, J=3e2, Aw=1e6, zy=1, yz=1, Wt=1, mat="steel", k=E_, kg=0)))
    if FREE[0]:                                                          # a hinge between hanger and tube: 1 mm of bar that turns easily about the road's direction
        nm = {i: n for n, *ij, _ in f.bars for i in ij}; big = dict(A=145., Iz=5e5, J=4e6, Aw=1, zy=1, yz=1, Wt=1, k=1, kg=0, mat="steel")
        for m, (i, j, *t) in enumerate(f.links):
            if nm.get(i) == "hanger" and nm.get(j) == "axle tube": x, y, z = f.n[i]; q = f.node(x, y, z - 1, new=True); f.bars.append(("arm", i, q, {**big, "Iy": FREE[0] / N.E})); f.links[m] = (q, j)
    return f
def frame_forces(cases=CASES, free=0., knee=True, hinged=False):
    """{case: (safety of the rail, [(x, side, load of the tube on the hanger at z 366, load of the tube's middle part on this end)])}, frame alone; both sides turned so that y points outward."""
    N.Q["cases"][SIDE] = {"up": 1, "side": .1}; KN.clear(); SEAT.clear(); KNEE[0] = knee; FREE[0] = free; N.Q["axle"]["wall"] = 9.53; N.build = lean_build; o = {}; turn = lambda w, s: w * [1, s, 1, s, 1, s]
    try:
        for c in cases:
            f, st, *_ = N.run(c, share=V.SHARES[1], step=100, **(dict(joint="hinged") if hinged else dict(shell=False))); han, mid = {}, {}
            for n, ix, k, T, q, a, b in f.el:
                F = T.T @ k @ T @ f.u[ix]
                if n == "hanger" and abs(b[2] - 366) < 1: han[round(a[0]), int(np.sign(a[1]))] = turn(F[6:], np.sign(a[1]))
                if n == "arm" and abs(a[2] - D["knee"]["low"][1]) + abs(b[2] - D["knee"]["high"][1]) < 1: KN[c, end_of(a[0]), int(np.sign(a[1]))] = float((k @ T @ f.u[ix])[6])
                if n == "axle tube":
                    for p, r, w in ((a, b, F[:6]), (b, a, F[6:])):       # the tube just outside the knee's lower fork, told at the tube's middle there
                        if abs(abs(p[1]) - D["knee"]["low"][0]) < 1 and abs(r[1]) < abs(p[1]): SEAT[c, end_of(p[0]), int(np.sign(p[1]))] = turn(w, np.sign(p[1]))      # still with the knee's own push in it
                if n == "axle tube":
                    for p, r, w in ((a, b, F[6:]), (b, a, F[:6])):
                        if abs(abs(p[1]) - Y0) < 1: s = np.sign(p[1]); mid[round(a[0]), int(s)] = move(turn(w, s), [0, abs(r[1]) - Y0, ZT], [0, 0, ZT])
            if knee:
                for k_, v in KN.items():
                    if k_[0] == c: pin = ends_of_knee(k_[1])[0] - [0, D["knee"]["low"][0], 0]; SEAT[k_] = SEAT[k_] - move(np.r_[v * along_knee(k_[1]), 0, 0, 0], pin, [0, 0, ZT])      # what comes from the tube's outer part alone
            for k_ in han: mid[k_] = np.r_[mid[k_], -KN[c, end_of(k_[0]), k_[1]] * along_knee(end_of(k_[0])) if knee else np.zeros(3)]      # what the knee puts on its bracket
            o[c] = (N.MT["aluminium"]["fy"] / st["rail"][0], [(*k, w, mid[k]) for k, w in sorted(han.items())])
    finally: N.build = _build
    return o


KN, SEAT = {}, {}                                                           # pull of each knee in the last frame run, N
def block_weld(P):
    """Stress through the weld round the knee's lower block for a pull P in the bar: push along the block with its lever over the tube, upright part and shear."""
    q = D["knee"]; f = q["fork"]; a, l, w = q["weld"] / 2 ** .5, f["long"], f["gap"] + 2 * f["plate"]; up = max(along_knee(e)[2] for e in ("front", "rear")); flat = max(1 - along_knee(e)[2] ** 2 for e in ("front", "rear")) ** .5; run = 2 * a * (l + w); return float(np.hypot(P * flat * (q["low"][1] - D["tube"]["z"][1]) / (a * (l * l / 3 + l * w)) + P * up / run, P * flat / run))


def knee():
    """The knee's bar and bolts by hand. (kN at 1 g, for 1 g sideways, most, its case, length, [(name, value, limit)])"""
    q, w = D["knee"], D["ride"]; b, t = q["bar"]; each = {k[1:]: (abs(KN[ONE, *k[1:]]), abs(KN[SIDE, *k[1:]] - KN[ONE, *k[1:]]) * 10) for k in KN}; up, side = (max(v[i] for v in each.values()) for i in (0, 1)); c, most = max(((k[0], abs(v)) for k, v in KN.items()), key=lambda r: r[1]); L = max(float(np.linalg.norm(np.subtract(*ends_of_knee(e)))) for e in ("front", "rear")); net = (b - 17.5) * t; rms = np.hypot(w["up"] * up, w["side_high"] * side) / w["up"]; k = 1.2 * most
    return up, side, most, c, L, [("bar across a hole, life with 0.05 g sideways", rms / net, limit(90)), ("lower block's weld all round, with the lever over the tube, life", block_weld(rms), limit(D["life"]["root_class"])), ("bar's strength at the hole, 60% on one axle", k / net, 345 / 1.5), ("bar against buckling, 60% on one axle, kN", k / 1000, np.pi ** 2 * ES * b * t ** 3 / 12 / L ** 2 / 1500), ("slip of the M16, two faces, 60% on one axle, kN", k / 1000, 44.)]


def bead(o, T):
    """The fillet weld on both faces, a slope from the plate to the tube, all round."""
    import gmsh
    t, g = D["tube"], D["weld"]["leg"]; hh = (t["z"][1] - t["z"][0]) / 2; add = []
    def flat(off, y): f = o.addRectangle(-t["half"] - off, -hh - off, 0, 2 * (t["half"] + off), 2 * (hh + off), roundedRadius=t["corner"] + off); o.rotate([(2, f)], 0, 0, 0, 1, 0, 0, np.pi / 2); o.translate([(2, f)], 0, y, ZT); return f
    for s in (1, -1):
        w = []
        for off, y in ((g + .5, T - .5), (-.5, T + g + .5)): f = flat(off, s * y); o.synchronize(); w.append(o.addWire([abs(c[1]) for c in gmsh.model.getBoundary([(2, f)], oriented=False)]))
        core = [e for e in o.extrude([(2, flat(-3, -100))], 0, 200, 0) if e[0] == 3]; add += o.cut([e for e in o.addThruSections(w, makeSolid=True, makeRuled=True) if e[0] == 3], core)[0]
    return add


def grip(): return D["hold"]["washer"] / 2 + D["plate"]["t"] * np.tan(np.pi / 6)      # a tight bolt presses a cone of 30 degrees through the plate: this radius stays shut on the shim


def solve(end, h=4., H=22., hb=7., web=True, shut=None):
    """Plate and tube as one solid, plate held stiffly at its bolts. web: a shim at every bolt carries it into a piece of the rail's web, joined where the bolt keeps it shut, open elsewhere. Unit loads on both ends of the tube, told at the tube's middle. Stress at every node for each, kg."""
    import gmsh                                                       # only here, so that the hand sums run without it
    use(end); p, t = D["plate"], D["tube"]; bolts = p["bolts"][end]; T = p["t"] / 2; gmsh.initialize(); gmsh.option.setNumber("General.Terminal", 0); gmsh.model.add("w"); o = gmsh.model.occ
    try:
        half = [tuple(q) for q in p["outline"]]; pt = [o.addPoint(x, -T, z) for x, z in [*half, *((-x, z) for x, z in reversed(half))]]; pl = [q for q in o.extrude([(2, o.addPlaneSurface([o.addCurveLoop([o.addLine(i, j) for i, j in zip(pt, pt[1:] + pt[:1])])]))], 0, 2 * T, 0) if q[0] == 3]
        def ring(q): w, hh = 2 * t["half"] - 2 * q, t["z"][1] - t["z"][0] - 2 * q; f = o.addRectangle(-w / 2, -hh / 2, 0, w, hh, roundedRadius=t["corner"] - q); v = [e for e in o.extrude([(2, f)], 0, 0, 2 * TL) if e[0] == 3]; o.rotate(v, 0, 0, 0, 1, 0, 0, np.pi / 2); o.translate(v, 0, TL, ZT); return v
        pl = o.cut(pl, ring(0))[0]; o.synchronize(); kg = o.getMass(3, max(pl, key=lambda q: o.getMass(*q))[1]) * 7.85e-6; body = o.fuse(pl, o.cut(ring(0), ring(t["wall"]))[0] + bead(o, T))[0]; o.synchronize(); assert len(body) == 1, body; k_, rc = D["hold"], shut or grip()
        if web: y1 = T + k_["shim"]; disc = [(3, o.addCylinder(q, T, z, 0, k_["shim"], 0, rc)) for q in bolts for z in p["bolt_z"]] + bracket(o, end, T, rc); body = [q for q in o.fragment(body, disc + [(3, o.addBox(-k_["half"], y1, k_["z"][0], 2 * k_["half"], k_["t"], k_["z"][1] - k_["z"][0]))])[0] if q[0] == 3]; o.synchronize()
        m = gmsh.model.mesh; f = m.field; f.add("Box", 1); w = t["half"]
        for k, v in dict(VIn=h, VOut=H, XMin=-w - 22, XMax=w + 22, YMin=-28, YMax=28, ZMin=p["outline"][-1][1] - 15, ZMax=t["z"][1] + 22, Thickness=70).items(): f.setNumber(1, k, v)
        f.add("Box", 2); [f.setNumber(2, k, v) for k, v in dict(VIn=hb, VOut=H, XMin=-230, XMax=230, YMin=-T - 1, YMax=T + 4, ZMin=550, ZMax=690, Thickness=40).items()]; f.add("Box", 4); [f.setNumber(4, k, v) for k, v in dict(VIn=hb, VOut=H, XMin=-230, XMax=60, YMin=-T - 100, YMax=-T, ZMin=540, ZMax=690, Thickness=20).items()]; f.add("Min", 3); f.setNumbers(3, "FieldsList", [1, 2, *([4] if web else [])])
        f.setAsBackgroundMesh(3)
        for k, v in dict(MeshSizeExtendFromBoundary=0, MeshSizeFromPoints=0, MeshSizeFromCurvature=0, ElementOrder=2, HighOrderOptimize=1).items(): gmsh.option.setNumber("Mesh." + k, v)
        m.generate(3); tg, xy, _ = m.getNodes(); P = dict(zip(map(int, tg), xy.reshape(-1, 3))); take = lambda v: m.getElements(3, v)[2][0].reshape(-1, 10).astype(int)[:, [0, 1, 2, 3, 4, 5, 6, 7, 9, 8]]; vol = [q[1] for q in o.getEntities(3)]; alu = [v for v in vol if web and o.getCenterOfMass(3, v)[1] > T + k_["shim"]]; A = [take(v) for v in vol if v not in alu]; n_ = sum(map(len, A)); E = np.vstack(A + [take(v) for v in alu])
    finally: gmsh.finalize()
    ids = sorted(map(int, np.unique(E))); X = np.array([P[i] for i in ids]); T_ = ["*NODE, NSET=NALL"] + [f"{i},{x[0]:.6f},{x[1]:.6f},{x[2]:.6f}" for i, x in zip(ids, X)] + ["*ELEMENT, TYPE=C3D10, ELSET=A"] + [f"{k + 1}," + ",".join(map(str, e)) for k, e in enumerate(E)] + ["*MATERIAL, NAME=S", "*ELASTIC", f"{ES},.3", "*SOLID SECTION, ELSET=A, MATERIAL=S"]
    if web: T_[T_.index("*ELEMENT, TYPE=C3D10, ELSET=A") + 1 + n_:T_.index("*ELEMENT, TYPE=C3D10, ELSET=A") + 1 + n_] = ["*ELEMENT, TYPE=C3D10, ELSET=B"]; T_ += ["*MATERIAL, NAME=L", "*ELASTIC", f"{N.MT['aluminium']['E']},.33", "*SOLID SECTION, ELSET=B, MATERIAL=L"]
    fix = [i for i, x in zip(ids, X) if any((x[0] - q) ** 2 + (x[2] - z) ** 2 <= 225 for q in bolts for z in p["bolt_z"])]; side = [i for i, x in zip(ids, X) if x[1] > T + k_["shim"] - .01 and abs(x[0]) > k_["half"] - .01] if web else fix; T_ += ["*BOUNDARY"] + [f"{i},1,3" for i in side] + ([f"{i},2,2" for i, x in zip(ids, X) if x[1] > T + k_["shim"] - .01 and x[2] > k_["z"][1] - .01 and abs(x[0]) <= k_["half"] - .01] if web else []); free = max(ids) + 1; ends = []
    for y in (-TL, TL): T_ += ["*NODE"] + [f"{free + j},0,{y},{ZT}" for j in (0, 1)] + [f"*NSET, NSET=E{free}"] + [f"{i}," for i, x in zip(ids, X) if abs(x[1] - y) < 1e-4 and x[2] < 390] + [f"*RIGID BODY, NSET=E{free}, REF NODE={free}, ROT NODE={free + 1}"]; ends.append((free, y)); free += 2
    pin = None
    if web: a, b = ends_of_knee(end); pin = b - [0, Y0 + 6 - T, 0]; T_ += rigid(free, pin, pins(X, ids, pin, along_knee(end))); push = free; free += 2
    for q, y in ends:
        for a in range(6): u = np.eye(6)[a] * (1e4 if a < 3 else 1e6); w = move(u, [0, 0, ZT], [0, y, ZT]); T_ += ["*STEP", "*STATIC", "*CLOAD, OP=NEW"] + [f"{q + d // 3},{d % 3 + 1},{w[d]:.4f}" for d in range(6)] + ["*EL FILE", "S", "*END STEP"]
    if web:
        for a in range(3): T_ += ["*STEP", "*STATIC", "*CLOAD, OP=NEW", f"{push},{a + 1},10000", "*EL FILE", "S", "*NODE PRINT, NSET=PIN", "U", "*END STEP"]
    S, U = ccx(T_, ids); assert len(S) == (15 if web else 12); return dict(X=X, S=S / np.array([1e4] * 3 + [1e6] * 3 + [1e4] * 3 + [1e6] * 3 + [1e4] * 3)[:len(S), None, None], kg=kg, n=len(E), r=rc if web else 15., z=min(581., 600 - rc) if web else 581., give=U / 1e4 if web else None)


def ccx(T_, ids):
    """Runs the deck; stress at the nodes for every step, and what the set PIN moves in the steps that print it."""
    w = Path(tempfile.mkdtemp(prefix="hanger_"))
    try:
        (w / "m.inp").write_text("\n".join(T_) + "\n"); q = subprocess.run(["ccx", "-i", "m"], cwd=w, capture_output=True, text=True, timeout=1500, env={**os.environ, "OMP_NUM_THREADS": "6"}); S, cur = [], None
        if "Job finished" not in q.stdout or "*ERROR" in q.stdout: raise RuntimeError(q.stdout[-1500:])
        for r in open(w / "m.frd"):
            if r.startswith(" -4"): cur = {} if r.split()[1] == "STRESS" else None; S += [cur] if cur is not None else []
            elif r.startswith(" -1") and cur is not None: v = [float(r[13 + 12 * i:25 + 12 * i]) for i in range(6)]; cur[int(r[3:13])] = [v[0], v[1], v[2], v[3], v[5], v[4]]
            elif r.startswith(" -3"): cur = None
        U = [[float(v) for v in r.split()[1:4]] for r in (w / "m.dat").read_text().splitlines() if len(r.split()) == 4 and r.split()[0].isdigit()]
    finally: shutil.rmtree(w, ignore_errors=True)
    return np.array([[s[i] for i in ids] for s in S]), np.array(U)


def pins(X, ids, at, d):
    """Nodes round a knee's bolt: within 9 mm of its axis, which lies level and across the bar."""
    ax = np.array([d[1], -d[0], 0]) / np.hypot(d[0], d[1]); r = X - at; r = r - np.outer(r @ ax, ax); return [i for i, v in zip(ids, np.linalg.norm(r, axis=1)) if v < 9 and np.linalg.norm(X[ids.index(i)] - at) < 40]
def rigid(n, at, nodes): return ["*NODE"] + [f"{n + j},{at[0]:.4f},{at[1]:.4f},{at[2]:.4f}" for j in (0, 1)] + [f"*NSET, NSET=E{n}"] + [f"{i}," for i in nodes] + [f"*RIGID BODY, NSET=E{n}, REF NODE={n}, ROT NODE={n + 1}", "*NSET, NSET=PIN", f"{n},"]


def fork(o, at, d, back, on, z, th=None):
    """Two plates along the bar's direction in plan, from `back` behind the bolt to `on` past it."""
    k = {**D["knee"]["fork"], **({"plate": th} if th else {})}; e = np.arctan2(d[1], d[0]); v = []
    for s in (1, -1): b = o.addBox(-back, s * (k["gap"] / 2 + k["plate"] / 2) - k["plate"] / 2, z[0], back + on, k["plate"], z[1] - z[0]); o.rotate([(3, b)], 0, 0, 0, 0, 0, 1, e); o.translate([(3, b)], at[0], at[1], 0); v.append((3, b))
    return v


def bracket(o, end, T, rc):
    """The knee's upper bracket, open against the plate but where its bolts press it shut."""
    q = D["knee"]["foot"]; g = D["hold"]["shim"]; x0, x1 = q["x"][end]; y = -T - g - q["t"]; at = ends_of_knee(end)[1] - [0, Y0 + 6 - T, 0]; ears = o.cut(fork(o, at, along_knee(end), 25, 120, q["ears_z"], q["ear"]), [(3, o.addBox(-400, y + 1, 400, 800, 300, 400))])[0]
    v = [e for e in o.fuse([(3, o.addBox(x0, y, q["z"][0], x1 - x0, q["t"], q["z"][1] - q["z"][0]))], ears)[0]]; return v + [(3, o.addCylinder(c, -T - g, z, 0, g, 0, rc)) for c in D["plate"]["bolts"][end] if x0 < c < x1 for z in D["plate"]["bolt_z"]]


def base(o, at, d, z):
    """What is left of the lower block under its slot."""
    k = D["knee"]["fork"]; w = k["gap"] + 2 * k["plate"]; b = o.addBox(-k["long"] / 2, -w / 2, z, k["long"], w, k["slot"] - z); o.rotate([(3, b)], 0, 0, 0, 0, 0, 1, np.arctan2(d[1], d[0])); o.translate([(3, b)], at[0], at[1], 0); return [(3, b)]


def seat(end, h=4., H=16.):
    """The knee's lower block on a piece of the axle tube, 500 long: inner end held, loads on the outer end (told at the tube's middle at the fork) and at the bolt. Weld left out, stress read from its toe on."""
    import gmsh
    use(end); t, k = D["tube"], D["knee"]["fork"]; pin, d = ends_of_knee(end)[0] - [0, D["knee"]["low"][0], 0], along_knee(end); gmsh.initialize(); gmsh.option.setNumber("General.Terminal", 0); gmsh.model.add("s"); o = gmsh.model.occ
    try:
        def ring(q): w, hh = 2 * t["half"] - 2 * q, t["z"][1] - t["z"][0] - 2 * q; f = o.addRectangle(-w / 2, -hh / 2, 0, w, hh, roundedRadius=t["corner"] - q); v = [e for e in o.extrude([(2, f)], 0, 0, 500) if e[0] == 3]; o.rotate(v, 0, 0, 0, 1, 0, 0, np.pi / 2); o.translate(v, 0, 250, ZT); return v
        inner = ring(t["wall"]); fk = o.cut(fork(o, pin, d, k["long"] / 2, k["long"] / 2, (t["z"][1] - 8, k["up"])) + base(o, pin, d, t["z"][1] - 8), inner, removeTool=False)[0]; body = o.fuse(o.cut(ring(0), inner)[0], fk)[0]; o.synchronize(); assert len(body) == 1, body; m = gmsh.model.mesh; f = m.field; f.add("Box", 1)
        for a, v in dict(VIn=h, VOut=H, XMin=-60, XMax=60, YMin=-75, YMax=75, ZMin=340, ZMax=450, Thickness=60).items(): f.setNumber(1, a, v)
        f.setAsBackgroundMesh(1)
        for a, v in dict(MeshSizeExtendFromBoundary=0, MeshSizeFromPoints=0, MeshSizeFromCurvature=0, ElementOrder=2, HighOrderOptimize=1).items(): gmsh.option.setNumber("Mesh." + a, v)
        m.generate(3); tg, xy, _ = m.getNodes(); P = dict(zip(map(int, tg), xy.reshape(-1, 3))); E = np.vstack([m.getElements(3, v[1])[2][0].reshape(-1, 10).astype(int)[:, [0, 1, 2, 3, 4, 5, 6, 7, 9, 8]] for v in o.getEntities(3)])
    finally: gmsh.finalize()
    ids = sorted(map(int, np.unique(E))); X = np.array([P[i] for i in ids]); n = max(ids) + 1; T_ = ["*NODE, NSET=NALL"] + [f"{i},{x[0]:.6f},{x[1]:.6f},{x[2]:.6f}" for i, x in zip(ids, X)] + ["*ELEMENT, TYPE=C3D10, ELSET=A"] + [f"{j + 1}," + ",".join(map(str, e)) for j, e in enumerate(E)] + ["*MATERIAL, NAME=S", "*ELASTIC", f"{ES},.3", "*SOLID SECTION, ELSET=A, MATERIAL=S", "*BOUNDARY"] + [f"{i},1,3" for i, x in zip(ids, X) if x[1] < -249.99]
    T_ += rigid(n, [0, 250, ZT], [i for i, x in zip(ids, X) if x[1] > 249.99])[:-2] + rigid(n + 2, pin, pins(X, ids, pin, d))
    for q in range(9):
        w = move(np.eye(6)[q] * (1e4 if q < 3 else 1e6), [0, 0, ZT], [0, 250, ZT]) if q < 6 else None; T_ += ["*STEP", "*STATIC", "*CLOAD, OP=NEW"] + ([f"{n + i // 3},{i % 3 + 1},{w[i]:.4f}" for i in range(6)] if q < 6 else [f"{n + 2},{q - 5},10000"]) + ["*EL FILE", "S"] + (["*NODE PRINT, NSET=PIN", "U"] if q > 5 else []) + ["*END STEP"]
    S, U = ccx(T_, ids); return dict(X=X, S=S / np.array([1e4] * 3 + [1e6] * 3 + [1e4] * 3)[:, None, None], give=U / 1e4, n=len(E), pin=pin, d=d)


def bracket_toe(q, S, end):
    """Largest stress on the bracket's foot led to the toe of the ears' weld, along both sides and over their top."""
    from scipy.spatial import cKDTree
    k, ft, X, g = D["knee"]["fork"], D["knee"]["foot"], q["X"], D["knee"]["foot"]["weld"]; y = -D["plate"]["t"] / 2 - D["hold"]["shim"] - ft["t"]; d = along_knee(end); a, b = ends_of_knee(end); m = b[0] + (y - (b[1] - Y0 - 6 + D["plate"]["t"] / 2)) * d[0] / d[1]; e = (k["gap"] / 2 + ft["ear"]) * np.hypot(d[0], d[1]) / d[1]; i = np.where((abs(X[:, 1] - y) < .01) & (X[:, 2] > ft["z"][0] - 1))[0]; tr = cKDTree(X[i][:, [0, 2]]); v = []
    for c in (g + .4 * ft["t"], g + ft["t"]):
        p = np.array([(m + s * (e + c), z) for s in (1, -1) for z in np.linspace(ft["z"][0] + 4, ft["ears_z"][1], 12)] + [(m + x, ft["ears_z"][1] + c) for x in np.linspace(-e, e, 7)]); r, n = tr.query(p, 4); w = 1 / np.maximum(r, .05) ** 2; v.append(np.einsum("pk,pkm->pm", w / w.sum(1)[:, None], S[i[n]]))
    return abs(np.linalg.eigvalsh(tensor(1.67 * v[0] - .67 * v[1]))).max()


def seat_toe(q, S):
    """Largest stress on the tube led to the toe of the fork's weld, all round the fork."""
    from scipy.spatial import cKDTree
    k, X, t, g = D["knee"]["fork"], q["X"], D["tube"], D["knee"]["weld"]; a, b, e = k["long"] / 2, k["gap"] / 2 + k["plate"], np.arctan2(q["d"][1], q["d"][0]); R_ = np.array([[np.cos(e), -np.sin(e)], [np.sin(e), np.cos(e)]]); h, r = t["half"], t["corner"]
    pts = [((u, s * b), (0, s)) for u in np.linspace(-a, a, 25) for s in (1, -1)] + [((s * a, u), (s, 0)) for u in np.linspace(-b, b, 9) for s in (1, -1)]
    def z(x): c = max(abs(x) - (h - r), 0); return t["z"][1] - r + np.sqrt(max(r * r - c * c, 0))
    dx, dz = np.maximum(abs(X[:, 0]) - (h - r), 0), np.maximum(X[:, 2] - (t["z"][1] - r), 0); i = np.where((abs(np.hypot(dx, dz) - r) < .05) & (X[:, 2] > ZT) | (abs(abs(X[:, 0]) - h) < .05) & (X[:, 2] < t["z"][1] - r) & (X[:, 2] > ZT))[0]; tr = cKDTree(X[i]); best = 0
    for p, n in pts:
        v = []
        for c in (g + .4 * t["wall"], g + t["wall"]):
            x, y = q["pin"][:2] + R_ @ (np.array(p) + c * np.array(n)); x_ = np.clip(x, -h, h); m, j = tr.query([x_, y, z(x_)], 4); w = 1 / np.maximum(m, .05) ** 2; v.append((w / w.sum()) @ S[i[j]])
        best = max(best, abs(np.linalg.eigvalsh(tensor(1.67 * v[0] - .67 * v[1]))).max())
    return best


def loads(han, mid): return np.r_[mid[:6], move(han, [0, 0, 366.], [0, 0, ZT]) - mid[:6], mid[6:]]      # middle part of the tube on the inner end, wheel and arm on the outer end
def tensor(s): return s[..., [0, 3, 4, 3, 1, 5, 4, 5, 2]].reshape(*s.shape[:-1], 3, 3)
def mises(s): return np.sqrt(.5 * ((s[..., 0] - s[..., 1]) ** 2 + (s[..., 1] - s[..., 2]) ** 2 + (s[..., 2] - s[..., 0]) ** 2) + 3 * (s[..., 3:] ** 2).sum(-1))


def path(step=4.):
    """Points on the tube's outside along the weld, x, z, outward direction, length each: all round when the plate reaches below the tube, else from foot over the top to foot."""
    t = D["tube"]; h, r, zt, zb = t["half"], t["corner"], t["z"][1], t["z"][0]; zf = D["plate"]["outline"][-1][1]; ring = zf < zb; o = []
    def line(a, b, n): a, b = np.array(a, float), np.array(b, float); k = max(2, int(np.linalg.norm(b - a) / step)); [o.append((*(a + (b - a) * (i + .5) / k), *n, np.linalg.norm(b - a) / k)) for i in range(k)]
    def arc(sx, sz):
        for a in (np.arange(5) + .5) * np.pi / 10: o.append((sx * (h - r + r * np.cos(a)), (zt if sz > 0 else zb) - sz * r + sz * r * np.sin(a), sx * np.cos(a), sz * np.sin(a), r * np.pi / 10))
    low = zb + r if ring else zf
    for sx in (1, -1): line((sx * h, low), (sx * h, zt - r), (sx, 0)); arc(sx, 1)
    line((h - r, zt), (r - h, zt), (0, 1))
    if ring: arc(1, -1); arc(-1, -1); line((h - r, zb), (r - h, zb), (0, -1))
    return np.array(o)


def spots(q):
    """Places and weights for the stress led to the weld's toe: on the tube's outside beside the weld, on the plate's faces beside it. {name: (nodes, weights)}"""
    from scipy.spatial import cKDTree
    X, P = q["X"], path(); T, g, w = D["plate"]["t"] / 2, D["weld"]["leg"], D["tube"]["wall"]; o = {}
    def near(at, ok): i = np.where(ok)[0]; d, k = cKDTree(X[i]).query(at, 4); d = 1 / np.maximum(d, .05) ** 2; return i[k], d / d.sum(1)[:, None]
    h, r, zt = D["tube"]["half"], D["tube"]["corner"], D["tube"]["z"][1]; dx, dz = np.maximum(abs(X[:, 0]) - (h - r), 0), np.maximum(abs(X[:, 2] - ZT) - (76 - r), 0); skin = abs(np.hypot(dx, dz) - r) < .02
    for s, nm in ((1, "outer"), (-1, "inner")):
        o[f"tube beside the weld, {nm} side"] = [(near(np.c_[P[:, 0], np.full(len(P), s * (T + g + k * w)), P[:, 1]], skin & (s * X[:, 1] > T + .1)), c) for k, c in ((.4, 1.67), (1., -.67))]
        zf = D["plate"]["outline"][-1][1]; k_ = (P[:, 1] > zf + 14) & ((P[:, 3] > -.5) | (zf < D["tube"]["z"][0] - 30)); Q = P[k_]; o[f"plate beside the weld, {nm} face"] = [(near(np.c_[Q[:, 0] + Q[:, 2] * (g + k * 2 * T), np.full(len(Q), s * T), Q[:, 1] + Q[:, 3] * (g + k * 2 * T)], abs(X[:, 1] - s * T) < .01), c) for k, c in ((.4, 1.67), (1., -.67))]
    return o
def hot(sp, S): return {n: abs(np.linalg.eigvalsh(tensor(sum(c * np.einsum("pk,pkm->pm", w, S[i]) for (i, w), c in v)))).max() for n, v in sp.items()}


def bolted(q, S, cols):
    """Stress straight up in the plate just under the lower bolts, on each face, mean over the strip that belongs to one bolt, with its hole taken off; and the largest stress beside a washer, led to its edge. Both beside the ring that the bolt keeps shut."""
    from scipy.spatial import cKDTree
    X, T, r_, z = q["X"], D["plate"]["t"] / 2, q["r"], q["z"]; cut = [-225., *((a + b) / 2 for a, b in zip(cols, cols[1:])), 225.]; best, peak = (0, 0), 0
    for s in (1, -1):
        i = np.where(abs(X[:, 1] - s * T) < .01)[0]; tr = cKDTree(X[i][:, [0, 2]])
        def at(p): d, n = tr.query(p, 4); d = 1 / np.maximum(d, .05) ** 2; return np.einsum("pk,pkm->pm", d / d.sum(1)[:, None], S[i[n]])
        for c, a, b in zip(cols, cut, cut[1:]): best = max(best, (abs(at(np.c_[np.linspace(a + 1, b - 1, 25), np.full(25, z)])[:, 2].mean()) * (b - a) / (b - a - 17.5), c))
        ring = lambda r: at(np.array([(c + r * np.cos(v), z_ + r * np.sin(v)) for c in cols for z_, w in ((600, np.linspace(0, 2 * np.pi, 25)), (662, np.linspace(np.pi, 2 * np.pi, 13))) for v in w])); peak = max(peak, abs(np.linalg.eigvalsh(tensor(1.67 * ring(r_ + .8 * T) - .67 * ring(r_ + 2 * T)))).max())
    return best[0], best[1], peak


def at_bolts(F, z=600.):
    """The same by hand: both bendings and the straight push over the whole net width. {end: worst stress}"""
    net, o = 450 - 5 * 17.5, {}
    for x, s, w, _ in F["one g"][1]: t, m = NOW["t"][end_of(x)], move(w, [0, 0, 366.], [0, 0, z]); o[end_of(x)] = max(o.get(end_of(x), 0), abs(m[3]) * 6 / (net * t * t) + abs(m[4]) * 6 / (t * net ** 2) + abs(m[2]) / (t * net))
    return o


def throat(w):
    """Weld as a line on both faces, load w at the tube's middle: largest stress through its throat, by hand."""
    P = path(); a = D["weld"]["leg"] / 2 ** .5; pts = np.vstack([np.c_[P[:, 0], np.full(len(P), y), P[:, 1]] for y in (-D["plate"]["t"] / 2, D["plate"]["t"] / 2)]); L = np.tile(P[:, 4], 2) * a; c = (pts * L[:, None]).sum(0) / L.sum(); r = pts - c; m = move(w, [0, 0, ZT], c); I = sum(l * ((v @ v) * np.eye(3) - np.outer(v, v)) for v, l in zip(r, L)); return float(np.linalg.norm(w[:3] / L.sum() + np.cross(np.linalg.solve(I, m[3:]), r), axis=1).max())


def hand(F):
    """Cures that keep the bare plate and a clamp: (name, stress at 1 g, limit, kg for all four)."""
    one = [w for *_, w, _ in F["one g"][1]]; edge, weld = limit(D["life"]["edge_class"]), limit(80); at = lambda w, z: move(w, [0, 0, 366.], [0, 0, z])[3:]; push = lambda w: abs(at(w, 306)[1]) / 101.3; across = lambda w: abs(at(w, 400)[0]); leg = lambda t: t * 164 ** 2 / 6; lever = 400 - 255.3
    old = lambda t, k: max(k * (.5 * push(w) * lever / leg(t) + across(w) * 6 / (328 * t * t)) for w in one)
    return [("0 as drawn on 2026-12-26, moments with their signs, corner 2.0", old(12, 2.), edge, 0.), ("1 the same in 16 mm plate", old(16, 2.), edge, 4 * (13.47 + 3.7) / 3), ("2 a rib 60 x 10 welded over the notch, its weld ends decide", max(.5 * push(w) * lever / leg(12) * 1.3 + across(w) * 6 / (328 * 144) * .6 for w in one), weld, 4 * 330 * 60 * 10 * 7.85e-6)]


def fold():
    """A clamp's pull on a tube with round corners: walls as a closed frame, pressed 9.5 inside the wall's middle. MPa in the wall at the corner and in the flat."""
    c, t = D["clamp_tried"], D["tube"]; th = c["wall"]; w, h = 2 * t["half"] - th, t["z"][1] - t["z"][0] - th; e = c["wall_at"] - c["flat_to"]; P = c["bolt_kN"] * 1000 * c["bolts"] / 2 / (c["shoe"] + h / 2); m = P * e * (w - e) / (h + w); return m * 6 / th ** 2, (P * e - m) * 6 / th ** 2


def shake(up, side, lim, g=None): w = D["ride"]; return float(np.hypot(w["up"] * up, (g or w["side"]) * side) / w["up"] / lim)      # up-and-down and sideways shake as independent, both about 2.5 Hz; stress for 1 g each


def places(q, F, name):
    """{place: (use, use with a quarter more sideways, stress at 1 g up, at 1 g sideways, limit, side)}, the worse side of the axle."""
    use(name); sp, X, L, res = spots(q), q["X"], D["life"], {}; edge, spot, root = (limit(L[k]) for k in ("edge_class", "hot_spot_class", "root_class")); e_ = (abs(abs(X[:, 1]) - D["plate"]["t"] / 2) > .5) & (X[:, 2] < 560) & (np.hypot(np.maximum(abs(X[:, 0]) - 51, 0), np.maximum(abs(X[:, 2] - ZT) - 76, 0)) > 18) & (abs(X[:, 1]) < D["plate"]["t"] / 2)
    def look(h, m): S = np.einsum("c,cns->ns", loads(h, m)[:len(q["S"])], q["S"]); b = bolted(q, S, D["plate"]["bolts"][name]); return {**{n: (v, spot) for n, v in hot(sp, S).items()}, "at the lower bolts, over one bolt's strip": (b[0], L["at_bolts"]), "beside the ring a bolt keeps shut, taken as class 90": (b[2], spot), "plate's cut edge": (abs(np.linalg.eigvalsh(tensor(S[e_]))).max(), edge), "through the weld, by hand": (throat(move(h, [0, 0, 366.], [0, 0, ZT])), root)}
    for (x, s, h, m), (_, _, h2, m2) in zip(F[ONE][1], F[SIDE][1]):
        if end_of(x) != name: continue
        u, v = look(h, m), look(10 * (h2 - h), 10 * (m2 - m))
        for n in u: a, b, l = u[n][0], v[n][0], u[n][1]; res[n] = max(res.get(n, (0,)), (shake(a, b, l), shake(a, b, l, D["ride"]["side_high"]), a, b, l, "sun" if s < 0 else "door"))
    return res


def main():
    V.setup(); out = []; say = lambda s="": (print(s, flush=True), out.append(s)); L, p, tb, K_, w = D["life"], D["plate"], D["tube"], D["knee"], D["ride"]; new = {k: dict(BOTH[k]) for k in ("t", "wall")}; NOW["t"], NOW["wall"] = ({k: D["last"][g] for k in BOTH[g]} for g in ("t", "wall")); F0 = frame_forces((ONE,), knee=False); old = at_bolts(F0); edge, spot, root = (limit(L[k]) for k in ("edge_class", "hot_spot_class", "root_class"))
    say(f"AXLE HANGER. SIMULATED with CalculiX and the frame model, hand sums CALCULATED; sections ASSUMED. Design stage, shaker test planned. {V.SHARES[1]:.1%} of 5,670 kg on the hitch, frame alone unless a line says shell.")
    say(f"Life: 80,000 km three times, three lives being the brief's safety factor, {3 ** (1 / 3):.2f} on stress for steel; 60% on one axle. Shake {w['up']} g rms up and down with {w['side']} g sideways, second number with {w['side_high']}. Stress at 1 g that lasts: cut edge {edge:.1f}, beside a weld {spot:.1f} (stress led to the toe), through a weld {root:.1f}, at the bolts {L['at_bolts']}")
    say("\nCURES BY HAND, up-and-down shake alone, stress at 1 g of what lasts, kg for all four hangers against the drawing of 2026-12-26")
    for n, s, lim, kg in hand(F0): say(f"  {n}: {s:.0f} of {lim:.0f}, use {s / lim:.2f}; {kg:+.1f} kg")
    free = frame_forces(("side 0.5 g", R.SB), 1e6, knee=False); say(f"  3 the tube may lean freely in its clamp: the rails then take the side push alone: safety {min(v[0] for v in free.values()):.2f} of 1.5 asked; about -4 kg")
    a, b = fold(); say(f"  4 bolts press the tube against a wide seat: {D['clamp_tried']['bolt_kN']} kN a bolt bend the wall to {a:.0f} and the flat to {b:.0f} of {tb['yield']}: yields there while the bolts are tightened. WITHDRAWN")
    say(f"  5 plate of {D['last']['t']} welded round a tube of {D['last']['wall']} wall: at the bolts by hand front {old['front']:.0f}, rear {old['rear']:.0f} of {L['at_bolts']}, MISSES; {D['last']['total'] - D['before']['total']:+.1f} kg")
    NOW.update({k: dict(v) for k, v in new.items()}); F = frame_forces(); kn = knee(); fork_ = dict(KN=dict(KN), SEAT=dict(SEAT)); bare = frame_forces((ONE, SIDE), knee=False); shell = frame_forces((ONE, SIDE), hinged=True); r = {k: solve(k) for k in p["bolts"]}; area = lambda x: 4 * x * (tb["half"] + (tb["z"][1] - tb["z"][0]) / 2 - x); more = sum(tb["long"] * (area(x) - area(tb["was_wall"])) * 7.85e-6 for x in BOTH["wall"].values()); metal = 4 * D["weld"]["leg"] ** 2 * path()[:, 4].sum() * 7.85e-6; plates = 2 * sum(q["kg"] for q in r.values()) + metal
    vol = lambda *a: float(np.prod(a)) * 7.85e-6; fk, ft = K_["fork"], K_["foot"]; one = {k: vol(*K_["bar"], kn[4] + 45) + 2 * vol(fk["plate"], fk["long"], fk["up"] - tb["z"][1]) + vol(fk["gap"], fk["long"], fk["slot"] - tb["z"][1]) + vol(ft["t"], ft["x"][k][1] - ft["x"][k][0], ft["z"][1] - ft["z"][0]) + 2 * vol(ft["ear"], 110, ft["ears_z"][1] - ft["ears_z"][0]) + K_["bolts_kg"] for k in r}; knees = 2 * sum(one.values()); tot = plates + more + knees
    say(f"  6 plates {BOTH['t']['front']} in front and {BOTH['t']['rear']} at the rear, walls {BOTH['wall']['front']} and {BOTH['wall']['rear']}, a knee on each side of each axle (chosen): below; {tot - D['before']['total']:+.1f} kg")
    say(f"\nPLATE AND TUBE AS ONE SOLID, bolted through shims to a piece of the rail's web and its plate, {r['front']['n']} and {r['rear']['n']} tetrahedra of 10 nodes\nLIFE, share used with sideways shake {w['side']} and {w['side_high']}, over 1 misses; edges of the welds as welded; in brackets N/mm2 at 1 g up and at 1 g sideways")
    def show(q, k, F, lead):
        res = places(q, F, k); top = max(v[1] for n, v in res.items() if "beside the weld" in n); say(lead + "; ".join(f"{n} {v[0]:.2f} and {v[1]:.2f} ({v[2]:.0f}, {v[3]:.0f}, {v[5]})" for n, v in res.items())); say(f"    WORST {max(v[1] for v in res.values()):.2f}; hardest weld's edge {top:.2f}, ground smooth {top / D['toe_ground']:.2f}; with the code's 1.35 on top of three lives and ground {SAFE * max(v[1] / (D['toe_ground'] if 'beside the weld' in n else 1) for n, v in res.items()):.2f}"); return res
    for k, q in r.items(): show(q, k, F, f"  {k}: ")
    for k, q in r.items(): show(q, k, shell, f"  {k}, shell on the frame, hinged: ")
    for k, q in r.items(): show(q, k, bare, f"  {k}, WITHOUT ITS KNEES, for comparison: ")
    fine = solve("rear", 3., 26., 5.5); show(fine, "rear", F, f"  check with {fine['n']} tetrahedra, rear: ")
    show(solve("rear", shut=D["hold"]["washer"] / 2), "rear", F, "  rear, joined to the rail only over the washer's own size: "); show(solve("rear", web=False), "rear", F, "  rear, every bolt held stiffly instead of in the rail's web: ")
    up, side, most, c, long, rows = kn; say(f"\nKNEE, bar {K_['bar'][0]} x {K_['bar'][1]}, up to {long:.0f} between bolts; {up / 1000:.1f} kN at 1 g, {side / 1000:.1f} for 1 g sideways, most {most / 1000:.1f} ({c})")
    for k in r:
        s_ = seat(k); d = s_["d"]; g1, g2 = (1 / (d @ v["give"].T @ d) / 1000 for v in (s_, r[k])); top = (0,)
        for (c_, e, a) in fork_["SEAT"]:
            if c_ != ONE or e != k: continue
            v = [np.r_[fork_["SEAT"][n, e, a], fork_["KN"][n, e, a] * d] for n in (ONE, SIDE)]; u_, v_ = (seat_toe(s_, np.einsum("c,cns->ns", w_, s_["S"])) for w_ in (v[0], 10 * (v[1] - v[0]))); top = max(top, (shake(u_, v_, spot, w["side_high"]), shake(u_, v_, spot), u_, v_))
        hard = max((seat_toe(s_, np.einsum("c,cns->ns", np.r_[fork_["SEAT"][n], fork_["KN"][n] * d], s_["S"])), n[0]) for n in fork_["SEAT"] if n[1] == k)
        worst_ = (0,)
        for (x, a, h, m), (_, _, h2, m2) in zip(F[ONE][1], F[SIDE][1]):
            if end_of(x) == k: use(k); u_, v_ = (bracket_toe(r[k], np.einsum("c,cns->ns", loads(*q_), r[k]["S"]), k) for q_ in ((h, m), (10 * (h2 - h), 10 * (m2 - m)))); worst_ = max(worst_, (shake(u_, v_, spot, w["side_high"]), shake(u_, v_, spot), u_, v_))
        say(f"  {k}: tube beside the lower block's weld, solid of {s_['n']}: {top[1]:.2f} and {top[0]:.2f} ({top[2]:.0f}, {top[3]:.0f}); upper bracket's foot beside its ears' weld, in the hanger's solid: {worst_[1]:.2f} and {worst_[0]:.2f} ({worst_[2]:.0f}, {worst_[3]:.0f}); strength of the tube there {hard[0]:.0f} of {tb['yield']}, {tb['yield'] / hard[0] / 1.2:.2f} times with 60% on one axle ({hard[1]}); give of the joints {g1:.0f} and {g2:.0f} kN/mm, together {1 / (1 / g1 + 1 / g2):.0f}, taken {K_['give'][k]}")
    for n, v, lim in rows: say(f"  by hand, {n}: {v:.1f} of {lim:.1f}, use {v / lim:.2f}")
    say(f"  rails' safety in the frame's hardest case with the knees {min(v[0] for c_, v in F.items()):.2f}")
    say("\nSTRENGTH, 1.5 asked, all of the frame's load cases, largest stress led to the weld's edge against yield; second number: 60% on one axle, all loads times 1.2"); top = {}
    for k, q in r.items():
        use(k); X = q["X"]; sp = spots(q); away = (X[:, 2] < 560) & (abs(X[:, 1]) <= p["t"] / 2 + .01) & (np.hypot(np.maximum(abs(X[:, 0]) - 51, 0), np.maximum(abs(X[:, 2] - ZT) - 76, 0)) > D["weld"]["leg"])
        for c in CASES:
            for x, s, h_, m in F[c][1]:
                if end_of(x) == k:
                    S = np.einsum("c,cns->ns", loads(h_, m), q["S"]); b = hot(sp, S)
                    for n, v, y in (("plate away from the weld", mises(S[away]).max(), p["yield"]), ("tube beside the weld", max(v for n, v in b.items() if "tube" in n), tb["yield"]), ("plate beside the weld", max(v for n, v in b.items() if "plate" in n), p["yield"]), ("through the weld", throat(move(h_, [0, 0, 366.], [0, 0, ZT])), 262.)): top[n] = max(top.get(n, (0,)), (v / y, v, y, f"{k}, {c}"))
    for n, (_, v, y, c) in top.items(): say(f"  {n}: {v:.0f} of {y:.0f}, {y / v:.2f} times, {y / v / 1.2:.2f} with 60% on one axle ({c}){'' if y / v / 1.2 >= 1.5 else '   UNDER 1.5'}")
    say(f"\nWEIGHT, kg\n  plates: front {r['front']['kg']:.1f}, rear {r['rear']['kg']:.1f} each\n  all four plates with {metal:.1f} of weld {plates:.1f}, thicker wall of both axle tubes {more:.1f}, four knees {knees:.1f}, together {tot:.1f}; the welded state before {D['last']['total']}, with clamps {D['before']['total']}, first booked {D['before']['booked']}")
    (HERE / "axle_hanger.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__": main()
