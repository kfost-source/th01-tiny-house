# SPDX-License-Identifier: GPL-3.0-or-later
"""CalculiX check of the sized panels. Load the toolset, then:  python sim/wall-core/panel_fe.py
Each case runs on two meshes, all runs side by side. Bulk goes to _scratch, inputs' recipe and results stay here.
strip_*  simply supported strip, against the hand formula in wall_core.py (limit 25%, brief 6.2)
roof     whole roof on four edges with an unframed 1.0 x 2.0 m skylight hole in the middle, skylight load on the hole edge
roof_framed  the same with a glass-fiber box round the hole, its two cross members running to the side walls
window, window_framed  the long wall with a big window, the same way, under wind
knee_roof_*  1000 N on 50 x 50 mm on the outside roof skin
foot     1000 N on 50 x 50 mm on the floor panel, underside held flat, against the Winkler hand formula
Peaks for the roof leave out 100 mm around the sharp hole corner; that corner needs a radius and a doubler, not designed here.
Solids C3D20R, skins one element thick, small displacement, no glue line, linear foam. Foam E and G are set separately.
"""
import json, os, re, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import wall_core as wc  # noqa: E402

WORK = Path(os.environ.get("TH01_SCRATCH", HERE.parent.parent / "_scratch")) / "wall-core"
SK = wc.SKINS["glass-epoxy"]
RIB = (3750.0, 450.0)     # MPa, a 40 mm wide glass-fiber box with 3 mm walls (E 25, G 3 GPa) smeared over its width, ASSUMED; 1.7 kg/m
CORNER = [(0, 0, 0), (2, 0, 0), (2, 2, 0), (0, 2, 0), (0, 0, 2), (2, 0, 2), (2, 2, 2), (0, 2, 2)]
MID = [(1, 0, 0), (2, 1, 0), (1, 2, 0), (0, 1, 0), (1, 0, 2), (2, 1, 2), (1, 2, 2), (0, 1, 2), (0, 0, 1), (2, 0, 1), (2, 2, 1), (0, 2, 1)]


def split(marks, h):
    out = [marks[0]]
    for a, b in zip(marks, marks[1:]):
        n = max(1, int(np.ceil((b - a) / h - 1e-9))); out += [a + (b - a) * i / n for i in range(1, n + 1)]
    return np.array(out)


def near(h):                                              # fine under the foot, coarse far away
    return np.concatenate([split([0, 25, 100], h), split([100, 400], 3 * h)[1:]])


def half(x):                                             # corner and midside coordinates on one doubled grid
    r = np.empty(2 * len(x) - 1); r[::2] = x; r[1::2] = (x[1:] + x[:-1]) / 2; return r


