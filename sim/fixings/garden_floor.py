# SPDX-License-Identifier: GPL-3.0-or-later
"""The three 8 mm aluminium plates in the floor under garden and dosing machine: every pull of garden/floor_points.py (gate3/garden-safe-food 83bc23e) at full value at once, then one pull and pairs of pulls at several distances. Solid elements, straight-line material, everything glued. SIMULATED with CalculiX.
Floor: 3.0 mm skin on top, plate under it, 135 mm XPS, 1.2 mm below. Held up and down along the sun wall and over the rail (y 298 to 348), clamped at the far cut; open edge at the wheel cover. Stress is the mean of an element's points, elements about 30 x 30 x 9 mm at the plate.
Allowed: half of the foam's strength, pull (0.30) and shear (0.20 MPa) together; skin 75, plate 160 MPa.
Run: python sim/fixings/garden_floor.py [mesh in mm] [runs at once] [words of the runs wanted]"""
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
import fixing as F
PLATES = [(1430, 2233, 135, 925), (2233, 2400, 252, 925), (2480, 3391, 252, 925), (4032, 4302, 505, 865)]; TP = 8.; RAIL = (298, 348); COVER = (2233, 4153, 252)
DRAIN = (4173, 4211, 527, 565)          # garden tray's drain through plate 3, a square as large as the 42 mm hole
HALF = 1.13                             # one ring of the narrow tank
TANK = {(2270, 355): 2.0, (2270, 665): 1.4, (2590, 355): 1.6, (2590, 665): 1.1, (2890, 355): 2.9, (2890, 665): 2.0}
G = [(2.9, [(1700, 775)]), (2.9, [(1900, 775)]), (HALF, [(2020, 235), (2062, 235)]), (HALF, [(2020, 775), (2062, 775)]), *[(k, [(x, y), (x, y + 60)]) for (x, y), k in TANK.items()],
     (1.12, [(2114, 780), (2254, 780)]), (1.12, [(2850, 780), (2990, 780)]), (.71, [(2600, 825)]), (.30, [(3188, 355), (3188, 450)]), *[(3.4, [(x, y) for x in X for y in (670, 710)]) for X in ((3231, 3291), (4137, 4197))]]
FRONT = [((1532, 825), 2.9), ((1630, 825), -1.3), ((3120, 825), -1.3), ((3218, 825), 2.9)]          # glass front's posts: one bolt pulled, the other pressed (garden-front.md)
ALL = [(b, kn / len(B)) for kn, B in G for b in B] + FRONT; REAR = [q for q in ALL if q[0][0] > 3700]; FORE = [q for q in ALL if q[0][0] < 3700]
A, B = dict(box=(1100, 3700, 0, 1400), plates=PLATES[:3]), dict(box=(3700, 4660, 0, 1400), plates=PLATES[3:], hole=DRAIN)          # the two parts of the floor stand 640 mm apart


def grid(a, b, h, marks): out = [a]; [out.extend(np.linspace(p, q, max(1, int(np.ceil((q - p) / (h if q < b or q - p < 300 else 2 * h) - .01))) + 1)[1:]) for p, q in zip([a, *marks], [*marks, b])]; return np.array(out)          # twice as wide on the far side of the last mark


