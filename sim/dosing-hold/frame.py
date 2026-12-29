# SPDX-License-Identifier: GPL-3.0-or-later
"""Holder of the dosing machine as a frame: road loads of SAF-08, each fixing left out in turn.      python sim/dosing-hold/frame.py          writes frame.csv

Two end bars, two legs, the sheet between them, two rods. The machine is a stiff body that sits on four arms and is held down, sideways and along the road by eight tongues in its base tubes. Sizes from cad/route/dosing_hold.yaml, the same file the drawing reads. Linear bars; arms and pads only press, and the tongues hold upward only, unless the arm beside them is lost.
Loads: 3 g up or down, 0.8 g forward, 0.5 g rearward or sideways, each alone, and all together at 60%, with gravity; factor 1.5, not on gravity where it helps. Every result already has the factor in it. Units N, mm.
Not in it: the machine's own frame, shaking, long life, play. SIMULATED with book values for the steel (ASSUMED); checked against the hand sums at the end of this file.
"""
import csv
from itertools import product
from pathlib import Path
import numpy as np
import yaml
HERE = Path(__file__).resolve().parent; D = yaml.safe_load((HERE.parents[1] / "cad/route/dosing_hold.yaml").read_text(encoding="utf-8"))
G, SF, E, NU = 9.81, 1.5, 200e3, .3; EA, NA = 69e3, .33; OWN = 13.5                          # kg of holder that shakes with the machine, spread along the two end bars
YIELD = {"steel S235": 235, "tongues, steel S355": 355, "machine's tube, stainless": 205}                        # N/mm2, book values, ASSUMED
B = D["blocks"]["dosing machine"]; M = D["machine"]; Z = B[4] + M["tubes"]["z"] + M["tubes"]["high"] / 2; XE = [B[0] + M["reach"]["x"] - t for t in (910, 20)]; OUT = (-1, 1); Y = lambda y: B[2] + M["reach"]["y"] - y
bar, leg, ap, rodd = D["bar"], D["leg"], D["apron"], D["rod"]; UB = D["gap"] + bar["wide"] / 2; FACE = D["gap"] + bar["wide"]; W_, H_, T_ = bar["wide"], bar["high"], bar["wall"]; SLOT = D["tongue"]["high"] + 2
TY = [Y(y + M["tubes"]["wide"] / 2) for y in M["tubes"]["y"]]; SHOE_Y = D["shoe"]["back"] + D["shoe"]["grip"] / 2; KNEE_Y = sum(leg["flange"][:2]) / 2; FOOT_Z = D["foot"]["size"][2]
CG = np.array([B[0] + M["reach"]["x"] - M["center"][0], Y(M["center"][1]), B[4] + M["center"][2]]); KZ, KY, KX = 982 / .057 / 20, 308 / .057 / 20, 5e4        # N/mm for each mm of length where a tongue lies in the tube: tube_end.py; pad ASSUMED
tg = D["tongue"]; KY = 308 / .041 / 20; STEPS = (10, 10, 10, 15, 15, 20); assert sum(STEPS) + tg["free"] == tg["in"]; BLOCK = tg["block"]; MOUTH = (4, BLOCK); SIDES = (MOUTH[1] - MOUTH[0], *STEPS); AT = [tg["free"] + sum(STEPS[:i]) + v / 2 for i, v in enumerate(STEPS)]      # pieces of a tongue's length, short where it begins to touch
ar = D["arm"]; ARM_AT = (20, 50, 75); AW, AH = ar["y"][0][1] - ar["y"][0][0], ar["high"]; ARM = (AW * AH, AH * AW ** 3 / 12, AW * AH ** 3 / 12, AH * AW ** 3 / 3 * .7); ARM_Z = B[4] + ar["under"] - AH / 2      # touches at these depths
SOLID = (2 * tg["plate"] * tg["high"] + 15 * tg["high"], tg["high"] * tg["across"] ** 3 / 12, tg["across"] * tg["high"] ** 3 / 12, tg["high"] * tg["across"] ** 3 / 3 * .65)      # where the block joins the plates
TONG = (2 * tg["plate"] * tg["high"], tg["high"] * tg["plate"] ** 3 / 12, 2 * tg["plate"] * tg["high"] ** 3 / 12, 2 * tg["high"] * tg["plate"] ** 3 / 3)      # beyond it: sideways the tube presses one plate only, and that one bends alone
RUB = lambda u, v, w: np.array([[0, w, -v], [-w, 0, u], [v, -u, 0]])                  # shift of a point at (u, v, w) from its node = turn x arm