def write(path, xs, ys, z, foam, hole=None, press=0.0, patch=None, edge_total=0.0, support="ends", rib=0.0):
    """z layers: underside skin, foam, topside skin. Symmetry planes at x = 0 and y = 0 (mm, N, MPa)."""
    X, Y, Z = half(xs), half(ys), half(z); ids, els = {}, []
    nid = lambda t: ids.setdefault(t, len(ids) + 1)
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            cx, cy = (xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2
            if hole and cx < hole[0] and cy < hole[1]: continue
            r = rib and (hole[0] < cx < hole[0] + rib or (hole[1] < cy < hole[1] + rib and cx < hole[0]))
            for k in range(len(z) - 1):
                els.append((k + 100 * bool(r and 0 < k < len(z) - 2), cx, cy, [nid((2 * i + a, 2 * j + b, 2 * k + c)) for a, b, c in CORNER + MID]))
    top = len(z) - 2; f = foam; o = ["*NODE,NSET=ALL"]
    P = {n: (X[a], Y[b], Z[c]) for (a, b, c), n in ids.items()}
    o += [f"{n},{p[0]:.6g},{p[1]:.6g},{p[2]:.8g}" for n, p in P.items()]
    for name, test in (("BOT", lambda k: k == 0), ("CORE", lambda k: 0 < k < top), ("TOP", lambda k: k == top), ("RIB", lambda k: k > 99)):
        if name == "RIB" and not rib: continue
        o.append(f"*ELEMENT,TYPE=C3D20R,ELSET={name}")
        for e, (k, _, _, n) in enumerate(els, 1):
            if test(k): o += [f"{e}," + ",".join(map(str, n[:15])) + ",", ",".join(map(str, n[15:]))]
    E, G = f["Ec"] / 1e6, f["G"] / 1e6
    o += ["*MATERIAL,NAME=SKIN", "*ELASTIC", f"{SK['E']/1e6},0.3", "*MATERIAL,NAME=FOAM", "*ELASTIC,TYPE=ENGINEERING CONSTANTS",
          f"{E},{E},{E},0.3,0.3,0.3,{G},{G}", f"{G}"]
    if rib: o += ["*MATERIAL,NAME=RIB", "*ELASTIC,TYPE=ENGINEERING CONSTANTS", "{0},{0},{0},0.3,0.3,0.3,{1},{1}".format(*RIB), f"{RIB[1]}", "*SOLID SECTION,ELSET=RIB,MATERIAL=RIB"]
    o += ["*SOLID SECTION,ELSET=BOT,MATERIAL=SKIN", "*SOLID SECTION,ELSET=TOP,MATERIAL=SKIN", "*SOLID SECTION,ELSET=CORE,MATERIAL=FOAM"]
    o += ["*NSET,NSET=SYMX"] + [f"{n}," for n, p in P.items() if p[0] < 1e-6] 
    o += ["*NSET,NSET=SYMY"] + [f"{n}," for n, p in P.items() if p[1] < 1e-6]
    sup = {"ends": lambda p: p[0] > xs[-1] - 1e-6, "all": lambda p: p[0] > xs[-1] - 1e-6 or p[1] > ys[-1] - 1e-6,
           "under": lambda p: p[2] < 1e-6}[support]
    o += ["*NSET,NSET=SUP"] + [f"{n}," for n, p in P.items() if sup(p)]
    o += ["*BOUNDARY", "SYMX,1,1", *([] if support == "ends" else ["SYMY,2,2"]), "SUP,3,3"]
    if support == "ends": o += [f"{next(n for n, p in P.items() if max(p) < 1e-6)},2,2"]
    o += ["*STEP", "*STATIC", "*DLOAD"]
    for e, (k, cx, cy, _) in enumerate(els, 1):
        if k == top and press: o.append(f"{e},P2,{press:.8g}")
        if k == top and patch and cx < patch[0] and cy < patch[1]: o.append(f"{e},P2,{patch[2]:.8g}")
    if edge_total:                                       # quarter share of the skylight load, spread along the hole edge
        e = [n for n, p in P.items() if abs(p[2] - z[-1]) < 1e-6 and
             ((abs(p[0] - hole[0]) < 1e-6 and p[1] <= hole[1] + 1e-6) or (abs(p[1] - hole[1]) < 1e-6 and p[0] <= hole[0] + 1e-6))]
        o += ["*CLOAD"] + [f"{n},3,{-edge_total/len(e):.8g}" for n in e]
    o += ["*NODE PRINT,NSET=ALL", "U"] + [l for s in ("BOT", "CORE", "TOP") for l in (f"*EL PRINT,ELSET={s}", "S")] + ["*END STEP"]
    path.write_text("\n".join(o) + "\n"); return P, els


def solve(name, **k):
    d = WORK / name; shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
    P, els = write(d / "p.inp", **k)
    ccx = shutil.which("ccx"); env = dict(os.environ, OMP_NUM_THREADS="2")
    env["PATH"] = str(Path(ccx).parent.parent / "mingw-w64" / "bin") + ";" + env["PATH"]     # the loader leaves this out
    t = time.time(); r = subprocess.run([ccx, "-i", "p"], cwd=d, env=env, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    if r.returncode or not (d / "p.dat").exists(): raise RuntimeError(name + r.stdout[-1500:] + r.stderr[-500:])
    U, S, sec = {}, {}, None
    for l in (d / "p.dat").read_text().splitlines():
        if "displacements" in l: sec = "U"; continue
        m = re.search(r"stresses.*set (\w+)", l)
        if m: sec = m.group(1); S[sec] = []; continue
        w = l.split()
        if len(w) == 4 and sec == "U": U[int(w[0])] = [float(x) for x in w[1:]]
        elif len(w) == 8 and sec in S: S[sec].append([float(x) for x in w[2:]])
    S = {a: np.array(b) for a, b in S.items()}
    hole, top, far = k.get("hole"), len(k["z"]) - 2, {}
    for a, test in (("BOT", lambda q: q == 0), ("CORE", lambda q: 0 < q < top), ("TOP", lambda q: q == top)):
        ok = [not hole or max(abs(cx - hole[0]), abs(cy - hole[1])) > 100 for q, cx, cy, _ in els if test(q)]
        far[a] = np.repeat(ok, 8)                         # 8 stress points per element
    return dict(P=P, U=U, S=S, elements=len(els), seconds=round(time.time() - t, 1), nodes=len(P), far=far)


def measure(r):
    s = {a: b[r["far"][a]] for a, b in r["S"].items()}; c = s["CORE"]
    return dict(defl_mm=max(-u[2] for u in r["U"].values()), skin_MPa=max(abs(s["TOP"][:, :2]).max(), abs(s["BOT"][:, :2]).max()),
                skin_push_MPa=-min(s["TOP"][:, :2].min(), s["BOT"][:, :2].min()), shear_MPa=float(np.hypot(c[:, 4], c[:, 5]).max()),
                core_crush_MPa=float(-c[:, 2].min()), elements=r["elements"], nodes=r["nodes"], seconds=r["seconds"])


def cases():
    z0 = json.loads((HERE / "results.json").read_text())["options"][wc.CH]["zones"]
    live = wc.SNOW["40 psf"]; out = {}
    for zone, q, span in (("roof", live, None), ("wall", wc.WIND, wc.H)):
        z = z0[zone]; f = wc.design(wc.FOAMS[z["core"]]); tc, to, ti = z["core_mm"], z["outer_mm"], z["inner_mm"]
        span = span or wc.W - tc / 1e3
        lay = lambda n, tc=tc, to=to, ti=ti: np.array([0, *(ti + tc * i / n for i in range(n + 1)), ti + tc + to])
        hand = wc.panel(wc.FOAMS[z["core"]], SK, tc / 1e3, to / 1e3, ti / 1e3, q, q, span, 180)
        c = tc + (to + ti) / 2
        out[f"strip_{zone}"] = dict(hand=dict(defl_mm=hand["defl_mm"], skin_MPa=q * span ** 2 / 8 / (c * min(to, ti)) , shear_MPa=q * span / 2 / c / 1e3),
            mesh=lambda h, n, lay=lay, f=f, span=span, q=q: dict(xs=split([0, span * 500], h), ys=split([0, 100], 50), z=lay(n), foam=f, press=q / 1e6))
        if zone == "roof":
            qs = live + wc.ROOF_DEAD
            for name, rib in (("roof", 0), ("roof_framed", 40)): out[name] = dict(hand=None, props=dict(f, wrinkle=.5 * (SK["E"] * f["Ec"] * f["G"]) ** (1 / 3)),
                mesh=lambda h, n, lay=lay, f=f, span=span, tc=tc, rib=rib: dict(rib=rib, xs=split([0, 1000, 1040, (wc.L * 1e3 - tc) / 2], h), ys=split([0, 500, 540, span * 500], h), z=lay(n),
                    foam=f, hole=(1000, 500), press=live / 1e6, edge_total=(live + 30 * 9.81) * 2.0 / 4, support="all"), strength_factor=(qs + 12 * 9.81) / live)
        else:                                            # long wall with a 3.0 x 1.5 m window, size ASSUMED
            for name, rib in (("window", 0), ("window_framed", 40)): out[name] = dict(hand=None, props=f,
                mesh=lambda h, n, lay=lay, f=f, rib=rib: dict(rib=rib, xs=split([0, 1500, 1540, wc.L * 500], h), ys=split([0, 750, 790, wc.H * 500], h), z=lay(n),
                    foam=f, hole=(1500, 750), press=wc.WIND / 1e6, edge_total=wc.WIND * 4.5 / 4, support="all"))
    for name, core, t in (("knee_roof_PVC", wc.V, 120), ("knee_roof_XPS", wc.X, 135)):      # 1000 N on 50 x 50 mm on the outside roof skin
        g = wc.design(wc.FOAMS[core]); out[name] = dict(hand=None, props=g, mesh=lambda h, n, g=g, t=t: dict(xs=near(h), ys=near(h),
            z=np.array([0, .8, .8 + t * .4, .8 + t * .7, .8 + t * .88, .8 + t * .96, .8 + t, 2.0 + t]), foam=g, patch=(25, 25, wc.FOOT / 2500), support="under"))
    z = z0["floor"]; f = wc.design(wc.FOAMS[z["core"]]); tc, to, ti = z["core_mm"], z["outer_mm"], z["inner_mm"]
    out["foot"] = dict(hand=dict(core_crush_MPa=z["foot_use"] * f["sc"] / 1e6 / wc.FOOT_FE / wc.SF_FOOT), props=f,
        mesh=lambda h, n: dict(xs=near(h), ys=near(h), z=np.array([0, to, to + tc * .4, to + tc * .7, to + tc * .88, to + tc * .96, to + tc, to + tc + ti]) if n == 3
                               else np.concatenate([[0, to], to + tc * (1 - np.geomspace(1, .02, 9)[1:]), [to + tc, to + tc + ti]]),
                               foam=f, patch=(25, 25, wc.FOOT / 2500), support="under"))
    return out


if __name__ == "__main__":
    C = cases(); jobs = {}
    sizes = {"strip_roof": ((60, 3), (30, 5)), "strip_wall": ((60, 3), (30, 5)), "roof": ((100, 3), (60, 4)), "roof_framed": ((100, 3), (60, 4)), "window": ((100, 3), (60, 4)), "window_framed": ((100, 3), (60, 4)),
             "knee_roof_PVC": ((12.5, 3), (8.4, 3)), "knee_roof_XPS": ((12.5, 3), (8.4, 3)), "foot": ((12.5, 3), (8.4, 9))}
    with ThreadPoolExecutor(4) as pool:
        for n, c in C.items():
            for tag, a in zip(("coarse", "fine"), sizes[n]): jobs[n, tag] = pool.submit(solve, f"{n}_{tag}", **c["mesh"](*a))
        got = {k: measure(j.result()) for k, j in jobs.items()}
    res = {}
    for n, c in C.items():
        a, b = got[n, "coarse"], got[n, "fine"]
        res[n] = dict(coarse=a, fine=b, change_pct={k: round((b[k] / a[k] - 1) * 100, 1) for k in ("defl_mm", "skin_MPa", "shear_MPa", "core_crush_MPa")},
                      hand=c["hand"], fe_over_hand={k: round(b[k] / h, 3) for k, h in (c["hand"] or {}).items()},
                      design={k: float(x) for k, x in c.get("props", {}).items()}, strength_factor=c.get("strength_factor"))
        print(n, json.dumps(res[n], indent=None, default=float))
    (HERE / f"fe_results{wc.TAG}.json").write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