def run(loads, box, plates, h=30., cover=COVER, hole=None, rail=RAIL, tp=TP, foam="xps", top=3., clamp=False, firm=None, core="pvc", glued=False, beams=(), posts=(), ties=(), railz=True, beam=34700):
    """loads: [((x, y), kN up)], or [((x, y), kN, 1 or 2)] for a push along x or y. firm: a rectangle of firm foam of the kind core instead, x0, x1, y0, y1. hole: one rectangle x0, x1, y0, y1, or a list of them. glued: the rail holds the floor along x and y too, by its glue, and the edge y1 under the side wall holds up and down only. beams: rectangles of an aluminium tube 50 deep right under the skin (as a full piece of the same stiffness). posts: (rectangle, N/mm), glass-fibre struts from there through the floor on a spring. railz: True holds the rail's strip up and down; a number lets it give, N/mm for each mm of its length, beside the posts. beam: N/mm² of that full piece. ties: ((x, y), N/mm) springs that hold the beam down. Returns per bolt neighbourhood and overall the used share of what is allowed."""
    holes = [] if not hole else hole if isinstance(hole, list) else [hole]; firms = [] if not firm else firm if isinstance(firm, list) else [firm]; more = [*firms, *beams, *[q for q, _ in posts]]; within = lambda L, a, b: any(q[0] < a < q[1] and q[2] < b < q[3] for q in L); x0, x1, y0, y1 = box; ins = lambda v, a, b: sorted({p for p in v if a + 5 < p < b - 5}); X = grid(x0, x1, h, ins([p for q in plates for p in q[:2]] + ([*cover[:2]] if cover else []) + [p for q in holes for p in q[:2]] + [p for q in more for p in q[:2]], x0, x1)); Y = grid(y0, y1, h, ins([p for q in plates for p in q[2:]] + ([*rail] if rail else []) + ([cover[2]] if cover else []) + [p for q in holes for p in q[2:]] + [p for q in more for p in q[2:]], y0, y1))
    zt = 1.2 + 135; Z = np.array([0, 1.2, 35, 70, zt - 50 if beams else 100, zt - tp - 9 if tp else 118, zt - tp if tp else 127, zt, zt + top]); m2 = lambda v: np.unique(np.concatenate([v, (v[1:] + v[:-1]) / 2])); XX, YY, ZZ = m2(X), m2(Y), m2(Z); ny, nz = len(YY), len(ZZ); N = lambda i, j, k: 1 + (i * ny + j) * nz + k
    out = lambda a, b: cover and cover[0] < a < cover[1] and b < cover[2] or any(q[0] < a < q[1] and q[2] < b < q[3] for q in holes); inp = lambda a, b: any(p[0] < a < p[1] and p[2] < b < p[3] for p in plates)
    E = {"PLATE": [], "FOAM": [], "TOP": [], "BOT": [], "FIRM": [], "BEAM": [], "POST": []}; pos = {}; used = set(); e = 0; S = ((0, 0, 0), (2, 0, 0), (2, 2, 0), (0, 2, 0), (0, 0, 2), (2, 0, 2), (2, 2, 2), (0, 2, 2), (1, 0, 0), (2, 1, 0), (1, 2, 0), (0, 1, 0), (1, 0, 2), (2, 1, 2), (1, 2, 2), (0, 1, 2), (0, 0, 1), (2, 0, 1), (2, 2, 1), (0, 2, 1))
    for i in range(len(X) - 1):
        for j in range(len(Y) - 1):
            a, b = (X[i] + X[i + 1]) / 2, (Y[j] + Y[j + 1]) / 2
            if out(a, b): continue
            for k in range(8):
                e += 1; n = [N(2 * i + s[0], 2 * j + s[1], 2 * k + s[2]) for s in S]; used.update(n); w = "TOP" if k == 7 else "BOT" if k == 0 else "PLATE" if k == 6 and tp and inp(a, b) else "BEAM" if k > 3 and within(beams, a, b) else "POST" if within([q for q, _ in posts], a, b) else "FIRM" if within(firms, a, b) else "FOAM"; E[w].append((e, n)); pos[e] = (w, a, b, (Z[k] + Z[k + 1]) / 2)
    f = {}
    for (x, y), kn, *way in loads:                       # on the top face of the plate, spread over the corners of its element
        i, j = np.clip(np.searchsorted(X, x) - 1, 0, len(X) - 2), np.clip(np.searchsorted(Y, y) - 1, 0, len(Y) - 2); s, t = (x - X[i]) / (X[i + 1] - X[i]), (y - Y[j]) / (Y[j + 1] - Y[j])
        for a, b, w in ((0, 0, (1 - s) * (1 - t)), (1, 0, s * (1 - t)), (1, 1, s * t), (0, 1, (1 - s) * t)): n = (N(2 * (i + a), 2 * (j + b), 14), *(way or (3,))); f[n] = f.get(n, 0) + kn * 1000 * w
    mats = {"PLATE": (69000, .33), "FOAM": F.FOAM[foam][:2], "FIRM": F.FOAM[core][:2], "TOP": (18000, .13), "BOT": (18000, .13), "BEAM": (beam, .33), "POST": (9500, .3)};          # post: tube 50 x 50 x 6 of 22,000 as a full piece
    T = ["*NODE,NSET=ALL"] + [f"{N(i, j, k)},{x:.3f},{y:.3f},{z:.3f}" for i, x in enumerate(XX) for j, y in enumerate(YY) for k, z in enumerate(ZZ) if N(i, j, k) in used]
    for k, v in E.items():
        if v: T += [f"*ELEMENT,TYPE=C3D20R,ELSET={k}"] + [", ".join(map(str, [q, *n[:14]])) + ",\n" + ", ".join(map(str, n[14:])) for q, n in v] + [f"*MATERIAL,NAME=M{k}", "*ELASTIC", f"{mats[k][0]},{mats[k][1]}", f"*SOLID SECTION,ELSET={k},MATERIAL=M{k}"]
    bc = []
    for i, x in enumerate(XX):
        for j, y in enumerate(YY):
            side = y > y1 - .1 or clamp and (x < x0 + .1 or x > x1 - .1 or y < y0 + .1)
            for k in range(nz):
                n = N(i, j, k)
                if n not in used: continue
                if side: bc.append(f"{n},{3 if glued and y > y1 - .1 else 1},3")
                elif k == 0 and (not clamp and y < y0 + .1 or rail and rail[0] - .1 < y < rail[1] + .1): bc.append(f"{n},{1 if glued else 3},{3 if railz is True else 2}")
    near = lambda x, y: min((abs(a - x) + abs(b - y), N(i, j, 14)) for i, a in enumerate(XX) for j, b in enumerate(YY) if N(i, j, 14) in used)[1]; held = [[N(i, j, 0) for i, x in enumerate(XX) for j, y in enumerate(YY) if q[0] - .1 < x < q[1] + .1 and q[2] - .1 < y < q[3] + .1 and N(i, j, 0) in used] for q, _ in posts] + [[near(x, y)] for (x, y), _ in ties]
    if railz is not True: line = [N(i, j, 0) for i, x in enumerate(XX) for j, y in enumerate(YY) if rail[0] - .1 < y < rail[1] + .1 and N(i, j, 0) in used and not any(q[0] - .1 < x < q[1] + .1 and q[2] - .1 < y < q[3] + .1 for q, _ in posts)]; held.append(line); posts = [*posts]; ties = [*ties, (None, railz * (x1 - x0))]
    for i, (n, (_, k)) in enumerate(zip(held, [*posts, *ties])): T += [f"*ELEMENT,TYPE=SPRING1,ELSET=SP{i}"] + [f"{e + 1 + sum(map(len, held[:i])) + j},{v}" for j, v in enumerate(n)] + [f"*SPRING,ELSET=SP{i}", "3", f"{k / len(n):.4f}"]
    if held: T += ["*NSET,NSET=HELD"] + [str(v) for n in held for v in n]
    T += ["*BOUNDARY", *bc, "*STEP", "*STATIC", "*CLOAD", *[f"{n},{d},{v:.4f}" for (n, d), v in f.items()], *[q for k in E if E[k] for q in (f"*EL PRINT,ELSET={k}", "S")], *(["*NODE PRINT,NSET=HELD", "U"] if held else []), "*END STEP"]
    with tempfile.TemporaryDirectory() as d: (Path(d) / "a.inp").write_text("\n".join(T)); p = subprocess.run([F.CCX, "a"], cwd=d, env=F.ENV, capture_output=True, text=True); assert (Path(d) / "a.dat").exists(), p.stdout[-500:]; txt = (Path(d) / "a.dat").read_text()
    if held:
        d = {int(w[0]): float(w[3]) for w in (l.split() for l in txt.splitlines()) if len(w) == 4 and w[0].isdigit()}; run.held = [k * float(np.mean([d[v] for v in n])) / 1000 for n, (_, k) in zip(held, [*posts, *ties])]          # kN, minus is pressed down
    rows = np.array([w for w in (l.split() for l in txt.splitlines()) if len(w) == 8 and w[0].isdigit()], float); ids = rows[:, 0].astype(int); s = np.zeros((e + 1, 6)); c = np.zeros(e + 1)
    np.add.at(s, ids, rows[:, 2:]); np.add.at(c, ids, 1); s = s[1:] / c[1:, None]; P = np.array([pos[q][1:] for q in range(1, e + 1)]); kind = np.array([pos[q][0] for q in range(1, e + 1)]); fp, fs = F.FOAM[foam][2:4]
    use = np.zeros(e); q = kind == "FOAM"; use[q] = np.sqrt((s[q, 2] / fp) ** 2 + (s[q, 4] ** 2 + s[q, 5] ** 2) / fs ** 2) / .5; q = kind == "FIRM"; gp, gs = F.FOAM[core][2:4]; use[q] = np.sqrt((s[q, 2] / gp) ** 2 + (s[q, 4] ** 2 + s[q, 5] ** 2) / gs ** 2) / .5; q = (kind == "TOP") | (kind == "BOT"); use[q] = abs(s[q][:, :2]).max(1) / 75
    q = kind == "PLATE"; v = s[q]; use[q] = np.sqrt(.5 * ((v[:, 0] - v[:, 1]) ** 2 + (v[:, 1] - v[:, 2]) ** 2 + (v[:, 2] - v[:, 0]) ** 2) + 3 * (v[:, 3:] ** 2).sum(1)) / 160
    best = {k: (use[kind == k].max(), P[kind == k][use[kind == k].argmax()].round().tolist(), s[kind == k][use[kind == k].argmax()].round(3).tolist()) for k in E if (kind == k).any()}
    return best, use, P, kind, s


