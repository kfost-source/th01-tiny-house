# SPDX-License-Identifier: GPL-3.0-or-later
"""Foot of the riser as thin plates in CalculiX: how the neck's bending gets from the riser into the channel in the rail. SIMULATED, sections ASSUMED.
Two shapes. "standing": the riser stands on the channel's upper flange. "through": the riser runs down to the channel's lower edge, the channel butts against its rear flange, plates between the riser's flanges carry the channel's flange forces on.
Stress at a weld is read as the usual hot spot: surface stress at 0.4 and 1.0 plate thickness from the weld, drawn on in a straight line, against weld class 90 for a load-carrying full-penetration weld ground flush, ASSUMED.
Run with the toolset loaded and ccx on the path:  python sim/gooseneck/foot.py     writes foot.txt"""
import os, re, shutil, subprocess, tempfile
from pathlib import Path
import numpy as np
import neck_frame as N
from frame_loads import fatigue_1g
XF, YR, ZC = N.Q["riser"]["x"], N.Q["neck"]["y"], N.Q["rail"]["z"]; TOP = 1500                        # the riser is cut here; its bending is put on as forces in the flanges, far from the foot
S_ = N.Q["sections"]; RI, CH = S_["riser"], S_["lap"]; YW, YT = 733, 798                              # channel: middle of its web, tip of its flanges
W50 = .625 * fatigue_1g("steel, welded cross-member on the flange", .20); HOT = W50 * 90 / 50; LAPB = N.Q["lap"]["bolts"]; COVER = XF + 125 + 450


def forces(case, share, **kw):
    """Largest bending of a riser at its foot, Nmm, the force along it, N, and the upright force each bolt column puts on that channel, N."""
    f = N.run(case, share=share, step=100, **kw)[0]; out = (0,)
    for n, ix, k, T, q, a, b in f.el:
        if n == "riser" and abs(b[2] - ZC) < 1:
            v = k @ T @ f.u[ix]
            m = max(v[10], v[11], key=abs)
            if abs(m) > abs(out[0]): out = (float(m), float(v[6]), np.sign(a[1]))
    c = [float(f.u[6 * j + 2] - f.u[6 * i + 2]) * t[0] for i, j, *t in f.links if t and f.n[i][1] * out[2] > 0]; return abs(out[0]), abs(out[1]), c


