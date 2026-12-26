# SPDX-License-Identifier: GPL-3.0-or-later
"""The guard under the two MG batteries of DEC-055, ways to make it stronger. CALCULATED by hand and with a grid of beams, no solver for solids.
  python sim/floor-pack-road/guard_mg.py        prints and writes guard_mg.txt
x runs from the guard's front end (house x 2,722) to the rear, y across from its sun side (house y 610), z up from the underside of its runners. mm, N.
Nothing is counted for a sheet that pulls like a hammock: that needs sleeves which hold sideways, and M10 sleeves 28 mm long can't (shell's runs ask up to 63 kN of them).
grid(): the most a grid of beams carries when every part may bend until it yields (lower bound of plasticity). sag(): its movement as an elastic grid. Sleeves push without limit; a bolt pulls PULL at most in grid() and nothing in sag(). With blocks a lost sleeve or bolt still leaves the push."""
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

LONG, WIDE, HIGH, E, G = 709., 926., 37., 210000., 81000.
YIELD, WELD = 700., .9          # plate of strength 700; 0.9 for the softer steel beside a weld, ASSUMED
FRONT, REAR = 36.5, 691.          # the two rows of sleeves, dec-055.yaml
SLEEVES = [(FRONT, y - 610) for y in (672, 986, 1160, 1474)] + [(REAR, y - 610) for y in (624.5, 1033.5, 1112.5, 1521.5)]
# n runners, foot = width of a runner, t sheet, slot along x, across y, one every; ends: flat steel across the house at both rows of sleeves [how many, thick]; bars: flat bars between the runners [thick]; top: thickness of the top sheet where it differs from t; more: extra supports
WAYS = {
    "0 as drawn, 2 mm": dict(n=9, pitch=100, foot=40, t=2., slot=(20, 50, 50), ends=(1, 4)),
    "1 thicker sheet, 3 mm": dict(n=9, pitch=100, foot=40, t=3., slot=(20, 50, 50), ends=(1, 4)),
    "1 thicker sheet, 4 mm": dict(n=9, pitch=100, foot=40, t=4., slot=(20, 50, 50), ends=(1, 4)),
    "2 four more supports, 2 mm": dict(n=9, pitch=100, foot=40, t=2., slot=(20, 50, 50), ends=(1, 4), more=[(FRONT, 220), (FRONT, 706), (REAR, 220), (REAR, 706)], extra_kg=6.),
    "3 flat bar between the runners": dict(n=9, pitch=100, foot=40, t=2., slot=(14, 22, 40), ends=(2, 5), bars=5, blocks=True),
    "4 closer runners, 2 mm": dict(n=12, pitch=74, foot=40, t=2., slot=(14, 28, 40), ends=(2, 5), blocks=True),
    "4 closer runners, 2.5 mm": dict(n=11, pitch=84, foot=46, t=2.5, slot=(14, 30, 40), ends=(2, 5), blocks=True),
    "5 closer runners, 2.5 mm, narrow slots": dict(n=12, pitch=76, foot=42, t=2.5, slot=(14, 22, 30), ends=(2, 5), blocks=True)}
CHOSEN = WAYS["5 closer runners, 2.5 mm, narrow slots"]
PUSH = {"jack, painted middle": (352, 463, 45), "jack, worst place": (None, None, 45), "jack at the free side": (352, 63, 31), "curb": (352, 263, 30)}      # x, y, kN of the whole guard
PULL = 20.          # kN an M10 of class 8.8 pulls here, proof load 37, ASSUMED
BEARER = 14.      # air from the guard's top to the cradles' bearers, 320.5 to 334.5; 26 to the rear plates, 28 to the front ones, 34 to the battery