def section(rects):
    """Area, middle, second moments of rectangles (a0, a1, b0, b1)."""
    A = [(q[1] - q[0]) * (q[3] - q[2]) for q in rects]; ca = sum(a * (q[0] + q[1]) / 2 for a, q in zip(A, rects)) / sum(A); cb = sum(a * (q[2] + q[3]) / 2 for a, q in zip(A, rects)) / sum(A)
    Ia = sum(a * ((q[1] - q[0]) ** 2 / 12 + ((q[0] + q[1]) / 2 - ca) ** 2) for a, q in zip(A, rects)); Ib = sum(a * ((q[3] - q[2]) ** 2 / 12 + ((q[2] + q[3]) / 2 - cb) ** 2) for a, q in zip(A, rects)); J = sum(max(q[1] - q[0], q[3] - q[2]) * min(q[1] - q[0], q[3] - q[2]) ** 3 / 3 for q in rects); return sum(A), ca, cb, Ia, Ib, J


f0, f1, ft = leg["flange"]; w0, w1, wr = leg["web"]; LEG = [(FACE, FACE + ft, f0, f1), (FACE + ft, FACE + ft + wr, w0, w1)]; LA, LU, LY, L_U, L_Y, LJ = section(LEG)      # a: outward, b: across the house

LINES = [(FACE - 3, FACE, f0, f1), (FACE + ft, FACE + ft + wr, w0 - 3, w0), (FACE + ft, FACE + ft + wr, w1, w1 + 3)]; WELD = section(LINES)      # welds at the foot, throat 3: inner side of the flange, both sides of the rib; none outside, where the screw heads stand
RW, RH = W_ + 2 * (D["shoe"]["t"] + D["shoe"]["play"]), H_ + 2 * (D["shoe"]["t"] + D["shoe"]["play"]); RLINES = [(0, RW, -2, 0), (0, RW, RH, RH + 2), (-2, 0, 0, RH)]; RING = section(RLINES)      # shoe's ring: above, below and on the side toward the machine; two screw heads stand on the other side. Lever 30: the bar presses near the mouth

IW, IH = (H_ * W_ ** 3 - (H_ - 2 * T_) * (W_ - 2 * T_) ** 3) / 12, (W_ * H_ ** 3 - (W_ - 2 * T_) * (H_ - 2 * T_) ** 3) / 12
NW, NH, NA_ = IW - 2 * SLOT * T_ * ((W_ - T_) / 2) ** 2, IH - 2 * T_ * SLOT ** 3 / 12, W_ * H_ - (W_ - 2 * T_) * (H_ - 2 * T_) - 2 * T_ * SLOT      # what the tongues' slots leave


def beam(p, q, A, Iy, Iz, J, up, e=E, nu=NU):
    """12 x 12 stiffness of a bar in house axes. Iz: bending in the plane of axis and `up`; Iy: across it. Also returns the turn matrix and the local stiffness."""
    d = np.subtract(q, p); L = np.linalg.norm(d); x = d / L; y = np.array(up, float); y -= x * (y @ x); y /= np.linalg.norm(y); R = np.array([x, y, np.cross(x, y)]); g = e / 2 / (1 + nu); k = np.zeros((12, 12))
    for i, j, v in ((0, 6, e * A / L), (3, 9, g * J / L)): k[i, i] += v; k[j, j] += v; k[i, j] -= v; k[j, i] -= v
    for a, r, I, s in ((1, 5, Iz, 1), (2, 4, Iy, -1)):
        ix = [a, r, a + 6, r + 6]; k[np.ix_(ix, ix)] += e * I / L ** 3 * np.array([[12, s * 6 * L, -12, s * 6 * L], [s * 6 * L, 4 * L * L, -s * 6 * L, 2 * L * L], [-12, -s * 6 * L, 12, -s * 6 * L], [s * 6 * L, 2 * L * L, -s * 6 * L, 4 * L * L]])
    T = np.kron(np.eye(4), R); return T.T @ k @ T, T, k


