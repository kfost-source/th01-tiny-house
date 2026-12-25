# SPDX-License-Identifier: GPL-3.0-or-later
"""3D beam model of the frame alone: VT-02 loads, stresses in every bar. SIMULATED from ASSUMED places and sections.

Run with the toolset loaded:  python chassis/frame3d.py [bar length mm]     writes chassis/frame3d.txt
Left out: help from the floor and walls, local stress at bolts, and the twist of open channels between cross-members (see rail_shell.py).
"""
import sys
from pathlib import Path
import numpy as np
from frame_loads import C, G, HERE, K, TONGUE, axle_place, blocks, places
F = C["frame"]; MAT = C["materials"]["aluminium"]; E, NU = MAT["E"], 0.33; YC = K.W / 2


def props(s, n=1):
    """Channel: area, bending about y (strong) and z (weak), torsion, distances to the outer fibres."""
    d, b, tf, tw = (s[k] for k in ("d", "b", "tf", "tw")); h = d - 2 * tf; A = 2 * b * tf + h * tw; c = (b * b * tf + h * tw * tw / 2) / A
    Iy = 2 * (b * tf ** 3 / 12 + b * tf * ((d - tf) / 2) ** 2) + tw * h ** 3 / 12; Iz = 2 * (tf * b ** 3 / 12 + b * tf * (b / 2 - c) ** 2) + h * tw ** 3 / 12 + h * tw * (c - tw / 2) ** 2; J = (2 * b * tf ** 3 + h * tw ** 3) / 3
    if n == 2: Iz += A * c * c
    return dict(A=n * A, Iy=n * Iy, Iz=2 * Iz if n == 2 else Iz, J=n * J, zy=d / 2, yz=max(b - c, c) if n == 1 else b, c=c, d=d, Aw=n * h * tw)


class Frame:
    def __init__(s, step=100): s.step = step; s.n = []; s.bars = []; s.links = []; s.k = {}; s.f = {}
    def node(s, x, y, z, new=False):
        p = (float(x), float(y), float(z))
        if not new:
            for i, q in enumerate(s.n):
                if max(abs(a - b) for a, b in zip(p, q)) < 0.5: return i
        s.n.append(p); return len(s.n) - 1
    def member(s, name, a, b, sec, stops=()):
        a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); t = sorted({0.0, 1.0, *[min(max(q, 0), 1) for q in stops]}); u = [t[0]]
        for q in t[1:]: k = max(1, int(np.ceil((q - u[-1]) * L / s.step))); u += list(np.linspace(u[-1], q, k + 1)[1:])
        ids = [s.node(*(a + q * (b - a)), new=True) for q in u]
        for i, j in zip(ids, ids[1:]): s.bars.append((name, i, j, sec))
        return ids
    def solve(s):
        N = len(s.n) * 6; Kg = np.zeros((N, N)); P = np.zeros(N); X = np.array(s.n); s.el = []
        for name, i, j, q in s.bars:
            d = X[j] - X[i]; L = np.linalg.norm(d); ex = d / L; ey = np.cross([0, 0, 1], ex) if abs(ex[2]) < .99 else np.array([1., 0, 0]); ey /= np.linalg.norm(ey); T = np.kron(np.eye(4), np.array([ex, ey, np.cross(ex, ey)])); k = np.zeros((12, 12)); Gm = E / 2 / (1 + NU)
            for a, v in ((0, E * q["A"] / L), (3, Gm * q["J"] / L)): k[a, a] = k[a + 6, a + 6] = v; k[a, a + 6] = k[a + 6, a] = -v
            for w, r, I, g in ((1, 5, q["Iz"], 1), (2, 4, q["Iy"], -1)):
                e = E * I / L ** 3; ix = [w, r, w + 6, r + 6]; k[np.ix_(ix, ix)] += e * np.array([[12, 6 * L * g, -12, 6 * L * g], [6 * L * g, 4 * L * L, -6 * L * g, 2 * L * L], [-12, -6 * L * g, 12, -6 * L * g], [6 * L * g, 2 * L * L, -6 * L * g, 4 * L * L]])
            ix = [*range(6 * i, 6 * i + 6), *range(6 * j, 6 * j + 6)]; Kg[np.ix_(ix, ix)] += T.T @ k @ T; s.el.append((name, ix, k, T, q, X[i], X[j]))
        for (i, a), v in s.k.items(): Kg[6 * i + a, 6 * i + a] += v
        for (i, a), v in s.f.items(): P[6 * i + a] += v
            # stiff links between bars that are bolted together off centre
        for i, j, *turn in s.links:                                     # a third entry: a bolt column of that stiffness, N/mm, free to turn about the axis across the house
            r = X[j] - X[i]; B = np.zeros((6, 12)); B[:, :6] = -np.eye(6); B[:, 6:] = np.eye(6); B[:3, 3:6] -= np.array([[0, r[2], -r[1]], [-r[2], 0, r[0]], [r[1], -r[0], 0]]); ix = [*range(6 * i, 6 * i + 6), *range(6 * j, 6 * j + 6)]
            Kg[np.ix_(ix, ix)] += B.T @ np.diag([turn[0] if turn else 1e7] * 3 + [1e11, 0 if turn else 1e11, 1e11]) @ B
        s.u = np.linalg.solve(Kg, P); s.res = np.abs(Kg @ s.u - P).max(); return s
    def stress(s):
        """Per member: largest edge stress (axial + both bendings), web shear, and where."""
        out = {}
        for name, ix, k, T, q, a, b in s.el:
            f = k @ T @ s.u[ix]
            for o, p in ((0, a), (6, b)):
                v = abs(f[o]) / q["A"] + abs(f[o + 4]) * q["zy"] / q["Iy"] + abs(f[o + 5]) * q["yz"] / q["Iz"]; t = (abs(f[o + 2])) / q["Aw"]; e = (v * v + 3 * t * t) ** .5
                if e > out.get(name, (0,))[0]: out[name] = (e, abs(f[o + 4]) / 1e6, t, *p)
        return out


