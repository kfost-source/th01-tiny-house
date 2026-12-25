# SPDX-License-Identifier: GPL-3.0-or-later
"""A push from the side on the trailer's main rail beside one battery half: which layout of the cross tubes holds 100 kN? Plastic, large movements, CalculiX.
  python sim/floor-pack-road/side_push.py             all twelve runs, two at a time, writes rerun/side_push.txt
  python sim/floor-pack-road/side_push.py low         only the layouts whose name begins with that word: low or high
  python sim/floor-pack-road/side_push.py write       only writes the input files to rerun/side_push/, no solver
Needs CalculiX as guard.py does. NEVER RUN when written (2026-12-25): only the mesh and the loads were checked. Sizes ASSUMED or from the trailer thread.
x runs along the rail, y across (0 at the web's inner face, + outward to the road), z up from the rail's underside. One 12 in aluminium channel, flanges outward.
Left out on the kind side: welds, bolts, tubes that give. On the bad side: the house floor on top of the rail. Tubes and struts are firm stops in y, also against a pull."""
import re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import os
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from guard import HERE, MAT, lines, solver  # noqa: E402

HIGH, FLANGE, TF, TW, PAST = 304.8, 102.0, 11.9, 7.4, 500.0      # rail; PAST: rail that goes on beyond both cross-members
BAY, TUBES, PLATE, RAIL_Z = 1119.0, (240.0, 805.0), 600.0, 395.0      # cross-members at room x 2,533 and 3,652, tube middles 2,773 and 3,338
CROSS, STRUT = (178.0, HIGH, 51.0), (245.0, 295.0, 25.0)      # z from, z to, half width: cross-member joined to the web, strut at the rail's top
LAYOUT = {"low tubes": dict(tube=(0.0, 21.0)), "low tubes and strut": dict(tube=(0.0, 21.0), strut=True), "high tubes on the bare web": dict(tube=(163.0, 243.0)), "high tubes, two angles each": dict(tube=(163.0, 243.0), angles=True)}
PUSH = {"between, half height": (None, .5), "on a tube, half height": (TUBES[0], .5), "on a tube, 480 mm over the road": (TUBES[0], 1 - (480 - RAIL_Z) / HIGH)}      # middle of the plate, share of the lower flange
HAND = {"low tubes": "100 to 174", "low tubes and strut": "135 or more", "high tubes on the bare web": "about 70", "high tubes, two angles each": "about 210"}
STEEL = [(355, 0), (470, .10)]
TOP, ASK, MOVE, STRAIN = 250.0, 100.0, 25.0, .04      # kN at the end of the run; pass: 100 kN with less than 25 mm inward and 4% strain (torn at 8)


