# SPDX-License-Identifier: GPL-3.0-or-later
"""Shell model of one rail with its cross-members in CalculiX: what the open channel really sees at 3 g, with the twist that the wheels put in.

Run with the toolset loaded and py/Library/mingw-w64/bin on the path:  python chassis/rail_shell.py     writes chassis/rail_shell.txt. SIMULATED.
Half model, mirror at the centre line. The axle tube is a spring by hand formula. Bolted joints are drawn as fully joined.
"""
import json, os, re, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
from frame_loads import C, G, HERE, K, TONGUE, axle_place, blocks, lines, places, X
F = C["frame"]; S = F["sections"]; W = C["wheel"]; E = C["materials"]["aluminium"]["E"]; ES = C["materials"]["steel"]["E"]; GAP = K.C["under_floor"]["gap"]


def grid(points, h):
    """Even numbers of small steps between all the fixed points."""
    p = sorted(set(round(q, 1) for q in points)); g = [p[0]]
    for a, b in zip(p, p[1:]): n = max(1, round((b - a) / h)); g += list(np.linspace(a, b, n + 1)[1:])
    return np.array(g)


def run(h=20, floor=True, tube_I=1.2e6, plate=F["slide"]["t"], place=None, front=0.5, g=3.0, keep=None, cross_n=1, cleat=F["cleat"]["t"]):
    r = F["rail"]; c10, c5, c8 = S["C10"], S["C5"], S["C8"]; top = F["top"]; zt, zb = top - c10["tf"] / 2, top - c10["d"] + c10["tf"] / 2; y0 = r["inside"] + c10["tw"] / 2; y1 = r["inside"] + c10["b"]
    zc = top - c5["d"] + c5["tf"] / 2; bl, rm = blocks(); T = TONGUE; ax = axle_place(bl, rm, T); mt = sum(b[0] for b in bl); sm = sum(b[0] * (b[1] + b[2]) / 2 for b in bl); ax = ax if place is None else places(ax)[place]; T = mt - sm / (ax + (0.5 - front) * GAP)      # front: share of the front axle
    brk = [ax + a - W["arm"] for a in (-GAP / 2, GAP / 2)]; hl = 75; l = F["leg"]; fr = F["cross"]["front"]["x"]; cx = [q["x"] for q in F["cross"].values()]
    pl = F["slide"]["x"] if plate else []
    cl = [[x - 60, x + 60] for x in cx] + [[b - 140, b + 140] for b in brk] if cleat else []; cl = [[max(a, r["x"][0]), min(b, r["x"][1])] for a, b in cl]      # angle or plate bolted to the web at every cross-member and axle bracket
    xs = grid([*r["x"], *cx, l["x"][1], l["x"][1] - 150, *[b + s * hl for b in brk for s in (-1, 1)], *pl, *sum(cl, [])], h); ys = grid([y0, y1], h); zs = grid([zb, zc, zt], h); yl = l["y"][0] + (l["y"][1] - l["y"][0]) * (fr - l["x"][0]) / (l["x"][1] - l["x"][0]); yc = grid([0, yl, y0], 1.5 * h)
    nid, xyz, els = {}, [], {}                                         # S8R plates: corners plus mid-side nodes
    def nd(p):
        k = tuple(round(q, 1) for q in p)
        if k not in nid: nid[k] = len(xyz) + 1; xyz.append(p)
        return nid[k]
    def sheet(name, A, B, f):
        for a0, a1 in zip(A, A[1:]):
            for b0, b1 in zip(B, B[1:]):
                am, bm = (a0 + a1) / 2, (b0 + b1) / 2; els.setdefault(name, []).append([nd(f(a, b)) for a, b in ((a0, b0), (a1, b0), (a1, b1), (a0, b1), (am, b0), (a1, bm), (am, b1), (a0, bm))])
    inside = lambda a: any(p - .1 <= a <= q + .1 for p, q in cl)
    for a0, a1 in zip(xs, xs[1:]): sheet("WEBC" if inside(a0) and inside(a1) else "WEB", [a0, a1], zs, lambda a, b: (a, y0, b))
    sheet("TOP", xs, ys, lambda a, b: (a, b, zt))
    inp = [x for x in xs if pl and pl[0] - 1 <= x <= pl[1] + 1] if pl else []
    sheet("BOT", [x for x in xs if not inp or x <= inp[0]], ys, lambda a, b: (a, b, zb))
    if inp: sheet("BOTP", inp, ys, lambda a, b: (a, b, zb)); sheet("BOT", [x for x in xs if x >= inp[-1]], ys, lambda a, b: (a, b, zb))
    zw = zs[zs >= zc - .1]
    for k, q in F["cross"].items(): sheet("CWEB2" if q["n"] == 2 else "CWEB", yc, zw, lambda a, b, x=q["x"]: (x, a, b))
    # flanges of the cross-members are bars of the same area on the edges: beam elements B32R
    bars = []
    for q in F["cross"].values():
        for z in (zc, zt):
            for a0, a1 in zip(yc, yc[1:]): bars.append((q["n"], nd((q["x"], a0, z)), nd((q["x"], (a0 + a1) / 2, z)), nd((q["x"], a1, z))))
    P = np.array(xyz); foot = [[i + 1 for i in np.where((abs(P[:, 0] - b) <= hl + .1) & (abs(P[:, 2] - zb) < .1) & (P[:, 1] >= y0 - .1))[0]] for b in brk]; n0 = len(xyz)
    ref = [n0 + 1, n0 + 3]; rot = [n0 + 2, n0 + 4]; zt_ = 360.0; extra = [(b, W["y"] * 0 + 794.0, zt_) for b in brk for _ in (0, 1)]
    _, _, _ = lines(bl, []); w = np.zeros_like(X); dx = X[1] - X[0]
    for m, a, b in bl: c = np.clip(np.minimum(X + dx / 2, b) - np.maximum(X - dx / 2, a), 0, None); w += m * c / c.sum()
    un = C["loads"]["uneven_rails"]; load = {}
    tm = [i + 1 for i in np.where((abs(P[:, 2] - zt) < .1) & (abs(P[:, 1] - ys[len(ys) // 2]) < .1))[0]]; tx = P[[i - 1 for i in tm], 0]
    for x, m in zip(X, w):
        if m and x >= r["x"][0]: i = tm[np.argmin(abs(tx - x))]; load[i, 3] = load.get((i, 3), 0) - m * G * g * un / 2
    ton = sum(m for x, m in zip(X, w) if x < r["x"][0]); tx0 = sum(m * x for x, m in zip(X, w) if x < r["x"][0]) / max(ton, 1e-9); q = un / 2 * g * G; xe = l["x"][1]                 # the leg as a lever over the front cross-member
    F1 = q * (T * xe - ton * (xe - tx0)) / (xe - fr); F2 = q * (T - ton) - F1; k = nd((fr, yl, zc)); load[k, 3] = load.get((k, 3), 0) + F1; wl = [i + 1 for i in np.where((P[:, 0] <= xe + .1) & (P[:, 0] >= xe - 150.1) & (abs(P[:, 1] - y0) < .1) & (P[:, 2] <= l["top"] + .1))[0]]
    for i in wl: load[i, 3] = load.get((i, 3), 0) + F2 / len(wl)
    sym = [i + 1 for i in np.where(abs(P[:, 1]) < .1)[0]]; topn = [i + 1 for i in np.where((abs(P[:, 2] - zt) < .1) & (P[:, 1] >= y0 - .1))[0]]
    def solve(mom, name):
        t = ["*NODE, NSET=NALL"] + [f"{i + 1},{p[0]:.4f},{p[1]:.4f},{p[2]:.4f}" for i, p in enumerate(list(xyz) + extra)]; e = 0; own = {}
        for k, v in els.items():
            t.append(f"*ELEMENT, TYPE=S8R, ELSET={k}")
            for q in v: e += 1; own[e] = (k, q); t.append(f"{e}," + ",".join(map(str, q)))
        for n in (1, 2):
            t.append(f"*ELEMENT, TYPE=B32R, ELSET=BAR{n}")
            for q in bars:
                if q[0] == n: e += 1; t.append(f"{e},{q[1]},{q[2]},{q[3]}")
        t += ["*MATERIAL, NAME=AL", "*ELASTIC", f"{E},0.33"]
        for k, th in (("WEB", c10["tw"]), ("WEBC", c10["tw"] + cleat), ("TOP", c10["tf"]), ("BOT", c10["tf"]), ("BOTP", c10["tf"] + plate), ("CWEB", c5["tw"] * cross_n), ("CWEB2", 2 * c5["tw"])):
            if k in els: t += [f"*SHELL SECTION, ELSET={k}, MATERIAL=AL", f"{th}"]
        bf = c5["b"] - c5["tw"]
        for n in (1, 2): t += [f"*BEAM SECTION, ELSET=BAR{n}, MATERIAL=AL, SECTION=RECT", f"{bf * n * (cross_n if n == 1 else 1)},{c5['tf']}", "1,0,0"]
        for j in (0, 1): t += [f"*NSET, NSET=FOOT{j}"] + [",".join(map(str, foot[j][i:i + 12])) for i in range(0, len(foot[j]), 12)] + [f"*RIGID BODY, NSET=FOOT{j}, REF NODE={ref[j]}, ROT NODE={rot[j]}"]
        t += ["*BOUNDARY"] + [f"{i},2,2" for i in sym] + [f"{i},4,4" for i in sym] + [f"{i},6,6" for i in sym] + [f"{ref[j]},2,3" for j in (0, 1)] + [f"{ref[0]},1,1"]
        if floor: t += [f"{i},2,2" for i in topn]
        t += ["*STEP", "*STATIC", "*CLOAD"] + [f"{i},{a},{v:.4f}" for (i, a), v in load.items()] + [f"{rot[j]},{a},{m:.3f}" for j in (0, 1) for a, m in ((1, mom[j]), (2, mom[2 + j])) if m] + ["*NSET, NSET=REFS", ",".join(map(str, ref + rot)), "*NODE PRINT, NSET=REFS", "U,RF", "*ELSET, ELSET=RAIL", ",".join(k for k in ("WEB", "WEBC", "TOP", "BOT", "BOTP") if k in els), "*EL PRINT, ELSET=RAIL", "S", "*ELSET, ELSET=CR", "CWEB,CWEB2", "*EL PRINT, ELSET=CR", "S", "*END STEP"]
        d = Path(tempfile.mkdtemp(prefix="rail_")); (d / "m.inp").write_text("\n".join(t) + "\n"); o = subprocess.run(["ccx", "-i", "m"], cwd=d, capture_output=True, text=True, timeout=1800, env={**os.environ, "OMP_NUM_THREADS": "2"})
        if "ERROR" in o.stdout or not (d / "m.dat").exists(): raise RuntimeError(o.stdout[-1500:])
        txt = (d / "m.dat").read_text(); b = re.split(r"\n\s*\n", txt); num = lambda s: np.array([[float(v) for v in q.split()[:8]] for q in s.strip().splitlines()]); u = [num(b[i + 1]) for i, s in enumerate(b[:-1]) if "displacements" in s][0]; rf = [num(b[i + 1]) for i, s in enumerate(b[:-1]) if "forces (" in s][0]
        st = np.vstack([num(b[i + 1]) for i, s in enumerate(b[:-1]) if "stresses" in s]); u = {int(q[0]): q[1:] for q in u}; rf = {int(q[0]): q[1:] for q in rf}; return u, rf, st, own
    arm = [-W["arm"] * q * (mt - T) * s_ for s_ in (front, 1 - front)]                          # each wheel stands behind its bracket, so its push also turns the bracket
    M = [0, 0, *arm]; u, rf, st, own = solve(M, "a"); R = [rf[ref[j]][2] for j in (0, 1)]; th0 = np.array([u[rot[j]][0] for j in (0, 1)]); unit = 1e6; A = np.zeros((2, 2))
    for j in (0, 1): m = [0, 0, *arm]; m[j] = unit; v = solve(m, "b")[0]; A[:, j] = (np.array([v[rot[i]][0] for i in (0, 1)]) - th0) / unit
    kt = ES * tube_I / 800                                             # half the tube, 800 mm from its middle to the bracket
    Mw = np.array([q * (W["y"] - 794) for q in R]); M = np.linalg.solve(np.eye(2) + kt * A, Mw - kt * th0); u, rf, st, own = solve([*M, *arm], "c")
    cen = np.array([P[np.array(own[int(e)][1][:4]) - 1].mean(0) for e in st[:, 0]]); part = np.array([own[int(e)][0] for e in st[:, 0]]); s = st[:, 2:8]; vm = np.sqrt(.5 * ((s[:, 0] - s[:, 1]) ** 2 + (s[:, 1] - s[:, 2]) ** 2 + (s[:, 2] - s[:, 0]) ** 2) + 3 * (s[:, 3:] ** 2).sum(1))
    joint = np.min([abs(cen[:, 0] - x) for x in cx + [xe, xe - 150] + [b + s_ * hl for b in brk for s_ in (-1, 1)] + pl], 0); away = joint > 25; res = dict(elements=len(own), reactions=[round(q) for q in R], tube_share=[round(float(1 - a / b), 2) for a, b in zip(M, Mw)], moment_kNm=[round(q / 1e6, 2) for q in M])
    for k in ("TOP", "WEB", "WEBC", "BOT", "BOTP", "CWEB", "CWEB2"):
        z = part == k
        if z.any(): i = np.argmax(np.where(z, vm, 0)); j = np.argmax(np.where(z & away, vm, 0)) if k[0] != "C" else i; res[k] = (round(float(vm[i])), [round(float(q)) for q in cen[i]], round(float(vm[j])), [round(float(q)) for q in cen[j]])
    return res


if __name__ == "__main__":
    cases = (("floor holds the top flange, 40 mm mesh", dict(h=40)), ("the same, 20 mm mesh", dict(h=20)), ("the same, 13 mm mesh", dict(h=13)), ("floor gives no sideways hold", dict(floor=False)), ("front axle carries 60%", dict(front=.6)), ("front axle carries 40%", dict(front=.4)), ("axle tube half as stiff, front axle 60%", dict(front=.6, tube_I=6e5)), ("no slide plate", dict(plate=0)), ("no plates on the web", dict(cleat=0)), ("stiffer axle tube, 2.8e6 mm4", dict(tube_I=2.8e6)), ("no plates on the web, front axle 60%", dict(cleat=0, front=.6)), ("front axle 60%, 13 mm mesh", dict(front=.6, h=13)), ("mount at its front end", dict(place=1)), ("mount at its rear end", dict(place=2)), ("mount at its front end, front axle 60%", dict(place=1, front=.6)), ("mount at its rear end, front axle 60%", dict(place=2, front=.6)), ("mount at its rear end, front axle 40%", dict(place=2, front=.4)), ("mount at its front end, front axle 40%", dict(place=1, front=.4)), ("axle tube half as stiff, even axles", dict(tube_I=6e5)))
    with ThreadPoolExecutor(4) as ex: out = [n + "\n   " + json.dumps(r) for (n, _), r in zip(cases, ex.map(lambda c: run(**c[1]), cases))]
    print("\n".join(out)); (HERE / "rail_shell.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