def ends(f):
    """Forces at both ends of every member, own axes: [along N, sideways N, upright N, twist, upright bending, sideways bending Nmm]."""
    out = {}
    for name, ix, k, T, q, a, b in f.el:
        v = k @ T @ f.u[ix]; out.setdefault((name, a[1] > 0, round(float(a[0])) if name == "hanger" else 0) if name in ("rail", "tongue leg", "hanger") else name, []).append((a, b, v))
    return {k: ((v[0][0], v[0][2][:6]), (v[-1][1], v[-1][2][6:])) for k, v in out.items() if k[0] != "rail"}


def add(d, k, v): d[k] = d.get(k, 0) + v


def build(case, step=100, water=None, shift=0.0, share=0.5, tube=1.0):
    """Frame with one load case. Masses from the floor plan, each split between the two rails by its place across the house."""
    c = C["cases"][case]; f = Frame(step); S = F["sections"]; r, l = F["rail"], F["leg"]; P = {k: props(v) for k, v in S.items()}; top = F["top"]; full = "jacks" in c
    bx = K.boxes(K.CHOSEN); wat = {k: x["liters"] for k, x in bx.items() if x.get("liters")} if full else water; bl, run = blocks(wat, K.v("chassis", "design_mass") + (sum(wat.values()) - K.v("load_budget", "travel_water") if full else 0)); ax = axle_place(blocks()[0], run, TONGUE) + shift; gap = K.C["under_floor"]["gap"]
    yr = r["inside"] + P["C10"]["c"]; zr = top - S["C10"]["d"] / 2; zc = top - S["C5"]["d"] / 2; zl = l["top"] - S["C8"]["d"] / 2; x0, x1 = r["x"]; at = lambda x: (x - x0) / (x1 - x0)
    brk = [ax + a - C["wheel"]["arm"] for a in (-gap / 2, gap / 2)]; cr = {k: dict(q) for k, q in F["cross"].items()}; stops = [at(x) for x in [q["x"] for q in cr.values()] + brk + [l["x"][1]] + list(c.get("jacks", []))]
    rail = {s: f.member("rail", (x0, s * yr, zr), (x1, s * yr, zr), P["C10"], stops) for s in (-1, 1)}
    near = lambda ids, x: min(ids, key=lambda i: abs(f.n[i][0] - x)); xb = F["battery_beam"]; ends = {}
    yl = lambda x: l["y"][0] + (l["y"][1] - l["y"][0]) * (x - l["x"][0]) / (l["x"][1] - l["x"][0]); fr = cr["front"]["x"]
    for k, q in cr.items():
        p = props(S[q["sec"]], q["n"]); w = r["inside"]; g = lambda y: (y + w) / 2 / w; st = [g(-yl(fr)), g(yl(fr))] if k == "front" else [g(xb["y"])] if q["x"] in xb["x"] else []
        ids = f.member(f"cross-member, {k}", (q["x"], -w, zc), (q["x"], w, zc), p, st); ends[k] = ids; f.links += [(near(rail[-1], q["x"]), ids[0]), (near(rail[1], q["x"]), ids[-1])]
    ball = f.node(0, 0, C["ball_z"]); nose = f.node(l["x"][0], 0, zl)
    f.links.append((ball, nose)); legs = {}
    for s in (-1, 1):
        ids = legs[s] = f.member("tongue leg", (l["x"][0], s * yl(l["x"][0]), zl), (l["x"][1], s * yl(l["x"][1]), zl), P["C8"], [(fr - l["x"][0]) / (l["x"][1] - l["x"][0])]); f.links.append((nose, ids[0])); f.links.append((near(rail[s], l["x"][1]), ids[-1]))
        i = near(ids, fr); j = min(ends["front"], key=lambda n: abs(f.n[n][1] - s * yl(fr))); f.links.append((j, i))
    beam = f.member("battery beam", (xb["x"][0], xb["y"], zc), (xb["x"][1], xb["y"], zc), P["C5"]); ny = lambda ids: min(ids, key=lambda n: abs(f.n[n][1] - xb["y"])); f.links += [(ny(ends["legs end"]), beam[0]), (ny(ends["ahead of the axles"]), beam[-1])]
    # masses: kg per place along x, split across, with the height of each for side and braking loads
    up, br, sd = c["up"], c.get("brake", 0), c.get("side", 0); tot = 0; Mz = 0; Mx = 0
    names = {(1000 * K.X0 + q["box"][0], 1000 * K.X0 + q["box"][1]): q["box"] for q in bx.values()}; it = [i for i in K.items(K.CHOSEN, wat) if i[1] != "axle"]; zs = [1000 * i[2] for i in it] + [1200]
    body = np.array([f.n[i][0] for i in rail[1]]); xc = body.mean()
    for (m, a, b), z in zip(bl, zs):
        tot += m; q = next((v for k, v in names.items() if abs(k[0] - a) < 2 and abs(k[1] - b) < 2), None); y = (q[2] + q[3]) / 2 - YC if q else 0; n = max(1, round((b - a) / 100)); hang = q is not None and q[5] == -140 and z < 700 and y < -300
        for x in a + (np.arange(n) + .5) * (b - a) / n:
            w = m / n * G
            if x < x0:                                                 # cooling unit and frame weight on the tongue
                for s in (-1, 1): i = near(legs[s], x); add(f.f, (i, 2), -w * up / 2); add(f.f, (i, 0), -w * br / 2); add(f.f, (i, 1), w * sd / 2)
                continue
            if hang:                                                   # battery: sun-side rail and battery beam
                k = (y + yr) / (xb["y"] + yr); T = ((rail[-1], 1 - k), (beam, k))
            else: k = (y + yr) / 2 / yr; T = ((rail[-1], 1 - k), (rail[1], k))
            for ids, k in T:
                i = near(ids, x); add(f.f, (i, 2), -w * up * k); add(f.f, (i, 0), -w * br * k); add(f.f, (i, 1), w * sd * k)
            t = w * sd * (z - zr) / (2 * yr)                           # side load above the frame pushes one rail down and lifts the other
            add(f.f, (near(rail[1], x), 2), -t); add(f.f, (near(rail[-1], x), 2), t); Mx += w * br * (z - zr)
    if br:                                                             # braking load above the frame: the stiff body presses the front down and lifts the rear
        q = (body - xc); q = q / (q @ q) * Mx / 2
        for s in (-1, 1):
            for i, v in zip(rail[s], q): add(f.f, (i, 2), v)
    big = 1e9; w = C["wheel"]
    for a in (0, 1, 2): f.k[ball, a] = big
    f.k[ball, 3] = 1.0
    f.wheels = []
    if full:
        for s in (-1, 1):
            for x in c["jacks"]: i = near(rail[s], x); f.k[i, 2] = big; f.wheels.append((i, 0, big)); f.k[i, 1] = 1e3
        f.k[ball, 2] = 0; f.k.pop((ball, 2))
    else:
        for n, x in enumerate(brk):
            ids = {}; hub = {}; hg = F["hanger"]; yh = r["inside"] - hg["t"] / 2; b = 2 * hg["half"]; k = 210000 / E
            for s in (-1, 1):                                          # flexible steel hanger from the rail web down to the axle tube
                m = f.member("hanger", (x, s * yh, hg["patch"][0]), (x, s * yh, hg["clamp"][1]), dict(A=k * b * hg["t"], Iy=k * b * hg["t"] ** 3 / 12, Iz=k * hg["t"] * b ** 3 / 12, J=k * b * hg["t"] ** 3 / 3, zy=hg["t"] / 2, yz=hg["half"], Aw=k * b * hg["t"])); f.links.append((near(rail[s], x), m[0])); ids[s] = m[-1]
            for s in (-1, 1):                                          # wheel: spring at the tyre, stiff arm to the foot of its hanger; the tube joins both sides
                h = f.node(x + w["arm"], s * w["y"], 0, new=True); f.links.append((ids[s], h)); lift = c.get("lift", 0) if (n, s) == (0, -1) else 0; ks = w["rate"]; lift += (1 - 2 * n) * (share - .5) * tot * G * up / 2 / ks; f.k[h, 2] = ks; add(f.f, (h, 2), ks * lift); f.k[h, 1] = 40.0; hub[s] = h; f.wheels.append((h, lift, ks))
            for s in (-1, 1): add(f.f, (hub[s], 0), tot * G * br / 4 * (1 + run / tot))
            f.member("axle tube", (x, -yh, 360), (x, yh, 360), dict(A=2400, Iy=tube * 3.04 * F['tube']['I'], Iz=tube * 3.04 * F['tube']['I'], J=4 * F['tube']['I'], zy=38, yz=38, Aw=1200)); a = len(f.n); ids2 = [i for i in range(a) if abs(f.n[i][2] - 360) < 1 and abs(f.n[i][0] - x) < 1]
            f.links += [(ids[-1], min(ids2, key=lambda i: f.n[i][1])), (ids[1], max(ids2, key=lambda i: f.n[i][1]))]
    f.tot, f.ax, f.ball = tot, ax, ball; return f


