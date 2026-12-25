# SPDX-License-Identifier: GPL-3.0-or-later
"""The two corners of the riser as thin plates in CalculiX. Below, the riser turns into the channel bolted to the rail; above, into the neck. Both are one piece: web cut from plate, flanges bent round the curve and welded along it. SIMULATED, sections ASSUMED.
Loads: the frame model's forces and moments at the cut, sideways ones included. Below, the aluminium rail stands beside the channel's web as plates, held 3.3 m behind the pin. Above, the riser is held 900 mm above the road.
Checked at 1 g for life: stress along the welds and flange edges against weld class 100, bending of the flange across its web weld and of the web across the curved weld against class 80, ASSUMED. Strength: von Mises against yield, 450 N/mm2 in the lower piece, 345 elsewhere.
Run with the toolset loaded and ccx on the path:  python sim/gooseneck/foot.py [quick]     writes foot.txt"""
import os, re, shutil, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
import neck_frame as N
from frame_loads import fatigue_1g
W50 = .625 * fatigue_1g("steel, welded cross-member on the flange", .20); YW, ZC, XR = N.Q["neck"]["y"], N.Q["rail"]["z"], N.Q["riser"]["x"]; ZN = N.Q["neck"]["z"]
SEC = N.Q["sections"]; RI, CH, NK = SEC["riser"], SEC["lap"], SEC["neck"]; HOLD, LOW, UP = 3300, dict(cut=1350, end=2240), dict(cut=1000, foot=900)
skew = lambda r: np.array([[0, -r[2], r[1]], [r[2], 0, -r[0]], [-r[1], r[0], 0]])


class Plates:
    def __init__(s): s.key, s.P, s.el, s.th = {}, [], {}, {}
    def node(s, p):
        k = tuple(np.round(p, 1))
        for q in (k, (round(k[0] + .1, 1), *k[1:]), (round(k[0] - .1, 1), *k[1:]), (*k[:2], round(k[2] + .1, 1)), (*k[:2], round(k[2] - .1, 1))):
            if q in s.key: return s.key[q]
        s.key[k] = len(s.P); s.P.append(np.array(p, float)); return s.key[k]
    def add(s, name, t, f, a0, a1, b0, b1): am, bm = (a0 + a1) / 2, (b0 + b1) / 2; s.th[name] = t; s.el.setdefault(name, []).append([s.node(f(*q)) for q in ((a0, b0), (a1, b0), (a1, b1), (a0, b1), (am, b0), (a1, bm), (am, b1), (a0, bm))])


def grid(p, h): p = sorted(p); return np.concatenate([[p[0]]] + [np.linspace(a, b, max(1, round((b - a) / h)) + 1)[1:] for a, b in zip(p, p[1:]) if b - a > .05])


def strip(m, h, sg, nn, pos, web, flanges, wide):
    """One bent piece: s runs along it, n across the web from 0 at the inner flange to 1 at the outer one. web(s): (name, thickness); wide(s): (left, right) edges of the flanges beside the web."""
    k = max(2, round(73 / h))
    for a0, a1 in zip(sg, sg[1:]):
        am = (a0 + a1) / 2; nm, tw, tf = web(am)
        for b0, b1 in zip(nn, nn[1:]): m.add("WEB" + nm, tw, lambda s, n: (pos(s, n)[0], YW, pos(s, n)[1]), a0, a1, b0, b1)
        for fl, n in (("IN", 0), ("OUT", 1)):
            for side in (0, 1):
                if max(abs(wide(am)[side]), abs(wide(a0)[side])) < 4: continue
                for u0, u1 in zip(np.linspace(0, 1, k + 1), np.linspace(0, 1, k + 1)[1:]): m.add(fl + nm, tf, lambda s, u, n=n: (pos(s, n)[0], YW + u * wide(s)[side], pos(s, n)[1]), a0, a1, u0, u1)


