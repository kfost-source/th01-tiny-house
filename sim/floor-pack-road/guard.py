# SPDX-License-Identifier: GPL-3.0-or-later
"""One bay of the guard under the floor pack: a sheet with closed runners below it, between two cross tubes. Slow push, plastic, large movements, CalculiX.
  python sim/floor-pack-road/guard.py [size mm] [loose or long]      writes guard.txt (needs ccx).  SIMULATED; sizes and strengths ASSUMED
z = 0 is the lowest face of the runners, up is toward the battery. Ends in x are held as if bolted, or one end may slide ("loose", the bolts then take no pull), edges in y are planes of symmetry."""
import math, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
WIDE, PITCH, FOOT = 480.0, 160.0, 50.0
MAT = {"steel 700": (210000, 7.85e-9, [(700, 0), (770, .05), (800, .12)]), "steel 500": (210000, 7.85e-9, [(500, 0), (590, .05), (640, .14)]), "aluminium 6061-T6": (69000, 2.7e-9, [(240, 0), (285, .04), (300, .08)])}
KIND = {"steel 700, 1.5 mm": ("steel 700", 1.5), "steel 700, 2 mm": ("steel 700", 2.0), "steel 700, 2.5 mm": ("steel 700", 2.5), "steel 500, 2.5 mm": ("steel 500", 2.5), "aluminium planks, 5 mm": ("aluminium 6061-T6", 5.0)}
BREAK = {"steel 700": .12, "steel 500": .14, "aluminium 6061-T6": .08}       # strain at which we call it torn
# patch x, y (middle), side in mm, kN up, share of it along x
CASE = {"jack between two runners": (275, 160, 50, 45, 0), "jack on a runner": (275, 240, 50, 45, 0), "sliding over a curb": (275, 200, 150, 30, .5), "ball of 30 mm between runners": (275, 160, 30, 40, 0)}


def lines(cuts, h):
    out = [cuts[0]]
    for a, b in zip(cuts, cuts[1:]): n = max(1, math.ceil((b - a) / h - 1e-6)); out += [a + (b - a) * i / n for i in range(1, n + 1)]
    return np.array(out)


