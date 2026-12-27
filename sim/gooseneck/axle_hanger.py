# SPDX-License-Identifier: GPL-3.0-or-later
"""Axle hanger: cures for its long life by hand, then the chosen one, a plate welded round the axle tube, as one solid with a piece of tube in CalculiX. Forces from the frame model.
Run with the toolset loaded and ccx on the path:  python sim/gooseneck/axle_hanger.py     writes axle_hanger.txt
Left out: the push of the axle's rubber on the tube from inside, stress left by welding, the rail's web behind the plate, the axle's rubber."""
import os, shutil, subprocess, tempfile
from pathlib import Path
import numpy as np, yaml
import neck_frame as N, savings as V, rail_local as R
HERE = Path(__file__).resolve().parent; D = yaml.safe_load((HERE / "axle_hanger.yaml").read_text(encoding="utf-8")); ES = 210000.; TL = 150.; Y0 = 715.; ZT = sum(D["tube"]["z"]) / 2
BOTH = {k: dict(D[g][k]) for g, k in (("plate", "t"), ("tube", "wall"), ("tube", "corner"))}; NOW = {k: dict(BOTH[k]) for k in ("t", "wall")}; SAFE = D["safety"]
def use(end): D["plate"]["t"], D["tube"]["wall"], D["tube"]["corner"] = (BOTH[k][end] for k in ("t", "wall", "corner"))      # which axle the solid is drawn for
def end_of(x): return "front" if x < 5500 else "rear"
CASES = ("one g", "shock 3 g", "braking 0.8 g, all wheels", "side 0.5 g", R.SB, "one wheel 100 mm up"); FREE = [0.]
def limit(cls): return V.W80 * cls / 80 / 1.2                               # 1.2: 60% on one axle
def move(w, a, b): return np.r_[w[:3], w[3:] + np.cross(np.array(a) - np.array(b), w[:3])]      # the same load, told at b


_build = N.build
def lean_build(*a, **k):
    f = _build(*a, **k); I = lambda w, b, h: (b * h ** 3 - (b - 2 * w) * (h - 2 * w) ** 3) / 12; u, h = 2 * D["tube"]["half"], D["tube"]["z"][1] - D["tube"]["z"][0]
    for m, (n, i, j, q) in enumerate(f.bars):                             # both axles have a plate and a tube of their own; the frame file knows one of each
        e = end_of(f.n[i][0]); r = NOW["t"][e] / N.Q["axle"]["plate"][1]; w, w0 = NOW["wall"][e], N.Q["axle"]["wall"]
        if n == "hanger": f.bars[m] = (n, i, j, {**q, **{c: q[c] * r for c in ("A", "Iz", "Aw", "zy")}, "Iy": q["Iy"] * r ** 3, "J": q["J"] * r ** 3, "Wt": q["Wt"] * r * r})
        if n == "axle tube": f.bars[m] = (n, i, j, {**q, "A": q["A"] * w / w0, "J": q["J"] * w / w0, "Iy": q["Iy"] * I(w, u, h) / I(w0, u, h), "Iz": q["Iz"] * I(w, h, u) / I(w0, h, u)})
    if FREE[0]:                                                          # a hinge between hanger and tube: 1 mm of bar that turns easily about the road's direction
        nm = {i: n for n, *ij, _ in f.bars for i in ij}; big = dict(A=145., Iz=5e5, J=4e6, Aw=1, zy=1, yz=1, Wt=1, k=1, kg=0, mat="steel")
        for m, (i, j, *t) in enumerate(f.links):
            if nm.get(i) == "hanger" and nm.get(j) == "axle tube": x, y, z = f.n[i]; q = f.node(x, y, z - 1, new=True); f.bars.append(("arm", i, q, {**big, "Iy": FREE[0] / N.E})); f.links[m] = (q, j)
    return f