class Frame:
    def __init__(s, out=None, foot="fixed", wall=1.0):
        s.n, s.K, s.bars, s.out, s.springs, s.links = [], [], [], out, [], []; add = lambda *p: s.n.append(np.array(p, float)) or len(s.n) - 1; s.body = add(*CG); s.leg, s.tongues, s.knee, s.arms = [], [], [], []
        BAR = (W_ * H_ - (W_ - 2 * T_) * (H_ - 2 * T_), IW, IH, 4 * ((W_ - T_) * (H_ - T_)) ** 2 * T_ / 2 / (W_ + H_ - 2 * T_)); s.bar_nodes = []
        for e, (x, d) in enumerate(zip(XE, OUT)):
            ys = [SHOE_Y] + sorted(TY) + [KNEE_Y]; b = [add(x + d * UB, y, Z) for y in ys]; s.bar_nodes.append(b); [s.add(("bar", e, i), b[i], b[i + 1], BAR, (0, 0, 1)) for i in range(5)]
            z = [FOOT_Z, ap["at"][0], ap["at"][2], Z]; l = [add(x + d * LU, KNEE_Y, v) for v in z]; s.leg.append(l); [s.add(("leg", e, i), l[i], l[i + 1], (LA, L_Y, L_U, LJ), (1, 0, 0)) for i in range(3)]      # Iz bends along the house
            s.link(b[5], l[3], None if out != ("knee hinge", e) else (0, 1, 2)); s.knee.append(s.links[-1])
            for i, y in enumerate(sorted(TY)):
                if out == ("tongue", (e, i)): continue
                root = add(x + d * D["gap"], y, Z); s.link(b[1 + i], root); q = [root] + [add(x - d * a, y, Z) for a in (sum(MOUTH) / 2, BLOCK, *AT)]; [s.add(("block" if k < 2 else "tongue", e, i), q[k], q[k + 1], SOLID if k < 2 else TONG, (0, 0, 1)) for k in range(8)]; s.tongues.append((e, i, [q[0], q[1], *q[3:]], np.array([x, y, Z])))
            s.springs.append((("shoe x", e), b[0], None, s.n[b[0]], (1, 0, 0), 4e4 * wall)); s.springs.append((("shoe z", e), b[0], None, s.n[b[0]], (0, 0, 1), 4e4 * wall))
            for i, (m0, m1) in enumerate(ar["y"]):
                if out == ("arm", (e, i)): continue
                y = Y((m0 + m1) / 2); near = min(range(1, 5), key=lambda k: abs(ys[k] - y)); root = add(x + d * D["gap"], y, ARM_Z); s.link(b[near], root); q = [root] + [add(x - d * a, y, ARM_Z) for a in ARM_AT]; [s.add(("arm", e, i), q[k], q[k + 1], ARM, (0, 0, 1)) for k in range(3)]; s.arms.append((e, i, q))
            if out != ("rod", e): s.springs += [(("rod", e), b[5], None, s.n[b[5]], (0, 1, 0), 193e3 * 36.6 / 690), (("bar end", e), b[0], None, s.n[b[0]], (0, 1, 0), 4e4 * wall)]
            for a in range(3): s.springs.append((("foot " + "xyz"[a], e), l[0], None, s.n[l[0]], tuple(np.eye(3)[a]), 1e5))
        (a1, a2), (b1, b2) = (s.leg[0][1:3], s.leg[1][1:3]); L = XE[1] - XE[0] - 2 * FACE; h = ap["at"][2] - ap["at"][0]; th = np.arctan2(h, L); t = ap["t"]; dia = EA / 2 / (1 + NA) * t * h / (2 * EA * np.sin(th) ** 2 * np.cos(th)); chord = t * (ap["lip"] + 15); s.sheet = (h, th)
        cut = out[1] if out and out[0] == "sheet corner" else None                   # which corner of the sheet is loose
        for n, p, q, A, k in (("top", a2, b2, chord, (1, 3)), ("low", a1, b1, chord, (0, 2)), ("d1", a1, b2, dia, (0, 3)), ("d2", a2, b1, dia, (1, 2))):
            if cut in k: continue
            v = s.n[q] - s.n[p]; l_ = np.linalg.norm(v); s.springs.append((("sheet " + n, 0), p, q, None, tuple(v / l_), EA * A / l_))
        s.foot, s.wall, s.done = foot, wall, {}

    def add(s, name, i, j, sec, up): k, T, kl = beam(s.n[i], s.n[j], *sec, up); s.bars.append((name, i, j, T, kl)); s.K.append((i, j, k))

    def link(s, i, j, only=None):                                                    # stiff tie between two nodes; only: which of its six directions hold
        arm = s.n[j] - s.n[i]; mid = arm / 2; T = np.zeros((6, 12)); T[:3, :3], T[:3, 6:9] = -np.eye(3), np.eye(3); T[:3, 3:6], T[:3, 9:12] = -RUB(*mid), RUB(*(-mid)); T[3:, 3:6], T[3:, 9:12] = -np.eye(3), np.eye(3)
        k = np.diag([2e5] * 3 + [2e8] * 3)
        if only is not None: k[3, 3] = 0                                              # free to turn about the bolts' axis, which runs along the house
        s.K.append((i, j, T.T @ k @ T)); s.links.append((i, j, T, k))

    def solve(s, F):
        """F: forces at the machine's middle. Returns shifts, spring forces and the forces of each tongue."""
        n = 6 * len(s.n); K0 = np.zeros((n, n)); ix = lambda i: list(range(6 * i, 6 * i + 6))
        for i, j, k in s.K: q = ix(i) + ix(j); K0[np.ix_(q, q)] += k
        def row(i, at, d): r = np.zeros(n); d = np.array(d, float); r[6 * i:6 * i + 3] = d; r[6 * i + 3:6 * i + 6] = np.cross(at - s.n[i], d); return r
        rows = [(name, row(i, at if at is not None else s.n[i], d) - (row(j, s.n[j], d) if j is not None else 0), k) for name, i, j, at, d, k in s.springs]
        if s.foot == "fixed": 
            for e in (0, 1):
                for a in range(3): r = np.zeros(n); r[6 * s.leg[e][0] + 3 + a] = 1; rows.append((("foot m" + "xyz"[a], e), r, 1e8))
        else:
            for e in (0, 1): r = np.zeros(n); r[6 * s.leg[e][0] + 5] = 1; rows.append((("foot mz", e), r, 1e8))
        if not s.done:
            touch = []; body = lambda at, a: row(s.body, at, np.eye(3)[a])
            for e, i, b, at in s.tongues:
                for j, w in enumerate(SIDES): p = s.n[b[j + 1]]; rows.append((("tongue y", (e, i, j)), body(p, 1) - row(b[j + 1], p, (0, 1, 0)), KY * w))
                for j, w in enumerate(STEPS):
                    p = s.n[b[j + 2]]; touch.append((("tongue z", (e, i, j)), body(p, 2) - row(b[j + 2], p, (0, 0, 1)), KZ * w, 0 if s.out and s.out[0] == "arm" and s.out[1][0] == e else 1))      # 1: only when the machine goes up, 0: both ways
                touch.append((("tongue x", (e, i)), body(at, 0) - row(b[0], at, (1, 0, 0)), KX, OUT[e]))
            for e, i, q in s.arms:
                for j, a in enumerate(ARM_AT): p = s.n[q[j + 1]] + (0, 0, AH / 2); touch.append((("arm", (e, i, j)), body(p, 2) - row(q[j + 1], p, (0, 0, 1)), 3e4, -1))
            R_ = np.array([r for _, r, _ in rows]); k_ = np.array([k for _, _, k in rows]); soft = np.zeros(n); soft[:3], soft[3:6] = 1, 1e5; I_ = np.linalg.inv(K0 + np.diag(soft) + R_.T @ (k_[:, None] * R_)); C = np.array([t[1] for t in touch]); s.done = dict(I=I_, R=R_, k=k_, names=[t[0] for t in rows], C=C, IC=I_ @ C.T, CIC=C @ I_ @ C.T, ck=np.array([t[2] for t in touch]), way=np.array([t[3] for t in touch]), touch=[t[0] for t in touch])
        q = s.done; f = np.zeros(n); f[:3] = np.array(F) * M["kg"] / KG_ALL
        for b in s.bar_nodes:
            for i in b: f[6 * i:6 * i + 3] += np.array(F) * OWN / KG_ALL / 12
        u0 = q["I"] @ f; g0 = q["C"] @ u0; on = np.ones(len(g0), bool); seen = 0
        while True:                                                                      # find which contacts press: they give force only in their own sense
            a = np.nonzero(on)[0]; p = np.zeros(len(g0)); p[a] = np.linalg.solve(q["CIC"][np.ix_(a, a)] + np.diag(1 / q["ck"][a]), g0[a]); g = g0 - q["CIC"] @ p; new = (q["way"] == 0) | np.where(on, p * q["way"] > 1e-9, g * q["way"] > 1e-9); seen += 1
            if (new == on).all(): break
            if seen > 60: raise SystemExit(f"contacts do not settle: {s.out} {F}")
            on = new if seen < 25 else np.where(np.arange(len(on)) == np.nonzero(new != on)[0][0], new, on)
        u = u0 - q["IC"] @ p; return u, {**dict(zip(q["names"], (q["k"] * (q["R"] @ u)).tolist())), **dict(zip(q["touch"], p.tolist()))}