def run(kind, case, h=12.0, SPAN=550.0, DEEP=25.0, loose=False):
    mat, t = KIND[kind]; px, py, side, kN, along = CASE[case]; px += (SPAN - 550) / 2; E, rho, curve = MAT[mat]; hats = [PITCH / 2 + PITCH * i for i in range(3)]
    fine = sorted({0, WIDE, py - side / 2, py + side / 2} | {c + s * q for c in hats for s in (-1, 1) for q in (FOOT / 2, FOOT / 2 - t)})
    fine = [q for i, q in enumerate(fine) if i == 0 or q - fine[i - 1] > .6]
    X, Y, Z = lines([0, px - side / 2, px + side / 2, SPAN], h), lines(fine, h), np.array([0, t / 2, t, *np.linspace(t, DEEP, 5)[1:], DEEP + t / 2, DEEP + t])
    nx, ny, nz = len(X), len(Y), len(Z); num = lambda i, j, k: 1 + i + nx * (j + ny * k); el, push = [], []
    for k in range(nz - 1):
        zc = (Z[k] + Z[k + 1]) / 2
        for j in range(ny - 1):
            d = min(abs((Y[j] + Y[j + 1]) / 2 - c) for c in hats); sheet = zc > DEEP; foot = zc < t and d < FOOT / 2; web = zc < DEEP and FOOT / 2 - t - .3 < d < FOOT / 2
            if not (sheet or foot or web): continue
            for i in range(nx - 1):
                el.append([num(i + a, j + b, k + c) for c in (0, 1) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]); n = len(el)
                xc, yc = (X[i] + X[i + 1]) / 2, (Y[j] + Y[j + 1]) / 2
                if abs(xc - px) < side / 2 and abs(yc - py) < side / 2 and ((k == 0 and foot) or (sheet and Z[k] == DEEP and d > FOOT / 2 and not (case.startswith("sliding")))): push.append((n, (X[i + 1] - X[i]) * (Y[j + 1] - Y[j])))
    used = sorted({q for e in el for q in e}); at = lambda q: (X[(q - 1) % nx], Y[((q - 1) // nx) % ny], Z[(q - 1) // (nx * ny)])
    area = sum(a for _, a in push); p = kN * 1000 / area; s = ["*NODE, NSET=ALL"] + ["%d, %.4f, %.4f, %.4f" % (q, *at(q)) for q in used] + ["*ELEMENT, TYPE=C3D8I, ELSET=E"] + ["%d, %s" % (i + 1, ", ".join(map(str, e))) for i, e in enumerate(el)]
    ends = [q for q in used if at(q)[0] in (0, SPAN)]; top = [q for q in ends if at(q)[2] >= DEEP]; sym = [q for q in used if at(q)[1] in (0, WIDE)]
    hit = {q for n, _ in push for q in el[n - 1][:4]}; watch = sorted(q for q in used if at(q)[2] == Z[-1])
    st = lambda name, v: ["*NSET, NSET=" + name] + ["%d," % q for q in v]
    s += st("TOP", top) + st("TOPA", [q for q in top if at(q)[0] == 0]) + st("ENDS", ends) + st("SYM", sym) + st("WATCH", watch) + ["*MATERIAL, NAME=M", "*ELASTIC", f"{E}, 0.3", "*PLASTIC"] + ["%g, %g" % q for q in curve] + ["*SOLID SECTION, ELSET=E, MATERIAL=M", "*BOUNDARY", *(["TOPA, 1, 3", "TOP, 2, 3"] if loose else ["TOP, 1, 3"]), "ENDS, 3, 3", "SYM, 2, 2"]
    s += ["*STEP, NLGEOM, INC=400", "*STATIC", "0.05, 1.0, 1e-5, 0.1", "*DLOAD"] + ["%d, P1, %.5f" % (n, p) for n, _ in push]
    if along: s += ["*CLOAD"] + ["%d, 1, %.3f" % (q, along * kN * 1000 / len(hit)) for q in sorted(hit)]
    s += ["*NODE PRINT, NSET=WATCH, FREQUENCY=1", "U", "*EL PRINT, ELSET=E, FREQUENCY=1", "PEEQ", "*END STEP"]
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / "g.inp").write_text("\n".join(s)); q = subprocess.run(["ccx", "g"], cwd=tmp, capture_output=True, text=True, env={"OMP_NUM_THREADS": "1", "PATH": "/usr/bin:/bin:/usr/local/bin"}); dat = Path(tmp) / "g.dat"; text = dat.read_text() if dat.exists() else ""
    if "displacements" not in text: raise RuntimeError(q.stdout[-600:])
    blocks = re.split(r"\n\s*(displacements|equivalent plastic strain)[^\n]*time\s+([\dE+.\-]+)\s*\n", text); hist = {}
    for name, tm, body in zip(blocks[1::3], blocks[2::3], blocks[3::3]):
        n = 4 if name[0] == "d" else 3; v = np.array([q for q in (l.split() for l in body.splitlines()) if len(q) == n and q[0].isdigit()], float); hist.setdefault(float(tm), {})[name] = v[:, 3].max() if name[0] == "d" else v[:, 2].max()
    path = [(0, 0, 0)] + [(tm * kN, d.get("displacements"), d.get("equivalent plastic strain", 0)) for tm, d in sorted(hist.items())]; work = 0; out = dict(kind=kind, case=case, span=SPAN, deep=DEEP, loose=loose, elements=len(el), path=path, torn=None)
    for (f0, w0, _), (f1, w1, e1) in zip(path, path[1:]):
        work += (f0 + f1) / 2 * (w1 - w0)      # kN mm = J
        if case.startswith("ball") and work >= 150: out.update(at_kN=f1, dent=w1, strain=e1, work=work); return out
        if e1 > BREAK[mat] and out["torn"] is None: out["torn"] = f1
    out.update(at_kN=path[-1][0], dent=path[-1][1], strain=path[-1][2], work=work, reached=path[-1][0] > .999 * kN); return out


def line(r): return f"{r['span']:.0f} span {r['deep']:.0f} deep{', one end free to slide' if r['loose'] else ''}  {r['kind']:26s} {r['case']:31s} {r['at_kN']:5.1f} kN  moves up {r['dent']:5.1f} mm  strain {100 * r['strain']:5.1f}%  work {r['work']:5.0f} J  {('at 25 kN %.1f mm  ' % np.interp(25, [q[0] for q in r['path']], [q[1] for q in r['path']])) if r['case'].startswith('jack') else ''}{'torn at %.0f kN' % r['torn'] if r['torn'] else ''}{'' if r.get('reached', True) else ' STOPPED, load not reached'}  {r['elements']} elements"


if __name__ == "__main__":
    h = float(sys.argv[1]) if len(sys.argv) > 1 else 14.0
    jobs = [(k, c, h, 550.0, 25.0) for k in KIND if k != "steel 700, 2.5 mm" for c in CASE] + [("steel 700, 2 mm", c, h, 550.0, 40.0) for c in list(CASE)[:3]]
    jobs += [(k, c, h, 550.0, d, True) for k, d in (("steel 700, 2 mm", 25.0), ("steel 700, 2 mm", 40.0), ("steel 500, 2.5 mm", 25.0)) for c in list(CASE)[:2]]
    if len(sys.argv) > 2: jobs = jobs[-6:]
    if len(sys.argv) > 2 and sys.argv[2] == "long": jobs = [(k, c, h, 770.0, 25.0) for k in ("steel 700, 2 mm", "steel 700, 2.5 mm") for c in list(CASE)[:2]]
    elif h != 14: jobs = [("steel 700, 2 mm", c, h, 550.0, 25.0) for c in CASE]
    def safe(q):
        try: return line(run(*q)), True
        except Exception as e: return f"{q}: NO RESULT, {str(e)[-200:]!r}", None
    with ThreadPoolExecutor(4) as ex: res = [r[0] for r in ex.map(safe, jobs)]
    dens = lambda k, d: MAT[KIND[k][0]][1] * 1e12 * KIND[k][1] / 1000 * (1 + (FOOT + 2 * (d - KIND[k][1])) / PITCH)
    t = f"mesh {h:g} mm\n" + "\n".join(res) + "\n" + "\n".join(f"{k}, {d} deep: {dens(k, d):.1f} kg/m2" for k in KIND for d in (25, 40)) + "\n"; (HERE / ((f"guard-{sys.argv[2]}.txt" if len(sys.argv) > 2 else "guard.txt") if h == 14 or len(sys.argv) > 2 else f"guard-{h:g}mm.txt")).write_text(t, encoding="utf-8"); print(t)