def lower(h, R=200, L=0, web=12, flange=16, end=LOW["end"], b=CH["b"]):
    m = Plates(); zt, zb = ZC + (CH["d"] - flange) / 2, ZC - (CH["d"] - flange) / 2; D = zt - zb; xe = end - L; f1 = xe - R; q = R * np.pi / 2; cut = LOW["cut"] - (zt + R); tip = b - web / 2; b2 = RI["b"] / 2
    pos = lambda s, n: (f1 - n * D, zt + R - s) if s <= 0 else (xe + s - q, zt - n * D) if s >= q else (xe - (R + n * D) * np.cos(s / R), zt + R - (R + n * D) * np.sin(s / R)); f = lambda s: min(max(s / (q + L), 0), 1)
    sg = grid([-cut - 150, -max(1067 - zt - R, 1), 0, q, *([q + L] if L else []), q + 2300 - xe, q + 3045 - xe, *[q + x - xe for x in (2350, 2490, 2675, 2860, 3000)]], h); rows = [(zt - ZC - z) / D for z in (-72, -24, 24, 72)]; nn = grid([0, 1, *[r for r in rows]], h / D)
    strip(m, h, sg, nn, pos, lambda s: ("u", RI["tw"], RI["tf"]) if s < -max(1067 - zt - R, 1) else ("c", web, flange) if s < q + 2300 - xe else ("l", web, flange), None, lambda s: (-b2 * (1 - f(s)), b2 + (tip - b2) * f(s)))
    xs = grid([2300, 2350, 2490, 2675, 2860, 3000, 3045, HOLD], h); xs = np.array([min([p[0] for p in m.P if abs(p[1] - YW) < .1 and abs(p[2] - zt) < .1] + [x], key=lambda v: abs(v - x)) if x < 3044 else x for x in xs]); zr = np.r_[ZC - 146.5, zb + (1 - nn[::-1]) * 0 + nn * D, ZC + 146.5]; zr = np.unique(np.round(np.r_[ZC - 146.5, zt - nn * D, ZC + 146.5], 4))
    for a0, a1 in zip(xs, xs[1:]):
        for b0, b1 in zip(zr, zr[1:]): m.add("ALW", 14., lambda a, b: (a, YW, b), a0, a1, b0, b1)
        for z in (ZC - 146.5, ZC + 146.5):
            for b0, b1 in zip(grid([0, 98], h), grid([0, 98], h)[1:]): m.add("ALF", 11.9, lambda a, b: (a, YW + b, z), a0, a1, b0, b1)
    P = np.array(m.P); bc = [f"{i + 1},1,3" for i in np.where(abs(P[:, 0] - HOLD) < .1)[0]] + ([f"{i + 1},2,2" for i in np.where((abs(P[:, 0] - 3260) < 45) & (abs(P[:, 1] - YW) < .1) & (P[:, 2] > 573))[0]])
    kg = 7.85e-6 * sum(m.th[k] * np.linalg.norm(np.cross(P[q[2]] - P[q[0]], P[q[3]] - P[q[1]])) / 2 for k, v in m.el.items() if k[:2] != "AL" and not k.endswith("u") for q in v)
    return m, P, bc, np.where(abs(P[:, 2] - (LOW["cut"] + 150)) < .1)[0], kg


def upper(h, R=200, web=8, flange=12, reach=350, drop=150):
    """The neck comes from the front and turns down. reach, drop: length of the plate piece along the neck and down the riser beyond the curve."""
    m = Plates(); D0, D1 = NK["d"] - NK["tf"], RI["d"] - RI["tf"]; zb = ZN - D0 / 2; f0 = XR - D1 / 2; xc, zc = f0 - R, zb - R; q = R * np.pi / 2; D = lambda s: D0 + (D1 - D0) * min(max(s / q, 0), 1)
    pos = lambda s, n: (xc + s, zb + n * D0) if s <= 0 else (f0 + n * D1, zc - (s - q)) if s >= q else (xc + (R + n * D(s)) * np.sin(s / R), zc + (R + n * D(s)) * np.cos(s / R)); wide = lambda s: (-(NK["b"] + (RI["b"] - NK["b"]) * min(max((s + reach) / (q + reach), 0), 1)) / 2,) * 2
    w = lambda s: (wide(s)[0], -wide(s)[0]); sg = grid([UP["cut"] - xc, -reach, 0, q, q + drop, q + zc - UP["foot"]], h); strip(m, h, sg, grid([0, 1], h / 220), pos, lambda s: ("u", NK["tw"], NK["tf"]) if s < -reach else ("c", web, flange) if s < q + drop else ("r", RI["tw"], RI["tf"]), None, w)
    P = np.array(m.P); bc = [f"{i + 1},1,3" for i in np.where(abs(P[:, 2] - UP["foot"]) < .1)[0]]; kg = 7.85e-6 * sum(m.th[k] * np.linalg.norm(np.cross(P[q[2]] - P[q[0]], P[q[3]] - P[q[1]])) / 2 for k, v in m.el.items() if k.endswith("c") for q in v)
    return m, P, bc, np.where(abs(P[:, 0] - UP["cut"]) < .1)[0], kg


