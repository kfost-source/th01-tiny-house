# SPDX-License-Identifier: GPL-3.0-or-later
"""One lower rail as thin plates in CalculiX, cut free from neck_frame.py: what the open channel sees where the axles hang and where cross-members meet it. SIMULATED.
Every force the 3D frame puts on the rail is laid on the patch where it really acts, as nodal forces only, so no patch is stiffened by its neighbour (safe side). The loads balance on their own; six supports only stop drifting.
Stress is read at the surface of the plates: the solver lists it at 58% of the half thickness, the rest is drawn on in a straight line.
Run with the toolset loaded and py/Library/mingw-w64/bin on the path:  python sim/gooseneck/rail_local.py     writes rail_local.txt"""
import os, re, shutil, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
import neck_frame as N
from frame3d import props
from frame_loads import fatigue_1g
Q = N.Q; C12 = Q["sections"]["C12"]; PL = N.CH["frame"]["web_plate"]["t"]; ES = N.MT["aluminium"]["E"]; TOP = 700
S12 = props(C12)["Iy"] / props(C12)["zy"]; OVER = ((2250, 3100),)          # web plates beside those at the hangers and cross-members, from and to: the neck's overlap
skew = lambda r: np.array([[0, r[2], -r[1]], [-r[2], 0, r[0]], [r[1], -r[0], 0]])


def frame(case, low=True, **kw):
    """3D frame solved. low: side push of the house enters at the rail's middle, as neck_frame.py has it. False: at the top flange, where the floor sits; the rail is then twisted by it."""
    old = N.build
    def new(*a, **k):
        f = old(*a, **k); y, z = Q["rail"]["y"], Q["rail"]["z"]
        for (i, a_), v in list(f.f.items()):
            p = f.n[i]
            if a_ == 1 and abs(abs(p[1]) - y) < 1 and abs(p[2] - z) < 1: N.add(f.f, (i, 3), -(TOP - z) * v); N.add(f.f, (i, 2), np.sign(p[1]) * v * (TOP - z) / y)
        return f
    try:
        if not low: N.build = new
        return N.run(case, **kw)[0]
    finally: N.build = old


def bending(f, x):
    """Upright bending of both rails at x, kNm, sun side and door side."""
    out = []
    for s in (-1, 1):
        t = [(a[0], b[0], -(v := k @ T @ f.u[ix])[4], v[10]) for n, ix, k, T, q, a, b in f.el if n == "rail" and a[1] * s > 0]; a, b, m, n = min(t, key=lambda r: abs((r[0] + r[1]) / 2 - x)); out.append((m + (n - m) * (min(max(x, a), b) - a) / (b - a)) / 1e6)
    return np.array(out)


def loads(f, s):
    """[(kind, point, force, moment about the point)] on the rail of side s."""
    X = np.array(f.n); rail = {i for n, i, j, q in f.bars if n == "rail" for i in (i, j) if X[i][1] * s > 0}; kind = {}
    for n, i, j, q in f.bars: kind.setdefault(i, n); kind.setdefault(j, n)
    out = [("floor", X[i], np.array([f.f.get((i, a), 0.) for a in range(3)]), np.array([f.f.get((i, a), 0.) for a in (3, 4, 5)])) for i in sorted(rail)]
    for i, j, *turn in f.links:
        if (i in rail) == (j in rail): continue
        r = X[j] - X[i]; B = np.zeros((6, 12)); B[:, :6] = -np.eye(6); B[:, 6:] = np.eye(6); B[:3, 3:6] -= skew(r); u = np.r_[f.u[6 * i:6 * i + 6], f.u[6 * j:6 * j + 6]]; g = -B.T @ np.diag([turn[0] if turn else 1e7] * 3 + [1e11, 0 if turn else 1e11, 1e11]) @ B @ u; me, ot = (i, j) if i in rail else (j, i); k = g[:6] if me == i else g[6:]; out.append((kind[ot], X[me], k[:3], k[3:]))
    return out


def ends(x, cx):
    """Web plate behind a hanger. By the rule in chassis.yaml it may not stop beside a cross-member: it runs on past it."""
    w = N.CH["frame"]["web_plate"]; e = [x - w["half"], x + w["half"]]
    for i, s in enumerate((-1, 1)):
        for q in cx:
            if abs(e[i] - q) < w["past"]: e[i] = q + s * w["past"]
    return e