def section(parts):
    """Plastic modulus, second moment, area of rectangles (width, z from, z to)."""
    cut = sorted({z for _, a, b in parts for z in (a, b)}); lay = [(a, b, sum(w for w, p, q in parts if p <= a and q >= b)) for a, b in zip(cut, cut[1:])]; A = sum((b - a) * w for a, b, w in lay); half, na = A / 2, None
    for a, b, w in lay:
        if na is None and half <= (b - a) * w + 1e-9: na = a + half / w
        elif na is None: half -= (b - a) * w
    zc = sum((b - a) * w * (a + b) / 2 for a, b, w in lay) / A; Z = sum(w * abs(((b - na) * abs(b - na) - (a - na) * abs(a - na)) / 2) if (a - na) * (b - na) >= 0 else w * ((b - na) ** 2 + (na - a) ** 2) / 2 for a, b, w in lay)
    return Z, sum(w * ((b - zc) ** 3 - (a - zc) ** 3) / 3 for a, b, w in lay), A


def runner(w):
    """One runner with its share of the top sheet: plastic moment, bending and twisting stiffness, plastic twist."""
    t, f, c = w["t"], w["foot"], w.get("top", w["t"]); gap = w["pitch"] - f; top = f + gap - w["slot"][1]; parts = [(top, HIGH - c, HIGH), (2 * t, t, HIGH - c), (f, 0, t)] + ([(w["bars"], 0, HIGH - c)] if w.get("bars") else [])
    Z, I, A = section(parts); Am = (f - t) * (HIGH - t); return Z * YIELD * WELD, E * I, G * 4 * Am ** 2 * t / (2 * (f + HIGH - 2 * t)), 2 * Am * t * YIELD * WELD / 3 ** .5


def weight(w):
    t, s, c = w["t"], w["slot"], w.get("top", w["t"]); holes = (w["n"] - 1) * len(np.arange(65, 655, s[2])) * s[0] * s[1]; top = (LONG * WIDE - holes) * c
    run = w["n"] * (w["foot"] + 2 * (HIGH - t - c)) * t * LONG; k, e = w["ends"]; end = 2 * k * e * (HIGH - 2) * WIDE; side = 2 * 4 * (HIGH - 2) * LONG; bars = (w["n"] - 1) * w.get("bars", 0) * (HIGH - c) * LONG
    return (top + run + end + side + bars) * 7.85e-6 + (1.2 if w.get("blocks") else 0) + (w.get("extra_kg", 0)) + .8, holes / 1e6      # .8: eight sleeves and bolts; 1.2: blocks 8 x 0.06, thick washers and the lip


def stone(w, d=30., kN=40.):
    """A hard point d wide against the sheet between two runners and against a runner's foot: share of what the sheet carries by bending and by shear alone, no hammock.
    Hinges along the web and along the point's edge, softened beside the weld, spread at 45 degrees; a hinge line that runs through the slots has only the steel between them."""
    t, s = w["t"], w["slot"]; gap = w["pitch"] - w["foot"]; free = (gap - w["bars"]) / 2 if w.get("bars") else gap; left = 1 - s[0] / s[2]; out = {}
    for name, clear, net in (("between", free, left if s[1] > d and not w.get("bars") else 1.), ("foot", w["foot"] - 2 * t, 1.)):
        a = max(0., (clear - d) / 2); b = d + 2 * a; q = kN * 500; m = t * t / 4 * YIELD * WELD; out[name] = (q * a / (m * b * (1 + net)), q / (b * net * t * YIELD * WELD / 3 ** .5))
    return out


def model(w, lost=()):
    """Nodes on every runner and on both cross lines; members as (node a, node b, kind, length)."""
    ys = [463 + (i - (w["n"] - 1) / 2) * w["pitch"] for i in range(w["n"])]; xs = [FRONT, *np.linspace(FRONT, REAR, 27)[1:-1], REAR]; sup = SLEEVES + w.get("more", []); sup = [(p, i in lost) for i, p in enumerate(sup) if i not in lost or w.get("blocks")]
    at, node = {}, []
    def N(x, y):
        k = (round(x, 1), round(y, 1))
        if k not in at: at[k] = len(node); node.append(k)
        return at[k]
    mem = [(N(a, y), N(b, y), "run", b - a) for y in ys for a, b in zip(xs, xs[1:])]; step = xs[1] - xs[0]
    mem += [(N(x, a), N(x, b), "sheet", step if x not in (FRONT, REAR) else step / 2) for x in xs for a, b in zip(ys, ys[1:])]
    for x in (FRONT, REAR): line = sorted({round(q, 1) for q in ys + [0., WIDE] + [p[1] for p, _ in sup if p[0] == x]}); mem += [(N(x, a), N(x, b), "end", b - a) for a, b in zip(line, line[1:])]
    return node, mem, [N(*p) for p, _ in sup], ys, xs, at, [0. if gone else PULL for _, gone in sup]


