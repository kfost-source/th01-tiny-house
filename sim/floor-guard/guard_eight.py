# SPDX-License-Identifier: GPL-3.0-or-later
"""The guard under the floor battery as DEC-055 hangs it (gate2/floor-pack b4895da): 926 x 705 mm, 37 high, on eight M10 sleeves. Half of it, cut at the house's middle line. Slow push, plastic, large movements, CalculiX. SIMULATED.
Grown out of guard.py of the road study (gate3/floor-pack-road), whose guard was held along both ends. Sheet 2 mm with closed runners along the house, 40 wide, 35 deep, every 100 mm; slots 20 x 50 mm between them; both ends and the free side closed by strips 4 mm thick standing down from the sheet. Section and strips ASSUMED from the pack study's weights.
Run: python sim/floor-guard/guard_eight.py [mesh in mm] [words of the cases wanted]
z = 0: underside of the runners. Pass: load reached, nothing torn, highest movement under 28 mm (air to the cradle plates; 34 to the battery)."""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
CCX = os.environ.get("CCX") or shutil.which("ccx"); SPAN, HALF, DEEP, PITCH, FOOT, END = 705., 463., 35., 100., 40., 4.
FRONT, REAR = (36.5, [62., 376.]), (691., [14.5, 423.5])          # sleeves: x from the guard's front end, y from its free side; middles of the hangers in dec-055.yaml
CURVE = [(700, 0), (770, .05), (800, .12)]; BREAK = .12
# middle of the push x, y; side of the square; kN up; share of it to the rear; loads are for the whole guard, a push on the middle line counts half here
CASE = {"jack at the painted middle": (352, 463, 80, 45, 0), "jack off the middle, on a runner": (352, 263, 50, 45, 0), "jack off the middle, between two runners": (352, 313, 50, 45, 0), "jack near the free side": (352, 63, 50, 31, 0), "sliding over a curb": (352, 263, 150, 30, .5), "stone of 30 mm between runners": (352, 313, 30, 40, 0)}


def cells(cuts, h):
    v = [a for i, a in enumerate(sorted(cuts)) if i == 0 or a - sorted(cuts)[i - 1] > .6]; return np.array([v[0], *[q for a, b in zip(v, v[1:]) for q in np.linspace(a, b, max(1, int(np.ceil((b - a) / h - .01))) + 1)[1:]]])