def report(case, **kw):
    f = build(case, **kw).solve(); st = f.stress(); R = [k * (d - f.u[6 * i + 2]) for i, d, k in f.wheels]; ball = -f.k.get((f.ball, 2), 0) * f.u[6 * f.ball + 2]; Pz = sum(v for (i, a), v in f.f.items() if a == 2) - sum(k * d for i, d, k in f.wheels); return f, st, R, ball, Pz


if __name__ == "__main__":
    step = float(sys.argv[1]) if len(sys.argv) > 1 else 100; out = []; say = lambda t: (print(t), out.append(t)); bad = 0
    b0, r0 = blocks(); AX = axle_place(b0, r0, TONGUE); say("3 g also with 40 and 60% on the front axle and with an axle tube half as stiff"); say("axle centres tried, mm behind the ball: " + ", ".join(f"{a:.0f}" for a in places(AX)))
    for c in C["cases"]:
        worst = {}
        for sh, sr, tb in ([(0, .5, 1)] if "parked" in c else [(a - AX, .5, 1) for a in places(AX)] + ([(a - AX, q, u) for a in places(AX) for q in (.4, .5, .6) for u in (1, .5) if (q, u) != (.5, 1)] if "shock" in c else [])):
            f, st, R, b, Pz = report(c, step=step, shift=sh, share=sr, tube=tb)
            for k, v in st.items():
                if v[0] > worst.get(k, (0,))[0]: worst[k] = v
            if (sh, sr, tb) == (0, .5, 1): say(f"{c}: {f.tot:.0f} kg on the frame, balance error {sum(R) + b + Pz:.1f} N, ball {b/G:.0f} kg, wheels or jacks {', '.join(f'{x/G:.0f}' for x in R)} kg, largest sag {-min(f.u[2::6]) - 0:.1f} mm")
        for k, v in sorted(worst.items(), key=lambda t: -t[1][0]):
            if k == "axle tube": say(f"   axle tube, bought part: {v[1] * 1.0:.1f} kNm bending"); continue
            if k == "hanger": v = (v[0] * 210000 / E, *v[1:])          # stress was worked out for aluminium
            fy = F["hanger"]["fy"] if k == "hanger" else MAT["fy"]; sf = fy / v[0]; bad += sf < C["loads"]["safety_yield"]; say(f"   {k:38} {v[0]:5.0f} N/mm2 at x {v[3]:.0f} y {v[4]:.0f}, safety on yield {sf:.2f}{'' if sf >= 1.5 else '  UNDER 1.5'}")
    say(f"bars under the asked safety of 1.5: {bad}"); step == 100 and (HERE / "frame3d.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n"); sys.exit(bool(bad))
