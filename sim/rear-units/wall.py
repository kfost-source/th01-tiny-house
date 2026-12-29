# SPDX-License-Identifier: GPL-3.0-or-later
"""The rear wall between glass door and corner under the two outdoor units: solid elements, plates behind the outer skin, every bolt load of unit_arms.py (road with 1.5 and one bolt open; storm of 45 m/s once). SIMULATED with CalculiX, straight-line material, everything glued.
Wall: 1.2 mm outer skin, 135 XPS, 0.8 inner. The piece runs from the door's bare edge (y 1,460, no frame counted) to the outer face of the side wall (y 2,281, held), from the floor's underside (held) to the ceiling (held).
Allowed: half of the foam's strength in pull (0.30) and shear (0.20 MPa) together, skins 75, plates 160 MPa.   Run: python sim/rear-units/wall.py [mesh in mm] [check] [120] ["80 x 120"] [chosen] ["chosen, 4 thick"] [80] [one of CORNER, 2 minutes]     about 5 minutes for each size of plate"""
import subprocess
import sys
import tempfile
from pathlib import Path
import numpy as np
sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[1] / "fixings")]
import unit_arms as A                    # noqa: E402
import fixing as F                  # noqa: E402

FIRM = (90., .35, 1., .9)          # PVC foam of 80 kg/m3: E, Poisson, pull, shear, MPa, ASSUMED as in the floor strip
Y0, Y1, Z0, Z1 = 1460., 2281., -137., 2440.; TO, TC, TI = 1.2, 135., .8
S20 = ((0, 0, 0), (2, 0, 0), (2, 2, 0), (0, 2, 0), (0, 0, 2), (2, 0, 2), (2, 2, 2), (0, 2, 2), (1, 0, 0), (2, 1, 0), (1, 2, 0), (0, 1, 0), (1, 0, 2), (2, 1, 2), (1, 2, 2), (0, 1, 2), (0, 0, 1), (2, 0, 1), (2, 2, 1), (0, 2, 1))


def grid(a, b, marks, h, far):
    """Cells of h within 160 mm of a mark, up to far elsewhere; marks closer than 5 mm together count as one."""
    m = sorted({a, b, *[q for q in marks if a + 5 < q < b - 5]}); m = [q for i, q in enumerate(m) if i == 0 or q - m[i - 1] > 5]; m[-1] = b; out = [a]
    for p, q in zip(m, m[1:]): out += list(np.linspace(p, q, max(1, int(np.ceil((q - p) / (h if q - p < 200 else far) - .01))) + 1)[1:])
    return np.array(out)