def solve(M, V, cols, shape="through", h=8, plate=10, side=True, cover=9, YR=YR, XF=XF, haunch=None):
    """side: a plate in line with the channel's web between the riser's flanges. haunch: (length, height) of a sloped bracket in the inner corner, its web in line with both webs, its flange as wide as the riser's."""
    COVER = XF + 700
    nid, X, el = {}, [], {}
    def nd(p):
        k = tuple(np.round(p, 1))
        if k not in nid: nid[k] = len(X); X.append(p)
        return nid[k]
    def sheet(n, A, B, g):
        for a0, a1 in zip(A, A[1:]):
            for b0, b1 in zip(B, B[1:]): am, bm = (a0 + a1) / 2, (b0 + b1) / 2; el.setdefault(n, []).append([nd(g(*q)) for q in ((a0, b0), (a1, b0), (a1, b1), (a0, b1), (am, b0), (a1, bm), (am, b1), (a0, bm))])
    grid = lambda p: np.concatenate([[p[0]]] + [np.linspace(a, b, max(1, round((b - a) / h)) + 1)[1:] for a, b in zip(p, p[1:])]); d2 = RI["d"] / 2 - RI["tf"] / 2; f0, f1 = XF - d2, XF + d2; zt, zb = ZC + CH["d"] / 2 - CH["tf"] / 2, ZC - CH["d"] / 2 + CH["tf"] / 2; bz = [ZC - 72, ZC - 24, ZC + 24, ZC + 72]; b2 = RI["b"] / 2
    x0 = f1 if shape == "through" else f0 - 15; xs = grid(sorted({x0, *([f0, f1] if shape != "through" else []), *LAPB, COVER, LAPB[-1] + 45, *([f1 + haunch[0]] if haunch else [])})); zc = grid([zb, *bz, zt]); uniq = lambda *q: [a for a, b in zip(sorted(q), [*sorted(q)[1:], 1e9]) if b - a > 1]; yc = grid(uniq(YW, YT, min(max(YR, YW), YT))); yf = grid(uniq(YR - b2, YW, YR, YT, YR + b2)); xr = grid([f0, f1]) if shape == "through" else xs[(xs >= f0 - .1) & (xs <= f1 + .1)]; zr = np.concatenate([zc, grid([zt, zt + (haunch[1] if haunch else 40), TOP])[1:]]) if shape == "through" else grid([zt, zt + 40, TOP])
    sheet("CWEB", xs, zc, lambda a, b: (a, YW, b))
    for n, z in (("CTOP", zt), ("CBOT", zb)): c = xs <= COVER + .1; sheet(n + "c", xs[c], yc, lambda a, b, z=z: (a, b, z)); sheet(n, xs[xs >= COVER - .1], yc, lambda a, b, z=z: (a, b, z))
    sheet("RWEB", xr, zr, lambda a, b: (a, YR, b)); [sheet("RFL", yf, zr, lambda a, b, x=x: (x, a, b)) for x in (f0, f1)]
    if shape == "through":
        for z in (zt, zb): sheet("PLATE", xr, yf, lambda a, b, z=z: (a, b, z))
        if haunch:
            l_, h_ = haunch; na = int((((xs > f1 + .1) & (xs <= f1 + l_ + .1)).sum())); aa = np.linspace(0, 1, na + 1); hz = zr[(zr >= zt - .1) & (zr <= zt + h_ + .1)]; wide = lambda z, a: f1 + a * (l_ * (1 - (z - zt) / h_) + 15 * (z - zt) / h_)
            sheet("HWEB", aa, hz, lambda a, z: (wide(z, a), YR, z)); sheet("HFL", yf, hz, lambda a, z: (wide(z, 1), a, z))
        if side: sheet("SIDE", xr, zc, lambda a, b: (a, YW, b))
    P = np.array(X); th = dict(CWEB=CH["tw"], CTOPc=CH["tf"] + cover, CBOTc=CH["tf"] + cover, CTOP=CH["tf"], CBOT=CH["tf"], RWEB=RI["tw"], RFL=RI["tf"], PLATE=plate, SIDE=plate, HWEB=8, HFL=10)
    return run(P, el, th, M, V, cols, f0, f1, zt, zb, XF, YR, bz, RI["b"], RI["tw"], RI["tf"])


