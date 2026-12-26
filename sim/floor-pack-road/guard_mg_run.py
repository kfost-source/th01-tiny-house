# SPDX-License-Identifier: GPL-3.0-or-later
"""Slow push on the whole guard under the two MG batteries, plastic, large movements, CalculiX. Run on the project's computer 2026-12-25: 22 of 26 pass (rerun/guard_mg.txt). Version 3: guard_mg3_run.py.
  python sim/floor-pack-road/guard_mg_run.py            all runs of both thicknesses, two at a time, writes rerun/guard_mg.txt
  python sim/floor-pack-road/guard_mg_run.py 2.5        only the guard of that sheet: 2.5 (chosen) or 2
  python sim/floor-pack-road/guard_mg_run.py write      only writes the input files to rerun/guard_mg/, no solver
Needs CalculiX as guard.py does. Sizes from guard_mg.py, fused at the welds; drain holes and the bolts' play are left out.
The sleeves stand on springs up and down and give way across, the soft end of what M10 sleeves do. "held": they hold across too, the stiff end. A lost sleeve: its block beside it carries instead, and may not pull.
"soft": steel beside every weld at 0.9 of its strength."""
import os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from guard import HERE, solver  # noqa: E402
from guard_mg import BEARER, CHOSEN, HIGH, LONG, PULL, SLEEVES, WAYS, WELD, WIDE  # noqa: E402

CURVE, BREAK = [(700, 0), (770, .05), (800, .12)], .12
GUARD = {"2.5": CHOSEN, "2": WAYS["4 closer runners, 2 mm"]}
FLATS = [(18.5, 23.5), (49.5, 54.5), (673., 678.), (704., 709.)]      # flat steel across, a pair at each row of sleeves, closed below by a strip with a hole under every bolt
UNDER = [(54.5, 94.5), (343.5, 383.5), (542.5, 582.5), (831.5, 871.5)]      # the cradles' bearers in y, x 135 to 645
LOCAL = 30., 27.          # half length and half width of the box with small cells, mm
OVER_REAR, OVER = 18., 34.      # air to the bolt heads under the rear cradle plates and to the batteries
SPRING = [300.] * 4 + [75.] * 4      # kN/mm up and down of each front leg and rear strip, ASSUMED (reader's rough sum for the rear ones)


def cases(w):
    """name: x, y, side of the push, kN, share of it to the rear, lost sleeves, held across, soft beside the welds. Runner 1 is the hand sums' worst line."""
    y = [463 + (i - (w["n"] - 1) / 2) * w["pitch"] for i in range(w["n"])]; r = y[1]; g = (y[2] + y[3]) / 2; no = ()
    return {"jack, painted middle": (352, 463, 80, 45, 0, no, False, False), "jack, painted middle, held": (352, 463, 80, 45, 0, no, True, False), "jack at the worst place": (390, r, 50, 45, 0, no, False, False), "jack at the worst place, soft": (390, r, 50, 45, 0, no, False, True),
            "jack between two runners": (390, g, 50, 45, 0, no, False, False), "jack near the rear end": (600, y[4], 50, 45, 0, no, False, False), "jack at the free side": (352, 63, 50, 31, 0, no, False, False), "sliding over a curb": (352, g, 150, 30, .5, no, False, False),
            "stone 30 mm between two runners": (352, g, 30, 40, 0, no, False, False), "stone 30 mm between two runners, soft": (352, g, 30, 40, 0, no, False, True), "stone 30 mm on a runner, soft": (352, y[2], 30, 40, 0, no, False, True),
            "jack, painted middle, both inner rear sleeves lost": (352, 463, 80, 45, 0, (5, 6), False, False), "jack at the worst place, sleeve 1 lost": (390, r, 50, 45, 0, (1,), False, False)}


def cells(cuts, h, extra=()):
    cuts = sorted(cuts); cuts = cuts + [q for q in extra if cuts[0] < q < cuts[-1] and min(abs(q - c) for c in cuts) > 1.]; v = []
    for q in sorted(cuts):
        if not v or q - v[-1] > .6: v.append(q)
    return np.array([v[0], *[q for a, b in zip(v, v[1:]) for q in np.linspace(a, b, max(1, int(np.ceil((b - a) / h - .01))) + 1)[1:]]])


