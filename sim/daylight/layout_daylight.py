# SPDX-License-Identifier: GPL-3.0-or-later
"""SYS-015 again, now with the furniture, the garden glass and the depth of the window openings of the real floor plans.

Run with the toolset loaded:  python sim/daylight/layout_daylight.py     (needs the weather files, see daylight.py)
Uses the method of daylight.py with the scene taken from layout/layouts.yaml. SIMULATED from ASSUMED geometry.
"""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
TIME = "--time" in sys.argv; sys.argv = [sys.argv[0], "--wall", "137"]                              # sets the inside width before daylight.py reads it
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE.parent.parent / "layout")]
import daylight as Y, check_layout as K
PLANS = [K.CHOSEN]; T = K.WALL / 1000; ROOF = 0.122; PANE = 0.88      # one garden pane, visible transmission, ASSUMED
Y.W = Y.SKYDIR / "layout"; Y.W.mkdir(parents=True, exist_ok=True); (Y.W / "sky.rad").write_text(Y.SKY)
D, H = K.W / 1000, K.H / 1000; Y.D, Y.H = D, H; Y.CASES = {}
for n in PLANS:                                                         # a rear lounge is mirrored front to back, which only swaps morning and evening sun
    p = K.C["plans"][n]; b = K.boxes(n); m = lambda q: [c / 1000 for c in q]; mir = p["lounge_end"] == "rear"
    X = lambda q: [K.L - q[1], K.L - q[0], *q[2:]] if mir else list(q); f = {"south": ("south", "y0"), "far": ("other", "yD"), "front": ("other", "x0"), "rear": ("other", "x0")}
    q = b["partition 1"]["box"]
    Y.CASES[n] = dict(win=[(*f[g[0]], *m(X(g[1:]) if f[g[0]][1] != "x0" else g[1:])) for g in p["glass"]] + [("sky", "zH", *m(X(p["skylight"])))], vine=m(X(p["vines"])), tray=m(X(p["trays"])), end=X(q)[0] / 1000,
        box={k: m(X(x["box"])) for k, x in b.items() if x["box"][5] > 0 and x.get("mode") != "night" and x["kind"] not in ("wall", "bath")})


def out(face, u0, u1, v0, v1):
    """Glass at the outer skin, and the four sides of the opening."""
    a = Y.plane(face, u0, u1, v0, v1); k = {"y0": (0, -T, 0), "yD": (0, T, 0), "x0": (-T, 0, 0), "zH": (0, 0, ROOF)}[face]; b = [tuple(c + e for c, e in zip(q, k)) for q in a]
    return b, [[a[i], a[(i + 1) % 4], b[(i + 1) % 4], b[i]] for i in range(4)]


def scene(case, group, plants):
    c = Y.CASES[case]; mats = "".join(f"void plastic {n}\n0\n0\n5 {r} {r} {r} 0 0\n" for n, r in Y.REFL.items()); E = c["end"]
    for n, tv in (("glazing", Y.TVIS), ("pane", PANE)): mats += f"void glass {n}\n0\n0\n3 " + " ".join([f"{tv * 1.0895:.4f}"] * 3) + "\n"
    col = Y.LEAF_REFL + Y.LEAF_THROUGH + Y.GAP; mats += f"void trans leaf\n0\n0\n7 {col} {col} {col} 0 0 {(Y.LEAF_THROUGH + Y.GAP) / col:.4f} {Y.GAP / (Y.GAP + Y.LEAF_THROUGH):.4f}\n"; s = ""
    for face, u, v, m in (("y0", (0, E), (0, H), "wall"), ("yD", (0, E), (0, H), "wall"), ("x0", (0, D), (0, H), "wall"), ("zH", (0, E), (0, D), "ceiling"), ("z0", (0, E), (0, D), "floor")):
        s += Y.wall(m, face, u, v, [w[2:] for w in c["win"] if w[1] == face])
    s += Y.quad("wall", "bath", [(E, 0, 0), (E, 0, H), (E, D, H), (E, D, 0)])
    for i, w in enumerate(c["win"]):
        g, sides = out(*w[1:]); s += Y.quad("glazing" if w[0] == group else "closed", f"win{i}", g) + "".join(Y.quad("wall", f"rev{i}_{j}", q) for j, q in enumerate(sides))
    a, b_, y, z0, z1 = c["vine"]; tx = c["tray"]
    for k, q in c["box"].items():
        if k.startswith("root trays"):
            top = 0.95 if plants else 0.72; s += Y.box("soil", "crop", *q[:4], q[4], top)
            if q[5] > 2: s += Y.quad("pane", "gfront", [(q[0], q[3], .72), (q[0], q[3], H), (q[1], q[3], H), (q[1], q[3], .72)])
            else: s += Y.quad("pane", "gfront", [(q[0], q[2], .72), (q[0], q[2], q[5]), (q[1], q[2], q[5]), (q[1], q[2], .72)]) + Y.quad("pane", "glid", [(q[0], q[2], q[5]), (q[1], q[2], q[5]), (q[1], q[3], q[5]), (q[0], q[3], q[5])])
        elif k == "vine cabinet":
            s += Y.box("cabinet", "vbase", *q[:4], 0, z0 - .05) + Y.quad("pane", "vfront", [(q[0], q[3], z0), (q[0], q[3], H), (q[1], q[3], H), (q[1], q[3], z0)])
        else: s += Y.box("cabinet", k.replace(" ", "_").replace(",", ""), *q)          # climate units hang from the ceiling and count here too
    if tx[2] == 0: s += Y.box("soil", "trough", a, b_, .06, .30, 1.15, 1.30)
    if plants: s += Y.quad("leaf", "vine", [(a, y, z0), (a, y, z1), (b_, y, z1), (b_, y, z0)])
    return mats, s