def knee(M, V, cols, h=8, R=100, web=10, flange=12, low=20, cut=400, inner=0, L=0, box=0):
    """Riser and channel as one piece: the web cut from one plate, the flanges bent round the inner and outer curve and welded along it, so no weld runs across the corner. R: inner radius. The flanges narrow from the riser's width to the channel's one-sided flange inside the curve. cut: above this height over the channel the riser is the rolled beam again, a butt weld. inner: extra thickness of the inner flange in the curve. L: length of a straight piece behind the curve in which the flanges go on narrowing. box: thickness of a second web along the flanges' outer edge, over the curve and that piece, which closes the section."""
    zt, zb = ZC + CH["d"] / 2 - CH["tf"] / 2, ZC - CH["d"] / 2 + CH["tf"] / 2; D = zt - zb; xe = 2290 - L; f1 = xe - R; f0 = f1 - D; bz = [ZC - 72, ZC - 24, ZC + 24, ZC + 72]; nid, X, el = {}, [], {}; b2 = RI["b"] / 2
    grid = lambda p: np.concatenate([[p[0]]] + [np.linspace(a, b, max(1, round((b - a) / h)) + 1)[1:] for a, b in zip(p, p[1:])]); q = R * np.pi / 2; up = TOP - zt - R; sg = grid(sorted([-up, -max(cut - R, 1), *([-80] if box else []), 0, *([q + L] if L else []), q, *[q + x - xe for x in LAPB], q + LAPB[-1] + 45 - xe])); ng = grid(sorted([0, D, *[zt - z for z in bz]]))
    def pos(s_, n):
        if s_ <= 0: return f1 - n, zt + R - s_
        if s_ >= q: return xe + s_ - q, zt - n
        a = s_ / R; return xe - (R + n) * np.cos(a), zt + R - (R + n) * np.sin(a)
    f = lambda s_: min(max(s_ / (q + L), 0), 1); left = lambda s_: YW - (b2 + (3 - b2) * f(s_)); right = lambda s_: YW + (b2 + (YT - YW - b2) * f(s_)); nl, nr = max(1, round(b2 / h)), max(1, round(b2 / h))
    def nd(p):
        k = tuple(np.round(p, 1))
        if k not in nid: nid[k] = len(X); X.append(p)
        return nid[k]
    def add(n, g, a0, a1, b0, b1): am, bm = (a0 + a1) / 2, (b0 + b1) / 2; el.setdefault(n, []).append([nd(g(*v)) for v in ((a0, b0), (a1, b0), (a1, b1), (a0, b1), (am, b0), (a1, bm), (am, b1), (a0, bm))])
    for a0, a1 in zip(sg, sg[1:]):
        am = (a0 + a1) / 2; z = "u" if am < -(cut - R) else "c" if am < q + L else "l"
        for b0, b1 in zip(ng, ng[1:]):
            add("WEB" + z, lambda s_, n: (pos(s_, n)[0], YW, pos(s_, n)[1]), a0, a1, b0, b1)
            if box and -80 < am < q + L: add("BOX", lambda s_, n: (pos(s_, n)[0], right(s_), pos(s_, n)[1]), a0, a1, b0, b1)
        for nm, n in (("IN", 0), ("OUT", D)):
            for u0, u1 in zip(np.linspace(0, 1, nr + 1), np.linspace(0, 1, nr + 1)[1:]): add(nm + z, lambda s_, u, n=n: (pos(s_, n)[0], YW + u * (right(s_) - YW), pos(s_, n)[1]), a0, a1, u0, u1)
            if z != "l":
                for u0, u1 in zip(np.linspace(0, 1, nl + 1), np.linspace(0, 1, nl + 1)[1:]): add(nm + z, lambda s_, u, n=n: (pos(s_, n)[0], YW - u * (YW - left(s_)), pos(s_, n)[1]), a0, a1, u0, u1)
    th = dict(WEBu=RI["tw"], WEBc=web, WEBl=web, INu=RI["tf"], OUTu=RI["tf"], INc=flange + inner, OUTc=flange, INl=low, OUTl=low, BOX=box or 1); r = run(np.array(X), el, th, M, V, cols, f0, f1, zt, zb, (f0 + f1) / 2, YW, bz, RI["b"], RI["tw"], RI["tf"])
    kg = 7.85e-6 * (web * D * (cut - R + (LAPB[-1] + 45 - xe)) + web * np.pi / 4 * ((R + D) ** 2 - R ** 2) + 2 * flange * RI["b"] * (cut - R) + flange * .75 * RI["b"] * np.pi / 2 * (2 * R + D) + 2 * low * (YT - YW) * (LAPB[-1] + 45 - xe - L) + 2 * flange * .55 * RI["b"] * L + box * D * (80 + L + np.pi / 4 * (2 * R + D))); return r, kg


