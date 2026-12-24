# SPDX-License-Identifier: GPL-3.0-or-later
"""One lower rail as thin plates in CalculiX, cut free from neck_frame.py: what the open channel sees where the axles hang and where cross-members meet it. SIMULATED.
Every force the 3D frame puts on the rail is laid on the patch where it really acts, as nodal forces only, so no patch is stiffened by its neighbour (safe side). The loads balance on their own; six supports only stop drifting.
Run with the toolset loaded and py/Library/mingw-w64/bin on the path:  python sim/gooseneck/rail_local.py     writes rail_local.txt"""
import os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
import neck_frame as N
from frame3d import props
Q = N.Q; C12 = Q["sections"]["C12"]; PL = N.CH["frame"]["web_plate"]["t"]; ES = N.MT["aluminium"]["E"]
skew = lambda r: np.array([[0, r[2], -r[1]], [-r[2], 0, r[0]], [r[1], -r[0], 0]])


def loads(f, s):
    """[(kind, point, force, moment about the point)] on the rail of side s."""
    X = np.array(f.n); rail = {i for n, i, j, q in f.bars if n == "rail" for i in (i, j) if X[i][1] * s > 0}; kind = {}
    for n, i, j, q in f.bars: kind.setdefault(i, n); kind.setdefault(j, n)
    out = [("floor", X[i], np.array([f.f.get((i, a), 0.) for a in range(3)]), np.array([f.f.get((i, a), 0.) for a in (3, 4, 5)])) for i in sorted(rail)]
    for i, j in f.links:
        if (i in rail) == (j in rail): continue
        r = X[j] - X[i]; B = np.zeros((6, 12)); B[:, :6] = -np.eye(6); B[:, 6:] = np.eye(6); B[:3, 3:6] -= skew(r); u = np.r_[f.u[6 * i:6 * i + 6], f.u[6 * j:6 * j + 6]]; g = -B.T @ np.diag([1e7] * 3 + [1e11] * 3) @ B @ u; me, ot = (i, j) if i in rail else (j, i); k = g[:6] if me == i else g[6:]; out.append((kind[ot], X[me], k[:3], k[3:]))
    return out


