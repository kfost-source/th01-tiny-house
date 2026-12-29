# SPDX-License-Identifier: GPL-3.0-or-later
"""Steps and crates in the aisle on the road as interior ties them down (gate2/plan-5-places 018b0330, steps-on-and-off.md): two stiff bodies on a hard floor, straps and loops that only pull and slip freely over the edges, stop bars and floor that only push. Every case of SAF-08, all together at 60% as well, 1.5 in it; one strap, loop or ring open in turn. No friction on the floor. Gives the pull on every ring plate, the push on every bar, and how far each load moves. CALCULATED; stiffness of webbing and corners ASSUMED, all varied.
Run: python sim/fixings/aisle_loads.py          a few seconds"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "interfaces"))
import fixing_points as P
Y = (1090, 1420); FRONT, SHARED, REAR = 2440, 3884, 4575
TIGHT, SNUG = 600., 50.          # N in a strap and in a loop before the drive
EA = 44000.                      # N: webbing of 25 mm gives 5% at its working load of 2.2 kN, ASSUMED
STEPS = dict(kg=60, at=(3162, 1202, 99), foot=(2490, 3834, 894, 1511), top=198, bars=(84, 138))
CRATES = dict(kg=66.5, at=(4247, 1200, 388), foot=(3950, 4544, 926, 1474), top=655, bars=(60, 60))          # top: over what lies on the crates


def ties(b, x0, x1, loops=False, third=False):
    """[name, points along the tie, tension before the drive]. The straps lie as a cross; the four loops start at one pair of rings and go round the far end of what lies on the crates."""
    a, c, _, _ = b["foot"]; t = b["top"]; m = b["at"][1]
    out = [("strap " + n, [(x0, p, 0), (a, p + (q - p) * .1, t), (c, q - (q - p) * .1, t), (x1, q, 0)], TIGHT) for n, p, q in (("1", *Y), ("2", *Y[::-1]), *([("3", Y[0], Y[0])] if third else []))]          # 3: straight along y 1,090, the side nearer the middle
    if loops: out += [(f"loop, {w}, {i + 1}", [(x, p, 0), (e, p, 560)], SNUG) for w, x, e in (("holds rearward", x0, 4664), ("holds forward", x1, 3655)) for i, p in enumerate(Y)]
    return out


def along(e=195, span=330, E=69000., I=(60 * 20**3 - 54 * 14**3) / 12): return 3 * E * I / (e**2 * (span + e))          # N/mm at a bar's end, its overhang beyond the foot, by hand; tilt of the foot left out, so this is stiff


def solve(b, tie, case, lost=None, k_floor=400., k_bar=None, k_side=2000., ea=EA, gap=1.):
    """Newton on six movements. Returns ring pulls {(x, y): vector}, pushes of the four stops, movement of the body's middle and turn."""
    mid = np.array(b["at"], float); a, c, l, r = b["foot"]; F = np.array([*(P.SF * P.G * b["kg"] * g for g in case), 0, 0, 0]); T = []; k_bar = k_bar or along()
    row = lambda p, d: np.r_[d, np.cross((np.array(p, float) - mid) / 1000, d)]          # turns in mrad
    for n, pts, t0 in tie:
        if n == lost or any((x, y) == lost for x, y, z in (pts[0], pts[-1]) if z == 0): continue
        pts = [np.array(p, float) for p in pts]; L = sum(np.linalg.norm(q - p) for p, q in zip(pts, pts[1:])); R = np.zeros(6); legs = [(pts[0], pts[1])] + ([(pts[-1], pts[-2])] if len(pts) > 2 else [])
        ends = []
        for ring, edge in legs: d = (edge - ring) / np.linalg.norm(edge - ring); R += row(edge, d); ends.append((tuple(ring[:2].astype(int)), d))
        T.append((R, ea / L, t0, ends))
    C = [(row((x, y, 0), (0, 0, -1.)), k_floor, 0., "floor") for x in (a, c) for y in (l, r)] + [(row((e, y, z), (s, 0, 0)), k_bar, gap, w) for e, z, s, w in ((a, b["bars"][0], -1., "front bar"), (c, b["bars"][1], 1., "rear bar")) for y in (l, r)] + [(row((e, y, z), (0, s, 0)), k_side, gap, w) for e, z in ((a, b["bars"][0]), (c, b["bars"][1])) for y, s, w in ((l, -1., "sun side"), (r, 1., "door side"))]
    u = np.zeros(6)
    def state(u): return [max(0., t0 + k * R @ u) for R, k, t0, _ in T], [max(0., k * (R @ u - g_)) for R, k, g_, _ in C]
    def energy(u): t, q = state(u); return sum(v * v / 2 / k for v, (_, k, _, _) in zip(t, T)) + sum(v * v / 2 / k for v, (_, k, _, _) in zip(q, C)) - F @ u
    for _ in range(300):
        t, q = state(u); g = -F.copy(); K = np.eye(6) * 1e-3
        for v, (R, k, _, _) in zip(t, T): g += v * R; K += k * np.outer(R, R) * (v > 0)
        for v, (R, k, _, _) in zip(q, C): g += v * R; K += k * np.outer(R, R) * (v > 0)
        if np.abs(g).max() < .05: break
        d = -np.linalg.solve(K, g); s = 1.
        while energy(u + s * d) > energy(u) and s > 1e-6: s /= 2
        u = u + s * d
    else: return None
    rings = {}; push = {}
    for v, (_, _, _, ends) in zip(t, T):
        for r_, d in ends: rings[r_] = rings.get(r_, 0) + v * d
    for v, (_, _, _, n) in zip(q, C): push[n] = push.get(n, 0) + v
    return rings, push, u, max(t, default=0)