def run(P, el, th, M, V, cols, f0, f1, zt, zb, XF, YR, bz, b, tw, tf):
    """Loads, supports and solver, the same for every shape."""
    RI = dict(b=b, tw=tw, tf=tf); d2 = (f1 - f0) / 2; F = np.zeros_like(P); top = abs(P[:, 2] - TOP) < .1; Iw = RI["tw"] * (2 * d2) ** 3 / 12; If = 2 * RI["b"] * RI["tf"] * d2 ** 2
    for x, s in ((f0, 1), (f1, -1)):                               # flanges and web take the bending as a beam does; mid-side nodes of an 8-node edge take 2/3
        i = np.where(top & (abs(P[:, 0] - x) < .1))[0]; w = np.array([edge(P[i, 1], y) for y in P[i, 1]]); F[i, 2] += s * M / (2 * d2) * If / (If + Iw) * w / w.sum()
    i = np.where(top & (abs(P[:, 1] - YR) < .1))[0]; w = np.array([edge(P[i, 0], x) for x in P[i, 0]]); g = w * (XF - P[i, 0]); F[i, 2] += M * Iw / (If + Iw) * g / (g @ (XF - P[i, 0])); F[i, 2] += -V * w / w.sum()
    T = ["*NODE, NSET=NALL"] + [f"{i + 1},{p[0]:.3f},{p[1]:.3f},{p[2]:.3f}" for i, p in enumerate(P)]; own = []
    for k, v in el.items():
        T.append(f"*ELEMENT, TYPE=S8R, ELSET={k}")
        for q in v: own.append((k, P[q[:4]].mean(0))); T.append(f"{len(own)}," + ",".join(str(i + 1) for i in q))
    at = lambda x, z: int(np.argmin(abs(P - [x, YW, z]).sum(1))) + 1; T += ["*MATERIAL, NAME=ST", "*ELASTIC", "210000,0.3"] + [w for k in el for w in (f"*SHELL SECTION, ELSET={k}, MATERIAL=ST", f"{th[k]}")] + ["*BOUNDARY"] + [f"{at(x, z)},2,2" for x in LAPB for z in bz] + [f"{at(LAPB[-1], ZC + 24)},1,1"]
    T += [f"{i + 1},2,2" for i in np.where(top)[0]]; ends = {at(x, z) for x in (LAPB[0], LAPB[-1]) for z in (ZC - 24, ZC + 24)}; T += [f"{i},3,3" for i in ends]      # the first and last bolt column hold it up, the two between push with the force the frame model gives them
    sg = np.sign(sum(c * (x - XF) for c, x in zip(cols, LAPB))) * np.sign(-(F[:, 2] * (P[:, 0] - XF)).sum())
    for c, x in zip(cols[1:-1], LAPB[1:-1]):
        for z in bz: F[at(x, z) - 1, 2] += sg * c / 4
    T += ["*STEP", "*STATIC", "*CLOAD"] + [f"{i + 1},{a + 1},{F[i, a]:.4f}" for i, a in zip(*np.where(abs(F) > 1e-6))] + ["*ELSET, ELSET=ALL", ",".join(el), "*EL PRINT, ELSET=ALL", "S", "*END STEP"]
    w = Path(tempfile.mkdtemp(prefix="foot_")); (w / "m.inp").write_text("\n".join(T) + "\n"); o = subprocess.run(["ccx", "-i", "m"], cwd=w, capture_output=True, text=True, timeout=900, env={**os.environ, "OMP_NUM_THREADS": "4"})
    if "ERROR" in o.stdout or not (w / "m.dat").exists(): raise RuntimeError(o.stdout[-1500:])
    b = re.split(r"\n\s*\n", (w / "m.dat").read_text()); shutil.rmtree(w, ignore_errors=True); st = np.vstack([np.array([[float(v) for v in l.split()[:8]] for l in b[i + 1].strip().splitlines()]) for i, q in enumerate(b[:-1]) if "stresses" in q]); st = st[np.lexsort((st[:, 1], st[:, 0]))].reshape(len(own), 8, 8)[:, :, 2:]
    mid, hf = (st[:, :4] + st[:, 4:]) / 2, (st[:, 4:] - st[:, :4]) / 2 * 3 ** .5; S = np.stack([(mid + hf).mean(1), (mid - hf).mean(1)], 1); pr = np.abs(np.linalg.eigvalsh(S[..., [0, 3, 4, 3, 1, 5, 4, 5, 2]].reshape(-1, 2, 3, 3))).max((1, 2)); s = S; vm = np.sqrt(.5 * ((s[..., 0] - s[..., 1]) ** 2 + (s[..., 1] - s[..., 2]) ** 2 + (s[..., 2] - s[..., 0]) ** 2) + 3 * (s[..., 3:] ** 2).sum(-1)).max(1)
    return dict(C=np.array([q[1] for q in own]), part=np.array([q[0] for q in own]), pr=pr, vm=vm, S=S.mean(1), th=th, f=(f0, f1, zt, zb))


def edge(all_, v):
    """Share of an even line load that the node at v takes on an edge of 8-node elements."""
    a = np.unique(np.round(all_, 1)); j = int(np.argmin(abs(a - v))); end = 1 / 6; w = lambda i: a[i + 1] - a[i - 1]
    return 2 / 3 * w(j) if j % 2 else end * ((a[j] - a[j - 2] if j else 0) + (a[j + 2] - a[j] if j + 2 < len(a) else 0))