def solve(f, s, h=20, floor=False, over=OVER, web=PL, strap=(), end=600, hold=0, plates=True, arm=300, tubes=False, ribs=(), rib_t=6, thicker=(), back=None, hangers=(), knees=()):
    """floor: the glued floor holds the top flange sideways, as in daily use. Without it: the glue has let go.
    web: thickness of the web plates, mm. strap: [(TOP or BOT, from x, to x, mm)] flat bars bolted on a flange, counted as a thicker flange. end: length of flange that takes the load at the rail's two ends. hold: moves the six supports in from the ends, to show that they carry nothing. arm: half the length of flange that takes the force of one tie to the shell; the ties stand 600 mm apart for a floor that touches all along. tubes: with floor, the cross-members also hold the rail upright where they meet it; beam forces alone do not know that an open channel wants to roll. ribs: places x of upright plates of rib_t mm, welded or bolted between web and both flanges. thicker: [(from x, to x, mm)] web plates that stand in for the usual one there. back: (from x, to x, mm) the steel channel of the overlap lies flat on the web there and bends with it; it takes no pull or push along the plate. hangers: [(from x, to x, mm)] steel hanger plates bolted flat on the web's other face, the same way, only between their two rows of bolts. knees: [(x of the axle tube, point, force)] pushes that go into the web at two bolt columns of their own instead of over the whole hanger. Plates lie loose on each other: the thickness of the model carries their bending, the stress along the plate is then set back to the sum of the aluminium."""
    d, b, tf, tw = (C12[k] for k in ("d", "b", "tf", "tw")); c = props(C12)["c"]; zc = Q["rail"]["z"]; yw = s * (Q["rail"]["y"] - c + tw / 2); yo = s * (Q["rail"]["y"] - c + b); x0, x1 = Q["rail"]["x"]; zt, zb = zc + d / 2 - tf / 2, zc - d / 2 + tf / 2; hg = Q["axle"]; ld = loads(f, s)
    hx = sorted({round(float(p[0])) for k, p, *_ in ld if k == "hanger"}); cx = sorted({round(float(p[0])) for k, p, *_ in ld if k == "cross-members"})
    for x, at, g in knees:                                             # the knee's push goes in at its own two bolt columns, out of the hanger's
        n = min((n for n, q in enumerate(ld) if q[0] == "hanger"), key=lambda n: abs(ld[n][1][0] - x)); _, p, g0, m0 = ld[n]; m = np.cross(np.array(at) - p, g); ld[n] = ("hanger", p, g0 - g, m0 - m); p2 = np.array([at[0], p[1], p[2]]); ld.append(("knee", p2, np.array(g), np.cross(np.array(at) - p2, g)))
    pat = {"knee": (55, 578, 684), "hanger": (hg["plate"][0] / 2, 578, 684), "cross-members": (38, zb, zt), "battery tube": (91, 578, 684), "lap": (25, zc - 100, zc + 100), "lap corner": (25, zc - 100, zc + 100), "arm": (arm, zt, zt), "tongue leg": (100, zb, zt)}      # the tongue leg: plates and bolts over 200 mm of rail, ASSUMED
    grid = lambda pts: np.concatenate([[pts[0]]] + [np.linspace(a, e, max(1, round((e - a) / h)) + 1)[1:] for a, e in zip(pts, pts[1:])]); uniq = lambda v: [v[0]] + [q for p, q in zip(sorted(v), sorted(v)[1:]) if q - p > 1]
    webs = [tuple(ends(x, cx)) for x in hx] + [(x - 38, x + 38) for x in cx] + [*over, *[q[:2] for q in [*thicker, *hangers]]] if plates else []; xs = grid(uniq(sorted({x0, x1, *[min(max(q, x0), x1) for a in [*webs, *[q[1:3] for q in strap], ribs] for q in a]}))); zs = grid([zb, 578, 684, zt]); ys = np.linspace(yw, yo, max(2, round(b / h)) + 1)
    nid, P, els, lay = {}, [], {}, {}; thick = {"WEB": tw, "WEBP": (tw ** 3 + web ** 3) ** (1 / 3), "TOP": tf, "BOT": tf, "RIB": rib_t}
    def nd(p):
        k = tuple(round(float(q), 1) for q in p)
        if k not in nid: nid[k] = len(P); P.append(p)
        return nid[k]
    def sheet(name, A, B, g):
        for a0, a1 in zip(A, A[1:]):
            for b0, b1 in zip(B, B[1:]):
                am, bm = (a0 + a1) / 2, (b0 + b1) / 2; k = name if name != "WEB" or not any(p - 1 <= am <= q + 1 for p, q in webs) else "WEBP"
                if k == "WEBP":
                    t = next((t for xa, xb, t in thicker if xa <= am <= xb), web); st_ = back[2] if back and back[0] <= am <= back[1] else next((t for xa, xb, t in hangers if xa <= am <= xb and 600 < bm < 662), 0); k = f"WEBP{t:g}_{st_:g}".replace(".", "p"); thick[k] = (tw ** 3 + t ** 3 + 200000 / ES * st_ ** 3) ** (1 / 3); lay[k] = (thick[k] / (tw + t), max(tw, t) / thick[k])
                for n, (p, xa, xb, t) in enumerate(strap):
                    if p == name and xa <= am <= xb: k = f"{p}{n}"; thick[k] = tf + t
                els.setdefault(k, []).append([nd(g(a_, b_)) for a_, b_ in ((a0, b0), (a1, b0), (a1, b1), (a0, b1), (am, b0), (a1, bm), (am, b1), (a0, bm))])
    sheet("WEB", xs, zs, lambda a, e: (a, yw, e)); sheet("TOP", xs, ys, lambda a, e: (a, e, zt)); sheet("BOT", xs, ys, lambda a, e: (a, e, zb)); [sheet("RIB", ys, zs, lambda a, e, x=min(xs, key=lambda q: abs(q - x)): (x, a, e)) for x in ribs]; P = np.array(P); F = np.zeros_like(P); spots = []
    for k, p, g, m in ld:
        if k == "floor":
            if not (np.abs(g).any() or np.abs(m).any()): continue
            w = end if min(p[0] - x0, x1 - p[0]) < 1 else 60; ids = np.where((abs(P[:, 2] - zt) < 1) & (abs(P[:, 0] - p[0]) <= w))[0]
        else: w, lo, hi = pat[k]; ids = np.where((abs(P[:, 0] - (p[0] if k == "arm" else min(max(p[0], x0 + w), x1 - w))) <= w + 1) & (P[:, 2] >= lo - 1) & (P[:, 2] <= hi + 1) & ((abs(P[:, 1] - yw) < 1) if k != "arm" else (abs(P[:, 2] - zt) < 1)))[0]; spots.append((p[0], w, lo, hi, k))
        A = np.hstack([np.vstack([np.eye(3), -skew(P[i] - p)]) for i in ids]); q, *_ = np.linalg.lstsq(A, np.r_[g, m], rcond=None); e = np.abs(A @ q - np.r_[g, m]); assert e[:3].max() < 1 and e[3:].max() < 1e4, (k, e); F[ids] += q.reshape(-1, 3)
    sm = np.r_[F.sum(0), np.cross(P, F).sum(0)]
    t = ["*NODE, NSET=NALL"] + [f"{i + 1},{p[0]:.4f},{p[1]:.4f},{p[2]:.4f}" for i, p in enumerate(P)]; own = []
    for k, v in els.items():
        t.append(f"*ELEMENT, TYPE=S8R, ELSET={k}")
        for q in v: e = P[q[:4]]; k_ = "WEBP" if k.startswith("WEBP") else k[:3]; own.append((k_, e.mean(0), k,  np.linalg.norm(np.cross(e[1] - e[0], e[2] - e[1])) / np.linalg.norm(e[1] - e[0]) * thick[k])); t.append(f"{len(own)}," + ",".join(str(i + 1) for i in q))
    at = lambda x, z: int(np.argmin(np.abs(P - [x, yw, z]).sum(1))) + 1; A0, A1 = x0 + hold, x1 - hold
    t += ["*MATERIAL, NAME=AL", "*ELASTIC", f"{ES},0.33"] + [r for k in els for r in (f"*SHELL SECTION, ELSET={k}, MATERIAL=AL", f"{thick[k]}")] + ["*BOUNDARY", f"{at(A0, zb)},1,3", f"{at(A1, zb)},2,3", f"{at(A0, zt)},2,2"] + ([f"{i + 1},2,2" for i in np.where(abs(P[:, 2] - zt) < 1)[0]] if floor else []) + ([f"{i + 1},2,2" for x in cx for i in np.where((abs(P[:, 0] - x) < 39) & (abs(P[:, 1] - yw) < 1) & (P[:, 2] > TOP - 127) & (P[:, 2] < zt - 1))[0]] if tubes else [])
    t += ["*STEP", "*STATIC", "*CLOAD"] + [f"{i + 1},{a + 1},{F[i, a]:.5f}" for i, a in zip(*np.where(np.abs(F) > 1e-6))] + ["*NODE PRINT, NSET=NALL", "U", "*ELSET, ELSET=ALL", ",".join(els), "*EL PRINT, ELSET=ALL", "S", "*END STEP"]
    w = Path(tempfile.mkdtemp(prefix="rail_")); (w / "m.inp").write_text("\n".join(t) + "\n"); o = subprocess.run(["ccx", "-i", "m"], cwd=w, capture_output=True, text=True, timeout=900, env={**os.environ, "OMP_NUM_THREADS": "2"})
    if "ERROR" in o.stdout or not (w / "m.dat").exists(): raise RuntimeError(o.stdout[-1500:])
    bl = re.split(r"\n\s*\n", (w / "m.dat").read_text()); shutil.rmtree(w, ignore_errors=True); num = lambda q: np.array([[float(v) for v in r.split()[:8]] for r in q.strip().splitlines()]); st = np.vstack([num(bl[i + 1]) for i, q in enumerate(bl[:-1]) if "stresses" in q]); st = st[np.lexsort((st[:, 1], st[:, 0]))].reshape(len(own), 8, 8)[:, :, 2:]
    mis = lambda S: np.sqrt(.5 * ((S[..., 0] - S[..., 1]) ** 2 + (S[..., 1] - S[..., 2]) ** 2 + (S[..., 2] - S[..., 0]) ** 2) + 3 * (S[..., 3:] ** 2).sum(-1)); mid, half = (st[:, :4] + st[:, 4:]) / 2, (st[:, 4:] - st[:, :4]) / 2 * 3 ** .5; g_ = np.array([lay.get(q[2], (1, 1)) for q in own])[:, :, None, None]; mid, half = mid * g_[:, 0], half * g_[:, 1]; S = np.concatenate([mid + half, mid - half], 1)                # points 1 to 4 lie on one side of the plate's middle, 5 to 8 on the other
    vm = mis(S).max(1); pr = np.abs(np.linalg.eigvalsh(S[..., [0, 3, 4, 3, 1, 5, 4, 5, 2]].reshape(-1, 8, 3, 3))).max((1, 2)); cen = np.array([q[1] for q in own]); part = np.array([q[0] for q in own]); near = np.zeros(len(cen), bool)
    for x, w_, lo, hi, k in spots: near |= (abs(cen[:, 0] - x) < w_ + 1.5 * h) & (cen[:, 2] > lo - 1.5 * h) & (cen[:, 2] < hi + 1.5 * h) & (abs(cen[:, 1] - yw) < 1)
    return dict(cen=cen, part=part, vm=vm, mm=mis(mid).max(1), pr=pr, sx=mid[..., 0].mean(1), near=near, area=np.array([q[3] for q in own]), hx=hx, n=len(own), off=float(max(np.abs(sm[:3]).max(), np.abs(sm[3:]).max() / 1000)), S=S)


