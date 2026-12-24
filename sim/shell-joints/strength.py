# SPDX-License-Identifier: GPL-3.0-or-later
"""Strength of the wall-to-floor and wall-to-roof joints: a 1 mm slice across the whole house in CalculiX, half of it, plane strain, no windows.

Run with the toolset loaded:  python sim/shell-joints/strength.py     writes strength.json. Add "hand" for the window pier only.
Foam stress peaks at sharp inside corners have no real value, so foam is judged on the mean over a 10 mm square. Glue lines are taken as perfect.
"""
import json, os, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import joints as J  # noqa: E402
from heat import lines  # noqa: E402
W, F, R = J.W, J.F, J.R; HALF = J.v("body_width") / 2; TOP = F + 2440.0 + R          # 2,440 mm clear height, layout/layouts.yaml
MAT = dict(grp=(18000., .2), xps=(12., .3), pvc=(35., .3))              # MPa. Foam taken as equal in all directions: E from the wall study's figures
TENS = dict(xps=.60 * .8, pvc=1.1)                                                      # MPa pull strength from the makers' sheets: XPS 600 kPa (TR600) less 20%, PVC H45 minimum
CRUSH = dict(xps=.30 * .8, pvc=.5); SHEAR = dict(xps=.25 * .8, pvc=.46); SKIN = 150.
SUCK, SNOW = 1.61e-3, (1915 + 98) / 1e6                                                 # N/mm2, wall study: 45 m/s wind with factor 1.3; 40 lb/ft2 plus fittings
GROW = dict(grp=14e-6, xps=70e-6, pvc=35e-6)                                             # stretch per K, ASSUMED
T_GLUED, T_ROOM, T_COLD = 21., 21., -30.
CASES = {"wind pulls outward": dict(wall=-SUCK, roof=-SUCK), "wind pushes inward": dict(wall=SUCK, roof=0), "snow": dict(roof=SNOW), "cold outside, warm inside": dict(heat=1), "side wind, no help from cross walls": dict(sway=1), "3 g on the road": dict(edge=100 * 3 * 9.81 / 1e3, floor=4.5e-3)}      # edge: 100 kg of wall, roof and what hangs on them per metre of side, ASSUMED


def slice_(kind):
    H, C = TOP, HALF; b = [(-10, C, -20, H + 10, J.OUT), *[q for q in J.floor(0, C)], *J.wall(F, H - R), (0, C, H - R, H - R + J.ID, "grp"), (0, C, H - R + J.ID, H - J.OD, "pvc"), (0, C, H - J.OD, H, "grp"), (W, C, F, H - R, J.OUT)]
    if "outside" in kind: b += [(-2, 0, -2, F + 60, "grp"), (-2, 60, -2, 0, "grp"), (-1.5, 0, H - R - 60, H + 1.5, "grp"), (-1.5, 60, H, H + 1.5, "grp")]
    if "inside" in kind: b += [(W, W + 40, F, F + 2, "grp"), (W, W + 2, F, F + 40, "grp"), (W, W + 40, H - R - 2, H - R, "grp"), (W, W + 2, H - R - 40, H - R, "grp")]
    return b