def solve(bolts, plates, h=25., tp=5., foam="xps", firm=()):
    """Unit loads on every bolt in x, y, z, one step each. bolts: (y, z); plates: (y0, y1, z0, z1). firm: blocks of PVC foam of 80 kg/m3 through the full depth, (y0, y1, z0, z1). Returns element stresses for each unit kN and what each element is."""
    Y = grid(Y0, Y1, [q for p in (*plates, *firm) for q in p[:2]] + [b[0] for b in bolts] + [2146.], h, 60.); Z = grid(Z0, Z1, [q for p in (*plates, *firm) for q in p[2:]] + [b[1] for b in bolts] + [0.] + [q + d for b in bolts for q in (b[1],) for d in (-160, 160)], h, 90.)
    zt = TI + TC; X = np.array([0, TI, 30, 65, 95, zt - tp - 9, zt - tp, zt, zt + TO]); m2 = lambda v: np.unique(np.concatenate([v, (v[1:] + v[:-1]) / 2])); XX, YY, ZZ = m2(X), m2(Y), m2(Z); ny, nx = len(YY), len(XX); N = lambda i, j, k: 1 + (j * ny + i) * nx + k          # i along y, j along z, k through the wall
    E = {"PLATE": [], "FOAM": [], "FIRM": [], "OUT": [], "IN": []}; pos = []; used = set(); e = 0; inp = lambda a, b, L=plates: any(p[0] < a < p[1] and p[2] < b < p[3] for p in L)
    for i in range(len(Y) - 1):
        for j in range(len(Z) - 1):
            a, b = (Y[i] + Y[i + 1]) / 2, (Z[j] + Z[j + 1]) / 2
            for k in range(len(X) - 1):
                e += 1; n = [N(2 * i + s[0], 2 * j + s[1], 2 * k + s[2]) for s in S20]; used.update(n); w = "OUT" if k == 7 else "IN" if k == 0 else "PLATE" if k == 6 and inp(a, b) else "FIRM" if inp(a, b, firm) else "FOAM"; E[w].append((e, n)); pos.append((w, a, b, (X[k] + X[k + 1]) / 2))
    mats = {"PLATE": (69000, .33), "FOAM": F.FOAM[foam][:2], "FIRM": FIRM[:2], "OUT": (18000, .13), "IN": (18000, .13)}
    T = ["*NODE,NSET=ALL"] + [f"{N(i, j, k)},{y:.3f},{z:.3f},{x:.3f}" for i, y in enumerate(YY) for j, z in enumerate(ZZ) for k, x in enumerate(XX) if N(i, j, k) in used]
    for k, v in E.items(): T += [] if not v else [f"*ELEMENT,TYPE=C3D20R,ELSET={k}"] + [", ".join(map(str, [q, *n[:14]])) + ",\n" + ", ".join(map(str, n[14:])) for q, n in v] + [f"*MATERIAL,NAME=M{k}", "*ELASTIC", f"{mats[k][0]},{mats[k][1]}", f"*SOLID SECTION,ELSET={k},MATERIAL=M{k}"]
    T += ["*BOUNDARY"] + [f"{N(i, j, k)},1,3" for i, y in enumerate(YY) for j, z in enumerate(ZZ) for k in range(nx) if N(i, j, k) in used and (y > Y1 - .1 or z < Z0 + .1 or z > Z1 - .1)]
    for y, z in bolts:
        i, j = 2 * int(np.argmin(abs(Y - y))), 2 * int(np.argmin(abs(Z - z))); n = N(i, j, 14); assert abs(YY[i] - y) < 6 and abs(ZZ[j] - z) < 6, (y, z)
        for d in (3, 1, 2): T += ["*STEP", "*STATIC", "*CLOAD,OP=NEW", f"{n},{d},1000", *[q for k in E if E[k] for q in (f"*EL PRINT,ELSET={k}", "S")], "*END STEP"]          # out of the wall, along y, up
    with tempfile.TemporaryDirectory() as d: (Path(d) / "a.inp").write_text("\n".join(T)); p = subprocess.run([F.CCX, "a"], cwd=d, env=dict(F.ENV, OMP_NUM_THREADS="2"), capture_output=True, text=True); assert (Path(d) / "a.dat").exists(), p.stdout[-600:]; rows = np.array([w for w in (l.split() for l in (Path(d) / "a.dat").read_text().splitlines()) if len(w) == 8 and w[0].isdigit()], float)
    n = 3 * len(bolts); per = len(rows) // n; S = np.zeros((n, e, 6))
    for q in range(n): r = rows[q * per:(q + 1) * per]; np.add.at(S[q], r[:, 0].astype(int) - 1, r[:, 2:] / 8)
    return S, np.array([p[0] for p in pos]), np.array([p[1:] for p in pos])


def shares(S, kind, loads, foam="xps"):
    """loads: (bolts, 3) kN out, y, up. Share of what is allowed in every element."""
    s = np.tensordot(np.asarray(loads).ravel(), S, 1); use = np.zeros(len(kind))
    for k, (fp, fs) in (("FOAM", F.FOAM[foam][2:4]), ("FIRM", FIRM[2:4])): f = kind == k; use[f] = np.sqrt((s[f, 2] / fp) ** 2 + (s[f, 4] ** 2 + s[f, 5] ** 2) / fs ** 2) / .5
    for k, lim in (("OUT", 75), ("IN", 75), ("PLATE", 160)): q = kind == k; v = s[q]; use[q] = np.sqrt(.5 * ((v[:, 0] - v[:, 1]) ** 2 + (v[:, 1] - v[:, 2]) ** 2 + (v[:, 2] - v[:, 0]) ** 2) + 3 * (v[:, 3:] ** 2).sum(1)) / lim
    return use


