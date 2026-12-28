# SPDX-License-Identifier: GPL-3.0-or-later
"""Wall arms, posts and uprights of the two raised outdoor climate units (reports/gate-3/meltwater.md) as a small space frame: SAF-08's road loads with 1.5 and any one wall bolt open, and a storm of 45 m/s. Prints the hardest stresses and the pull on every wall bolt; wall.py puts those bolts on the panel. CALCULATED, places from house draft 11, sections chosen here.
Axes: x out from the wall's outer face, y from the sun side, z from the house floor, mm. N, MPa.   Run: python sim/rear-units/unit_arms.py"""
import numpy as np

G = 9.81; UNIT, TRAY, MOUNT = 26.0, 3.0, 2.0                # kg: unit 24.8 (SOURCED, an example type) with cap and valves; tray with cable, foam, post collars and 1 L left in it (ASSUMED); arms, stubs, posts and foot joints of one unit
FACE = 4815.2                                   # the wall's outer face with its angle, house x
FEET_X, FEET_Y = (134., 344.), (1671., 2169.)   # posts under the unit's feet, from cad/route/models/outside.py
CG = (239., 1920., 250.)                        # unit's middle; upright over the feet. 60 mm sideways for the compressor below (ASSUMED)
OFF = 60.
ARM_TOP = (240., 905.); POST = 100.
Q45 = .5 * 1.25 * 45 ** 2                       # Pa
CF, UP = 1.9, 1.5                               # on the unit's faces and its lid, ASSUMED at the level the US code gives for small things on a roof
BOX = (270., 720., 495.)
WINDS = [a + b for a in ("away", "against", "to the door side", "to the sun side") for b in ("", ", no lift")]          # the lift helps the top bolts when the wind pulls the unit off the wall: with and without
TRAYS = (326., 720., 77.)                       # the tray stands in the wind too
AL, ST = 69000., 200000.
CASES = {f"{a:+.2g} {b:+.2g} {c:+.2g} g": (a, b, c) for a, b, c in [(0, 0, -4), (0, 0, 2), (-.8, 0, -1), (.5, 0, -1), (0, .5, -1), (0, -.5, -1)] + [(a, b, c) for a in (-.48, .3) for b in (.3, -.3) for c in (-2.8, .8)]}     # g toward the rear, the door wall, up: the list of sim/interfaces/fixing_points.py


def tube(b, h, t): return dict(E=AL, A=2 * t * (b + h - 2 * t), Iy=(b * h ** 3 - (b - 2 * t) * (h - 2 * t) ** 3) / 12, Iz=(h * b ** 3 - (h - 2 * t) * (b - 2 * t) ** 3) / 12, J=2 * t * ((b - t) * (h - t)) ** 2 / (b + h - 2 * t), h=h, b=b)
def pipe(d, t): a = d - 2 * t; I = np.pi * (d ** 4 - a ** 4) / 64; return dict(E=ST, A=np.pi * (d * d - a * a) / 4, Iy=I, Iz=I, J=2 * I, h=d, b=d)
def rod(d): I = np.pi * d ** 4 / 64; return dict(E=ST, A=np.pi * d * d / 4, Iy=I, Iz=I, J=2 * I, h=d, b=d)


STIFF = dict(E=AL, A=1e4, Iy=1e7, Iz=1e7, J=1e7, h=1, b=1)


