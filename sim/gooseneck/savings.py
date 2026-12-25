# SPDX-License-Identifier: GPL-3.0-or-later
"""Weight that could come off the gooseneck with the 1 m shorter body, all in one model, tried without help from the shell. SIMULATED, sections ASSUMED, nothing booked.
Run with the toolset loaded and ccx on the path:  python sim/gooseneck/savings.py     writes savings.txt"""
import os, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
import neck_frame as N, compare as K, rail_local as R
from frame_loads import fatigue_1g
NAME = "gooseneck, 1 m shorter"; RIDE = .20; CUT = 800; SPLICE = 4                                 # the lighter neck beam ends at CUT mm behind the pin, 3 kg are for thicker plates at the hitch; kg of plates and weld at both splices, ASSUMED
LIGHT = dict(mat="steel", kind="beam", d=203, b=102, tf=6.5, tw=5.8)                                 # 8 in, 13 lb/ft
W80 = fatigue_1g("steel, welded cross-member on the flange", RIDE); HOLE = fatigue_1g("aluminium, bolt holes in the flange", RIDE)
LIFE = {"neck": W80, "neck, light": W80 * 63 / 80, "neck cross-members": W80 * 63 / 80, "pin beam": W80 * 63 / 80, "riser": W80, "neck corner": W80 * .625, "riser corner": W80 * .625, "lap": W80 * .625, "lap corner": W80 * .625, "cross-members": HOLE, "rail": HOLE}      # stress at 1 g that lasts 80,000 km; the splice and the ends of the small tubes as weld class 63, ASSUMED
STRENGTH = ("shock 3 g", "braking 0.8 g, all wheels", "house brakes dead, truck stops both at 0.5 g", "side 0.5 g", "side 0.5 g and braking 0.4 g", "one wheel 100 mm up")


def setup(light=True, short=False, members=False):
    """The shorter gooseneck as it is, or with the savings. Returns the kg saved."""
    K.setup(NAME); Q = N.Q; Q["cases"]["one g"] = {"up": 1}; Q["cases"]["one g, one side heavier"] = {**Q["cases"]["shock 3 g, one side 10% heavier"], "up": 1} if "shock 3 g, one side 10% heavier" in Q["cases"] else {"up": 1}
    if not light: return 0
    kg = lambda: (sum(N.weight()[0].values()), N.sec("C5")["kg"]); a = kg(); s = Q["sections"]; s["C5"]["t"] = 4.8 if members else s["C5"]["t"]; s["pin"]["t"] = 4.8; s["neck light"] = LIGHT
    if short: Q["lap"]["x"] = [2190, 2800]; Q["lap"]["bolts"] = [2350, 2450, 2700, 2800]
    b = kg(); old = N.build; q_ = N.sec("neck light")
    def new(c, **k):
        f = old(c, **k); f.bars = [("neck, light", i, j, q_) if n == "neck" and f.n[j][0] <= CUT + 1 else (n, i, j, q) for n, i, j, q in f.bars]; return f
    N.build = new; return a[0] - b[0] + 9 * (a[1] - b[1]) + 2 * (CUT + 120) / 1000 * (N.sec("neck")["kg"] - q_["kg"]) - SPLICE - 3


def beams():
    o, l, e, P = {}, {}, [], {}
    for sh in (.18, .225, .25):
        for how in (dict(shell=False), dict(joint="hinged")):
            for c in STRENGTH:
                f, st, p, *_ = N.run(c, share=sh, step=100, **how); P[c, sh] = np.array(p, float); e += K.ends(f)
                for n, v in st.items(): o[n] = min(o.get(n, (99,)), (v[1] / v[0], c))
            for c in ("one g", "one g, one side heavier") if sh < .25 else ():
                f, st, p, *_ = N.run(c, share=sh, step=100, **how); P[c, sh] = np.array(p, float)
                for n, v in st.items():
                    if n in LIFE: l[n] = max(l.get(n, 0), v[0] / LIFE[n])
    j = [K.joint(m) for m in e]; return o, l, {k: min(float(q[k]) for q in j) for k in ("rail_bolt", "leg", "tube_bolt")}, P