def single(d=0., n=1, kn=1., size=1600, **kw):
    """n pulls in a row, d apart, in the middle of one large plate on a floor held all round; share used per kN."""
    mid = size / 2; L = [((mid + (i - (n - 1) / 2) * d, mid), kn) for i in range(n)]; p = kw.pop("plate", (300, size - 300, mid - 336, mid + 336)); return run(L, box=(0, size, 0, size), plates=[p], cover=None, rail=None, clamp=True, **kw)


PIPES = [(4309, 4351, 479, 521), (4309, 4351, 159, 201)]          # overflow of the rear dirty tank, two holes of 42 as squares
WINDOW = dict(box=(2600, 3600, 1900, 2440), hole=(2600, 3100, 1900, 2300), cover=None, rail=None, clamp=True, top=.8, tp=5.)          # sun wall over the garden window's rear end, seen as a floor: x along the house, y is the height z
STRIP = [(2860, 3040, 2305, 2395), (3105, 3235, 2305, 2425)]          # plates of the rinse bag's bar and of rail B with the rack


F.FOAM.setdefault("pvc80", (90., .35, 1.0, .9))          # as in garden_thin.py, ASSUMED
LINTEL = (2850, 3300, 2300, 2440)          # block of that foam over the window's rear end


def over_window(rack, bag=.4, rail=.22, h=20., **kw): return run([((2900, 2345), bag), ((3000, 2345), bag), ((3145, 2335), rack), ((3129, 2394), rail / 2), ((3209, 2394), rail / 2)], plates=STRIP, h=h, **WINDOW, **kw)


