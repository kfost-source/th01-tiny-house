# SPDX-License-Identifier: GPL-3.0-or-later
"""The chosen gooseneck with the 1 m shorter body: strength, life, bolts of the overlap, hitch beam and rail plates in one go, next to the heavier parts it had before. SIMULATED, sections ASSUMED.
Run with the toolset loaded and ccx on the path:  python sim/gooseneck/savings.py     writes savings.txt"""
import os, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
import neck_frame as N, compare_trailers as K, rail_local as R
from frame_loads import fatigue_1g
NAME = "gooseneck, 1 m shorter"; RIDE = .20; SPLICE = 4; ALL = ("hitch beam", "neck", "members", "webs")      # SPLICE: kg of plates and weld at both splices of the neck, ASSUMED. Hitch beam: 3 kg go back on for thicker plates at the hitch
W80 = fatigue_1g("steel, welded cross-member on the flange", RIDE)
LIFE = {**K.life(), "neck, light": W80 * 63 / 80}                                                   # stress at 1 g that lasts 80,000 km; the splice as weld class 63, ASSUMED
STRENGTH = ("shock 3 g", "braking 0.8 g, all wheels", "house brakes dead, truck stops both at 0.5 g", "side 0.5 g", "side 0.5 g and braking 0.4 g", "one wheel 100 mm up")


def setup(steps=ALL):
    """The shorter gooseneck as neck.yaml has it, with all lighter parts, or with only some of them: the heavier part is put back for the others. Returns {step: kg saved}."""
    sh, _ = K.setup(NAME); N.AXLE[0] = K.BOX[NAME][2]; Q = N.Q; Q["cases"]["one g"] = {"up": 1}; s = Q["sections"]; kg = {}; SHARES[:] = sh; w = lambda n: N.sec(n)["kg"]
    al = N.MT["aluminium"]["rho"]; new = K.rail_plates()[0](5075); old = (*new, (3740, 4040)); ln = lambda q: sum(b - a for a, b in q) + 38 * 2 * 4 + 710
    for step, n, f in (("hitch beam", "pin", 1.58), ("members", "C5", 1.5 * len(Q["cross"]))):
        a, t = w(n), s[n]["t"]; s[n]["t"] = 6.35; kg[step] = (w(n) - a) * f - (3 if n == "pin" else 0)
        if step in steps: s[n]["t"] = t
    nk = Q["neck"]; kg["neck"] = 2 * (nk["light_to"] - nk["x"][0]) / 1000 * (w("neck") - w(nk["light"])) - SPLICE
    if "neck" not in steps: nk.pop("light")
    kg["webs"] = 281e-9 * al * 2 * (ln(old) * R.PL - ln(new) * K.WEBS["web"] - (1250 + 1200) * (R.PL - K.WEBS["web"])); WEB[:] = [K.WEBS, new] if "webs" in steps else [dict(web=R.PL), old]
    return {k: v for k, v in kg.items() if k in steps}


SHARES, WEB, TIPS = [], [], []


def beams():
    o, l, e, P = {}, {}, [], {}
    for sh in SHARES:
        for how in (dict(shell=False), {}, dict(joint="hinged")):
            for c in STRENGTH:
                try: f, st, p, *_ = N.run(c, share=sh, step=100, **how)
                except RuntimeError: TIPS.append((c, sh, str(how))); continue                          # the house tips over before this load is reached
                P[c, sh] = np.array(p, float); e += K.ends(f)
                for n, v in st.items(): o[n] = min(o.get(n, (99,)), (v[1] / v[0], c))
            for c in ("one g",):
                f, st, p, *_ = N.run(c, share=sh, step=100, **how); P[c, sh] = np.array(p, float)
                for n, v in st.items():
                    if n in LIFE: l[n] = max(l.get(n, 0), v[0] / LIFE[n])
    j = [K.joint(m) for m in e]; return o, l, {k: min(float(q[k]) for q in j) for k in ("rail_bolt", "leg", "tube_bolt")}, P


def lap_bolts():
    """Largest force on one bolt of the overlap, kN, {case: (bolts bear or hold at once, bolts loose in their holes)}. The first is the stiffness of a bolt in a tight hole by Huth's formula, the second a ninth of it, for a joint that has slipped. Grip of one M16 of class 8.8 by friction: 22 kN."""
    l = N.Q["lap"]; g = N.Q["corner_checks"]; keep = l["stiff"]; out = {}
    for c in (*STRENGTH, "one g"):
        r = []
        for k in (keep, keep / 9):
            l["stiff"] = k; F = 0
            try: f = N.run(c, share=SHARES[1], step=100, shell=False)[0]
            except RuntimeError: TIPS.append((c, SHARES[1], "bolts")); r.append(float("nan")); continue
            for i, j, *t in f.links:
                if t: d = f.u[6 * j:6 * j + 3] - f.u[6 * i:6 * i + 3] - np.cross(f.u[6 * i + 3:6 * i + 6], np.array(f.n[j]) - np.array(f.n[i])); F = max(F, float(np.linalg.norm(d)) * t[0] / l["rows"] / 1000)
            r.append(F)
        out[c] = r
    l["stiff"] = keep; return g["bolt_kN"] * g["friction"], out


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