def deck(case, h, t=2., lost=None, slide=False):
    px, py, side, kN, along = CASE[case]; hats = [HALF - 200 * 0 - PITCH * i for i in range(5)]; hats = [c for c in hats if c > 25]; cut = [(x, x + 20) for x in np.arange(60, SPAN - 70, 50)]      # one runner on the middle line
    pads = [(x, y) for x, Y in (FRONT, REAR) for y in Y]; X = cells({0, END, SPAN - END, SPAN, px - side / 2, px + side / 2} | {q for c in cut for q in c} | {x + s * 9 for x, _ in pads for s in (-1, 1)}, h)
    Y = cells({q for q in {0, END, HALF, py - side / 2, py + side / 2} | {c + s * q for c in hats for s in (-1, 1) for q in (FOOT / 2, FOOT / 2 - t, PITCH / 2 - 25)} | {y + s * 9 for _, y in pads for s in (-1, 1)} if 0 <= q <= HALF}, h); Z = np.array([0, t / 2, t, *np.linspace(t, DEEP, 5)[1:], DEEP + t / 2, DEEP + t]); nx, ny, nz = len(X), len(Y), len(Z); num = lambda i, j, k: 1 + i + nx * (j + ny * k); el, push = [], []
    for k in range(nz - 1):
        zc = (Z[k] + Z[k + 1]) / 2
        for j in range(ny - 1):
            yc = (Y[j] + Y[j + 1]) / 2; d = min(abs(yc - c) for c in hats); sheet, foot, web, rim = zc > DEEP, zc < t and d < FOOT / 2, zc < DEEP and FOOT / 2 - t - .3 < d < FOOT / 2, yc < END
            for i in range(nx - 1):
                xc = (X[i] + X[i + 1]) / 2; end = xc < END or xc > SPAN - END
                if not (sheet or foot or web or rim or end) or sheet and d > PITCH / 2 - 25 and any(a < xc < b for a, b in cut) and not any(abs(xc - x) < 25 and abs(yc - y) < 25 for x, y in pads): continue
                el.append([num(i + a, j + b, k + c) for c in (0, 1) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))])
                if abs(xc - px) < side / 2 and abs(yc - py) < side / 2 and (k == 0 and foot or sheet and Z[k] == DEEP and d > FOOT / 2 and along == 0): push.append((len(el), (X[i + 1] - X[i]) * (Y[j + 1] - Y[j])))
    used = sorted({q for e in el for q in e}); at = lambda q: (X[(q - 1) % nx], Y[((q - 1) // nx) % ny], Z[(q - 1) // (nx * ny)]); near = lambda q, x, y: abs(at(q)[0] - x) < 9.1 and abs(at(q)[1] - y) < 9.1; load = kN * 1000 / (2 if py > HALF - 1 else 1); p = load / sum(a for _, a in push)
    st = lambda n, v: [f"*NSET,NSET={n}"] + [f"{q}," for q in v]; top = [q for q in used if abs(at(q)[2] - DEEP - t) < 1e-6]; hold = [(f"P{i}", [q for q in top if near(q, *c)]) for i, c in enumerate(pads) if i != lost]; mid = [q for q in used if at(q)[1] > HALF - .01]; hit = {q for n, _ in push for q in el[n - 1][:4]}
    s = ["*NODE,NSET=ALL"] + ["%d,%.4f,%.4f,%.4f" % (q, *at(q)) for q in used] + ["*ELEMENT,TYPE=C3D8I,ELSET=E"] + ["%d,%s" % (i + 1, ",".join(map(str, e))) for i, e in enumerate(el)] + st("TOPF", top) + st("MID", mid) + [q for n, v in hold for q in st(n, v)]
    s += ["*MATERIAL,NAME=M", "*ELASTIC", "210000,.3", "*PLASTIC"] + ["%g,%g" % c for c in CURVE] + ["*SOLID SECTION,ELSET=E,MATERIAL=M", "*BOUNDARY"] + [f"{n},{'3,3' if slide else '1,3'}" for n, _ in hold] + ([f"{hold[0][0]},1,1"] if slide else []) + ["MID,2,2", "*STEP,NLGEOM,INC=300", "*STATIC", ".1,1.,1e-5,.2", "*DLOAD"] + ["%d,P1,%.5f" % (n, p) for n, _ in push]
    if along: s += ["*CLOAD"] + ["%d,1,%.4f" % (q, along * load / len(hit)) for q in sorted(hit)]
    return "\n".join(s + ["*NODE PRINT,NSET=TOPF,FREQUENCY=1", "U"] + [q for n, _ in hold for q in (f"*NODE PRINT,NSET={n},TOTALS=ONLY,FREQUENCY=1", "RF")] + ["*EL PRINT,ELSET=E,FREQUENCY=1", "PEEQ", "*END STEP"]), len(el)


def run(case, h=14., lost=None, slide=False, t=2.):
    """slide: the sleeves hold up and down only and give way across, the soft end of what M10 sleeves can do."""
    text, n = deck(case, h, t, lost, slide)
    with tempfile.TemporaryDirectory() as d: (Path(d) / "g.inp").write_text(text); q = subprocess.run([CCX, "g"], cwd=d, capture_output=True, text=True, env={**os.environ, "OMP_NUM_THREADS": "1"}); f = Path(d) / "g.dat"; out = f.read_text() if f.exists() else ""
    if "displacements" not in out: raise RuntimeError(q.stdout[-400:])
    part = re.split(r"\n\s*(displacements|equivalent plastic strain|total force)[^\n]*?(?:set (\w+) and )?time\s+([\dE+.\-]+)\s*\n", out); H = {}
    for kind, name, tm, body in zip(part[1::4], part[2::4], part[3::4], part[4::4]):
        r = np.array([v for v in (l.split() for l in body.splitlines()) if len(v) in (3, 4) and re.match(r"[-\d]", v[0])], float); q = H.setdefault(float(tm), {})
        if kind[0] == "t": q[name] = np.abs(r[0]) / 1000
        else: q[kind[0]] = r[:, 3 if kind[0] == "d" else 2].max()
    kN = CASE[case][3]; tm = sorted(H); last = H[tm[-1]]; torn = next((x * kN for x in tm if H[x]["e"] > BREAK), None); P = {k: v for k, v in last.items() if k[0] == "P"}; worst = max(P, key=lambda k: np.linalg.norm(P[k]))
    ok = tm[-1] > .999 and not torn and last["d"] < 28; return f"{case}{f', sleeve {lost} missing' if lost is not None else ''}{', sleeves give way across' if slide else ''}{f', sheet {t:g} mm' if t != 2 else ''}, {kN} kN, mesh {h:g} ({n} elements): {'PASS' if ok else 'FAIL'}; reached {tm[-1] * kN:.1f} kN, up {last['d']:.1f} mm, strain {100 * last['e']:.1f}% of 12; hardest sleeve {worst}: {P[worst][2]:.1f} kN upright, {np.hypot(*P[worst][:2]):.1f} across"


if __name__ == "__main__":
    h = float(next((a for a in sys.argv[1:] if a.replace(".", "").isdigit()), 14)); words = [a for a in sys.argv[1:] if not a.replace(".", "").isdigit()]; jobs = [(c, h, None) for c in CASE] + [("jack off the middle, on a runner", h, 1), ("jack at the painted middle", h, 3), ("jack at the painted middle", h, None, True), ("jack off the middle, between two runners", h, None, True), ("jack off the middle, between two runners", h, None, False, 2.5)]
    def safe(q):
        try: return run(*q)
        except Exception as e: return f"{q}: NO RESULT, {e}"
    with ThreadPoolExecutor(int(os.environ.get("JOBS", 1))) as ex:
        for r in ex.map(safe, [j for j in jobs if not words or any(w in j[0] + ', sleeves give way' * (len(j) > 3 and j[3]) + ', thicker' * (len(j) > 4) for w in words)]): print(r, flush=True)