def worst(r, part, x=(0, 1e5), what="vm", joint=None):
    """Largest stress in these parts between two x, and where. joint: only plates at joints, or only the others."""
    ok = np.isin(r["part"], part) & (r["cen"][:, 0] >= x[0]) & (r["cen"][:, 0] <= x[1])
    if joint is not None: ok &= (r["near"] | (r["part"] == "WEBP")) == joint
    i = np.argmax(np.where(ok, r[what], 0)); return round(float(r[what][i]), 1), [round(float(v)) for v in r["cen"][i]]


AXLE_M = 7.5; LIM = {k: fatigue_1g(f"aluminium, {n}", 1) for k, n in (("no holes in the flange", "plain flange, holes only in the web"), ("holes in the flange", "bolt holes in the flange"))}      # kNm of both rails over the front axle at rest that its 0.35 g belongs to; stress at 1 g that lasts, at 1 g rms
SB = "side 0.5 g and braking 0.4 g"; FIX = ((2250, 3400), (5000, 5720)); STRAP = [("BOT", 2900, 4400, 8)]


def moved(r, f, s, to):
    """The same plates with the bending of this rail at the front axle set to `to` kNm; what the hanger does locally stays as at 1 g."""
    S = r["S"].copy(); S[..., 0] += ((to - bending(f, r["hx"][0])[(s + 1) // 2]) * 1e6 / S12 * (r["cen"][:, 2] - Q["rail"]["z"]) / (C12["d"] / 2))[:, None]; return {**r, "pr": np.abs(np.linalg.eigvalsh(S[..., [0, 3, 4, 3, 1, 5, 4, 5, 2]].reshape(-1, 8, 3, 3))).max((1, 2))}


def kg(a, b, t, w=None): return 2 * (b - a) * t * (w or C12["d"] - 2 * C12["tf"]) * 1e-9 * N.MT["aluminium"]["rho"]


def main():
    Q["cases"]["one g"] = {"up": 1}; fy = N.MT["aluminium"]["fy"]; J = []; fr = {}; out = []
    try:
        for sh in (.21, .22):
            for c, low in (("shock 3 g", True), ("side 0.5 g", False), (SB, False)): fr[c, sh] = frame(c, low, share=sh, shell=False)
            for s in (-1, 1): J += [(f"{c}, frame alone, floor NOT holding", sh, c, s, 20, {}) for c in ("shock 3 g", "side 0.5 g", SB)]
        fr["low"] = frame(SB, share=.21, shell=False); J.append((f"{SB}, frame alone, floor NOT holding, side push at the rail's middle", .21, "low", 1, 20, {}))
        J += [(f"{SB}, frame alone, floor NOT holding", .21, SB, 1, 12, {}), ("side 0.5 g, frame alone, floor NOT holding", .21, "side 0.5 g", 1, 12, {})] + [(f"{c}, frame alone, floor NOT holding, WITH LONGER WEB PLATES {FIX}", .22, c, 1, h, dict(over=FIX)) for c, h in (("shock 3 g", 20), (SB, 12))]
        for n, k in (("clamped", {}), ("hinged", dict(joint="hinged"))):
            fr["1 g", n] = frame("one g", share=.21, **k); J += [(f"1 g, shell {n}, floor HOLDS the top flange sideways", .21, ("1 g", n), s, 20, dict(floor=True)) for s in (-1, 1)] + [(f"1 g, shell {n}, floor HOLDS and cross-members keep the rail from rolling", .21, ("1 g", n), 1, 20, dict(floor=True, tubes=True))]
        J += [("1 g, shell clamped, floor HOLDS the top flange sideways", .21, ("1 g", "clamped"), 1, 12, dict(floor=True)), (f"1 g, shell clamped, floor HOLDS, WITH A STRAP {STRAP}", .21, ("1 g", "clamped"), 1, 20, dict(floor=True, strap=STRAP))]
    finally: del Q["cases"]["one g"]
    get = lambda k, sh: fr[k, sh] if (k, sh) in fr else fr[k]
    with ThreadPoolExecutor(4) as ex: R = list(ex.map(lambda j: solve(get(j[2], j[1]), j[3], j[4], **j[5]), J))
    say = out.append; F = fr["1 g", "clamped"]; r = next(r for j, r in zip(J, R) if j[2] == ("1 g", "clamped") and j[4] == 20)
    say(f"Lower rail as thin plates, SIMULATED. Yield {fy}, 1.5 asked = {fy / 1.5:.0f} N/mm2. Stress at the plate's surface; in brackets the mean through its thickness. Side push enters at the top flange unless said otherwise.")
    say("Stress at 1 g that lasts 80,000 km times 3, N/mm2: " + "; ".join(f"{k} " + ", ".join(f"{v / g:.1f} at {g} g" for g in (.18, .20, .35)) for k, v in LIM.items()))
    say("\nSTRENGTH")
    for (lab, sh, k, s, h, o), r in zip(J, R):
        if lab[:3] == "1 g": continue
        say(f"{lab}, {sh:.0%} on the hitch, {'sun' if s < 0 else 'door'} side, mesh {h} mm: " + "; ".join(f"{n} {(a := worst(r, p))[0]:.0f} ({worst(r, p, what='mm')[0]:.0f}), safety {fy / a[0]:.2f}{'' if fy / a[0] >= 1.5 else ' UNDER 1.5'}, at {a[1]}" for n, p in (("top flange", ["TOP"]), ("bottom flange", ["BOT"]), ("web", ["WEB"]), ("web with plate", ["WEBP"]))) + f"; loads out of balance {r['off']:.1f} N")
    say("\nLIFE, 1 g, 21% on the hitch, largest pull or push in the flanges; use of the life limit, over 1 = misses")
    for (lab, sh, k, s, h, o), r in zip(J, R):
        if lab[:3] != "1 g": continue
        f = get(k, sh); ov = {p: worst(r, [p], (3000, 5000), "pr") for p in ("BOT", "TOP")}; use = lambda v, gs: ", ".join(f"{n}: " + " / ".join(f"{v / LIM[n] * g:.2f}" for g in gs) for n in LIM); q = r["cen"][(r["part"] == "BOT") & (r["pr"] > LIM["holes in the flange"] / .20) & (r["cen"][:, 0] > 3000)][:, 0]; ax = max(worst(moved(r, f, s, m * AXLE_M * .55), ["TOP", "BOT"], (r["hx"][0] - 300, r["hx"][0] + 300), "pr") for m in (-1, 1)); a1 = worst(r, ["TOP", "BOT"], (r["hx"][0] - 300, r["hx"][0] + 300), "pr"); rear = worst(r, ["TOP", "BOT"], (7900, 8300), "pr")
        say(f"{lab}, {'sun' if s < 0 else 'door'} side, mesh {h} mm: behind the overlap bottom {ov['BOT'][0]:.1f} at x {ov['BOT'][1][0]} (at 0.18 / 0.20 g {use(ov['BOT'][0], (.18, .20))}), top {ov['TOP'][0]:.1f} at x {ov['TOP'][1][0]}; " + (f"bottom flange over the limit for holes at 0.20 g from x {q.min():.0f} to {q.max():.0f}; " if len(q) else "bottom flange inside the limit for holes everywhere behind x 3000; ") + f"front axle {a1[0]:.1f} at rest, {ax[0]:.1f} with {AXLE_M} kNm there (at 0.35 g {use(ax[0], (.35,))}); rear end {rear[0]:.1f}")
    say(f"\nWeights for both rails: overlap plate to {FIX[0][1]} instead of {OVER[0][1]}: {kg(OVER[0][1], FIX[0][1], PL):.1f} kg; front hanger plate from {FIX[1][0]} instead of 5160: {kg(FIX[1][0], 5160, PL):.1f} kg; strap {STRAP[0][3]} mm, x {STRAP[0][1]} to {STRAP[0][2]}: {kg(STRAP[0][1], STRAP[0][2], STRAP[0][3], C12['b']):.1f} kg")
    c = next(r for j, r in zip(J, R) if j[2] == ("1 g", "clamped") and j[3] == 1 and j[4] == 20); e = np.unique(np.round(c["cen"][:, 0], 1)); x = e[np.argmin(abs(e - 3700))]; m = 0
    for p in ("TOP", "BOT", "WEB"):
        i = (c["part"] == p) & (abs(c["cen"][:, 0] - x) < .2); z = c["cen"][i][:, 2]; A = c["area"][i]; m += (c["sx"][i] * A * (z - Q["rail"]["z"])).sum() / 1e6
    say(f"Hand check at x {x:.0f}, 1 g: the stresses in the cut plates add up to {m:.2f} kNm, the 3D frame has {bending(F, x)[1]:.2f} kNm; plain bending gives {abs(bending(F, x)[1]) * 1e6 / S12:.1f} N/mm2, the plates {worst(c, ['BOT'], (x - 20, x + 20), 'pr')[0]:.1f} at the web's edge, because load that enters by the web alone rolls the open channel")
    print("\n".join(out)); (N.S.HERE / "rail_local.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__": main()