def solve(f, s, h=20, plates=True, floor=False):
    """floor: the glued floor holds the top flange sideways, as in daily use. Without it: the glue has let go."""
    d, b, tf, tw = (C12[k] for k in ("d", "b", "tf", "tw")); c = props(C12)["c"]; zc = Q["rail"]["z"]; yw = s * (Q["rail"]["y"] - c + tw / 2); yo = s * (Q["rail"]["y"] - c + b); x0, x1 = Q["rail"]["x"]; zt, zb = zc + d / 2 - tf / 2, zc - d / 2 + tf / 2; hg = Q["axle"]; ld = loads(f, s)
    hx = sorted({round(float(p[0])) for k, p, *_ in ld if k == "hanger"}); cx = sorted({round(float(p[0])) for k, p, *_ in ld if k == "cross-members"})
    pat = {"hanger": (hg["plate"][0] / 2, 578, 684), "cross-members": (38, zb, zt), "lap": (25, zc - 100, zc + 100), "lap corner": (25, zc - 100, zc + 100), "arm": (60, zt, zt)}
    grid = lambda pts: np.concatenate([[pts[0]]] + [np.linspace(a, e, max(1, round((e - a) / h)) + 1)[1:] for a, e in zip(pts, pts[1:])]); uniq = lambda v: [v[0]] + [q for p, q in zip(sorted(v), sorted(v)[1:]) if q - p > 1]
    webs = [(x - 240, x + 240) for x in hx] + [(x - 38, x + 38) for x in cx] + [(2250, 3100)] if plates else []; xs = grid(uniq(sorted({x0, x1, *[min(max(q, x0), x1) for a in webs for q in a]}))); zs = grid([zb, 578, 684, zt]); ys = np.linspace(yw, yo, max(2, round(b / h)) + 1)
    nid, P, els = {}, [], {}
    def nd(p):
        k = tuple(round(float(q), 1) for q in p)
        if k not in nid: nid[k] = len(P); P.append(p)
        return nid[k]
    def sheet(name, A, B, g):
        for a0, a1 in zip(A, A[1:]):
            for b0, b1 in zip(B, B[1:]):
                am, bm = (a0 + a1) / 2, (b0 + b1) / 2; k = name if name != "WEB" or not any(p - 1 <= am <= q + 1 for p, q in webs) else "WEBP"; els.setdefault(k, []).append([nd(g(a_, b_)) for a_, b_ in ((a0, b0), (a1, b0), (a1, b1), (a0, b1), (am, b0), (a1, bm), (am, b1), (a0, bm))])
    sheet("WEB", xs, zs, lambda a, e: (a, yw, e)); sheet("TOP", xs, ys, lambda a, e: (a, e, zt)); sheet("BOT", xs, ys, lambda a, e: (a, e, zb)); P = np.array(P); F = np.zeros_like(P); spots = []
    for k, p, g, m in ld:
        if k == "floor":
            if not (np.abs(g).any() or np.abs(m).any()): continue
            ids = np.where((abs(P[:, 2] - zt) < 1) & (abs(P[:, 0] - p[0]) <= 60))[0]
        else:
            w, lo, hi = pat[k]; z0 = zt if k == "arm" else None; ids = np.where((abs(P[:, 0] - min(max(p[0], x0 + w), x1 - w)) <= w + 1) & (P[:, 2] >= lo - 1) & (P[:, 2] <= hi + 1) & ((abs(P[:, 1] - yw) < 1) if k != "arm" else (abs(P[:, 2] - zt) < 1)))[0]; spots.append((p[0], w, lo, hi, k))
        A = np.vstack([np.vstack([np.eye(3), np.cross(np.eye(3), P[i] - p, axisa=1, axisb=0).T * -1 if False else np.array([[0, -(P[i] - p)[2], (P[i] - p)[1]], [(P[i] - p)[2], 0, -(P[i] - p)[0]], [-(P[i] - p)[1], (P[i] - p)[0], 0]])]).T for i in ids]).T
        q, *_ = np.linalg.lstsq(A, np.r_[g, m] * np.r_[1, 1, 1, 1, 1, 1], rcond=None); e = np.abs(A @ q - np.r_[g, m]); assert e[:3].max() < 1 and e[3:].max() < 1e4, (k, e); F[ids] += q.reshape(-1, 3)
    sm = np.r_[F.sum(0), np.cross(P, F).sum(0)]
    tp = (tw ** 3 + PL ** 3) ** (1 / 3) if plates else tw; t = ["*NODE, NSET=NALL"] + [f"{i + 1},{p[0]:.4f},{p[1]:.4f},{p[2]:.4f}" for i, p in enumerate(P)]; own = []
    for k, v in els.items():
        t.append(f"*ELEMENT, TYPE=S8R, ELSET={k}")
        for q in v: own.append((k, P[q[:4]].mean(0))); t.append(f"{len(own)}," + ",".join(str(i + 1) for i in q))
    t += ["*MATERIAL, NAME=AL", "*ELASTIC", f"{ES},0.33"] + [r for k, th in (("WEB", tw), ("WEBP", tp), ("TOP", tf), ("BOT", tf)) if k in els for r in (f"*SHELL SECTION, ELSET={k}, MATERIAL=AL", f"{th}")]; at = lambda x, z: int(np.argmin(np.abs(P - [x, yw, z]).sum(1))) + 1
    t += ["*BOUNDARY", f"{at(x0, zb)},1,3", f"{at(x1, zb)},2,3", f"{at(x0, zt)},2,2"] + ([f"{i + 1},2,2" for i in np.where(abs(P[:, 2] - zt) < 1)[0]] if floor else []) + ["*STEP", "*STATIC", "*CLOAD"] + [f"{i + 1},{a + 1},{F[i, a]:.5f}" for i, a in zip(*np.where(np.abs(F) > 1e-6))] + ["*NODE PRINT, NSET=NALL", "RF,U", "*ELSET, ELSET=ALL", ",".join(els), "*EL PRINT, ELSET=ALL", "S", "*END STEP"]
    w = Path(tempfile.mkdtemp(prefix="rail_")); (w / "m.inp").write_text("\n".join(t) + "\n"); o = subprocess.run(["ccx", "-i", "m"], cwd=w, capture_output=True, text=True, timeout=900, env={**os.environ, "OMP_NUM_THREADS": "2"})
    if "ERROR" in o.stdout or not (w / "m.dat").exists(): raise RuntimeError(o.stdout[-1500:])
    bl = re.split(r"\n\s*\n", (w / "m.dat").read_text()); num = lambda q: np.array([[float(v) for v in r.split()[:8]] for r in q.strip().splitlines()]); st = np.vstack([num(bl[i + 1]) for i, q in enumerate(bl[:-1]) if "stresses" in q]); rf = np.abs(np.vstack([num(bl[i + 1]) for i, q in enumerate(bl[:-1]) if "forces (" in q])[:, 1:4] - F)[[at(x0, zb) - 1, at(x1, zb) - 1]][:, [0, 2]].max(); S = st[:, 2:8]
    vm = np.sqrt(.5 * ((S[:, 0] - S[:, 1]) ** 2 + (S[:, 1] - S[:, 2]) ** 2 + (S[:, 2] - S[:, 0]) ** 2) + 3 * (S[:, 3:] ** 2).sum(1)); cen = np.array([own[int(e) - 1][1] for e in st[:, 0]]); part = np.array([own[int(e) - 1][0] for e in st[:, 0]]); res = {}
    near = np.zeros(len(cen), bool)
    for x, w_, lo, hi, k in spots: near |= (abs(cen[:, 0] - x) < w_ + 1.5 * h) & (cen[:, 2] > lo - 1.5 * h) & (cen[:, 2] < hi + 1.5 * h) & (abs(cen[:, 1] - yw) < 1)
    for lab, z in (("top flange", part == "TOP"), ("bottom flange", part == "BOT"), ("web away from joints", (part == "WEB") & ~near), ("web at joints", near | (part == "WEBP"))):
        if z.any(): i = np.argmax(np.where(z, vm, 0)); res[lab] = (round(float(vm[i])), [round(float(v)) for v in cen[i]])
    a = (abs(cen[:, 0] - hx[0]) < 300) & (part != "WEBP") & ~near; i = np.argmax(np.where(a & ((part == "TOP") | (part == "BOT")), vm, 0)); res["flanges at the front axle"] = (round(float(vm[i]), 1), [round(float(v)) for v in cen[i]])
    return res, len(own), float(max(np.abs(sm[:3]).max(), np.abs(sm[3:]).max() / 1000)), float(rf)