def hot(r, part, axis, weld, sign):
    """Hot spot in a part beside a weld at `weld` along an axis, looking to one side: worst strip across the plate, N/mm2."""
    t = r["th"][part]; m = r["part"] == part; d = sign * (r["C"][m][:, axis] - weld); c = r["C"][m]; p = r["pr"][m]; oth = [1] if part in ("HFL", "HWEB") and axis == 2 else [a for a in range(3) if a != axis]; best = (0, None)
    ok = (d > 0) & (d < 6 * t); c, p, d = c[ok], p[ok], d[ok]
    for key in {tuple(np.round(q[oth], 0)) for q in c}:
        i = np.where((np.round(c[:, oth], 0) == key).all(1))[0]; i = i[np.argsort(d[i])]
        if len(i) < 2: continue
        a, b = np.interp([.4 * t, t], d[i], p[i]); v = max(1.67 * a - .67 * b, a)
        if v > best[0]: best = (float(v), key)
    return best


def tell(say, lab, r, kg, M, Ms, R=100, L=0, box=0, **k):
    """Largest stress of the one-piece shape, part by part. Welds along the stress count as class 100, the butt weld to the rolled beam, ground, as class 80."""
    zt = r["f"][2]; xe = 2290; C, pr = r["C"], r["pr"]; q = {}
    for n, p, ok in (("inner flange in the curve", "INc", C[:, 2] < TOP), ("outer flange in the curve", "OUTc", C[:, 2] < TOP), ("web in the curve", "WEBc", C[:, 2] < TOP), ("inner flange in the rail", "INl", C[:, 0] < LAPB[0] + 30), ("outer flange in the rail", "OUTl", C[:, 0] < LAPB[0] + 30), ("second web", "BOX", C[:, 2] < TOP), ("rolled beam above", "INu", C[:, 2] < TOP - 300)):
        m = (r["part"] == p) & ok
        if not m.any(): continue
        j = np.argmax(np.where(m, pr, 0)); q[n] = (pr[j], W50 * (80 if p == "INu" else 100) / 50, np.round(C[j]).tolist())
    xo, zo = 2290 - L, zt + R; D = zt - r["f"][3]; dx, dz = xo - C[:, 0], zo - C[:, 2]; ra = np.hypot(dx, dz); a, b = dx / ra, dz / ra; rad = np.abs(r["S"][:, 0] * a * a + r["S"][:, 2] * b * b + 2 * r["S"][:, 4] * a * b); m = np.char.startswith(r["part"].astype(str), "WEB") & (dx > 0) & (dz > 0) & ((ra < R + 12) | (ra > R + D - 12)); q["web across the curved weld"] = (rad[m].max(), W50 * 80 / 50, np.round(C[np.argmax(np.where(m, rad, 0))]).tolist())
    if box: m = np.isin(r["part"].astype(str), ("INc", "OUTc", "INl", "OUTl")) & (abs(C[:, 0] - 2290) < 12); q["flange where the second web ends"] = (pr[m].max(), W50, [2290, YT, 0])
    hole = np.zeros(len(C), bool)
    for x in LAPB:
        for z in (ZC - 72, ZC - 24, ZC + 24, ZC + 72): hole |= np.char.startswith(r["part"].astype(str), "WEB") & (np.hypot(C[:, 0] - x, C[:, 2] - z) < 20)
    j = np.argmax(np.where(~hole & (C[:, 2] < TOP - 300), r["vm"], 0)); say(f"{lab}, {kg:.0f} kg a side: " + ", ".join(f"{n} {v[0]:.0f} ({v[0] / v[1]:.2f}) at {v[2]}" for n, v in q.items()) + f"; worst case, safety on yield {345 / (r['vm'][j] * Ms / M):.2f} at {r['part'][j]} {np.round(C[j]).tolist()}")


KNEES = {f"one piece, radius {R}, narrowing over {L} more, web {w}, flanges {t}" + (f", second web {b} that ends behind the curve" if b else ""): dict(R=R, L=L, web=w, flange=t, low=t, box=b) for R, L, w, t, b in ((150, 100, 12, 16, 0), (100, 0, 10, 12, 0), (100, 100, 8, 16, 6))}