def props(w):
    M, EI, GJ, T = runner(w); t, s = w.get("top", w["t"]), w["slot"]; k, e = w["ends"]; Z, I, _ = section([(k * e, 0, HIGH - t), (30, HIGH - t, HIGH)]); return M, EI, GJ, T, Z * YIELD * WELD, E * I, min(1., (1 - s[0] / s[2]) * (w["pitch"] - w["foot"]) / s[1])


def patch(w, ys, xs, at, x, y, side=50.):
    """Shares of the push on the nodes: along x between the two next ones, across on the runners it touches."""
    hit = [q for q in ys if abs(q - y) < (side + w["foot"]) / 2 - 2] or sorted(ys, key=lambda q: abs(q - y))[:2]; lo, hi = min(hit), max(hit); u = {lo: 1.} if lo == hi else {lo: (hi - y) / (hi - lo), hi: (y - lo) / (hi - lo)} if len(hit) == 2 else {q: 1 / len(hit) for q in hit}
    j = max(i for i, q in enumerate(xs[:-1]) if q <= x + .01); f = (x - xs[j]) / (xs[j + 1] - xs[j]); return {at[(round(q, 1), round(yy, 1))]: g * h for q, g in ((xs[j], 1 - f), (xs[j + 1], f)) for yy, h in u.items() if g * h > 1e-9}


def grid(w, x, y, lost=(), side=50.):
    """Most kN at one place."""
    node, mem, sup, ys, xs, at, pull = model(w, lost); M, _, _, T, ME, _, net = props(w); n = len(node); eq, row, col, val, A, b = 3 * n, [], [], [], [], []
    def put(r, c, v): row.append(r); col.append(c); val.append(v)
    nv = 0; ub = []
    # each member: shear v, moment at a, twist q. w up; node equations: force z, moment about y (bending along x), moment about x
    for a, e, kind, l in mem:
        v, m, q = nv, nv + 1, nv + 2; nv += 3
        if kind == "run":
            put(3 * a, v, 1); put(3 * e, v, -1); put(3 * a + 1, m, 1); put(3 * e + 1, m, -1); put(3 * e + 1, v, -l); put(3 * a + 2, q, 1); put(3 * e + 2, q, -1); caps = [({m: 1.}, M), ({m: 1., v: l}, M)]; tw = (q, T)
        elif kind == "end":
            put(3 * a, v, 1); put(3 * e, v, -1); put(3 * a + 2, m, 1); put(3 * e + 2, m, -1); put(3 * e + 2, v, -l); caps = [({m: 1.}, ME), ({m: 1., v: l}, ME)]; tw = (q, 0)
        else:
            p = abs(node[e][1] - node[a][1]); r = w["foot"] / 2; cap = w.get("top", w["t"]) ** 2 / 4 * YIELD * WELD * l * net; put(3 * a, v, 1); put(3 * e, v, -1); put(3 * a + 2, m, 1); put(3 * e + 2, m, -1); put(3 * e + 2, v, -p); caps = [({m: 1., v: r}, cap), ({m: 1., v: p - r}, cap)]; tw = (q, 0)      # hinges at the runners' webs
        for c, lim in caps:
            for s in (1, -1):
                for z in (1, -1) if tw[1] else (0,): ub.append(({**{k: s * g / lim for k, g in c.items()}, **({tw[0]: z / tw[1]} if z else {})}, 1.))
        if not tw[1]: ub.append(({q: 1.}, 0.)); ub.append(({q: -1.}, 0.))
    for p in sup: put(3 * p, nv, 1e4); nv += 1      # push of a sleeve, down on the guard, 10 kN a unit
    lam = nv; nv += 1
    for p, s in patch(w, ys, xs, at, x, y, side).items(): put(3 * p, lam, -1000. * s)
    Aeq = coo_matrix((val, (row, col)), (eq, nv)).tocsr(); S = np.array([1e-3, 1e-5, 1e-5] * n); R, C, D, B = [], [], [], []
    for i, (c, lim) in enumerate(ub):
        for k, g in c.items(): R.append(i); C.append(k); D.append(g)
        B.append(lim)
    scale = np.ones(nv); scale[:3 * len(mem)] = np.tile([1e4, 1e6, 1e6], len(mem)); from scipy.sparse import diags
    Q = diags(scale); cost = np.zeros(nv); cost[lam] = -1; bound = [(None, None)] * (3 * len(mem)) + [(-q / 10, None) for q in pull] + [(0, None)]
    r = linprog(cost, A_ub=coo_matrix((D, (R, C)), (len(ub), nv)).tocsr() @ Q, b_ub=B, A_eq=diags(S) @ Aeq @ Q, b_eq=np.zeros(eq), bounds=bound, method="highs"); return r.x[lam] if r.status == 0 else float("nan")