SAVED, TOP, PULLS = {}, {}, []                                                                 # TOP: hardest ways a tongue presses the machine's tube, for tube_pair.py


def group(P, at, F, Mo, lost):
    """Hardest pull with shear on a group of bolts (stiff plate). P: bolts, at: where F acts, lost: one left out."""
    key = (tuple(map(tuple, P)), lost)
    if key not in SAVED: q = np.array([p for i, p in enumerate(P) if i != lost], float); c = q.mean(0); SAVED[key] = c, np.linalg.pinv(np.vstack([np.hstack([np.eye(3)] * len(q)), np.hstack([np.array([[0, -r[2], r[1]], [r[2], 0, -r[0]], [-r[1], r[0], 0]]) for r in q - c])]))
    c, A = SAVED[key]; return (A @ np.r_[F, np.cross(np.array(at) - c, F) + Mo]).reshape(-1, 3)


def cases():
    """{name: g on x, y, z}, gravity in it: times 1.5 where it adds, once where it helps."""
    alone = {"bump down": (0, 0, -3), "bump up": (0, 0, 3), "forward": (-.8, 0, 0), "rearward": (.5, 0, 0), "to the walkway": (0, .5, 0), "to the wall": (0, -.5, 0)}
    both = {f"together {'forward' if x < 0 else 'rearward'}, {'walkway' if y > 0 else 'wall'}, {'up' if z > 0 else 'down'}": (.6 * x, .6 * y, .6 * z) for x, y, z in product((-.8, .5), (.5, -.5), (3, -3))}; out = {}
    for n, (x, y, z) in {**alone, **both}.items():
        for g in ((1, 1 / SF) if z > 0 else (1,)): out[n + (", gravity once" if g != 1 and z > 0 else ", gravity x 1.5" if z > 0 else "")] = (x, y, z - g)
    return out