def rail():
    """The rail's plates at the largest hitch load, floor let go in the strength cases and glued for the life at the planned load."""
    J, end = [], N.Q["rail"]["x"][0] - 10
    for c, low in (("shock 3 g", True), ("side 0.5 g", False), (R.SB, False)):
        f = R.frame(c, low, share=SHARES[1], shell=False); hx = min(float(p[0]) for k, p, *_ in R.loads(f, 1) if k == "hanger"); k = dict(over=(WEB[1][0], (hx - 440, hx + 280), *WEB[1][2:]), ribs=[end], **WEB[0]); J += [(c, f, s, 20, k) for s in (-1, 1)] + ([(c + ", mesh 12", f, 1, 12, k)] if c != "side 0.5 g" else [])
    for sh in SHARES: f = R.frame("one g", share=sh, joint="hinged"); hx = min(float(p[0]) for k, p, *_ in R.loads(f, 1) if k == "hanger"); J += [(f"one g, {sh:.1%}", f, 1, 20, dict(over=(WEB[1][0], (hx - 440, hx + 280), *WEB[1][2:]), floor=True, ribs=[end], **WEB[0]))]
    with ThreadPoolExecutor(1) as ex: return list(zip(J, ex.map(lambda j: R.solve(j[1], j[2], j[3], **j[4]), J)))


def main():
    out = []; say = lambda t: (out.append(t), print(t, flush=True))
    say(f"SIMULATED, sections ASSUMED. {NAME}, axles 5.63 m behind the pin, 5,670 kg, planned and largest hitch load, frame alone and with a shell on stiff and hinged joints. 1.5 on yield asked; use of the life limit at {RIDE} g rms, over 1 misses.")
    for lab, st_ in (("as chosen", ALL),):
        kg = setup(st_); li = "hitch beam" in st_; o, l, j, P = beams(); say(f"\n{lab}: {sum(kg.values()):.0f} kg saved " + ", ".join(f"{k} {v:.1f}" for k, v in kg.items()) + f"; hitch {SHARES[0]:.1%} and {SHARES[1]:.1%}\n  strength: " + ", ".join(f"{n} {v[0]:.2f} ({v[1]})" for n, v in sorted(o.items(), key=lambda q: q[1][0])[:12])); say("  life: " + ", ".join(f"{n} {v:.2f}" for n, v in sorted(l.items(), key=lambda q: -q[1]))); say("  cross-member ends: " + ", ".join(f"{k} {v:.2f}" for k, v in j.items()))
        if TIPS: say(f"  tips over before the load is reached, left out: {TIPS}")
        g, b = lap_bolts(); say(f"  overlap, largest force on one M16, kN, tight holes / after slip, grip by friction {g:.0f}: " + "; ".join(f"{c}: {F[0]:.1f} / {F[1]:.1f}" for c, F in b.items()))
        for (c, s_), p in P.items():
            if s_ == SHARES[1] and c in ("shock 3 g", "house brakes dead, truck stops both at 0.5 g", R.SB, "one g"):
                v = p[:3] * 1000; t = N.Q["sections"]["pin"]["t"]; r = pin(v, t, sleeve=127, ts=12.7, saddle=10 if li else 6); say(f"  hitch beam as plates, wall {t} with plates of {10 if li else 6} mm over and under the hitch, {c}, ball force {np.round(p[:3], 1).tolist()} kN: " + ", ".join(f"{n} {q[0]:.0f} at {q[1]}" for n, q in r.items()) + f"; lowest safety {345 / max(q[0] for q in r.values()):.2f}")
        for (c, f, s, h, k), r in rail():
            if "one g" in c: a, b_ = (R.worst(r, [p], (3000, 5000), "pr") for p in ("BOT", "TOP")); say(f"  rail plates, {c}, floor glued: bottom flange {a[0]:.0f} at x {a[1][0]}, top {b_[0]:.0f} at x {b_[1][0]}; life {max(a[0], b_[0]) / R.LIM['no holes in the flange'] * RIDE:.2f} without flange holes, {max(a[0], b_[0]) / R.LIM['holes in the flange'] * RIDE:.2f} with")
            else: say(f"  rail plates, {c}, side {s}: " + ", ".join(f"{n} {240 / (a := R.worst(r, p))[0]:.2f} at {a[1]}" for n, p in (("flanges", ["TOP", "BOT"]), ("web", ["WEB"]), ("web with plate", ["WEBP"]))))
    (N.S.HERE / "savings.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__": main()