def hold_at(i, lost):
    x, y = SLEEVES[i]; s = [1, 1, 1, 1, 1, -1, 1, -1][i]      # block 23 mm beside the sleeve, over the same cradle plate: front plates have the sleeve in their middle, rear ones at one end
    return x, y + (s * 23 if i in lost else 0)


def deck(w, case, h=None, C=None, sup=None, off=(), fine=False):
    """C: other cases than cases(w). sup: other supports, each (x from, to, y from, to, kN/mm). off: supports that have let go. fine: cells of 3.5 mm round the push, or of this size; (size, least, n, k): no cell there wider than size, at least so many cells between any two edges of the drawing, n layers through the top sheet and k through the runners' feet instead of 2, and 25 instead of 14 mm for the cells far off. A fifth entry, True: these small cells only in a box round the push, coarse cells everywhere else, tied together by tie(). "strips" as fifth entry: the very same cells in the box, their lines led on across the whole guard, so without a tie. Two numbers there: half length and half width of the box instead of LOCAL. A sixth entry: the coarse cells outside get as many layers as those in the box. w["top"]: thickness of the top sheet where it differs."""
    local = isinstance(fine, tuple) and len(fine) > 4; fine_box = local and fine[4] != "strips"; reach = fine[4] if local and isinstance(fine[4], tuple) else LOCAL; fine_ = fine; most, least, lay, foot = fine[:4] if isinstance(fine, tuple) else (None, 1, 2, 2); h = h or (25. if most else 14.); fine = False if most else fine; tt = w.get("top", w["t"])
    px, py, side, kN, along, lost, held, soft = (C or cases(w))[case]; t, f = w["t"], w["foot"]; gap = w["pitch"] - f; sx, sy, every = w["slot"]; ys = [463 + (i - (w["n"] - 1) / 2) * w["pitch"] for i in range(w["n"])]
    step = 3.5 if fine is True else fine; pads = [hold_at(i, lost) for i in range(8)]; spring = [q[4] for q in sup] if sup else SPRING; area = [q[:4] for q in sup] if sup else [(x - 9, x + 9, y - 9, y + 9) for x, y in pads]; near_x, near_y = (set(np.linspace(px - 35, px + 35, 2 * round(35 / step) + 1)), set(np.linspace(py - 24.5, py + 24.5, 2 * round(24.5 / step) + 1))) if fine else (set(), set()); slots = [(a, a + sx) for a in np.arange(65, 655, every)]; mids = [(a + b) / 2 for a, b in zip(ys, ys[1:])]
    X = cells({0, LONG, px - side / 2, px + side / 2} | {q for s in FLATS + slots for q in s} | {x + s * 9 for x, _ in SLEEVES for s in (-1, 1)} | {q for a in area for q in a[:2]}, h, near_x)
    Y = cells({0, 4, WIDE - 4, WIDE, py - side / 2, py + side / 2} | {c + s * q for c in ys for s in (-1, 1) for q in (f / 2, f / 2 - t)} | {c + s * sy / 2 for c in mids for s in (-1, 1)} | {q for a in area for q in a[2:]}, h, near_y)
    if local: X, Y = (cells([*v, p - e, p + e], 1e9) for v, p, e in ((X, px, reach[0]), (Y, py, reach[1])))
    coarse = X, Y; box = [sorted(min(v, key=lambda q: abs(q - p - q_)) for q_ in (-e, e)) for v, p, e in ((X, px, reach[0]), (Y, py, reach[1]))]
    if most: X, Y = (np.concatenate([[v[0]], *[np.linspace(a, b, max(int(np.ceil((b - a) / most - .01)), least if b - a > .99 else 1) + 1)[1:] if (c[0] < (a + b) / 2 < c[1] if local else abs((a + b) / 2 - p) < r) else [b] for a, b in zip(v, v[1:])]]) for v, p, r, c in ((X, px, 24, box[0]), (Y, py, 24.5, box[1])))
    level = lambda foot, lay: np.array([*np.linspace(0, t, foot + 1), *np.linspace(t, HIGH - tt, 5)[1:], *np.linspace(HIGH - tt, HIGH, lay + 1)[1:]]); Z = level(foot, lay); nx, ny, nz = len(X), len(Y), len(Z); num = lambda i, j, k: 1 + i + nx * (j + ny * k); el, push, weak = [], [], []
    def fill(U, V, W, want):
        """Elements of the grid U x V x W whose middle `want` asks for, numbered as in the grid X x Y x Z, which holds every line of the other."""
        at_x, at_y, at_z = (np.searchsorted(big, v - 1e-6) for big, v in ((X, U), (Y, V), (Z, W)))
        for k in range(len(W) - 1):
            zc = (W[k] + W[k + 1]) / 2; top, low = zc > HIGH - tt, zc < t
            for j in range(len(V) - 1):
                yc = (V[j] + V[j + 1]) / 2; d = min(abs(yc - c) for c in ys); rim = yc < 4 or yc > WIDE - 4; slotted = min(abs(yc - c) for c in mids) < sy / 2
                for i in range(len(U) - 1):
                    xc = (U[i] + U[i + 1]) / 2
                    if not want(xc, yc): continue
                    flat = any(a < xc < b for a, b in FLATS); row = 23 < xc < 50 or 678 < xc < 704; over = [p for p in SLEEVES if abs(xc - p[0]) < 12 and abs(yc - p[1]) < 20]
                    if top: here = not (slotted and any(a < xc < b for a, b in slots))
                    elif flat: here = True
                    elif row: here = rim or (low and not [p for p in SLEEVES if abs(xc - p[0]) < 12 and abs(yc - p[1]) < 10]) or (bool(over) and zc > HIGH - tt - 7)      # strip below, thick washer above
                    else: here = (rim and 19 < xc < 708) or (54 < xc < 673 and ((low and d < f / 2) or (not low and f / 2 - t < d < f / 2)))
                    if not here: continue
                    el.append([int(num(at_x[i + a], at_y[j + b], at_z[k + c])) for c in (0, 1) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))])
                    if soft and (top or low) and -t - .1 < d - f / 2 < 8: weak.append(len(el))
                    if abs(xc - px) < side / 2 and abs(yc - py) < side / 2 and ((k == 0) or (top and W[k] < HIGH - tt + 1e-6 and d > f / 2 and side <= gap and not along)): push.append((len(el), (U[i + 1] - U[i]) * (V[j + 1] - V[j])))
    inside = lambda x, y: box[0][0] < x < box[0][1] and box[1][0] < y < box[1][1]
    if local and fine_box: fill(*coarse, level(foot, lay) if len(fine_) > 5 else level(2, 2), lambda x, y: not inside(x, y)); rough = len(el); fill(X, Y, Z, inside)
    else: fill(X, Y, Z, lambda x, y: True)
    used = sorted({q for e in el for q in e}); at = lambda q: (X[(q - 1) % nx], Y[((q - 1) // nx) % ny], Z[(q - 1) // (nx * ny)]); load = kN * 1000.; p = load / sum(a for _, a in push); top = [q for q in used if abs(at(q)[2] - HIGH) < 1e-6]
    hold = [[q for q in top if a - .1 < at(q)[0] < b + .1 and c - .1 < at(q)[1] < d + .1] for a, b, c, d in area]; st = lambda n, v: [f"*NSET,NSET={n}"] + [f"{q}," for q in v]; hit = sorted({q for n, _ in push for q in el[n - 1][:4]})
    s = ["*NODE,NSET=ALL"] + ["%d,%.4f,%.4f,%.4f" % (q, *at(q)) for q in used] + ["*ELEMENT,TYPE=C3D8I,ELSET=E"] + ["%d,%s" % (i + 1, ",".join(map(str, e))) for i, e in enumerate(el)] + st("TOPF", top) + [q for i, v in enumerate(hold) for q in st(f"P{i}", v)]
    s += [q for name, part, f_ in (("M", sorted(set(range(1, len(el) + 1)) - set(weak)), 1.), ("W", weak, WELD)) if part for q in [f"*ELSET,ELSET={name}"] + [f"{e}," for e in part] + [f"*MATERIAL,NAME={name}", "*ELASTIC", "210000,.3", "*PLASTIC"] + ["%g,%g" % (c * f_, e) for c, e in CURVE] + [f"*SOLID SECTION,ELSET={name},MATERIAL={name}"]]
    ties = tie(el, rough, at) if fine_box else {}; assert not ties.keys() & {q for v in hold for q in v}; s += equations(ties); n = len(el)
    for i, v in enumerate(hold):
        if i in off: continue
        s += [f"*ELEMENT,TYPE=SPRING1,ELSET=S{i}"] + [f"{n + j + 1},{q}" for j, q in enumerate(v)] + [f"*SPRING,ELSET=S{i}", "3", f"{spring[i] * 1000 / len(v):.3f}"]; n += len(v)
    s += ["*BOUNDARY"] + ([f"P{i},1,2" for i in range(8)] if held else ["P0,1,2", "P3,1,1"])
    s += ["*STEP,NLGEOM,INC=300", "*STATIC", ".1,1.,1e-5,.2", "*DLOAD"] + ["%d,P1,%.5f" % (n, p) for n, _ in push] + (["*CLOAD"] + ["%d,1,%.4f" % (q, along * load / len(hit)) for q in hit] if along else [])
    s += ["*NODE PRINT,NSET=TOPF,FREQUENCY=1", "U"] + [q for i in range(8) for q in (f"*NODE PRINT,NSET=P{i},TOTALS=ONLY,FREQUENCY=1", "RF")] + ["*EL PRINT,ELSET=E,FREQUENCY=1", "PEEQ", "*END STEP"]
    return "\n".join(s), dict(at={q: at(q) for q in used}, elements=el, push=push, pressure=p, hold=hold, top=top, ties=ties, box=box if local else None)


def tie(el, rough, at):
    """Where small cells meet coarse ones, the corners in between move with the coarse face they lie on: {node: {coarse node: share}}. el: first `rough` coarse elements, then small ones, which hold every coarse node of the border."""
    big = {q for e in el[:rough] for q in e}; new = sorted({q for e in el[rough:] for q in e} - big); a, b = (np.array([at(e[c]) for e in el[:rough]]) for c in (0, 6)); out = {}
    small = np.array([at(q) for q in new]); lo, hi = small.min(0), small.max(0); near = np.nonzero(((a <= hi + 1e-6) & (b >= lo - 1e-6)).all(1))[0]          # coarse elements that touch the box
    for q, p in zip(new, small):
        i = next((i for i in near if (a[i] - 1e-6 <= p).all() and (p <= b[i] + 1e-6).all()), None)
        if i is None: continue          # inside the box or at a free face
        u = np.clip((p - a[i]) / (b[i] - a[i]), 0, 1); share = {el[i][4 * c + n]: (u[0] if x else 1 - u[0]) * (u[1] if y else 1 - u[1]) * (u[2] if c else 1 - u[2]) for c in (0, 1) for n, (x, y) in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))}; out[q] = {n: float(v) for n, v in share.items() if v > 1e-9}
    return out


def equations(ties):
    """The ties as linear equations for the solver, the tied node first."""
    s = []
    for q, share in ties.items():
        for d in (1, 2, 3): t = [f"{q},{d},-1."] + [f"{n},{d},{v:.12g}" for n, v in share.items()]; s += ["*EQUATION", str(len(t))] + [",".join(t[i:i + 4]) for i in range(0, len(t), 4)]
    return s


def read(text, at, hold, spring=SPRING):
    """Per step time: highest movement under a bearer, near the rear plates, anywhere; largest strain; push of the sleeves up in kN (minus: the bolt pulls), from the springs; hold across."""
    part = re.split(r"\n\s*(displacements|equivalent plastic strain|total force)[^\n]*?(?:set (\w+) and )?time\s+([\dE+.\-]+)\s*\n", text); H = {}
    for kind, name, tm, body in zip(part[1::4], part[2::4], part[3::4], part[4::4]):
        r = np.array([v for v in (l.split() for l in body.splitlines()) if len(v) in (3, 4) and re.match(r"[-\d]", v[0])], float); q = H.setdefault(float(tm), {})
        if kind[0] == "t": q["across " + name] = float(np.hypot(*r[0][:2])) / 1000
        elif kind[0] == "e": q["strain"] = r[:, 2].max()
        else:
            z = dict(zip(r[:, 0].astype(int), r[:, 3])); q |= {f"P{i}": spring[i] * float(np.mean([z[v] for v in part])) for i, part in enumerate(hold)}
            xy = [at[int(v)] for v in r[:, 0]]; low = [u for u, p in zip(r[:, 3], xy) if 135 <= p[0] <= 645 and any(a <= p[1] <= b for a, b in UNDER)]; back = [u for u, p in zip(r[:, 3], xy) if p[0] > 645]
            q |= {"bearer": max(low, default=0.), "rear": max(back, default=0.), "up": r[:, 3].max()}
    return dict(sorted(H.items()))


def verdict(sheet, w, case, H):
    kN, lost = cases(w)[case][3], cases(w)[case][5]; tm = list(H); last = H[tm[-1]]; torn = next((x * kN for x in tm if H[x]["strain"] > BREAK), None); full = tm[-1] > .999; hard = {k: v for k, v in last.items() if k[0] == "P"}; across = max(v for k, v in last.items() if k[:6] == "across"); pull = -min(hard.values()); strip = max(v for k, v in hard.items() if k in ("P4", "P5", "P6", "P7")); why = [] if full else ["load not reached"]
    why += [f"torn at {torn:.0f} kN"] if torn else []; why += [f"{n}: {last[k]:.1f} of {lim:g} mm" for k, lim, n in (("bearer", BEARER, "touches a cradle"), ("rear", OVER_REAR, "touches a rear plate"), ("up", OVER, "touches a battery")) if last[k] >= lim]
    why += [f"a bolt pulls {pull:.0f} of {PULL:g} kN"] if pull > PULL else []; why += [f"block {i} would have to pull {-last[f'P{i}']:.1f} kN" for i in lost if last[f"P{i}"] < -.5]
    return f"{sheet} mm, {case}, {kN} kN: {'FAIL, ' + '; '.join(why) if why else 'PASS'}; reached {tm[-1] * kN:.1f} kN; up {last['up']:.1f} mm, under the cradles {last['bearer']:.1f}; strain {100 * last['strain']:.1f}% of 12; hardest sleeve {max(hard.values()):.1f} kN, largest pull {max(pull, 0):.1f}, across {across:.1f}; hardest rear strip {strip:.1f} of 29" + (" TOO MUCH FOR ONE STRIP" if strip > 29 else "")


def run(sheet, case):
    w = GUARD[sheet]; text, m = deck(w, case); ccx = solver()
    with tempfile.TemporaryDirectory() as d: (Path(d) / "g.inp").write_text(text, encoding="ascii"); q = subprocess.run([ccx, "g"], cwd=d, capture_output=True, text=True, env={**os.environ, "OMP_NUM_THREADS": "1"}); f = Path(d) / "g.dat"; out = f.read_text() if f.exists() else ""
    if "displacements" not in out: raise RuntimeError((q.stdout + q.stderr)[-400:])
    return verdict(sheet, w, case, read(out, m["at"], m["hold"]))


if __name__ == "__main__":
    word = sys.argv[1] if len(sys.argv) > 1 else ""
    if word not in ("", "write", *GUARD): raise SystemExit("use 2.5, 2, write or nothing")
    jobs = [(s, c) for s in GUARD if word in ("", "write", s) for c in cases(GUARD[s])]; out = HERE / "rerun"; out.mkdir(exist_ok=True)
    if word == "write":
        (out / "guard_mg").mkdir(exist_ok=True)
        for i, (s, c) in enumerate(jobs, 1): (out / "guard_mg" / f"{i:02d}.inp").write_text(deck(GUARD[s], c)[0], encoding="ascii"); print(f"{i:02d}.inp  {s} mm, {c}")
        raise SystemExit
    solver(); name = out / f"guard_mg{'-' + word if word else ''}.txt"; name.write_text("")
    def safe(q):
        try: r = run(*q)
        except Exception as e: r = f"{q[0]} mm, {q[1]}: NO RESULT, {str(e)[-300:]!r}"
        with name.open("a", encoding="utf-8") as f: f.write(r + "\n")
        print(r, flush=True)
    with ThreadPoolExecutor(2) as ex: list(ex.map(safe, jobs))