def floor(e, l, F, Mo):
    """Pull of each floor bolt when the foot's plate also presses on the floor. F, Mo at the plate's middle; l: open bolt. The plate is stiff; bolts 2e4 N/mm, floor 20 N/mm3 on a grid of 10 mm, ASSUMED."""
    a, b, _ = D["foot"]["size"]; c = np.array([B[0] + D["foot"]["x"][e], D["foot"]["y"], 0]); P = [np.array(p) - c for i, p in enumerate(FOOT(e)) if i != l]; Q = [np.array((x, y, 0.)) for x in np.arange(-a / 2 + 5, a / 2, 10) for y in np.arange(-b / 2 + 5, b / 2, 10)]
    R = np.array([(1, p[1], -p[0]) for p in P + Q]); k = np.array([2e4] * len(P) + [200.0 * 10] * len(Q)); on = np.ones(len(k), bool); f = np.array((F[2], Mo[0], Mo[1]))
    for _ in range(80):
        w = R @ np.linalg.solve(R[on].T @ (k[on, None] * R[on]) + 1e-3 * np.eye(3), f); new = np.r_[w[:len(P)] > 0, w[len(P):] < 0]
        if (new == on).all(): break
        on = new
    v = np.where(on, k * w, 0)[:len(P)]; return v


LOST = [None] + [("arm", (e, i)) for e in (0, 1) for i in (0, 1)] + [("tongue", (e, i)) for e in (0, 1) for i in range(4)] + [(n, e) for n in ("rod", "knee hinge") for e in (0, 1)] + [("sheet corner", c) for c in range(4)]
SHOE = lambda e: [(XE[e] + OUT[e] * (UB + a), 0, Z + b) for a in D["shoe"]["plate"][0] for b in D["shoe"]["plate"][1]]
FOOT = lambda e: [(B[0] + D["foot"]["x"][e] + a * D["foot"]["bolts"][0] / 2, D["foot"]["y"] + b * D["foot"]["bolts"][1] / 2, 0) for a in (-1, 1) for b in (-1, 1)]
KNEE = D["knee"]["at"]