def sag(w, x, y, kN, lost=(), side=50.):
    """Highest movement in mm of the elastic grid, with sleeves that let go when they would have to pull; and the hardest sleeve in kN."""
    node, mem, sup, ys, xs, at, _ = model(w, lost); _, EI, GJ, _, _, EE, net = props(w); n = len(node); K = np.zeros((3 * n, 3 * n))
    for a, e, kind, l in mem:
        i = [3 * a, 3 * a + 1, 3 * a + 2, 3 * e, 3 * e + 1, 3 * e + 2]; k = np.zeros((6, 6)); r = 0.
        if kind == "sheet": p = abs(node[e][1] - node[a][1]); r = w["foot"] / 2; ei, ll, d = E * w.get("top", w["t"]) ** 3 / 12 * l * net, p - 2 * r, 2
        else: ei, ll, d = (EI, l, 1) if kind == "run" else (EE, l, 2)
        B = ei / ll ** 3 * np.array([[12, 6 * ll, -12, 6 * ll], [6 * ll, 4 * ll * ll, -6 * ll, 2 * ll * ll], [-12, -6 * ll, 12, -6 * ll], [6 * ll, 2 * ll * ll, -6 * ll, 4 * ll * ll]]); Tm = np.eye(4); Tm[0, 1], Tm[2, 3] = r, -r; B = Tm.T @ B @ Tm; j = [0, d, 3, 3 + d]; k[np.ix_(j, j)] += B
        if kind == "run": k[np.ix_([2, 5], [2, 5])] += GJ / l * np.array([[1, -1], [-1, 1]])
        K[np.ix_(i, i)] += k
    F = np.zeros(3 * n)
    for p, s in patch(w, ys, xs, at, x, y, side).items(): F[3 * p] += s * kN * 1000
    on = list(sup); K += np.eye(3 * n) * 1e-3
    for _ in range(12):
        free = [i for i in range(3 * n) if i not in {3 * p for p in on}]; u = np.zeros(3 * n); u[free] = np.linalg.solve(K[np.ix_(free, free)], F[free]); R = {p: -(K @ u - F)[3 * p] for p in on}; keep = [p for p in sup if (p in on and R[p] > -1) or (p not in on and u[3 * p] > 1e-6)]
        if keep == on: break
        on = keep
    return u[::3].max(), max(R.values()) / 1000