def deck(layout, push, h=20.0):
    """CalculiX input as text and what the test looks at."""
    q = LAYOUT[layout]; ang = q.get("angles"); t0, t1 = q["tube"]; mid, low = PUSH[push]
    if mid is None: mid = TUBES[1] / 2 if q.get("strut") else BAY / 2      # middle of the longest free length
    p0, p1 = mid - PLATE / 2, mid + PLATE / 2; cx = {-PAST, BAY + PAST, p0, p1} | {c + s * CROSS[2] for c in (0, BAY) for s in (-1, 1)} | {c + s * 30 for c in TUBES for s in (-1, 1)}
    if q.get("strut"): cx |= {TUBES[1] - STRUT[2], TUBES[1] + STRUT[2]}
    if ang: cx |= {c + s * d for c in TUBES for s in (-1, 1) for d in (36, 80)}
    clean = lambda v, e=2.0: [a for i, a in enumerate(sorted(v)) if i == 0 or a - sorted(v)[i - 1] > e]
    X = lines(clean(cx), h); Z = lines(clean({0, TF / 2, TF, t0, t1, *CROSS[:2], *STRUT[:2], HIGH - TF, HIGH - TF / 2, HIGH}), 16); Y = np.array(([-100, -80, -60, -40, -20, -6] if ang else []) + [0, TW / 2, TW, 20, 36, 52, 69, 86, FLANGE], float)
    nx, ny, nz = len(X), len(Y), len(Z); num = lambda i, j, k: 1 + i + nx * (j + ny * k); alu, st, load = [], [], {0: [], 1: []}; n = 0
    for k in range(nz - 1):
        zc = (Z[k] + Z[k + 1]) / 2; lower, upper = zc < TF, zc > HIGH - TF
        for j in range(ny - 1):
            yc = (Y[j] + Y[j + 1]) / 2; rail = 0 < yc < TW or (yc > 0 and (lower or upper))
            for i in range(nx - 1):
                xc = (X[i] + X[i + 1]) / 2; d = min(abs(xc - c) for c in TUBES); plate = bool(ang) and yc < 0 and (30 < d < 36 or (yc > -6 and 30 < d < 80))
                if not (rail or plate): continue
                n += 1; (alu if rail else st).append((n, [num(i + a, j + b, k + c) for c in (0, 1) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]))
                if j == ny - 2 and p0 < xc < p1: load[0 if lower else 1].append((n, (X[i + 1] - X[i]) * (Z[k + 1] - Z[k])))
    used = sorted({v for _, e in alu + st for v in e}); at = lambda v: (X[(v - 1) % nx], Y[((v - 1) // nx) % ny], Z[(v - 1) // (nx * ny)]); near = lambda a, b, e=.01: abs(a - b) < e
    box = lambda c, w, a, b: [v for v in used if near(at(v)[1], 0) and abs(at(v)[0] - c) <= w + .01 and a - .01 <= at(v)[2] <= b + .01]
    hold = {"CROSSA": box(0, CROSS[2], *CROSS[:2]), "CROSSB": box(BAY, CROSS[2], *CROSS[:2])}
    for name, c in zip(("TUBEA", "TUBEB"), TUBES): hold[name] = [v for v in used if -100.01 <= at(v)[1] <= -39.99 and near(abs(at(v)[0] - c), 30) and t0 - .01 <= at(v)[2] <= t1 + .01] if ang else box(c, 30, t0, t1)
    if q.get("strut"): hold["STRUT"] = box(TUBES[1], STRUT[2], *STRUT[:2])
    tip = [v for v in used if near(at(v)[1], FLANGE)]; st_ = lambda nm, v: ["*NSET, NSET=" + nm] + ["%d," % a for a in v]
    s = ["*NODE, NSET=ALL"] + ["%d, %.4f, %.4f, %.4f" % (v, *at(v)) for v in used] + ["*ELEMENT, TYPE=C3D8I, ELSET=ALU"] + ["%d, %s" % (a, ", ".join(map(str, e))) for a, e in alu]
    if st: s += ["*ELEMENT, TYPE=C3D8I, ELSET=STEEL"] + ["%d, %s" % (a, ", ".join(map(str, e))) for a, e in st]
    for nm, v in hold.items(): s += st_(nm, v)
    s += st_("TIP", tip); E, _, curve = MAT["aluminium 6061-T6"]
    s += ["*MATERIAL, NAME=A", "*ELASTIC", f"{E}, 0.3", "*PLASTIC"] + ["%g, %g" % c for c in curve] + ["*SOLID SECTION, ELSET=ALU, MATERIAL=A"]
    if st: s += ["*MATERIAL, NAME=S", "*ELASTIC", "210000, 0.3", "*PLASTIC"] + ["%g, %g" % c for c in STEEL] + ["*SOLID SECTION, ELSET=STEEL, MATERIAL=S"]
    s += ["*BOUNDARY", "CROSSA, 1, 3", "CROSSB, 2, 3"] + [f"{nm}, 2, 2" for nm in hold if not nm.startswith("CROSS")]
    s += ["*STEP, NLGEOM, INC=400", "*STATIC", "0.05, 1.0, 1e-5, 0.05", "*DLOAD"]
    for side, share in ((0, low), (1, 1 - low)): area = sum(a for _, a in load[side]); s += ["%d, P5, %.6f" % (a, share * TOP * 1000 / area) for a, _ in load[side]]
    s += ["*NODE PRINT, NSET=TIP, FREQUENCY=1", "U"] + [z for nm in hold for z in (f"*NODE PRINT, NSET={nm}, TOTALS=ONLY, FREQUENCY=1", "RF")] + ["*EL PRINT, ELSET=ALU, FREQUENCY=1", "PEEQ", "*END STEP"]
    return "\n".join(s), dict(nodes={v: at(v) for v in used}, elements=alu + st, hold=hold, load=load, low=low)


def run(layout, push):
    text, _ = deck(layout, push); ccx = solver()
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / "g.inp").write_text(text, encoding="ascii"); p = subprocess.run([ccx, "g"], cwd=tmp, capture_output=True, text=True, env={**os.environ, "OMP_NUM_THREADS": "1"}); dat = Path(tmp) / "g.dat"; text = dat.read_text() if dat.exists() else ""
    if "displacements" not in text: raise RuntimeError((p.stdout + p.stderr)[-600:])
    return read(text)


def read(text):
    """Rows of kN, largest movement inward in mm, largest plastic strain; and the last forces on the stops, kN across the rail."""
    part = re.split(r"\n\s*(displacements|equivalent plastic strain)[^\n]*time\s+([\dE+.\-]+)\s*\n", text); hist = {}
    for name, tm, body in zip(part[1::3], part[2::3], part[3::3]):
        n = 4 if name[0] == "d" else 3; rows = []
        for l in body.splitlines():
            w = l.split()
            if len(w) == n and w[0].isdigit(): rows.append([float(v) for v in w])
            elif rows and w: break
        v = np.array(rows); hist.setdefault(float(tm), {})[name] = (-v[:, 2]).max() if name[0] == "d" else v[:, 2].max()
    path = [(tm * TOP, d["displacements"], d["equivalent plastic strain"]) for tm, d in sorted(hist.items()) if len(d) == 2]
    stops = {m[1]: float(m[2].split()[1]) / 1000 for m in re.finditer(r"total force[^\n]*for set (\w+) and time[^\n]*\n\s*\n?\s*([^\n]+)", text)}
    return path, stops


def verdict(layout, push, path, stops):
    f, u, e = (np.array([0] + [p[i] for p in path], float) for i in range(3)); at = lambda goal, v: float(np.interp(goal, v, f)) if v[-1] >= goal else None; show = lambda v: f"{v:.0f} kN" if v else "not reached"
    ok = f[-1] >= ASK and np.interp(ASK, f, u) < MOVE and np.interp(ASK, f, e) < STRAIN; full = f[-1] > .999 * TOP
    return (f"{layout:29s} {push:32s} {'PASS' if ok else 'FAIL'}  at 100 kN: " + (f"{np.interp(ASK, f, u):5.1f} mm in, strain {100 * np.interp(ASK, f, e):.1f}%" if f[-1] >= ASK else "not reached") + f"; first yield {show(at(.002, e))}; {MOVE:.0f} mm at {show(at(MOVE, u))}; torn (8%) {show(at(.08, e))}; "
            + ("whole 250 kN carried" if full else f"run ended at {f[-1]:.0f} kN") + "; stops at the end, kN: " + (", ".join(f"{k} {v:.0f}" for k, v in stops.items()) or "not read") + f"; by hand {HAND[layout]}")


if __name__ == "__main__":
    word = sys.argv[1] if len(sys.argv) > 1 else ""
    if word not in ("", "low", "high", "write"): raise SystemExit("use low, high, write or nothing")
    jobs = [(a, b) for a in LAYOUT for b in PUSH if word in ("", "write") or a.startswith(word)]; out = HERE / "rerun"; out.mkdir(exist_ok=True)
    if word == "write":
        (out / "side_push").mkdir(exist_ok=True)
        for i, q in enumerate(jobs, 1): (out / "side_push" / f"{i:02d}.inp").write_text(deck(*q)[0], encoding="ascii"); print(f"{i:02d}.inp  {q[0]}, {q[1]}")
        raise SystemExit
    solver()
    def safe(q):
        try: return verdict(*q, *run(*q))
        except Exception as e: return f"{q[0]}, {q[1]}: NO RESULT, {str(e)[-300:]!r}"
    with ThreadPoolExecutor(2) as ex: res = list(ex.map(safe, jobs))
    t = "\n".join(res) + "\n"; (out / f"side_push{'-' + word if word else ''}.txt").write_text(t, encoding="utf-8"); print(t)