def run():
    best = {}
    def see(n, v, why):
        if v > best.get(n, (0,))[0]: best[n] = (v, *why)
    w = KG_ALL * G * SF
    CUT = section([(FACE, FACE + ft, f0, 667.75), (FACE, FACE + ft, 676.25, 699.75), (FACE, FACE + ft, 708.25, f1), LEG[1]]); corners = [(a, b) for q in LEG for a in q[:2] for b in q[2:]]
    for lost, foot, wall in product(LOST, ("fixed", "pinned"), (1 / 3, 3)):
        m = Frame(lost, foot, wall)
        for name, c in cases().items():
            F = w * np.array(c); u, S = m.solve(F); why = (name, lost or "all in place", foot, round(wall, 2))
            for (n, k), v in S.items():
                if n == "rod" and v < 0: see("rod, let go by the load", -v, why)
                if n == "rod": see("rod, pull", abs(v), why)
                if n == "bar end": see("bar end, press or lift at the wall", abs(v), why)
                if n.startswith("sheet d"): see("sheet, shear N/mm2", 2 * abs(v) * np.sin(m.sheet[1]) / m.sheet[0] / ap["t"], why)
            for e, i, _, _ in m.tongues:
                z = [S[("tongue z", (e, i, j))] for j in range(6)]; y = [S[("tongue y", (e, i, j))] for j in range(7)]; see("tongue, up or down", abs(sum(z)), why); see("tongue, sideways", abs(sum(y)), why)
                for k, q in enumerate([abs(v / l) for v, l in zip(z + y, STEPS + SIDES)] + [sum(map(abs, z)) / 9 + sum(map(abs, y)) / 5]): TOP.setdefault((k, lost and lost[0]), {}); P_ = TOP[k, lost and lost[0]]; P_[q] = (z + y, why); len(P_) > 2 and P_.pop(min(P_))
            for e, i, _ in m.arms: see("arm, press", abs(sum(S[("arm", (e, i, j))] for j in range(3))), why)
            for (kind, e, i), a, b, T, kl in m.bars:
                q = kl @ T @ np.r_[u[6 * a:6 * a + 6], u[6 * b:6 * b + 6]]
                for r, sg in ((q[:6], 1), (q[6:], -1)):
                    if kind == "bar": s_ = abs(r[0]) / NA_ + abs(r[5]) / NH * H_ / 2 + abs(r[4]) / NW * W_ / 2; tau = abs(r[3]) / 2 / ((W_ - T_) * (H_ - T_) * T_) + abs(r[1]) / (2 * T_ * (H_ - SLOT)) + abs(r[2]) / (2 * T_ * W_); see("end bar, N/mm2", np.sqrt(s_ ** 2 + 3 * tau ** 2), why)
                    elif kind == "arm": see("arm, N/mm2", np.sqrt((abs(r[0]) / ARM[0] + abs(r[5]) / ARM[2] * AH / 2 + abs(r[4]) / ARM[1] * AW / 2) ** 2 + 3 * (1.5 * np.hypot(r[1], r[2]) / ARM[0]) ** 2), why); see("arm, bending at the bar Nm", abs(r[5]) / 1000, why)
                    elif kind == "block": see("block of a tongue, N/mm2", np.sqrt((abs(r[5]) / SOLID[2] * tg["high"] / 2 + abs(r[4]) / SOLID[1] * tg["across"] / 2) ** 2 + 3 * (1.5 * np.hypot(r[1], r[2]) / SOLID[0]) ** 2), why); see("tongue, bending at the bar Nm", np.hypot(r[4], r[5]) / 1000, why)
                    elif kind == "tongue": see("tongue's plates, N/mm2", np.sqrt((abs(r[0]) / TONG[0] + abs(r[5]) / TONG[2] * tg["high"] / 2 + abs(r[4]) / TONG[1] * tg["plate"] / 2) ** 2 + 3 * (1.5 * (abs(r[1]) / TONG[0] + abs(r[2]) / TONG[0] * 2) + abs(r[3]) * tg["plate"] / TONG[3]) ** 2), why)
                    else:                                                             # local y: along the house toward the rear, local z = up x that
                        x_, up = np.array([1.0, 0, 0]), np.array([0, 0, 1.0]); zc = np.cross(up, x_); d = OUT[e]; tau = abs(r[3]) * ft / LJ + np.hypot(r[1], r[2]) / (LA / 2)
                        s_ = max(abs(r[0] / CUT[0] + sg * (-r[5] * (d * (a_ - LU)) / CUT[3] + r[4] * ((b_ - LY) * zc[1]) / CUT[4])) for a_, b_ in corners); see("leg, N/mm2", np.sqrt(s_ ** 2 + 3 * tau ** 2), why)
            opened = range(4) if lost is None else (None,)                               # SAF-08 asks for any ONE fixing open: a bolt, or one of the parts in LOST
            for e in (0, 1):
                f = -np.array([S[("foot " + a, e)] for a in "xyz"]); mo = -np.array([S.get(("foot m" + a, e), 0) for a in "xyz"]); on = -f; mo = -mo; b_s = max(abs(on[2]) / WELD[0] + abs(mo[1]) * abs(q_[0] - WELD[1]) / WELD[3] + abs(mo[0]) * abs(q_[1] - WELD[2]) / WELD[4] for q_ in [(u_, v_) for t_ in LINES for u_ in t_[:2] for v_ in t_[2:]]); see("weld, leg to its foot", 2 ** .5 * b_s + 3 ** .5 * np.hypot(*on[:2]) / WELD[0], why); see("foot, pull up", on[2], why); see("foot, pull with shear", np.hypot(max(on[2], 0), np.hypot(*on[:2])), why); see("foot, press", -on[2], why)
                for l in opened: g = group(FOOT(e), m.n[m.leg[e][0]], on, mo, l); see("floor bolt, one of four open: pull with shear", max(np.hypot(max(v[2], 0), np.hypot(v[0], v[1])) for v in g), (*why, l)); see("floor bolt, one of four open: pull", max(v[2] for v in g), (*why, l)); PULLS.append((sum(max(v[2], 0) for v in g), e, l, tuple(on), tuple(mo + np.cross(m.n[m.leg[e][0]] - np.array([B[0] + D["foot"]["x"][e], D["foot"]["y"], 0]), on)), why))
                on = np.array([S[("shoe x", e)], 0, S[("shoe z", e)]]); yy = S.get(("rod", e), 0); ye = S.get(("bar end", e), 0); x0 = XE[e]; d = OUT[e]
                mo = np.zeros(3); on[1] = yy + ye
                see("wall shoe, all forces", np.linalg.norm(on), why); see("weld, shoe's ring to its plate", 3 ** .5 * (max(abs(on[2]) * 30 * abs(q_ - RING[2]) / RING[4] + abs(on[0]) * 30 * abs(p_ - RING[1]) / RING[3] for t_ in RLINES for p_ in t_[:2] for q_ in t_[2:]) + np.hypot(on[0], on[2]) / RING[0]), why)
                for l in opened: g = group(SHOE(e), (x0 + d * UB, SHOE_Y, Z), on, mo + np.cross([0, D["shoe"]["back"] - SHOE_Y, 0], [0, on[1], 0]), l); see("wall bolt, one of four open", max(np.linalg.norm(v) for v in g), (*why, l)); see("wall bolt, one of four open: pull", max(v[1] for v in g), (*why, l))
                i, j, T, k = m.knee[e]; q = k @ T @ np.r_[u[6 * i:6 * i + 6], u[6 * j:6 * j + 6]]; mid = (m.n[i] + m.n[j]) / 2
                if not (lost and lost[0] == "knee hinge"):
                    for l in opened: g = group([(mid[0], *p) for p in KNEE], mid, q[:3], q[3:], l); see("knee bolt, one of four open", max(np.linalg.norm(v) for v in g), (*why, l)); see("knee, plate bends at a bolt N/mm2", max(abs(v[0]) for v in g) * 8.5 / (38 * ft ** 2 / 6), (*why, l))
            for x_, y_ in product(M["wheels"]["x"], M["wheels"]["y"]):
                p = np.array([B[0] + M["reach"]["x"] - x_, Y(y_), B[4]]); v = u[:3] + np.cross(u[3:6], p - CG); see("a wheel moves down, mm", -v[2] / SF, why)      # true load, without the factor
    PULLS.sort(key=lambda q: -q[0])
    for _, e, l, F, Mo, why in PULLS[:400]: v = floor(e, l, F, Mo); see("foot, sum of its bolts' pulls, one open", v.sum(), (*why, l)); see("floor bolt, one open, plate presses", v.max(), (*why, l))
    for e in (0, 1):
        v = max((floor(e, None, F, Mo).sum(), why) for _, e_, l, F, Mo, why in PULLS[:400] if e_ == e) if any(q[1] == e for q in PULLS[:400]) else None
        if v: see("foot, sum of its bolts' pulls, all in", v[0], v[1])
    welds(best, see); return best