def frame_forces(cases=CASES, free=0.):
    """{case: (safety of the rail, [(x, side, load of the tube on the hanger at z 366, load of the tube's middle part on this end)])}, frame alone; both sides turned so that y points outward."""
    FREE[0] = free; N.Q["axle"]["wall"] = 9.53; N.build = lean_build; o = {}; turn = lambda w, s: w * [1, s, 1, s, 1, s]
    try:
        for c in cases:
            f, st, *_ = N.run(c, share=V.SHARES[1], step=100, shell=False); han, mid = {}, {}
            for n, ix, k, T, q, a, b in f.el:
                F = T.T @ k @ T @ f.u[ix]
                if n == "hanger" and abs(b[2] - 366) < 1: han[round(a[0]), int(np.sign(a[1]))] = turn(F[6:], np.sign(a[1]))
                if n == "axle tube":
                    for p, r, w in ((a, b, F[6:]), (b, a, F[:6])):
                        if abs(abs(p[1]) - Y0) < 1: s = np.sign(p[1]); mid[round(a[0]), int(s)] = move(turn(w, s), [0, abs(r[1]) - Y0, ZT], [0, 0, ZT])
            o[c] = (N.MT["aluminium"]["fy"] / st["rail"][0], [(*k, w, mid[k]) for k, w in sorted(han.items())])
    finally: N.build = _build
    return o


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


def solve(end, h=4., H=22., hb=7., face=False):
    """Plate and tube as one solid, plate held at its bolts; face: held only where it lies on the rail's web, free to turn under the washer. Unit loads on both ends of the tube, told at the tube's middle. Stress at every node for each, kg."""
    import gmsh                                                       # only here, so that the hand sums run without it
    use(end); p, t = D["plate"], D["tube"]; bolts = p["bolts"][end]; T = p["t"] / 2; gmsh.initialize(); gmsh.option.setNumber("General.Terminal", 0); gmsh.model.add("w"); o = gmsh.model.occ
    try:
        half = [tuple(q) for q in p["outline"]]; pt = [o.addPoint(x, -T, z) for x, z in [*half, *((-x, z) for x, z in reversed(half))]]; pl = [q for q in o.extrude([(2, o.addPlaneSurface([o.addCurveLoop([o.addLine(i, j) for i, j in zip(pt, pt[1:] + pt[:1])])]))], 0, 2 * T, 0) if q[0] == 3]
        def ring(q): w, hh = 2 * t["half"] - 2 * q, t["z"][1] - t["z"][0] - 2 * q; f = o.addRectangle(-w / 2, -hh / 2, 0, w, hh, roundedRadius=t["corner"] - q); v = [e for e in o.extrude([(2, f)], 0, 0, 2 * TL) if e[0] == 3]; o.rotate(v, 0, 0, 0, 1, 0, 0, np.pi / 2); o.translate(v, 0, TL, ZT); return v
        pl = o.cut(pl, ring(0))[0]; o.synchronize(); kg = o.getMass(3, max(pl, key=lambda q: o.getMass(*q))[1]) * 7.85e-6; body = o.fuse(pl, o.cut(ring(0), ring(t["wall"]))[0] + bead(o, T))[0]; o.synchronize(); assert len(body) == 1, body
        m = gmsh.model.mesh; f = m.field; f.add("Box", 1); w = t["half"]
        for k, v in dict(VIn=h, VOut=H, XMin=-w - 22, XMax=w + 22, YMin=-28, YMax=28, ZMin=p["outline"][-1][1] - 15, ZMax=t["z"][1] + 22, Thickness=70).items(): f.setNumber(1, k, v)
        f.add("Box", 2); [f.setNumber(2, k, v) for k, v in dict(VIn=hb, VOut=H, XMin=-230, XMax=230, YMin=-T - 1, YMax=T + 1, ZMin=560, ZMax=690, Thickness=40).items()]; f.add("Min", 3); f.setNumbers(3, "FieldsList", [1, 2])
        f.setAsBackgroundMesh(3)
        for k, v in dict(MeshSizeExtendFromBoundary=0, MeshSizeFromPoints=0, MeshSizeFromCurvature=0, ElementOrder=2, HighOrderOptimize=1).items(): gmsh.option.setNumber("Mesh." + k, v)
        m.generate(3); tg, xy, _ = m.getNodes(); P = dict(zip(map(int, tg), xy.reshape(-1, 3))); E = m.getElements(3)[2][0].reshape(-1, 10).astype(int)[:, [0, 1, 2, 3, 4, 5, 6, 7, 9, 8]]
    finally: gmsh.finalize()
    ids = sorted(map(int, np.unique(E))); X = np.array([P[i] for i in ids]); T_ = ["*NODE, NSET=NALL"] + [f"{i},{x[0]:.6f},{x[1]:.6f},{x[2]:.6f}" for i, x in zip(ids, X)] + ["*ELEMENT, TYPE=C3D10, ELSET=A"] + [f"{k + 1}," + ",".join(map(str, e)) for k, e in enumerate(E)] + ["*MATERIAL, NAME=S", "*ELASTIC", f"{ES},.3", "*SOLID SECTION, ELSET=A, MATERIAL=S"]
    fix = [i for i, x in zip(ids, X) if any((x[0] - q) ** 2 + (x[2] - z) ** 2 <= 225 for q in bolts for z in p["bolt_z"]) and (not face or x[1] > T - .01)]; T_ += ["*BOUNDARY"] + [f"{i},1,3" for i in fix]; free = max(ids) + 1; ends = []
    for y in (-TL, TL): T_ += ["*NODE"] + [f"{free + j},0,{y},{ZT}" for j in (0, 1)] + [f"*NSET, NSET=E{free}"] + [f"{i}," for i, x in zip(ids, X) if abs(x[1] - y) < 1e-4] + [f"*RIGID BODY, NSET=E{free}, REF NODE={free}, ROT NODE={free + 1}"]; ends.append((free, y)); free += 2
    for q, y in ends:
        for a in range(6): u = np.eye(6)[a] * (1e4 if a < 3 else 1e6); w = move(u, [0, 0, ZT], [0, y, ZT]); T_ += ["*STEP", "*STATIC", "*CLOAD, OP=NEW"] + [f"{q + d // 3},{d % 3 + 1},{w[d]:.4f}" for d in range(6)] + ["*EL FILE", "S", "*END STEP"]
    w = Path(tempfile.mkdtemp(prefix="hanger_"))
    try:
        (w / "m.inp").write_text("\n".join(T_) + "\n"); q = subprocess.run(["ccx", "-i", "m"], cwd=w, capture_output=True, text=True, timeout=1500, env={**os.environ, "OMP_NUM_THREADS": "6"}); S, cur = [], None
        if "Job finished" not in q.stdout or "*ERROR" in q.stdout: raise RuntimeError(q.stdout[-1500:])
        for r in open(w / "m.frd"):
            if r.startswith(" -4"): cur = {} if r.split()[1] == "STRESS" else None; S += [cur] if cur is not None else []
            elif r.startswith(" -1") and cur is not None: v = [float(r[13 + 12 * i:25 + 12 * i]) for i in range(6)]; cur[int(r[3:13])] = [v[0], v[1], v[2], v[3], v[5], v[4]]
            elif r.startswith(" -3"): cur = None
    finally: shutil.rmtree(w, ignore_errors=True)
    assert len(S) == 12; return dict(X=X, S=np.array([[s[i] for i in ids] for s in S]) / np.tile([1e4] * 3 + [1e6] * 3, 2)[:, None, None], kg=kg, n=len(E))