def lifted(b, push, end):
    """N of pull that a stop bar's push gives one ring plate, one foot doing all of it: push times its height over 80 mm, from the bolts to the foot's far edge."""
    return push * b["bars"][end] / 80


def worst(low=False, third=False, **k):
    A, B = ties(STEPS, FRONT, SHARED, third=third), ties(dict(CRATES, top=400) if low else CRATES, SHARED, REAR, True, third); out = {}; see = lambda n, v, why: out.__setitem__(n, (v, why)) if v > out.get(n, (0,))[0] else None
    lost = [None, *(n for n, _, _ in A), *("crates' " + n for n, _, _ in B), *((x, y) for x in (FRONT, SHARED, REAR) for y in Y)]
    for name, cases in (("one at a time", P.CASES[:6]), ("all at 60%", P.CASES[6:])):
        for c in cases:
            for o in lost:
                p, q = solve(STEPS, A, c, o, **k), solve(CRATES, B, c, o[8:] if isinstance(o, str) and o.startswith("crates'") else o if isinstance(o, tuple) else None, **k); why = (tuple(round(v, 2) for v in c), o)
                if p is None or q is None: see("does not come to rest " + name, 1, why); continue
                (ra, pa, ua, ta), (rb, pb, ub, tb) = p, q; stop = {FRONT: lifted(STEPS, pa["front bar"], 0), SHARED: max(lifted(STEPS, pa["rear bar"], 1), lifted(CRATES, pb["front bar"], 0)), REAR: lifted(CRATES, pb["rear bar"], 1)}
                for x in (FRONT, SHARED, REAR):
                    for y in Y: v = np.linalg.norm(ra.get((x, y), 0) + np.zeros(3) + rb.get((x, y), 0)); see(f"ring x {x}, straps and loops, {name}", v, why); see(f"ring x {x} with its stop, {name}", v + stop[x], why)
                see(f"strap or loop over the crates, {name}", tb, why); see(f"strap over the steps, {name}", ta, why)
                for w in ("front bar", "rear bar"): see(f"push on the crates' {w}, {name}", pb[w], why); see(f"push on the steps' {w}, {name}", pa[w], why)
                see(f"push sideways, crates, {name}", max(pb["sun side"], pb["door side"]), why)
                for w, b, u in (("steps", STEPS, ua), ("crates", CRATES, ub)):
                    a, e, l, r = b["foot"]; top = [u[:3] + np.cross(u[3:], (np.array(q_, float) - b["at"]) / 1000) for q_ in ((x, y, b["top"]) for x in (a, e) for y in (l, r))]; see(f"{w}: top moves lengthwise, mm, {name}", max(abs(t[0]) for t in top), why); see(f"{w}: top moves sideways, mm, {name}", max(abs(t[1]) for t in top), why); see(f"{w}: a corner lifts, mm, {name}", max(t[2] for t in top), why); isinstance(o, str) and see(f"{w}: a corner lifts with a strap or loop lost, mm, {name}", max(t[2] for t in top) + 1e-3, why)
    return out


if __name__ == "__main__":
    for title, k in (("as chosen", {}), ("webbing half as stiff", dict(ea=EA / 2)), ("webbing twice as stiff", dict(ea=EA * 2)), ("bars twice as stiff", dict(k_bar=2 * along(), k_side=4000.)), ("bars half as stiff", dict(k_bar=along() / 2, k_side=1000.)), ("bars twice as stiff, webbing half", dict(k_bar=2 * along(), k_side=4000., ea=EA / 2)), ("no play", dict(gap=0.)), ("3 of play", dict(gap=3.)), ("webbing over the crates alone, 400 high", dict(low=True)), ("a third strap over each load", dict(third=True)), ("a third strap, webbing half as stiff", dict(third=True, ea=EA / 2))):
        print("==", title); [print(f"{n}: {v:.0f}   {w}") for n, (v, w) in sorted(worst(**k).items())]