def welds(best, see):
    """Hand sums of the welds from the largest forces above. Throat 2 mm, stress as if all of it were shear times 1.73, against the steel's yield."""
    a = 2.0; g = lambda n: best[n][0]; w = lambda n: best[n][1:5]; q3 = 3 ** .5
    see("weld, arm's head to bar", q3 * (g("arm, bending at the bar Nm") * 1000 / W_ + g("arm, press") / 2) / ((ar["head"] - AW) * a), w("arm, bending at the bar Nm"))
    see("weld, tongue to bar", q3 * (g("tongue, bending at the bar Nm") * 1000 / (W_ - T_) + g("tongue, up or down") / 2 + g("tongue, sideways") / 2) / (2 * 2 * tg["high"] * a / 2), w("tongue, bending at the bar Nm"))      # one side of each plate only
    pull = 5000; see("weld, cap to its bar", q3 * pull / (2 * (W_ + H_ - 2 * T_) * T_ / 2), ("rod tightened to 5 kN, ASSUMED", "all in place", "", "")); see("weld, block to a tongue's plates", q3 * g("tongue, sideways") * BLOCK / (tg["across"] - tg["plate"]) / (2 * BLOCK * a / 2), w("tongue, sideways")); see("weld, leg's rib to its plate", q3 * 2 * g("knee bolt, one of four open") / (50 * 2 * a), w("knee bolt, one of four open"))
    see("knee, a sleeve presses the bar's walls", g("knee bolt, one of four open") / (D["knee"]["sleeve"] * 2 * T_), w("knee bolt, one of four open"))