class Frame:
    def __init__(s): s.at, s.bars, s.k, s.f = [], [], [], []
    def node(s, *p): s.at.append(np.array(p, float)); return len(s.at) - 1
    def bar(s, name, i, j, q): s.bars.append((name, i, j, q))
    def solve(s, open_bolt=None):
        n = 6 * len(s.at); K = np.zeros((n, n)); F = np.zeros(n); el = []; s.foot = []          # foot: what each post hands to its arm at the arm's middle, force and moment, x y z
        for name, i, j, q in s.bars:
            d = s.at[j] - s.at[i]; L = np.linalg.norm(d); ex = d / L; up = np.array([0, 0, 1.]) if abs(ex[2]) < .9 else np.array([1., 0, 0]); ey = np.cross(up, ex); ey /= np.linalg.norm(ey); T = np.kron(np.eye(4), np.array([ex, ey, np.cross(ex, ey)])); k = np.zeros((12, 12)); g = q["E"] / 2.6
            for a, v in ((0, q["E"] * q["A"] / L), (3, g * q["J"] / L)): k[a, a] = k[a + 6, a + 6] = v; k[a, a + 6] = k[a + 6, a] = -v
            for w, r, I, m in ((1, 5, q["Iz"], 1), (2, 4, q["Iy"], -1)): e = q["E"] * I / L ** 3; ix = [w, r, w + 6, r + 6]; k[np.ix_(ix, ix)] += e * np.array([[12, 6 * L * m, -12, 6 * L * m], [6 * L * m, 4 * L * L, -6 * L * m, 2 * L * L], [-12, -6 * L * m, 12, -6 * L * m], [6 * L * m, 2 * L * L, -6 * L * m, 4 * L * L]])
            if q.get("hinge"): r = [10, 11]; k = k - k[:, r] @ np.linalg.solve(k[np.ix_(r, r)], k[r])          # free to tilt at the far end
            ix = [*range(6 * i, 6 * i + 6), *range(6 * j, 6 * j + 6)]; K[np.ix_(ix, ix)] += T.T @ k @ T; el.append((name, ix, k, T, q))
        for b, (i, kk) in enumerate(s.k):
            if b != open_bolt:
                for a, v in enumerate(kk): K[6 * i + a, 6 * i + a] += v
        for i, v in s.f: F[6 * i:6 * i + 6] += v
        u = np.linalg.solve(K, F); out = {}
        for name, ix, k, T, q in el:
            f = k @ T @ u[ix]; v = max(abs(f[o]) / q["A"] + abs(f[o + 4]) * q["h"] / 2 / q["Iy"] + abs(f[o + 5]) * q["b"] / 2 / q["Iz"] for o in (0, 6)); out[name] = max(out.get(name, 0), v)
            if name == "post": out["post pulls, N"] = max(out.get("post pulls, N", 0), f[6]); s.foot.append(-(T.T @ f)[:6])
        bolts = [np.zeros(3) if b == open_bolt else np.array([kk[a] * u[6 * i + a] for a in range(3)]) for b, (i, kk) in enumerate(s.k)]          # what the bolt does to the wall: x out of it, y, z along it
        return u, out, bolts