def sensors(case, z=0.75, step=0.2):
    c = Y.CASES[case]; P = [(x, y, z, 0, 0, 1) for x in np.arange(step / 2, c["end"], step) for y in np.arange(step / 2, D, step)
        if not any(q[0] < x < q[1] and q[2] < y < q[3] and q[5] > z + .02 for q in c["box"].values())]
    n = len(P); a, b, y, z0, z1 = c["vine"]; P += [(a + (b - a) * (i + .5) / 6, y - .01, z0 + (z1 - z0) * (j + .5) / 3, 0, -1, 0) for i in range(6) for j in range(3)]
    m = len(P); t = c["tray"]; P += [(t[0] + (t[1] - t[0]) * (i + .5) / 6, t[2] + (t[3] - t[2]) * (j + .5) / 4, .97, 0, 0, 1) for i in range(6) for j in range(4)]; return np.array(P), n, m


Y.scene, Y.sensors = scene, sensors
OPT = "-ab 7 -ad 4000 -lw 1e-4 -as 0".split(); FINE = "-ab 7 -ad 12000 -lw 2e-5 -as 0".split()
ALL = sensors                                                          # sensors are shared out over the processors


def trace(case, group, plants, opt, pick, tag):
    """Daylight coefficients of the picked sensors, traced in chunks. Same call as daylight.coeff, minus the cache."""
    import subprocess
    m, s_ = scene(case, group, plants); P = ALL(case)[0][pick]; n = f"{tag}_{group}_{int(plants)}"; (Y.W / f"{n}.mat").write_text(m); (Y.W / f"{n}.rad").write_text(s_)
    def one(q):
        t = "\n".join(" ".join(f"{v:.4f}" for v in p) for p in q) + "\n"
        r = subprocess.run(["rfluxmtx", "-I+", "-faf", *opt, "-", "sky.rad", f"{n}.mat", f"{n}.rad"], cwd=Y.W, input=t.encode(), capture_output=True)
        if r.returncode: raise RuntimeError(r.stderr.decode()[-800:])
        return Y.readmtx(r.stdout) * Y.DIRT
    return [POOL.submit(one, P[i:i + 8]) for i in range(0, len(P), 8)]


if __name__ == "__main__":
    import json, time
    G = ("south", "sky", "other"); c = PLANS[0]; POOL = ThreadPoolExecutor(8); N = len(ALL(c)[0]); t0 = time.time()
    if TIME: [f.result() for f in trace(c, "south", True, OPT, slice(0, 64), "t")]; print("64 sensors, one window group:", round(time.time() - t0, 1), "s"); sys.exit()
    F = {g: trace(c, g, True, OPT, slice(0, N), "run") for g in G}; DC = {(c, g, True): np.vstack([f.result() for f in F[g]]) for g in G}; print("traced in", round(time.time() - t0), "s")
    pick = np.arange(0, N, 12); FF = {g: trace(c, g, True, FINE, pick, "fine") for g in G}; sky = np.r_[0.2, np.ones(2305)] / np.pi
    a, b = (sum(M[g] for g in G) @ sky for M in ({g: DC[c, g, True][pick] for g in G}, {g: np.vstack([f.result() for f in FF[g]]) for g in G}))
    chk = dict(sensors_checked=len(pick), mean_change_with_3x_rays=float(b.mean() / a.mean() - 1), largest_change=float(abs(b / a - 1).max())); print(chk, round(time.time() - t0), "s")
    for g in G: DC[c, g, False] = DC[c, g, True] * np.nan
    with ThreadPoolExecutor(3) as ex: parts = list(ex.map(lambda s: Y.one_site(s, DC, G), Y.SITES))
    r = pd.DataFrame([x for p in parts for x in p[0]]).round(3); r = r[r.plants]; q = pd.DataFrame([x for p in parts for x in p[1]]).round(2)
    r.to_csv(HERE / "layout_daylight.csv", index=False); q.to_csv(HERE / "layout_crop_light.csv", index=False); (HERE / "layout_checks.json").write_text(json.dumps(chk, indent=1))
    print(r.groupby("shades")[["hours_75pct_lit", "floor_lit_half_the_time", "winter_hours_75pct_lit", "darkest_spot_median_lux"]].agg(["min", "max"]).to_string())
    print(r.groupby(["site", "turned_deg"]).hours_75pct_lit.min().to_string())
    q["season"] = np.where(q.month.isin([6, 7, 8]), "summer", np.where(q.month.isin([12, 1, 2]), "winter", "between")); print(q.groupby(["shades", "season"])[["vines_mol", "trays_mol"]].agg(["min", "max"]).round(1).to_string()); print(round(time.time() - t0), "s")