KG_ALL = M["kg"] + OWN
LIMIT = {"arm, N/mm2": 235, "end bar, N/mm2": 235, "leg, N/mm2": 235, "tongue's plates, N/mm2": 355, "wall bolt, one of four open": 1500, "foot, sum of its bolts' pulls, one open": 3100, "foot, sum of its bolts' pulls, all in": 3100, "floor bolt, one of four open: pull with shear": 2600, "sheet, shear N/mm2": 55, "rod, pull": 36.6 * 450, "knee, plate bends at a bolt N/mm2": 235, "block of a tongue, N/mm2": 235, "knee bolt, one of four open": 36.6 * 450 * .6, "a wheel moves down, mm": 3.0, "weld, arm's head to bar": 235, "weld, tongue to bar": 235, "weld, leg to its foot": 235, "weld, shoe's ring to its plate": 235, "weld, cap to its bar": 235, "weld, block to a tongue's plates": 235, "weld, leg's rib to its plate": 235, "knee, a sleeve presses the bar's walls": 235}      # wall bolt, foot and floor bolt: what the shell confirmed on 2026-12-28 for this holder, not where they fail; A2-70 screws; sheet: thin 6061 in shear, it buckles first at about 60


def hand():
    """The same forces by hand, for comparison."""
    near = 1 - (M["center"][0] - 20) / 890; end = KG_ALL * G * SF * 4 * near; c = CG[1]; return {"one end, bump down with gravity": end, "its shoe": end * (KNEE_Y - c) / (KNEE_Y - SHOE_Y), "its foot, press": end * (c - SHOE_Y) / (KNEE_Y - SHOE_Y), "push on one end bar, forward": KG_ALL * G * SF * .8}


if __name__ == "__main__":
    best = run(); H = hand(); m = Frame(); u, S = m.solve(KG_ALL * G * SF * np.array((0, 0, -4))); near = 1
    rows = [("what", "most, factor 1.5 in it", "limit", "used", "load", "open or lost", "foot", "wall's stiffness")] + [(n, round(v[0], 2 if v[0] < 10 else 0), LIMIT.get(n, ""), f"{v[0] / LIMIT[n]:.0%}" if n in LIMIT else "", v[1], str(v[2]) + (f" and bolt {v[5] + 1}" if len(v) > 5 and v[5] is not None else ""), v[3], v[4]) for n, v in sorted(best.items())]
    with open(HERE / "frame.csv", "w", newline="", encoding="utf-8") as f: csv.writer(f, lineterminator="\n").writerows(rows)
    ways = {tuple(round(q) for q in v): w for d in TOP.values() for v, w in d.values()}
    with open(HERE / "tongue_ways.csv", "w", newline="", encoding="utf-8") as f: csv.writer(f, lineterminator="\n").writerows([[f"{a} N, {v} mm" for a in ("up", "side") for v in (STEPS if a == "up" else SIDES)] + ["load", "open or lost"]] + [[*v, w[0], w[1]] for v, w in sorted(ways.items(), key=str)])
    print(len(ways), "ways a tongue presses the tube, see tongue_ways.csv")
    for r in rows: print(*r, sep=" | ")
    print("bump down, frame against hand:", {"shoe": (round(max(abs(S[("shoe z", e)]) for e in (0, 1))), round(H["its shoe"])), "foot": (round(max(abs(S[("foot z", e)]) for e in (0, 1))), round(H["its foot, press"]))}); print("sum of supports", -round(sum(v for (n, _), v in S.items() if n in ("shoe z", "foot z"))), "load", round(KG_ALL * G * SF * 4))