def main():
    import savings as K
    K.setup(); sh = K.SHARES[1]; out = []; say = lambda t: (print(t, flush=True), out.append(t)); M, V, cols = forces("one g", sh, shell=False); Ms, *_ = max(forces(c, sh, shell=False) for c in ("shock 3 g", "braking 0.8 g, all wheels"))
    say(f"SIMULATED, sections ASSUMED. Foot of the riser, {sh:.1%} of 5,670 kg on the hitch, frame alone. At 1 g {M / 1e6:.1f} kNm and {V / 1e3:.1f} kN, worst case {Ms / 1e6:.1f} kNm. Hot spot allowed at 1 g for 80,000 km at 0.20 g rms: {HOT:.0f} N/mm2 (weld class 90)")
    for lab, k in KNEES.items():
        for h in ((8, 5) if not os.environ.get("FAST") else (8,)): r, kg = knee(M, V, cols, h=h, **k); tell(say, f"{lab}, mesh {h}", r, kg, M, Ms, **k)
    for lab, k in list(SHAPES.items())[:int(os.environ.get("ONLY", 9))]:
        for h in (8, 5):
            r = solve(M, V, cols, h=h, **k); f0, f1, zt, zb = r["f"]; q = {}
            if k.get("haunch"):
                l_, h_ = k["haunch"]; q = {"riser's flange above the bracket": hot(r, "RFL", 2, zt + h_, 1), "bracket's flange at the channel": hot(r, "HFL", 2, zt, 1), "bracket's flange at the riser": hot(r, "HFL", 2, zt + h_, -1), "channel's flange behind the bracket": hot(r, "CTOPc", 0, f1 + l_, 1), "channel's lower flange at the riser": hot(r, "CBOTc", 0, f1, 1), "channel's web at the riser": hot(r, "CWEB", 0, f1, 1), "plates between the riser's flanges": max(hot(r, "PLATE", 0, f1, -1), hot(r, "PLATE", 0, f0, 1))}
            elif k["shape"] == "through": q = {"channel's flanges at the riser": max(hot(r, p, 0, f1, 1) for p in ("CTOPc", "CBOTc")), "channel's web at the riser": hot(r, "CWEB", 0, f1, 1), "riser's flange above the upper plate": hot(r, "RFL", 2, zt, 1), "riser's flange below it": hot(r, "RFL", 2, zt, -1), "plates at the riser's flanges": max(hot(r, "PLATE", 0, f1, -1), hot(r, "PLATE", 0, f0, 1))}
            else: q = {"riser's flange on the channel": hot(r, "RFL", 2, zt, 1)}
            far = [("RFL", 2, zt + 100, TOP - 250)]; m = (r["part"] == "RFL") & (r["C"][:, 2] > zt + 100) & (r["C"][:, 2] < TOP - 250); keep = (r["C"][:, 2] < TOP - 250) & (abs(r["C"][:, 0] - LAPB[0]) > 3 * h) if False else r["C"][:, 2] < TOP - 250
            for x in LAPB:
                for z in (ZC - 72, ZC - 24, ZC + 24, ZC + 72): keep &= ~((r["part"] == "CWEB") & (np.hypot(r["C"][:, 0] - x, r["C"][:, 2] - z) < 20))
            j = np.argmax(np.where(keep, r["vm"], 0)); say(f"{lab}, mesh {h}: riser's flange far from the foot {r['pr'][m].max():.0f}; hot spots " + ", ".join(f"{n} {v[0]:.0f} ({v[0] / HOT:.2f})" for n, v in q.items()) + f"; worst case, safety on yield {345 / (r['vm'][j] * Ms / M):.2f} at {r['part'][j]} {np.round(r['C'][j]).tolist()}, bolt holes left out")
    (N.S.HERE / "foot.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")


SHAPES = {"riser 100 mm further forward, bracket 100 x 200, webs in line": dict(shape="through", side=False, YR=734, XF=2063, haunch=(100, 200)), "the same, bracket 100 x 150, plates 14 mm": dict(shape="through", side=False, YR=734, XF=2063, haunch=(100, 150), plate=14), "riser through, its web in line with the channel's, plates 10 mm": dict(shape="through", side=False, YR=734), "the same, plates 12 mm": dict(shape="through", side=False, YR=734, plate=12), "riser standing on the channel, bare": dict(shape="standing"), "riser through, plates 10 mm": dict(shape="through", side=False), "riser through, plates 10 mm and one in line with the channel's web": dict(shape="through")}
if __name__ == "__main__": main()