def loads(han, mid): return np.r_[mid, move(han, [0, 0, 366.], [0, 0, ZT]) - mid]      # middle part of the tube on the inner end, wheel and arm on the outer end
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


def bolted(q, S, cols, z=581.):
    """Stress straight up in the plate just under the lower bolts, on each face, mean over the strip that belongs to one bolt, with its hole taken off; and the largest stress beside a washer, led to its edge. The model holds a disc of 30 at every bolt quite stiff."""
    from scipy.spatial import cKDTree
    X, T = q["X"], D["plate"]["t"] / 2; cut = [-225., *((a + b) / 2 for a, b in zip(cols, cols[1:])), 225.]; best, peak = (0, 0), 0
    for s in (1, -1):
        i = np.where(abs(X[:, 1] - s * T) < .01)[0]; tr = cKDTree(X[i][:, [0, 2]])
        def at(p): d, n = tr.query(p, 4); d = 1 / np.maximum(d, .05) ** 2; return np.einsum("pk,pkm->pm", d / d.sum(1)[:, None], S[i[n]])
        for c, a, b in zip(cols, cut, cut[1:]): best = max(best, (abs(at(np.c_[np.linspace(a + 1, b - 1, 25), np.full(25, z)])[:, 2].mean()) * (b - a) / (b - a - 17.5), c))
        w = np.linspace(np.pi, 2 * np.pi, 13); ring = lambda r: at(np.array([(c + r * np.cos(v), 600 + r * np.sin(v)) for c in cols for v in w])); peak = max(peak, abs(np.linalg.eigvalsh(tensor(1.67 * ring(15 + .8 * T) - .67 * ring(15 + 2 * T)))).max())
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