def lap_bolts():
    """Safety on slip of the overlap's bolts at 3 g and in the side case with braking, by the forces at the riser's foot, four M16 on each pair of columns as drawn."""
    b = N.Q["lap"]["bolts"]; arm = (b[2] + b[3] - b[0] - b[1]) / 2; q = N.S.C["frame"] if "bolt_kN" in N.S.C["frame"] else N.CH["joints"]; out = {}
    for c in STRENGTH:
        f = N.run(c, share=.25, step=100, shell=False)[0]; v = [x for x in f.el if x[0] == "riser"]; M = max((max(abs((x[2] @ x[3] @ f.u[x[1]])[[o + 4, o + 5]])), abs((x[2] @ x[3] @ f.u[x[1]])[o])) for x in v for o in (0, 6) if abs((x[5], x[6])[o // 6][2] - N.Q["riser"]["z"][0]) < 1); out[c] = (M[0] / 1e6, (M[0] / arm + M[1] / 2) / 1e3)
    return arm, out


def pin(P, t, h=12, sleeve=102, ts=9.5, saddle=0):
    """The beam at the hitch as plates: a rectangular tube of wall t, a square coupler sleeve welded through its top and bottom walls, load at the ball. Ends held against sinking and twist, free to bend (safe side at midspan). saddle: thickness of a plate 300 long under and over the beam. P: force on the ball, N."""
    s = N.Q["sections"]["pin"]; H, B = s["d"] - t, s["b"] - t; L = 2 * N.Q["neck"]["y"]; z0 = N.Q["neck"]["z"]; zb = N.Q.get("ball_z", z0 - H / 2 - 100); g = lambda pts: np.concatenate([[pts[0]]] + [np.linspace(a, b, max(1, round((b - a) / h)) + 1)[1:] for a, b in zip(pts, pts[1:])])
    a = sleeve / 2; ys = np.concatenate([np.linspace(-L / 2, -200, 14)[:-1], g([-200, -150, -a, a, 150, 200]), np.linspace(200, L / 2, 14)[1:]]); xs = g([-B / 2, -a, a, B / 2]); zs = g([-H / 2, H / 2]); zl = g([-H / 2 - 100, -H / 2]); nid, X, el = {}, [], {}
    def nd(p):
        k = tuple(np.round(p, 2))
        if k not in nid: nid[k] = len(X); X.append(p)
        return nid[k]
    def sheet(name, A, C, f, skip=lambda u, v: False):
        for a0, a1 in zip(A, A[1:]):
            for b0, b1 in zip(C, C[1:]):
                u, v = (a0 + a1) / 2, (b0 + b1) / 2
                if not skip(u, v): el.setdefault(name(u, v), []).append([nd(f(*q)) for q in ((a0, b0), (a1, b0), (a1, b1), (a0, b1), (u, b0), (a1, v), (u, b1), (a0, v))])
    inside = lambda u, v: abs(u) < a and abs(v) < a
    for z in (-H / 2, H / 2): sheet(lambda u, v: "SAD" if abs(v) < 150 else "WALL", xs, ys, lambda u, v, z=z: (u, v, z), inside)
    for x in (-B / 2, B / 2): sheet(lambda u, v: "SIDE", ys, zs, lambda u, v, x=x: (x, u, v))
    ax = xs[abs(xs) <= a + 1e-6]; ay = ys[abs(ys) <= a + 1e-6]
    for zz in (zl, zs):
        for q in (-a, a): sheet(lambda u, v: "SLV", ax, zz, lambda u, v, q=q: (u, q, v)); sheet(lambda u, v: "SLV", ay, zz, lambda u, v, q=q: (q, u, v))
    X = np.array(X); low = np.where(abs(X[:, 2] - zl[0]) < .1)[0]; r = X[low] - [0, 0, zb - z0]; A = np.hstack([np.vstack([np.eye(3), -R.skew(q)]) for q in r]); F = (np.linalg.lstsq(A, np.r_[P, 0, 0, 0], rcond=None)[0]).reshape(-1, 3); th = {"WALL": t, "SIDE": t, "SLV": ts, "SAD": t + saddle}
    T = ["*NODE, NSET=NALL"] + [f"{i + 1},{p[0]:.4f},{p[1]:.4f},{p[2]:.4f}" for i, p in enumerate(X)]; own = []
    for k, v in el.items():
        T.append(f"*ELEMENT, TYPE=S8R, ELSET={k}")
        for q in v: own.append((k, X[q[:4]].mean(0))); T.append(f"{len(own)}," + ",".join(str(i + 1) for i in q))
    ends = np.where(abs(abs(X[:, 1]) - L / 2) < .1)[0]; T += ["*MATERIAL, NAME=ST", "*ELASTIC", "200000,0.3"] + [w for k in el for w in (f"*SHELL SECTION, ELSET={k}, MATERIAL=ST", f"{th[k]}")] + ["*BOUNDARY"] + [f"{i + 1},{d},{d}" for i in ends for d in (1, 3)] + [f"{ends[0] + 1},2,2"] + ["*STEP", "*STATIC", "*CLOAD"] + [f"{i + 1},{d + 1},{F[n, d]:.5f}" for n, i in enumerate(low) for d in range(3)] + ["*ELSET, ELSET=ALL", ",".join(el), "*EL PRINT, ELSET=ALL", "S", "*END STEP"]
    w = Path(tempfile.mkdtemp(prefix="pin_")); (w / "m.inp").write_text("\n".join(T) + "\n"); o = subprocess.run(["ccx", "-i", "m"], cwd=w, capture_output=True, text=True, timeout=600, env={**os.environ, "OMP_NUM_THREADS": "2"})
    if "ERROR" in o.stdout or not (w / "m.dat").exists(): raise RuntimeError(o.stdout[-1200:])
    b = re.split(r"\n\s*\n", (w / "m.dat").read_text()); shutil.rmtree(w, ignore_errors=True); st = np.vstack([np.array([[float(v) for v in l.split()[:8]] for l in b[i + 1].strip().splitlines()]) for i, q in enumerate(b[:-1]) if "stresses" in q]); st = st[np.lexsort((st[:, 1], st[:, 0]))].reshape(len(own), 8, 8)[:, :, 2:]
    m, d = (st[:, :4] + st[:, 4:]) / 2, (st[:, 4:] - st[:, :4]) / 2 * 3 ** .5; S = np.concatenate([m + d, m - d], 1); vm = np.sqrt(.5 * ((S[..., 0] - S[..., 1]) ** 2 + (S[..., 1] - S[..., 2]) ** 2 + (S[..., 2] - S[..., 0]) ** 2) + 3 * (S[..., 3:] ** 2).sum(-1)).max(1)
    out = {}
    for n in ("WALL", "SAD", "SIDE", "SLV"): i = [j for j, q in enumerate(own) if q[0] == n]; k = max(i, key=lambda j: vm[j]); out[n] = (float(vm[k]), [round(float(v)) for v in own[k][1]])
    return out


def rail(short):
    """The rail's plates with the overlap as drawn or shorter, with the longer web plates that are in the weight, floor glued or not."""
    J, fr = [], {}
    for c, low in (("shock 3 g", True), ("side 0.5 g", False), (R.SB, False)): fr[c] = R.frame(c, low, share=.25, shell=False)
    fr["1 g"] = R.frame("one g", share=.25, joint="hinged"); hx = min(float(p[0]) for k, p, *_ in R.loads(fr["1 g"], 1) if k == "hanger"); over = ((2250, 3500), (hx - 440, hx + 280), (3740, 4040)); end = N.Q["rail"]["x"][0] - 10; x1 = N.Q["rail"]["x"][1]; ribs = [x for x in np.arange(2700, x1 - 200, 600)]
    for c in ("shock 3 g", "side 0.5 g", R.SB): J += [(c, fr[c], s, 20, dict(over=over, ribs=[end])) for s in (-1, 1)]
    J += [(R.SB + ", ribs every 600", fr[R.SB], 1, 20, dict(over=over, ribs=[end, *ribs])), (R.SB + ", mesh 12", fr[R.SB], 1, 12, dict(over=over, ribs=[end])), ("one g, floor glued", fr["1 g"], 1, 20, dict(over=over, floor=True, ribs=[end])), ("one g, floor glued", fr["1 g"], -1, 20, dict(over=over, floor=True, ribs=[end])), ("one g, floor glued, ribs every 600", fr["1 g"], 1, 20, dict(over=over, floor=True, ribs=[end, *ribs]))]
    with ThreadPoolExecutor(4) as ex: return hx, list(zip(J, ex.map(lambda j: R.solve(j[1], j[2], j[3], **j[4]), J)))


def main():
    out = []; say = lambda t: (out.append(t), print(t, flush=True))
    say(f"SIMULATED, sections ASSUMED. {NAME}, 5,670 kg, 18, 22.5 and 25% on the hitch, life at 22.5%, frame alone and with a shell on hinged joints. 1.5 on yield asked; use of the life limit at {RIDE} g rms, over 1 misses.")
    for lab, li, sh in (("as it is", False, False), ("two savings: thinner hitch beam and lighter front of the neck", True, False)):
        kg = setup(li, sh); o, l, j, P = beams(); say(f"\n{lab}: {kg:.0f} kg saved\n  strength: " + ", ".join(f"{n} {v[0]:.2f} ({v[1]})" for n, v in sorted(o.items(), key=lambda q: q[1][0])[:9])); say("  life: " + ", ".join(f"{n} {v:.2f}" for n, v in sorted(l.items(), key=lambda q: -q[1]))); say("  cross-member ends: " + ", ".join(f"{k} {v:.2f}" for k, v in j.items()))
        arm, b = lap_bolts(); say(f"  overlap bolts, columns {arm:.0f} mm apart: " + "; ".join(f"{c}: {m:.1f} kNm, {F:.0f} kN on a pair of columns, safety on slip {132 / F:.2f} with 6 bolts a pair" for c, (m, F) in b.items()))
        if not sh:
            for (c, s_), p in P.items():
                if s_ == .25 and c in ("shock 3 g", "house brakes dead, truck stops both at 0.5 g", R.SB, "one g"):
                    v = p[:3] * 1000; t = N.Q["sections"]["pin"]["t"]; r = pin(v, t, sleeve=127, ts=12.7, saddle=10 if li else 6); say(f"  hitch beam as plates, wall {t} with plates of {10 if li else 6} mm over and under the hitch, {c}, ball force {np.round(p[:3], 1).tolist()} kN: " + ", ".join(f"{n} {q[0]:.0f} at {q[1]}" for n, q in r.items()) + f"; lowest safety {345 / max(q[0] for q in r.values()):.2f}")
        hx, q = rail(sh)
        for (c, f, s, h, k), r in q:
            if "one g" in c: a, b_ = (R.worst(r, [p], (3000, 5000), "pr") for p in ("BOT", "TOP")); say(f"  rail plates, {c}, side {s}: bottom flange {a[0]:.0f} at x {a[1][0]}, top {b_[0]:.0f} at x {b_[1][0]}; life {max(a[0], b_[0]) / R.LIM['no holes in the flange'] * RIDE:.2f} without flange holes, {max(a[0], b_[0]) / R.LIM['holes in the flange'] * RIDE:.2f} with")
            else: say(f"  rail plates, {c}, side {s}: " + ", ".join(f"{n} {240 / (a := R.worst(r, p))[0]:.2f} at {a[1]}" for n, p in (("flanges", ["TOP", "BOT"]), ("web", ["WEB"]), ("web with plate", ["WEBP"]))))
    (N.S.HERE / "savings.txt").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__": main()