def solve(kind, case, h, fine):
    boxes = slice_(kind); xs = lines([q for b in boxes for q in b[:2]] + [HALF - 750, HALF - 839] + [W + 60, W - 60], h, fine=fine); ys = lines([q for b in boxes for q in b[2:4]] + [F + 100, TOP - R - 100, F - 60, TOP - R + 60], h, fine=fine)
    cx, cy = (xs[1:] + xs[:-1]) / 2, (ys[1:] + ys[:-1]) / 2; M = np.full((len(cx), len(cy)), "", object)
    for x0, x1, y0, y1, m in boxes: M[np.ix_((cx > x0) & (cx < x1), (cy > y0) & (cy < y1))] = "" if isinstance(m, int) else m
    ids, els, load = {}, [], CASES[case]; nid = lambda i, j: ids.setdefault((i, j), len(ids) + 1); dl = []
    for i, j in np.argwhere(M != ""):
        a, b = 2 * i, 2 * j; els.append((M[i, j], i, j, [nid(*q) for q in ((a, b), (a + 2, b), (a + 2, b + 2), (a, b + 2), (a + 1, b), (a + 2, b + 1), (a + 1, b + 2), (a, b + 1))])); e = len(els)
        if load.get("sway") and (i == 0 or M[i - 1, j] == "") and cx[i] < 1.2: dl.append((e, 4, SUCK * 2.0 / 1.3 / 2))      # whole house in a 45 m/s side wind, push and pull together 2.0/1.3 of one wall's pressure (ASSUMED); half on each wall
        if load.get("wall") and (i == 0 or M[i - 1, j] == "") and cx[i] < 1.2: dl.append((e, 4, load["wall"]))
        if (j == len(cy) - 1 or M[i, j + 1] == "") and cy[j] > TOP - 1.3:
            q = load.get("roof", 0) + (load.get("edge", 0) / W if 0 < cx[i] < W else 0)
            if q: dl.append((e, 3, q))
        if load.get("floor") and cx[i] > W and cy[j] < F + 25 and cy[j] > F - 3 and M[i, j + 1] == "": dl.append((e, 3, load["floor"]))
    X = lambda k, a: a[k // 2] if k % 2 == 0 else (a[k // 2] + a[k // 2 + 1]) / 2; P = {n: (X(i, xs), X(j, ys)) for (i, j), n in ids.items()}
    t = ["*NODE,NSET=ALL"] + [f"{n},{x:.6g},{y:.8g},0" for n, (x, y) in P.items()]
    for m in MAT:
        q = [(e, n) for e, (k, _, _, n) in enumerate(els, 1) if k == m]
        if q: t += [f"*ELEMENT,TYPE=CPE8R,ELSET={m.upper()}"] + [f"{e}," + ",".join(map(str, n)) for e, n in q] + [f"*MATERIAL,NAME=M{m.upper()}", "*ELASTIC", f"{MAT[m][0]},{MAT[m][1]}", "*EXPANSION,ZERO=0", f"{GROW[m]}", f"*SOLID SECTION,ELSET={m.upper()},MATERIAL=M{m.upper()}", "1."]
    rail = [n for n, (x, y) in P.items() if abs(y) < 1e-6 and HALF - 839.01 <= x <= HALF - 749.99]; sym = [n for n, (x, y) in P.items() if abs(x - HALF) < 1e-6]
    t += ["*BOUNDARY"] + ([f"{n},2,2" for n in sym] + [f"{n},1,2" for n in rail] if load.get("sway") else [f"{n},1,1" for n in sym] + [f"{n},2,2" for n in rail])
    if load.get("heat"):                  # temperature falls evenly through each panel, counted from the nearest outer face
        depth = lambda x, y: np.clip(min(x / W, y / F, (TOP - y) / R), 0, 1); t += ["*INITIAL CONDITIONS,TYPE=TEMPERATURE", "ALL,0"]
    t += ["*STEP", "*STATIC"]
    if load.get("heat"): t += ["*TEMPERATURE"] + [f"{n},{T_COLD + (T_ROOM - T_COLD) * depth(x, y) - T_GLUED:.5g}" for n, (x, y) in P.items()]
    if dl: t += ["*DLOAD"] + [f"{e},P{f},{q:.8g}" for e, f, q in dl]
    t += ["*NODE PRINT,NSET=ALL", "U", "*NODE PRINT,NSET=ALL,TOTALS=ONLY", "RF"]
    used = [m for m in MAT if any(k == m for k, *_ in els)]; t += [q for m in used for q in (f"*EL PRINT,ELSET={m.upper()}", "S")] + ["*END STEP"]
    d = Path(tempfile.mkdtemp(prefix="joint_")); (d / "p.inp").write_text("\n".join(t) + "\n"); ccx = shutil.which("ccx"); env = dict(os.environ, OMP_NUM_THREADS="2"); env["PATH"] = str(Path(ccx).parent.parent / "mingw-w64" / "bin") + ";" + env["PATH"]
    r = subprocess.run([ccx, "-i", "p"], cwd=d, env=env, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    if r.returncode or "ERROR" in r.stdout: raise RuntimeError(r.stdout[-1500:])
    U, S, sec = {}, {}, ""
    for l in (d / "p.dat").read_text().splitlines():
        if "displacements" in l: sec = "U"
        elif "stresses" in l: sec = "S"
        elif "forces" in l: sec = ""
        w = l.split()
        if sec == "U" and len(w) == 4 and w[0].isdigit(): U[int(w[0])] = [float(q) for q in w[1:3]]
        if sec == "S" and len(w) >= 8 and w[0].isdigit(): S.setdefault(int(w[0]), []).append([float(q) for q in w[2:8]])
    shutil.rmtree(d, ignore_errors=True); s = {e: np.mean(v, 0) for e, v in S.items()}; peak = {e: np.array(v) for e, v in S.items()}
    out = dict(elements=len(els), wall_bow_mm=max(abs(U[n][0]) for n, (x, y) in P.items() if x < 0.1 and F < y < TOP - R), roof_mm=max(abs(U[n][1]) for n in sym if P[n][1] > TOP - 5))
    for foam in ("xps", "pvc"):            # mean over 10 mm squares, stepping 5 mm
        best = dict(pull=(0, None), shear=(0, None), squeeze=(0, None)); q = [(e, xs[i], xs[i + 1], ys[j], ys[j + 1]) for e, (k, i, j, _) in enumerate(els, 1) if k == foam]
        E, x0, x1, y0, y1 = (np.array(z) for z in zip(*q)); T = np.array([s[e] for e in E]); near = lambda c: (c[0] < 560) and (c[1] < 330 or c[1] > TOP - 330)
        for gx in np.arange(5, 560, 5):
            for gy in [*np.arange(5, 330, 5), *np.arange(TOP - 330, TOP - 4, 5)]:
                a = np.clip(np.minimum(x1, gx + 5) - np.maximum(x0, gx - 5), 0, None) * np.clip(np.minimum(y1, gy + 5) - np.maximum(y0, gy - 5), 0, None)
                if a.sum() < 60: continue
                m = (a[:, None] * T).sum(0) / a.sum(); c, r_ = (m[0] + m[1]) / 2, np.hypot((m[0] - m[1]) / 2, m[3])
                if c + r_ > best["pull"][0]: best["pull"] = (float(c + r_), [float(gx), float(gy)])
                if r_ - c > best["squeeze"][0]: best["squeeze"] = (float(r_ - c), [float(gx), float(gy)])
                if r_ > best["shear"][0]: best["shear"] = (float(r_), [float(gx), float(gy)])
        out[foam] = dict(pull=best["pull"][0], pull_at=best["pull"][1], squeeze=best["squeeze"][0], squeeze_safety=CRUSH[foam] / best["squeeze"][0], shear=best["shear"][0], shear_at=best["shear"][1], pull_safety=TENS[foam] / best["pull"][0], shear_safety=SHEAR[foam] / best["shear"][0])
    g = max(((float(np.abs(peak[e][:, :2]).max()), [float(cx[i]), float(cy[j])]) for e, (k, i, j, _) in enumerate(els, 1) if k == "grp")); out["skin"] = dict(MPa=g[0], at=g[1], safety=SKIN / g[0]); out["least"] = min(out["xps"]["squeeze_safety"], out["pvc"]["squeeze_safety"], out["xps"]["pull_safety"], out["xps"]["shear_safety"], out["pvc"]["pull_safety"], out["pvc"]["shear_safety"], out["skin"]["safety"]); return out


def pier(width=120., glass=(480., 1850.), span=2440., core="xps", doubler=0.):
    """The strip of wall between the two garden windows, by hand: it carries half of each window's wind and is taken as free to turn at top and bottom, full height."""
    q = SUCK * (width + sum(glass) / 2); M = q * span ** 2 / 8; d = W; t = (J.OD + J.ID) / 2 + doubler; s = M / (d * t * width); tau = q * span / 2 / (J.WC * width); G = dict(xps=6.4, pvc=12.)[core]; E = dict(xps=9.6, pvc=45.)[core]
    wrinkle = .5 * (MAT["grp"][0] * E * G) ** (1 / 3); sag = 5 * q * span ** 4 / 384 / (MAT["grp"][0] * t * width * d ** 2 / 2) + q * span ** 2 / 8 / (G * d * width)
    return dict(core=core, doubler_mm=doubler, width_mm=width, load_N_per_mm=q, skin_MPa=s, skin_safety=min(SKIN, wrinkle) / s, core_shear_MPa=tau, core_safety=SHEAR[core] / tau, bow_mm=sag, added_kg=(2 * doubler * 1900 + (45 - 33) * J.WC * (core == "pvc")) * width * span / 1e9)


if __name__ == "__main__":
    piers = [pier(), pier(core="pvc"), pier(core="pvc", doubler=2.), pier(core="pvc", doubler=3.), pier(width=240.)]
    for q in piers: print("window pier, hand sums:", {k: round(x, 2) if isinstance(x, float) else x for k, x in q.items()})
    if "hand" in sys.argv: raise SystemExit
    KINDS = ("no angles, foam and skins glued edge to edge", "angles outside only", "angles outside and inside"); jobs = [(k, c, 40, 2.) for k in KINDS[:3] for c in CASES] + [(KINDS[2], c, 30, 1.) for c in CASES]
    with ThreadPoolExecutor(2) as ex: res = list(ex.map(lambda j: solve(*j), jobs))
    out = [dict(build=j[0], case=j[1], mesh=j[3], **r) for j, r in zip(jobs, res)]
    for r in out: print(f"{r['build']:46} | {r['case']:19} | mesh {r['mesh']} | least {r['least']:.2f} | XPS pull {r['xps']['pull']:.3f} at {r['xps']['pull_at']} ({r['xps']['pull_safety']:.1f}) shear {r['xps']['shear']:.3f} ({r['xps']['shear_safety']:.1f}) squeeze {r['xps']['squeeze']:.3f} ({r['xps']['squeeze_safety']:.1f}) | PVC pull {r['pvc']['pull']:.3f} ({r['pvc']['pull_safety']:.1f}) shear {r['pvc']['shear']:.3f} ({r['pvc']['shear_safety']:.1f}) | skin {r['skin']['MPa']:.0f} at {[round(q) for q in r['skin']['at']]} ({r['skin']['safety']:.1f}) | wall {r['wall_bow_mm']:.1f} roof {r['roof_mm']:.1f} mm")
    (HERE / "strength.json").write_text(json.dumps(dict(cases=out, window_pier=piers), indent=1, default=float) + "\n", encoding="utf-8", newline="\n")