def main():
    V.setup(); out = []; say = lambda s="": (print(s, flush=True), out.append(s)); L, p = D["life"], D["plate"]; NOW["t"], NOW["wall"] = ({k: D["last"][g] for k in BOTH[g]} for g in ("t", "wall")); F0 = frame_forces(("one g",)); old = at_bolts(F0); NOW.update({k: dict(BOTH[k]) for k in ("t", "wall")}); F = frame_forces(); spot, edge, root = (limit(L[k]) for k in ("hot_spot_class", "edge_class", "root_class"))
    say(f"AXLE HANGER. SIMULATED with CalculiX and the frame model, hand sums CALCULATED; sections ASSUMED. Design stage, shaker test planned. {V.SHARES[1]:.1%} of 5,670 kg on the hitch, frame alone.")
    say(f"Stress at 1 g that lasts 80,000 km three times, before the safety factor of 1.35 where a crack endangers people; lines that say 1.35 have it in: cut edge {edge:.1f}, beside a weld {spot:.1f} (stress led to the toe), through a weld {root:.1f}, at the bolts {L['at_bolts']}"); say("\nCURES BY HAND, stress at 1 g of what lasts, kg for all four hangers against the drawing of 2026-12-26")
    for n, s, lim, w in hand(F0): say(f"  {n}: {s:.0f} of {lim:.0f}, use {s / lim:.2f}; {w:+.1f} kg")
    free = frame_forces(("side 0.5 g", R.SB), 1e6); say(f"  3 the tube may lean freely in its clamp: the rails then take the side push alone: safety {min(v[0] for v in free.values()):.2f} of 1.5 asked; about -4 kg")
    a, b = fold(); say(f"  4 bolts press the tube against a wide seat: the shoe stands on the tube's flat, {D['clamp_tried']['wall_at'] - D['clamp_tried']['flat_to']:.1f} inside its walls; {D['clamp_tried']['bolt_kN']} kN a bolt bend the wall to {a:.0f} and the flat to {b:.0f} of {D['tube']['yield']}: yields there while the bolts are tightened, so the pull is lost, and in the hard cases more is asked. WITHDRAWN; shoes that hold the corners are still to be looked at")
    say(f"  5 plate of {D['last']['t']} welded round a tube of {D['last']['wall']} wall, both axles alike: at the bolts by hand front {old['front']:.0f}, rear {old['rear']:.0f} of {L['at_bolts']}, {SAFE * old['rear'] / L['at_bolts']:.2f} with 1.35, MISSES; {D['last']['total'] - D['before']['total']:+.1f} kg"); r = {k: solve(k) for k in p["bolts"]}; tb = D["tube"]; area = lambda w: 4 * w * (tb["half"] + (tb["z"][1] - tb["z"][0]) / 2 - w); more = sum(tb["long"] * (area(w) - area(tb["was_wall"])) * 7.85e-6 for w in BOTH["wall"].values()); metal = 4 * D["weld"]["leg"] ** 2 * path()[:, 4].sum() * 7.85e-6; plates = 2 * sum(q["kg"] for q in r.values()) + metal; tot = plates + more; say(f"  6 THE SAME, front plate {BOTH['t']['front']} on a wall of {BOTH['wall']['front']}, rear {BOTH['t']['rear']} on {BOTH['wall']['rear']} (chosen): model below; {tot - D['before']['total']:+.1f} kg")
    say(f"\nPLATE AND TUBE AS ONE SOLID, {r['front']['n']} and {r['rear']['n']} tetrahedra of 10 nodes\nLIFE, stress at 1 g, use of the limit, over 1 misses; edges of the welds as welded, without the 1.35 but where it says so")
    ground = D["toe_ground"]; worst = lambda res: max(v[0] for n, v in res.items() if "beside" in n); tell = lambda res: "; ".join(f"{n} {v[1]:.0f}, use {v[0]:.2f} ({v[2]} side)" for n, v in res.items()) + f". Hardest weld's edge {worst(res):.2f} as welded, {worst(res) / ground:.2f} ground smooth, WITH 1.35 {SAFE * worst(res):.2f} and {SAFE * worst(res) / ground:.2f}"
    def judge(q, name):
        use(name); sp, res = spots(q), {}; X = q["X"]; hold = (0,); e_ = (abs(abs(X[:, 1]) - p["t"] / 2) > .5) & (X[:, 2] < 560) & (np.hypot(np.maximum(abs(X[:, 0]) - 51, 0), np.maximum(abs(X[:, 2] - ZT) - 76, 0)) > 18) & (abs(X[:, 1]) < p["t"] / 2)
        for x, s, h, m in F["one g"][1]:
            if x != (5056 if name == "front" else 5956): continue
            S = np.einsum("c,cns->ns", loads(h, m), q["S"]); v = {**{n: (k, spot) for n, k in hot(sp, S).items()}, "plate's edge": (abs(np.linalg.eigvalsh(tensor(S[e_]))).max(), edge), "through the weld, by hand": (throat(move(h, [0, 0, 366.], [0, 0, ZT])), root)}
            hold = max(hold, (*bolted(q, S, p["bolts"][name]), "sun" if s < 0 else "door"))
            for n, (k, lim) in v.items(): res[n] = max(res.get(n, (0,)), (k / lim, k, "sun" if s < 0 else "door"))
        res["hold"] = hold; return res
    by_hand = at_bolts(F)
    def show(q, k, lead):
        res = judge(q, k); m, c, e, s = res.pop("hold"); say(lead + tell(res)); say(f"    at the lower bolts, limit {L['at_bolts']}: by hand over the whole width {by_hand[k]:.0f}; in the solid {m:.0f} over the strip of the bolt at {c} ({s} side), use {m / L['at_bolts']:.2f}, WITH 1.35 {SAFE * m / L['at_bolts']:.2f}; beside a washer {e:.0f} of {edge:.0f} for plain plate, with 1.35 {SAFE * e / edge:.2f}")
    for k, q in r.items(): show(q, k, f"  {k}: ")
    fine = solve("rear", 2.7, 18., 5.); show(fine, "rear", f"  check with {fine['n']} tetrahedra, rear: ")
    show(solve("rear", face=True), "rear", "  the same solid, rear, held only on the face that lies against the rail: ")
    t = D["tube"]; u, h = 2 * t["half"], t["z"][1] - t["z"][0]
    for k in r: use(k); v_, g_ = u - 2 * t["wall"], h - 2 * t["wall"]; bend = max(abs(m[3]) * h / 2 / ((u * h ** 3 - v_ * g_ ** 3) / 12) + abs(m[5]) * u / 2 / ((h * u ** 3 - g_ * v_ ** 3) / 12) for x, *_, m in F["one g"][1] if end_of(x) == k); say(f"  {k} tube by hand, plain bending inside the hanger: {bend:.0f} at 1 g; the frame model's sum holds it to weld class 50, {limit(50):.1f}")
    say("\nSTRENGTH, 1.5 asked, all of the frame's load cases, largest stress led to the weld's edge against yield; second number: 60% on one axle, all loads times 1.2"); w = {}
    for k, q in r.items():
        use(k); X = q["X"]; sp = spots(q); away = (X[:, 2] < 560) & (abs(X[:, 1]) <= p["t"] / 2 + .01) & (np.hypot(np.maximum(abs(X[:, 0]) - 51, 0), np.maximum(abs(X[:, 2] - ZT) - 76, 0)) > D["weld"]["leg"])
        for c in CASES:
            for x, s, h_, m in F[c][1]:
                if x == (5056 if k == "front" else 5956):
                    S = np.einsum("c,cns->ns", loads(h_, m), q["S"]); b = hot(sp, S)
                    for n, v, y in (("plate away from the weld", mises(S[away]).max(), p["yield"]), ("tube beside the weld", max(v for n, v in b.items() if "tube" in n), t["yield"]), ("plate beside the weld", max(v for n, v in b.items() if "plate" in n), p["yield"]), ("through the weld", throat(move(h_, [0, 0, 366.], [0, 0, ZT])), 262.)): w[n] = max(w.get(n, (0,)), (v / y, v, y, f"{k}, {c}"))
    for n, (_, v, y, c) in w.items(): say(f"  {n}: {v:.0f} of {y:.0f}, {y / v:.2f} times, {y / v / 1.2:.2f} with 60% on one axle ({c}){'' if y / v / 1.2 >= 1.5 else '   UNDER 1.5'}")
    say(f"\nWEIGHT, kg\n  plates: front {r['front']['kg']:.1f}, rear {r['rear']['kg']:.1f}\n  all four plates with {metal:.1f} of weld {plates:.1f}, thicker wall of both axle tubes {more:.1f}, together {tot:.1f}, no clamps; the state before {D['last']['total']}, with clamps {D['before']['total']}, first booked {D['before']['booked']}")
    (HERE / "axle_hanger.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__": main()