def table():
    out = []
    for name, w in WAYS.items():
        kg, holes = weight(w); st = stone(w); ys = model(w)[3]; places = [(x, y) for x in (80, 200, 300, 350, 390, 440, 520, 600, 650) for y in [*ys[:w["n"] // 2 + 1], *[(a + b) / 2 for a, b in zip(ys, ys[1:])][:w["n"] // 2 + 1]]]
        mid = grid(w, 352, 463, side=80); worst = min((grid(w, *p), p) for p in places if p[1] > 100); edge = min(grid(w, x, 63) for x in (200, 352, 520)); lost = min((grid(w, 352, 463, (i,), 80), i) for i in range(8)); lostw = min((grid(w, *worst[1], (i,)), i) for i in range(8)); two = grid(w, 352, 463, (5, 6), 80)
        s1, r1 = sag(w, 352, 463, 45, side=80); s2, r2 = sag(w, *worst[1], 45); s3 = max(sag(w, 352, 463, 45, (i,), 80)[0] for i in range(8)); rear = max(sag(w, x, y, k)[1] for x, y, k in [(600, q, 45) for q in ys if q > 100] + [(600, 63, 31)])
        out.append(f"{name}: {kg:.1f} kg, slots {holes:.3f} m2; runner carries {runner(w)[0] / 1e6:.2f} kNm\n   grid carries, kN: painted middle {mid:.0f}, worst place {worst[0]:.0f} (x {worst[1][0]:.0f}, y {worst[1][1]:.0f}), free side {edge:.0f} of 31; one sleeve gone: middle {lost[0]:.0f} (sleeve {lost[1]}), worst place {lostw[0]:.0f} (sleeve {lostw[1]}); both inner rear sleeves gone, middle {two:.0f}\n"
                   f"   moves, mm, 45 kN, elastic: middle {s1:.1f}, worst place {s2:.1f}, middle with one sleeve gone {s3:.1f}; hardest rear strip {rear:.0f} kN of 29\n   stone 30 mm, 40 kN, share by bending / shear: between runners {st['between'][0]:.2f} / {st['between'][1]:.2f}, on a runner {st['foot'][0]:.2f} / {st['foot'][1]:.2f}")
    return "\n".join(out) + "\n"


def near_the_rear(w=CHOSEN):
    """Push of the hardest rear strip, kN, for a stray jack of 45 kN; one strip alone is at its limit at 29, taken as stiff (45 / 1.53, sim/floor-pack)."""
    return {x: max(sag(w, x, y, 45)[1] for y in range(110, 470, 20)) for x in (352, 440, 480, 520, 600, 650)}


def fixings(kg=37., bar=10.):
    """Shares of strength. Guard to the battery's frame: eight M10 of class 8.8 with sleeves 17 outside, 28 long. Pipe guard's rear bar on frame 1.1: rail's flange beside the web (y 345) at one end, the post moved in to y 490 at the other."""
    M10 = 58 * 800; down = kg * 9.81 * 3 * 1.5 / 7; along = 15000 / 7; W = np.pi * (17 ** 4 - 8.5 ** 4) / 32 / 17; f = bar * 1000; span = 490 - 345
    return {"bolt, guard's weight at 3 g times 1.5, one lost": down / (.45 * M10), "sleeve bent by 15 kN along the road, one lost": along * 14 / W / 355, "bolt, the same, shear": along / (.6 * M10 / 1.25),
            "pipe guard's rear bar, 8 x 40": f * span / 4 / (8 * 40 ** 2 / 6) / 355, "its post, buckling": 1.28 * f / (np.pi ** 2 * 210000 * 40 * 8 ** 3 / 12 / 235 ** 2), "its cap, 12 x 60 over 93": 1.28 * f * 93 / 4 / (60 * 12 ** 2 / 6) / 355}


def bay(w):
    """Open share of the bay's underside between axle tubes and rails: beside the guard, in its slots, together."""
    all_, own = .798 * 1.442, LONG * WIDE / 1e6; s = weight(w)[1]; return all_ - own, s, (all_ - own + s) / all_


if __name__ == "__main__":
    t = table() + "stray jack toward the rear, hardest strip, kN of 29: " + ", ".join(f"x {x}: {v:.0f}" for x, v in near_the_rear().items()) + "\nfixings, share of strength: " + ", ".join(f"{k} {v:.2f}" for k, v in fixings().items()) + "\nopen underside: " + ", ".join(f"{k} {100 * bay(w)[2]:.0f}%" for k, w in WAYS.items()) + "\n"
    (Path(__file__).with_name("guard_mg.txt")).write_text(t, encoding="utf-8"); print(t)