if __name__ == "__main__":
    h = float(next((a for a in sys.argv[1:] if a.isdigit()), 30)); say = lambda r: "; ".join(f"{k.lower()} {v[0]:.2f} at x {v[1][0]:.0f} y {v[1][1]:.0f} z {v[1][2]:.0f}" for k, v in r[0].items())
    jobs = {"check: one 250 x 350 plate, 8.1 kN, fixing.py says 1.00": lambda: single(kn=8.1, size=1000, plate=(325, 675, 375, 625), h=h), "plate 3, dosing machine's rear foot, with the drain hole": lambda: run(REAR, h=h, **B), "plate 3 of 4 mm, no drain, overflow's two holes": lambda: run(REAR, h=h, tp=4., **dict(B, hole=PIPES)), "over the garden window, rack 1.4 kN": lambda: over_window(1.4), "over the garden window, rack 1.4 kN, firm foam": lambda: over_window(1.4, firm=LINTEL, core="pvc80"), "over the garden window, rack 2.3 kN, firm foam": lambda: over_window(2.3, firm=LINTEL, core="pvc80"), "over the garden window, bag's trial, all on one bolt, 1.24 kN, firm foam": lambda: run([((3000, 2345), 1.24)], plates=STRIP, h=20., firm=LINTEL, core="pvc80", **WINDOW), "glass front's posts alone, plates 1 and 2": lambda: run(FRONT, h=h, **A),
            "plates 1 and 2, all pulls at once": lambda: run(FORE, h=h, **A), "plates 1 and 2, all pulls but the glass front's": lambda: run(FORE[:-4], h=h, **A),
            "one pull of 7.0 kN, 100 mm from the edge": lambda: single(kn=7., h=h, plate=(300, 1300, 700, 1372)), **{f"two pulls of 7.0 kN, {d} apart": (lambda d=d: single(d, 2, 7., h=h)) for d in (165, 250)}}
    words = [a for a in sys.argv[1:] if not a.isdigit()]; jobs = {k: v for k, v in jobs.items() if not words or any(w in k for w in words)}
    with ThreadPoolExecutor(int(next((a for a in sys.argv[2:] if a.isdigit()), 2))) as ex:
        for n, r in zip(jobs, ex.map(lambda f: f(), jobs.values())): print(f"{n}: share of what is allowed: {say(r)}", flush=True)