def build(y=(1671., 2125.), bolts=(100., 380., 660., 905.), arm=tube(40, 40, 2), upright=tube(40, 40, 2), post=rod(10), haunch=95., bolt_k=(830., 5000., 5000.), units=(0, 1), alone=False, lost=None, hinged=False):
    """Two uprights on the wall, four arms on them. alone: each arm on its own back plate instead, with two bolts at the heights of "bolts" below its upper face. hinged: the unit's rubber lets every post tilt at its top."""
    post = dict(post, hinge=hinged)
    s = Frame(); s.unit = []; s.bolt_at = []; mid = 20.
    for iy, yy in enumerate(y):
        zs = sorted({*bolts, *[ARM_TOP[u] - 20 for u in units], *[ARM_TOP[u] - 20 - haunch for u in units]}) if not alone else []; ids = {z: s.node(mid, yy, z) for z in zs}
        for a, b in zip(zs, zs[1:]): s.bar("upright", ids[a], ids[b], upright)
        for z in bolts if not alone else (): o = s.node(0, yy, z); s.bar("spacer", ids[z], o, STIFF); s.k.append((o, (*bolt_k, 0, 0, 0))); s.bolt_at.append((yy, z))          # the bolt holds at the skin, 20 mm behind the upright's middle
        for u in units:
            z = ARM_TOP[u] - 20
            if alone:
                B = [z + 20 - b for b in bolts]; ids = {v: s.node(mid, yy, v) for v in sorted({*B, z})}; v = sorted(ids); [s.bar("back plate", ids[p], ids[q], upright) for p, q in zip(v, v[1:])]
                for q in B: s.k.append((ids[q], (*bolt_k, 0, 0, 0))); s.bolt_at.append((yy, q))
            xs = [mid] + ([haunch] if haunch and not alone else []) + [*FEET_X]; A = [ids[z]] + [s.node(x, yy, z) for x in xs[1:]]
            for p, q in zip(A, A[1:]): s.bar("arm", p, q, arm)
            if haunch and not alone: s.bar("haunch", ids[z - haunch], A[1], tube(40, 20, 2))
            s.unit.append((u, iy, A[-2:]))
    s.cg = {}
    for u in units:                                 # posts stand on the arms, off the arm's middle where the foot asks for it; the unit is a stiff body
        c = s.node(CG[0], CG[1], ARM_TOP[u] + POST + CG[2]); s.cg[u] = c
        for uu, iy, feet in s.unit:
            if uu == u:
                for n, (x, a) in enumerate(zip(FEET_X, feet)):
                    if lost == (u, iy, n): continue          # a post whose bolt is open
                    low = s.node(x, FEET_Y[iy], ARM_TOP[u] - 20); s.bar("side step", a, low, STIFF) if abs(FEET_Y[iy] - y[iy]) > 1 else None; low = low if abs(FEET_Y[iy] - y[iy]) > 1 else a; top = s.node(x, FEET_Y[iy], ARM_TOP[u] + POST); s.bar("post", low, top, post); s.bar("unit", top, c, STIFF)
    s.at = s.at; s.bars = [b for b in s.bars if b is not None]; used = {i for b in s.bars for i in b[1:3]}; keep = {o: n for n, o in enumerate(sorted(used))}; s.at = [s.at[o] for o in keep]; s.bars = [(n, keep[i], keep[j], q) for n, i, j, q in s.bars]; s.k = [(keep[i], v) for i, v in s.k]; s.cg = {u: keep[c] for u, c in s.cg.items()}; s.where = dict(y=y); return s


def push(s, kind, value, side=1):
    """road: g along x, y, z with 1.5; wind: which way it blows, 45 m/s, its force once, gravity beside it."""
    s.f = []
    for u, c in s.cg.items():
        if kind == "road": v = 1.5 * G * np.array([value[0], value[1], value[2]]); F, T = v * UNIT, v * (TRAY + MOUNT)
        else:
            where, lift = value.split(",")[0], 0 if "no lift" in value else UP; blow = lambda L, W, H: np.array({"away": (CF * W * H, 0, 0), "against": (-CF * W * H, 0, 0), "to the door side": (0, CF * L * H, 0), "to the sun side": (0, -CF * L * H, 0)}[where]) * 1e-6 * Q45; F = blow(*BOX) + np.array([0, 0, lift * BOX[0] * BOX[1] * 1e-6 * Q45 - UNIT * G]); T = blow(*TRAYS) + np.array([0, 0, -(TRAY + MOUNT) * G])
        r = np.array([0, side * OFF, 0]) if kind == "road" else np.array([0, 0, 0]); s.f.append((c, np.concatenate([F, np.cross(r, F)])))
        d = np.array([0, 0, -POST - CG[2]]); s.f.append((c, np.concatenate([T, np.cross(d, T)])))          # the tray stands on the arms; carried here through the posts, a little too hard on them