CASES = [("3 g, frame alone", "shock 3 g", dict(shell=False)), ("3 g, shell clamped", "shock 3 g", {}), ("side 0.5 g, frame alone", "side 0.5 g", dict(shell=False)), ("side 0.5 g and braking 0.4 g, frame alone", "side 0.5 g and braking 0.4 g", dict(shell=False)), ("side 0.5 g and braking 0.4 g, shell hinged", "side 0.5 g and braking 0.4 g", dict(joint="hinged")), ("1 g, frame alone", "one g", dict(shell=False))]


def main():
    Q["cases"]["one g"] = {"up": 1}; fy = N.MT["aluminium"]["fy"]; jobs = []
    for lab, c, k in CASES:
        f, *_ = N.run(c, share=.21, **k)
        for s in (-1, 1): jobs.append((lab, s, f, 20))
        if "braking" in lab and "alone" in lab or lab.startswith("3 g, frame"): jobs += [(lab, s, f, 12) for s in (-1, 1)]
    with ThreadPoolExecutor(4) as ex: R = list(ex.map(lambda j: solve(j[2], j[1], j[3]), jobs))
    out = [f"{lab}, {'sun side' if s < 0 else 'door side'}, mesh {h} mm, {n} plates, loads out of balance {b:.1f} N, support force {rf:.1f} N: " + "; ".join(f"{k} {v[0]} N/mm2 (safety {fy / max(v[0], 1e-9):.2f}) at {v[1]}" for k, v in r.items()) for (lab, s, f, h), (r, n, b, rf) in zip(jobs, R)]
    print("\n".join(out)); (N.S.HERE / "rail_local.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__": main()