def wrench(f, side, names, axis, at):
    """Force and moment, N and Nmm, that the part of the frame nearer the pin puts on the rest where a member is cut; mirrored to the positive side. Returns the point too."""
    for (n, i, j, q), e in zip(f.bars, f.el):
        a, b = np.array(f.n[i]), np.array(f.n[j])
        if n in names and a[1] * side > 0 and min(a[axis], b[axis]) < at <= max(a[axis], b[axis]) + 1e-6 and abs(b[axis] - a[axis]) > 1:
            v = e[3].T @ (e[2] @ e[3] @ f.u[e[1]]); return b * [1, side, 1], -v[6:9] * [1, side, 1], -v[9:12] * [side, 1, side]
    raise ValueError(names)


def entering(f, side, case):
    """What comes in at the lower piece itself, through the bolted end plate of the tube between the feet: the tube's own force, and the strap on its ear under the tube. [(point, force, moment, box of the nodes that take it)]"""
    out = []; q = N.Q["sections"]["foot tube"]; b = N.Q["foot_brace"]; x0, x1, z0, z1 = b["plate"]; box = ((x0 + x1) / 2, (x1 - x0) / 2, (z0 + z1) / 2, (z1 - z0) / 2)
    for (n, i, j, _), e in zip(f.bars, f.el):
        for k, o in ((i, 0), (j, 6)):
            if n == "foot tube" and abs(f.n[k][1] - side * N.Q["neck"]["y"]) < 1: v = e[3].T @ (e[2] @ e[3] @ f.u[e[1]]); out.append((np.array(f.n[k]) * [1, side, 1], -v[o:o + 3] * [1, side, 1], -v[o + 3:o + 6] * [side, 1, side], box))
    s = N.Q["cases"][case].get("strap")
    if s and side > 0: out.append((np.array(N.Q["ear"], float), np.array([0, s[1], -s[0]]) * 1000., np.zeros(3), box))
    return out


def solve(model, w, more=()):
    m, P, bc, ids, kg = model; F = np.zeros_like(P)
    for p, g, mo, at in ((*w, None), *more):
        i_ = ids if at is None else np.where((abs(P[:, 0] - at[0]) <= at[1] + 5) & (abs(P[:, 1] - YW) < .1) & (abs(P[:, 2] - at[2]) <= at[3] + 5))[0]; A = np.hstack([np.vstack([np.eye(3), skew(P[i] - p)]) for i in i_]); F[i_] += np.linalg.lstsq(A, np.r_[g, mo], rcond=None)[0].reshape(-1, 3)
    T = ["*NODE, NSET=NALL"] + [f"{i + 1},{q[0]:.3f},{q[1]:.3f},{q[2]:.3f}" for i, q in enumerate(P)]; own = []
    for k, v in m.el.items():
        T.append(f"*ELEMENT, TYPE=S8R, ELSET={k}")
        for q in v: own.append((k, P[q[:4]])); T.append(f"{len(own)}," + ",".join(str(i + 1) for i in q))
    T += ["*MATERIAL, NAME=ST", "*ELASTIC", "210000,0.3", "*MATERIAL, NAME=AL", "*ELASTIC", "69000,0.33"] + [x for k in m.el for x in (f"*SHELL SECTION, ELSET={k}, MATERIAL={'AL' if k[:2] == 'AL' else 'ST'}", f"{m.th[k]}")] + ["*BOUNDARY"] + bc + ["*STEP", "*STATIC", "*CLOAD"] + [f"{i + 1},{d + 1},{F[i, d]:.5f}" for i, d in zip(*np.where(abs(F) > 1e-6))] + ["*ELSET, ELSET=ALL", ",".join(m.el), "*EL PRINT, ELSET=ALL", "S", "*END STEP"]
    d = Path(tempfile.mkdtemp(prefix="foot_")); (d / "m.inp").write_text("\n".join(T) + "\n"); o = subprocess.run(["ccx", "-i", "m"], cwd=d, capture_output=True, text=True, timeout=900, env={**os.environ, "OMP_NUM_THREADS": "3"}); b = re.split(r"\n\s*\n", (d / "m.dat").read_text()) if (d / "m.dat").exists() else []; shutil.rmtree(d, ignore_errors=True)
    if len(b) < 2: raise RuntimeError(o.stdout[-900:])
    st = np.vstack([np.array([[float(v) for v in l.split()[:8]] for l in b[i + 1].strip().splitlines()]) for i, q in enumerate(b[:-1]) if "stresses" in q]); st = st[np.lexsort((st[:, 1], st[:, 0]))].reshape(len(own), 8, 8)[:, :, 2:]; mid, hf = (st[:, :4] + st[:, 4:]) / 2, (st[:, 4:] - st[:, :4]) / 2 * 3 ** .5; S = np.stack([mid + hf, mid - hf], 1)
    G = np.zeros(S.shape[:3] + (3, 3)); [G.__setitem__((..., i, j), S[..., a]) or G.__setitem__((..., j, i), S[..., a]) for a, (i, j) in enumerate(((0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)))]; R = np.zeros((len(own), 3, 3))
    for n, (k, q) in enumerate(own):                              # CalculiX writes shell stresses in the shell's own axes: 1 is x laid on the plate, 3 stands on it
        nn = np.cross(q[1] - q[0], q[3] - q[0]); nn /= np.linalg.norm(nn); e = np.array([1., 0, 0]) if abs(nn[0]) < .9998 else np.array([0, 0, 1.]); e1 = e - e @ nn * nn; e1 /= np.linalg.norm(e1); R[n] = np.array([e1, np.cross(nn, e1), nn])
    return own, S, np.einsum("nai,nfpab,nbj->nfpij", R, G, R)