def worst(s, name="", bolts_too=True):
    top, pull, slide, rows = {}, (0,), (0,), {}
    for kind, L in (("road", CASES.values()), ("wind", WINDS)):
        for v in L:
            for side in (1, -1) if kind == "road" else (1,):
                push(s, kind, v, side)
                for o in (None, *range(len(s.k))) if kind == "road" and bolts_too else (None,):
                    u, S, B = s.solve(o)
                    for k, q in S.items():
                        if q > top.get((kind, k), (0,))[0]: top[kind, k] = (q, v, o)
                    rows.setdefault(kind, []).append((v, side, o, B, u))
    print(f"\n{name}")
    for kind in ("road", "wind"):
        R = rows[kind]; b = max(((B[i][0], s.bolt_at[i], v, o) for v, _, o, B, u in R for i in range(len(B))), key=lambda q: q[0]); t = max(((np.hypot(*B[i][1:]), s.bolt_at[i], v, o) for v, _, o, B, u in R for i in range(len(B))), key=lambda q: q[0]); mv = max(np.abs(u[6 * c:6 * c + 3]).max() for *_, u in R for c in s.cg.values())
        print(f"  {kind}: hardest pull {b[0] / 1000:.2f} kN at y {b[1][0]:.0f} z {b[1][1]:.0f} ({b[2]}, open {b[3]}); along the wall {t[0] / 1000:.2f} kN; unit moves {mv:.1f} mm; " + ", ".join(f"{k[1]} {q[0]:.0f}" + ("" if "pulls" in k[1] else " MPa") for k, q in top.items() if k[0] == kind and k[1] not in ("unit", "side step", "spacer")))
    return rows


CHOSEN = dict(bolts=(60., 480., 760.), post=pipe(20, 3), arm=tube(40, 40, 3), upright=tube(40, 40, 3))


def cases(s):
    """Every load on the wall's bolts, for wall.py: [(name, open bolt, [force on the wall at each bolt])]."""
    out = []
    for kind, L in (("road", CASES.items()), ("wind", [(w, w) for w in WINDS])):
        for n, v in L:
            for side in (1, -1) if kind == "road" else (1,):
                push(s, kind, v, side)
                for o in (None, *range(len(s.k))): out.append((f"{kind} {n}, compressor side {side:+d}", kind, o, s.solve(o)[2]))
    return out


if __name__ == "__main__":
    worst(build(alone=True, bolts=(20., 80.), haunch=0, y=FEET_Y, arm=dict(tube(30, 40, 3), E=ST), upright=dict(tube(30, 10, 2), E=ST), post=rod(10)), "As CAD draws it, now with posts of 100: four steel arms, each on a plate 100 high, two bolts 60 apart")
    worst(build(alone=True, bolts=(20., 180.), haunch=0, y=FEET_Y, arm=tube(40, 40, 2), upright=tube(40, 40, 2), post=pipe(20, 2)), "Four aluminium arms, each on a plate 200 high, two bolts 160 apart")
    for l in ((1, 0, 0), (1, 0, 1), (1, 1, 0), (1, 1, 1)): worst(build(**CHOSEN, lost=l), f"Chosen, the upper unit's post at the {('door', 'corner')[l[1]]} side, {('near the wall', 'outside')[l[2]]}, open, all wall bolts in place", False)
    for l in (None, (1, 0, 0), (1, 0, 1), (1, 1, 0), (1, 1, 1)): worst(build(**CHOSEN, lost=l, hinged=True), f"Chosen, soft rubber: every post free to tilt at its top, post open: {l}", l is None)
    thin = dict(CHOSEN, arm=tube(40, 40, 2), upright=tube(40, 40, 2))
    for name, q in (("Chosen: two uprights, bolts at z 60, 480, 760, tubes 40 x 40 x 3", CHOSEN), ("The same with tubes 40 x 40 x 2", thin), ("Tubes of 2, four bolts each, z 60, 320, 540, 760", dict(thin, bolts=(60., 320., 540., 760.))), ("Tubes of 2, two bolts each, z 60, 760", dict(thin, bolts=(60., 760.)))): worst(build(**q), name)
    print("\nStress for each 1 g up or down, without the 1.5, for the welds' long life, MPa:")
    for name, q in (("tubes of 3", CHOSEN), ("tubes of 2", thin)):
        for soft in (False, True):
            s = build(**q, hinged=soft); push(s, "road", (0, 0, -1)); print(f"  {name}, soft rubber {soft}: " + "; ".join(f"wall bolt open {o}: " + ", ".join(f"{k} {v / 1.5:.1f}" for k, v in s.solve(o)[1].items() if k in ("arm", "upright", "haunch")) for o in (None, 0, 2)))