def judge(name, plates, h=25., tp=5., frame=None, firm=()):
    s = A.build(**(frame or A.CHOSEN)); B = s.bolt_at; S, kind, P = solve(B, plates, h, tp, firm=firm); kg = sum((b - a) * (d - c) for a, b, c, d in plates) * tp * 2.7e-6; best = {}
    for n, w, o, f in A.cases(s):
        use = shares(S, kind, np.array(f) / 1000)
        for k in ("FOAM", "FIRM", "OUT", "PLATE", "IN"):
            q = np.where(kind == k)[0]
            if not len(q): continue
            i = q[use[q].argmax()]
            w = "storm" if w == "wind" and o is None else "storm, one bolt open" if w == "wind" else w
            if use[i] > best.get((w, k), (0,))[0]: best[w, k] = (use[i], P[i].round(), n, o)
    print(f"{name}, plates {tp:g} mm, {kg:.2f} kg, mesh {h:g}:"); [print(f"   {w:22}{dict(FOAM='foam', FIRM='firm foam', OUT='outer skin', PLATE='plate', IN='inner skin')[k]:12}{v[0]:.2f} of what is allowed, at y {v[1][0]:.0f} z {v[1][1]:.0f}, {v[1][2]:.0f} from the inside; {v[2]}, open bolt {v[3]}") for (w, k), v in best.items()]; sys.stdout.flush(); return best


def pads(w, hgt, bolts=A.CHOSEN["bolts"], y=(1671., 2125.), corner=2144.): return [(max(q - w / 2, 0) if q + w / 2 < corner else corner - w, min(q + w / 2, corner), z - hgt / 2, z + hgt / 2) for q in y for z in bolts]


CHOSEN = [(1631., 1711., 0., 120.), (1631., 1711., 420., 540.), (1611., 1731., 680., 840.), (2024., 2144., 0., 120.), (2064., 2144., 420., 540.), (2024., 2144., 660., 860.)]          # y0, y1, z0, z1; those beside the corner end at its inner angle
WAYS = {"120": lambda h: judge("plates 120 x 120", pads(120, 120), h), "80 x 120": lambda h: judge("plates 80 x 120", pads(80, 120), h, 4.), "chosen": lambda h: judge("plates as chosen", CHOSEN, h, 5.), "chosen, 4 thick": lambda h: judge("plates as chosen, 4 thick", CHOSEN, h, 4.), "80": lambda h: judge("plates 80 x 80", pads(80, 80), h, 4.)}


def check(h): S, kind, P = solve([(1750., 900.)], [(1690., 1810., 840., 960.)], h); print(f"check: one 120 x 120 x 5 plate away from edges, 2.6 kN out (edge.py allows 2.6 to 2.8), mesh {h:g}: share {shares(S, kind, [[2.6, 0, 0]])[kind == 'FOAM'].max():.2f}", flush=True)


BLOCK = (1960., 2146., 360., 940.)          # firm foam behind the plates of the top and the middle bolt at the corner
CORNER = {"plate as chosen, plain foam": ((2024., 2144., 660., 860.), 5., ()), "plate 160 x 230 x 6, plain foam": ((1984., 2144., 650., 880.), 6., ()), "plate as chosen, firm foam behind it": ((2024., 2144., 660., 860.), 5., (BLOCK,))}


def corner(name, h=30.):
    """Only the piece of wall round the two upper bolts at the corner, z 480 and 760: y from 1,800, z 240 to 1,130, the other four bolts left out. Gives the same 0.81 as the whole wall at 30 mm, in 3 minutes instead of 10 and more."""
    global Y0, Z0, Z1
    keep = Y0, Z0, Z1; Y0, Z0, Z1 = 1800., 240., 1130.; s = A.build(**A.CHOSEN); i = [s.bolt_at.index((2125., z)) for z in (480., 760.)]; plate, tp, firm = CORNER[name]
    try: S, kind, _ = solve([(2125., 480.), (2125., 760.)], [CHOSEN[4], plate], h, tp, firm=firm)
    finally: Y0, Z0, Z1 = keep
    best = {}
    for _, w, o, f in A.cases(s):
        use = shares(S, kind, [f[k] / 1000 for k in i]); w = "road, one bolt open or none" if w == "road" else "storm" if o is None else "storm, one bolt open"
        for k in ("FOAM", "FIRM", "OUT"):
            if (kind == k).any(): best[w, k] = max(best.get((w, k), 0), use[kind == k].max())
    print(f"corner, {name}, mesh {h:g}: " + "; ".join(f"{w}, {dict(FOAM='foam', FIRM='firm foam', OUT='outer skin')[k]} {v:.2f}" for (w, k), v in best.items()), flush=True); return best


if __name__ == "__main__":
    h = float(sys.argv[1]) if len(sys.argv) > 1 else 25.; [check(h) if w == "check" else corner(w, h) if w in CORNER else WAYS[w](h) for w in (sys.argv[2:] or ["check", *WAYS])]