def tell(res, lim=W50):
    own, S, T = res; C = np.array([q.mean(0) for _, q in own]); nm = np.array([k for k, _ in own]); al = np.array([(q[1] - q[0]) / np.linalg.norm(q[1] - q[0]) for _, q in own]); ra = np.cross(al, [0, 1, 0]); use = lambda v, c: v / lim / (c / 50); out = {}
    A = abs(np.einsum("ni,nfpij,nj->nfp", al, T, al).mean(2)).max(1); Y = abs(T[..., 1, 1].mean(2)).max(1); Q = abs(np.einsum("ni,nfpij,nj->nfp", ra, T, ra).mean(2)).max(1); ok = (C[:, 0] < 3040) & (C[:, 2] < LOW["cut"] + 20 if (nm == "ALW").any() else (C[:, 0] > UP["cut"] + 100) & (C[:, 2] > UP["foot"] + 150))
    hole = np.zeros(len(C), bool); st = np.char.startswith(nm, "AL") == False
    def top(name, val, m, c):
        i = np.where(m & ok & st)[0]
        if len(i): j = i[val[i].argmax()]; out[name] = (round(use(val[j], c), 2), round(float(val[j])), C[j].round().tolist())
    fl = np.char.startswith(nm, "IN") | np.char.startswith(nm, "OUT"); wb = np.char.startswith(nm, "WEB"); own_ = np.char.endswith(nm, "c") | np.char.endswith(nm, "l"); size = 9
    top("flange along", A, fl & own_, 100); top("flange across its weld", Y, fl & own_ & (abs(C[:, 1] - YW) < size), 80); top("web along", A, wb & own_, 100); top("web across the curved weld", Q, wb & np.char.endswith(nm, "c"), 80); top("rolled beams, butt weld", A, fl & ~own_, 80)
    vm = np.sqrt(.5 * ((S[..., 0] - S[..., 1]) ** 2 + (S[..., 1] - S[..., 2]) ** 2 + (S[..., 2] - S[..., 0]) ** 2) + 3 * (S[..., 3:] ** 2).sum(-1)).mean(2).max(1); fy = np.where(own_ & (nm == "ALW").any(), FY, 345.); i = np.where(ok & st)[0]; j = i[(vm / fy)[i].argmax()]; return out, (float(round(fy[j] / vm[j], 2)), str(nm[j]), C[j].round().tolist())


LOWER = {f"radius {R}, web {w}, flanges {t}, {b} wide": dict(R=R, web=w, flange=t, b=b) for R, w, t, b in ((200, 14, 18, 88), (200, 12, 16, 88), (200, 14, 20, 70))}
UPPER = {f"radius {R}, web {w}, flanges {t}": dict(R=R, web=w, flange=t) for R, w, t in ((250, 8, 16), (200, 8, 18), (300, 8, 15), (250, 8, 18))}


FY = 450                                                          # yield of the lower piece's plate, N/mm2: ASTM A572 grade 65. Everything else 345
NOSE = 540                                                        # kg ahead of the riser with the neck's own steel, the lightest the weight list allows


def light_nose(full, kg=NOSE):
    """The same total with less of it ahead of the riser: what is taken off there rides behind it."""
    x0 = XR / 1000; part = lambda q: 0 if q[1] == "axle" else min(max((x0 - q[1] + q[3] / 2) / q[3], 0), 1); front = sum(q[0] * part(q) for q in full); k = kg / front; back = sum(q[0] * (1 - part(q)) for q in full if q[1] != "axle"); out = []
    for q in full:
        p = part(q)
        if q[1] == "axle": out.append(q); continue
        if p > 0: a, b = q[1] - q[3] / 2, min(q[1] + q[3] / 2, x0); out.append((q[0] * p * k, (a + b) / 2, q[2], b - a))
        if p < 1: a, b = max(q[1] - q[3] / 2, x0) if p else q[1] - q[3] / 2, q[1] + q[3] / 2; out.append((q[0] * (1 - p) * (1 + (front - kg) / back), (a + b) / 2, q[2], b - a))
    return out


def main():
    import savings as K
    K.setup(); sh = K.SHARES[1]; out = []; say = lambda t: (print(t, flush=True), out.append(t)); quick = "quick" in sys.argv; cases = ("one g",) if quick else ("one g", "shock 3 g", "side 0.5 g", "side 0.5 g and braking 0.4 g", *[c for c in N.Q["cases"] if "strap" in c])
    say(f"SIMULATED, sections and weld classes ASSUMED. Corners of the riser, {sh:.1%} of 5,670 kg on the hitch, frame alone. Use of the limit at 1 g for 80,000 km at 0.20 g rms, stress in N/mm2, place in mm; over 1 misses")
    F = {c: N.run(c, share=sh, step=100, shell=False)[0] for c in cases}; H = {c: N.run(c, share=sh, step=100, joint="hinged")[0] for c in cases[1:]}; full = N.DES["full"]; N.DES["full"] = light_nose(full); Fl = N.run("one g", share=sh, step=100, shell=False)[0]; Fs = N.run("shock 3 g", share=sh, step=100, shell=False)[0]; N.DES["full"] = full
    for lab, make, shapes, cut in [q for q in (("lower corner", lower, LOWER, (("riser", "riser corner"), 2, LOW["cut"] + 150)), ("upper corner", upper, UPPER, (("neck", "neck corner", "neck, light"), 0, UP["cut"]))) if q[0].split()[0] in sys.argv or not {"lower", "upper"} & set(sys.argv)]:
        low = entering if make is lower else lambda *a: ()
        for s_, k in shapes.items():
            for h in ((9,) if quick else (9, 6)):
                for nose, f in (("planned nose", F["one g"]), (f"nose of {NOSE} kg", Fl)):
                    if quick and nose[0] == "p": continue
                    mod = make(h, **k); w = wrench(f, 1, *cut); r, v = tell(solve(mod, w, low(f, 1, "one g"))); say(f"{lab}, {s_}, mesh {h}, {mod[4]:.0f} kg a side, {nose}: " + ", ".join(f"{n} {q[0]:.2f} ({q[1]} at {q[2]})" for n, q in r.items()) + ("" if nose[0] == "p" else f"; 3 g {tell(solve(mod, wrench(Fs, 1, *cut), low(Fs, 1, "shock 3 g")))[1]}" if h == 9 else ""))
            if quick: say(f"   cut: at {w[0].round().tolist()} force {(w[1] / 1e3).round(2).tolist()} kN, moment {(w[2] / 1e6).round(2).tolist()} kNm"); continue
            mod = make(9, **k); say("   strength: " + "; ".join(f"{c}, {w_}: {min(tell(solve(mod, wrench(f[c], s, *cut), low(f[c], s, c)))[1] for s in (1, -1))}" for c in cases[1:] for w_, f in (("frame alone", F), ("shell hinged", H))))
            if s_ == next(iter(shapes)) and "all" not in sys.argv: break
    (N.S.HERE / "foot.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__": main()
