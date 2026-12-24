# SPDX-License-Identifier: GPL-3.0-or-later
"""Gate 1 job 1b: does daylight light the living floor with grown plants, and what light do the plants get? (SYS-015)

Run with the toolset loaded:  python sim/daylight/daylight.py
Method: Radiance daylight coefficients (rfluxmtx, 2,305 sky patches) for each window group on its own, times hourly skies
made by gendaymtx from the NASA POWER weather that reports/gate-0/budget_check.py fetched. SIMULATED from ASSUMED geometry.
Axes: x along the house from the front, y from the sun side inward, z up from the finished floor. Meters.
"""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd, pvlib

HERE = Path(__file__).resolve().parent; ROOT = HERE.parent.parent; W = ROOT / "_scratch" / "daylight"
WIDTH = float(sys.argv[sys.argv.index("--width") + 1]) if "--width" in sys.argv else 2420.0     # outside width, mm, owner choice DEC-004
WALL = float(sys.argv[sys.argv.index("--wall") + 1]) if "--wall" in sys.argv else 100.0       # wall thickness, mm; 137 is the chosen shell, run as a check
SUF = ("" if WIDTH == 2420 else f"_{WIDTH:.0f}") + ("" if WALL == 100 else f"_wall{WALL:.0f}")
D = round((WIDTH - 2 * WALL) / 1000, 3); H, BATH = 2.45, 5.3     # inside size; a closed bathroom fills x > BATH
TVIS, DIRT = 0.65, 0.92                       # glass visible transmission, dirt
REFL = dict(ceiling=0.85, wall=0.75, floor=0.40, cabinet=0.60, soil=0.10, closed=0.10)
LEAF_REFL, LEAF_THROUGH, GAP = 0.10, 0.04, 0.12   # canopy: reflected, passed by leaves, passed through gaps
LUX_PER_PPFD = 54.0                           # daylight, lux per umol/m2/s
SITES = {"Denver": (39.74, -104.99), "Minneapolis": (44.98, -93.27), "Seattle": (47.61, -122.33),
         "Phoenix": (33.45, -112.07), "Atlanta": (33.75, -84.39)}
OPT = "-ab 7 -ad 10000 -lw 1e-5 -as 0".split()

# windows: (group, face, u0, u1, v0, v1). face y0 = sun side, yD = far side, x0 = front end, zH = roof
W = W / (SUF or "base"); W.mkdir(parents=True, exist_ok=True); SKYDIR = W.parent
SKYLIGHT = ("sky", "zH", 1.90, 3.55, 1.08, min(2.29, D - 0.04)); TRAY = (2.10, round(2.10 + 1.5 / (D - 1.15), 3), 1.10, D - 0.05)    # tray stays 1.5 m2
# strip beside panels laid across the roof: from the panel edge plus frame to the wall, see sim/roof/roof_plan.py layout R6
STRIP = ("sky", "zH", 0.10, 5.20, 2.049, min(WIDTH / 1000 - 0.185, D - 0.025))
END = ("other", "x0", 0.60, 1.75, 1.00, 2.23)          # 1.41 m2
NORTH = ("other", "yD", 0.35, 1.44, 1.05, 2.05)        # 1.09 m2
CASES = {
    "A block of vines": dict(win=[("south", "y0", 0.8, 3.8, 0.80, 2.30), SKYLIGHT, END, NORTH],
        vines=[(0.8, 2.133, 0.80, 2.30)], tray=TRAY),
    "B low hedge": dict(win=[("south", "y0", 0.6, 4.35, 1.05, 2.25), SKYLIGHT, END, NORTH],
        vines=[(0.6, 4.35, 1.05, 1.583)], tray=TRAY),
    "C block of vines, roof strip": dict(win=[("south", "y0", 0.8, 3.8, 0.80, 2.30), STRIP, END, NORTH],
        vines=[(0.8, 2.133, 0.80, 2.30)], tray=(0.10, 4.10, D - 0.375, D)),
}
SHELF = (4.25, 5.25, D - 0.50, D, 0.1, 2.1)              # 4 tiers of 1.0 x 0.5 m = 2.0 m2, opaque block


def quad(mat, name, pts): return f"{mat} polygon {name}\n0\n0\n12 " + " ".join(f"{c:.4f}" for p in pts for c in p) + "\n"


def plane(face, u0, u1, v0, v1):
    if face == "y0": return [(u0, 0, v0), (u0, 0, v1), (u1, 0, v1), (u1, 0, v0)]              # normal +y, into the room
    if face == "yD": return [(u0, D, v0), (u1, D, v0), (u1, D, v1), (u0, D, v1)]              # normal -y
    if face == "x0": return [(0, u0, v0), (0, u1, v0), (0, u1, v1), (0, u0, v1)]              # normal +x
    if face == "zH": return [(u0, v0, H), (u0, v1, H), (u1, v1, H), (u1, v0, H)]              # normal -z
    if face == "z0": return [(u0, v0, 0), (u1, v0, 0), (u1, v1, 0), (u0, v1, 0)]


def wall(mat, face, u, v, holes):
    """Split one rectangle into tiles around its holes."""
    us = sorted({*u, *(h[i] for h in holes for i in (0, 1))}); vs = sorted({*v, *(h[i] for h in holes for i in (2, 3))}); s = ""
    for i in range(len(us) - 1):
        for j in range(len(vs) - 1):
            cu, cv = (us[i] + us[i + 1]) / 2, (vs[j] + vs[j + 1]) / 2
            if not any(h[0] < cu < h[1] and h[2] < cv < h[3] for h in holes):
                s += quad(mat, f"{face}_{i}_{j}", plane(face, us[i], us[i + 1], vs[j], vs[j + 1]))
    return s


def box(mat, n, x0, x1, y0, y1, z0, z1):
    r = subprocess.run(["genbox", mat, n, str(x1 - x0), str(y1 - y0), str(z1 - z0)], capture_output=True, text=True, check=True).stdout
    out = []
    for line in r.splitlines():
        t = line.split()
        if len(t) == 3 and all(c.replace(".", "").replace("-", "").replace("e", "").isdigit() for c in t):
            line = f"{float(t[0]) + x0} {float(t[1]) + y0} {float(t[2]) + z0}"
        out.append(line)
    return "\n".join(out) + "\n"


def scene(case, open_group, plants):
    c = CASES[case]; mats = ""
    for n, r in REFL.items(): mats += f"void plastic {n}\n0\n0\n5 {r} {r} {r} 0 0\n"
    tn = TVIS * 1.0895                                    # transmissivity that gives TVIS at normal incidence
    mats += f"void glass glazing\n0\n0\n3 {tn} {tn} {tn}\n"
    col = LEAF_REFL + LEAF_THROUGH + GAP; t = (LEAF_THROUGH + GAP) / col
    mats += f"void trans leaf\n0\n0\n7 {col} {col} {col} 0 0 {t:.4f} {GAP / (GAP + LEAF_THROUGH):.4f}\n"
    s = ""
    for face, u, v, m in (("y0", (0, BATH), (0, H), "wall"), ("yD", (0, BATH), (0, H), "wall"), ("x0", (0, D), (0, H), "wall"),
                          ("zH", (0, BATH), (0, D), "ceiling"), ("z0", (0, BATH), (0, D), "floor")):
        s += wall(m, face, u, v, [w[2:] for w in c["win"] if w[1] == face])
    s += quad("wall", "bath", [(BATH, 0, 0), (BATH, 0, H), (BATH, D, H), (BATH, D, 0)])
    for i, w in enumerate(c["win"]): s += quad("glazing" if w[0] == open_group else "closed", f"win{i}", plane(*w[1:]))
    s += box("cabinet", "shelf", *SHELF[:4], *SHELF[4:])
    x0, x1, y0, y1 = c["tray"]
    s += box("cabinet", "bench", x0, x1, y0, y1, 0.0, 0.50)
    if plants:
        s += box("soil", "crop", x0, x1, y0, y1, 0.50, 0.90)
        for i, (a, b, z0, z1) in enumerate(c["vines"]): s += quad("leaf", f"vine{i}", [(a, .30, z0), (a, .30, z1), (b, .30, z1), (b, .30, z0)])
    return mats, s


def sensors(case, z=0.75, step=0.25):
    c = CASES[case]; tr = c["tray"]; P = []
    for x in np.arange(step / 2, BATH, step):
        for y in np.arange(step / 2 + 0.05, D, step):
            garden = (tr[0] < x < tr[1] and tr[2] < y < tr[3]) or (SHELF[0] < x < SHELF[1] and y > SHELF[2]) or \
                     (y < 0.40 and any(a < x < b for a, b, *_ in c["vines"]))
            if not garden: P.append((x, y, z, 0, 0, 1))
    n = len(P)
    for a, b, z0, z1 in c["vines"]:
        k = max(2, round(9 * (b - a) * (z1 - z0) / 2.0))
        P += [(a + (b - a) * (i + .5) / k, .29, z0 + (z1 - z0) * (j + .5) / 3, 0, -1, 0) for i in range(k) for j in range(3)]
    m = len(P)
    P += [(tr[0] + (tr[1] - tr[0]) * (i + .5) / 5, tr[2] + (tr[3] - tr[2]) * (j + .5) / 4, .92, 0, 0, 1) for i in range(5) for j in range(4)]
    return np.array(P), n, m


SKY = """#@rfluxmtx h=u u=Y
void glow ground
0
0
4 1 1 1 0
ground source gnd
0
0
4 0 0 -1 180
#@rfluxmtx h=r4 u=Y
void glow sky
0
0
4 1 1 1 0
sky source dome
0
0
4 0 0 1 180
"""


(W / "sky.rad").write_text(SKY)          # once, before the parallel runs start


def readmtx(b):
    head, body = b.split(b"\n\n", 1); h = dict(l.split("=", 1) for l in head.decode("latin1").splitlines() if "=" in l)
    c = int(h["NCOLS"]); r = int(h.get("NROWS", len(body) // (12 * c)))     # rfluxmtx leaves NROWS out
    return np.frombuffer(body[:r * c * 12], "<f4").reshape(r, c, 3)[:, :, 1]


def coeff(case, group, plants, z=0.75, opt=OPT, tag=""):
    n = f"{list(CASES).index(case)}_{group}_{int(plants)}{tag}"; f = W / f"dc_{n}.npy"
    m, s = scene(case, group, plants); P, *_ = sensors(case, z)
    key = m + s + repr(P.tolist()) + repr(opt); kf = W / f"dc_{n}.key"
    if f.exists() and kf.exists() and kf.read_text() == key: return np.load(f)
    (W / f"{n}.mat").write_text(m); (W / f"{n}.rad").write_text(s)
    pts = "\n".join(" ".join(f"{v:.4f}" for v in p) for p in P) + "\n"
    r = subprocess.run(["rfluxmtx", "-I+", "-faf", *opt, "-", "sky.rad", f"{n}.mat", f"{n}.rad"], cwd=W, input=pts.encode(), capture_output=True)
    if r.returncode: raise RuntimeError(r.stderr.decode()[-800:])
    dc = readmtx(r.stdout) * DIRT; np.save(f, dc); kf.write_text(key); return dc


def weather(site):
    lat, lon = SITES[site]; d = pd.read_csv(ROOT / "_scratch" / "weather" / f"{site}.csv", index_col=0)
    d.index = pd.DatetimeIndex(pd.to_datetime(d.index, utc=True)); d = d.dropna()
    mid = d.index + pd.Timedelta("30min"); sp = pvlib.solarposition.get_solarposition(mid, lat, lon); sp.index = d.index
    d["alt"] = sp.elevation; d["south"] = pvlib.irradiance.get_total_irradiance(90, 180, sp.apparent_zenith, sp.azimuth, d.dni, d.ghi, d.dhi,
        albedo=0.2, model="isotropic").poa_global.fillna(0)
    d["local"] = mid + pd.Timedelta(hours=round(lon / 15)); return d[d.alt > 0]


def skies(site, d, rot=0):
    lat, lon = SITES[site]; f = SKYDIR / f"sky_{site}_{rot}.npy"
    if f.exists() and np.load(f, mmap_mode="r").shape[1] == len(d): return np.load(f)
    parts = []
    for y, q in d.groupby(d.local.dt.year):
        t = q.local; txt = f"place {site}\nlatitude {lat}\nlongitude {-lon}\ntime_zone {-round(lon / 15) * 15}\nsite_elevation 0\nweather_data_file_units 1\n"
        txt += "".join(f"{a.month} {a.day} {a.hour + a.minute / 60:.3f} {n:.0f} {h:.0f}\n" for a, n, h in zip(t, q.dni, q.dhi))
        w = W / f"{site}_{y}_{rot}.wea"; w.write_text(txt)
        r = subprocess.run(["gendaymtx", "-m", "4", "-of", "-O0", "-r", str(rot), str(w)], capture_output=True)
        m = readmtx(r.stdout); assert m.shape[1] == len(q), (site, y, m.shape, len(q)); parts.append(m)
    m = np.hstack(parts).astype("f4"); np.save(f, m); return m


def one_site(site, DC, groups):
    rows, crop = [], []
    d = weather(site); days = len(set(d.local.dt.date)); mon = d.local.dt.month.values
    shade = ((d.temp_air > 18) & (d.south > 200)).values
    for rot in ((0, 90, 180) if site in ("Denver", "Seattle") else (0,)):
        S = skies(site, d, rot)
        for c in CASES:
            P, n, m = sensors(c)
            for plants in (True, False):
                E = {g: 179 * DC[c, g, plants] @ S for g in groups}
                tot = sum(E.values()); sh = E["other"] + (E["south"] + E["sky"]) * np.where(shade, 0.25, 1.0)
                for name, e in (("open", tot), ("managed shades", sh), ("open, no skylight", tot - E["sky"]), ("managed shades, no skylight", sh - E["sky"] * np.where(shade, 0.25, 1.0)), ("open, front and far windows only", E["other"])):
                    cov = (e[:n] >= 300).mean(axis=0)                     # share of floor at 300 lux, each hour
                    med = np.median(e[:n], axis=1)
                    rows.append(dict(site=site, turned_deg=rot, layout=c, plants=plants, shades=name, hours_75pct_lit=(cov >= .75).mean(),
                        floor_lit_half_the_time=(((e[:n] >= 300).mean(axis=1)) >= .5).mean(), winter_hours_75pct_lit=(cov[np.isin(mon, (12, 1, 2))] >= .75).mean(),
                        median_lux=float(np.median(med)), darkest_spot_median_lux=float(med.min()), hours_over_3000lux_any=float(((e[:n] > 3000).mean(axis=0) > .1).mean())))
                    if plants and rot == 0 and "front" not in name:
                        for k in range(1, 13):
                            q = mon == k; dk = len(set(d.local.dt.date[q])); mol = lambda a: float(a[:, q].mean(axis=0).sum() * 3600 / LUX_PER_PPFD / 1e6 / dk)
                            crop.append(dict(site=site, layout=c, shades=name, month=k, vines_mol=mol(e[n:m]), trays_mol=mol(e[m:])))
    return rows, crop


def main():
    groups = ("south", "sky", "other"); jobs = [(c, g, p) for c in CASES for g in groups for p in (True, False)]
    with ThreadPoolExecutor(8) as ex: DC = dict(zip(jobs, ex.map(lambda j: coeff(*j), jobs)))
    with ThreadPoolExecutor(3) as ex: parts = list(ex.map(lambda x: one_site(x, DC, groups), SITES))
    rows, crop = [x for p in parts for x in p[0]], [x for p in parts for x in p[1]]
    pd.DataFrame(rows).round(3).to_csv(HERE / f"daylight_results{SUF}.csv", index=False)
    pd.DataFrame(crop).round(2).to_csv(HERE / f"crop_light{SUF}.csv", index=False)

    # ---- checks: overcast hand estimate, convergence, sensor height ----
    t = pd.DataFrame(rows); A = "A block of vines"; P, n, m = sensors(A)
    # uniform sky of 10,000 lux outdoors: average factor against the hand formula DF = T Aw theta / (A (1 - R^2))
    out = {}
    (W / "far.rad").write_text("void plastic x\n0\n0\n5 0 0 0 0 0\n" + quad("x", "far", [(90, 90, -9), (90, 91, -9), (91, 91, -9), (91, 90, -9)]))
    omega = subprocess.run(["rfluxmtx", "-I+", "-faf", "-ab", "1", "-ad", "60000", "-lw", "1e-7", "-as", "0", "-", "sky.rad", "far.rad"], cwd=W, input=b"0 0 5 0 0 1\n", capture_output=True)
    ow = readmtx(omega.stdout)[0]; out["outdoor_horizontal_from_unit_sky_should_be_pi"] = float(ow[1:].sum())
    sky1 = np.r_[0.2, np.ones(2305)]                                       # unit sky, ground 0.2 as bright
    df = sum(DC[A, g, False] for g in groups)[:n] @ sky1 / np.pi
    win = CASES[A]["win"]; area = lambda g: sum((w[3] - w[2]) * (w[5] - w[4]) for w in win if w[0] == g)
    surf = 2 * (BATH * D + BATH * H + D * H); rbar = (BATH * D * (.85 + .40) + 2 * BATH * H * .75 + 2 * D * H * .75) / surf
    aw = area("south") + area("other") + area("sky"); rbar = (rbar * surf - aw * .75 + aw * .1) / surf
    by = {g: float((DC[A, g, False][:n] @ sky1 / np.pi).mean()) for g in groups}
    # hand check without Radiance: add up window patches seen from each sensor, plus light bounced around the room evenly
    hand = dict.fromkeys(groups, 0.0); norm = {"y0": (0, 1, 0), "yD": (0, -1, 0), "x0": (1, 0, 0), "zH": (0, 0, -1)}
    for g_, face, u0, u1, v0, v1 in win:
        U, V = np.meshgrid(u0 + (u1 - u0) * (np.arange(30) + .5) / 30, v0 + (v1 - v0) * (np.arange(30) + .5) / 30); k = U.size; dA = (u1 - u0) * (v1 - v0) / k
        q = {"y0": (U, 0 * U, V), "yD": (U, 0 * U + D, V), "x0": (0 * U, U, V), "zH": (U, V, 0 * U + H)}[face]; q = np.stack([c.ravel() for c in q], 1)
        r_ = q[None] - P[:n, None, :3]; dist = np.linalg.norm(r_, axis=2); w_ = r_ / dist[..., None]
        ci = np.clip(-(w_ @ np.array(norm[face])), 0, 1); si = np.sqrt(1 - ci**2); tr_ = TVIS * 1.018 * ci * (1 + si**3) / np.maximum(ci, 1e-6) * ci
        bright = np.where(w_[..., 2] > 0, 1.0, 0.0)                         # a level sensor only sees upward
        direct = (np.minimum(tr_, TVIS) * bright * np.clip(w_[..., 2], 0, 1) * ci / dist**2).sum(1).mean() * dA / np.pi
        inflow = (1.0 if face == "zH" else 0.6) * TVIS * 0.92 * (u1 - u0) * (v1 - v0)
        hand[g_] += DIRT * (direct + inflow * rbar / (surf * (1 - rbar)))
    out.update(daylight_factor={g: dict(radiance=round(by[g], 4), hand=round(float(hand[g]), 4)) for g in groups},
               daylight_factor_total=dict(radiance=round(sum(by.values()), 4), hand=round(float(sum(hand.values())), 4)))
    fine = "-ab 9 -ad 30000 -lw 3e-6 -as 0".split()
    with ThreadPoolExecutor(6) as ex:
        F = dict(zip(groups, ex.map(lambda g: coeff(A, g, True, opt=fine, tag="_fine"), groups)))
        Z = dict(zip(groups, ex.map(lambda g: coeff(A, g, True, z=0.02, tag="_floor"), groups)))
    d = weather("Seattle"); S = skies("Seattle", d)
    for k, X in (("base", {g: DC[A, g, True] for g in groups}), ("finer rays", F), ("sensors on the floor", Z)):
        e = 179 * sum(X.values()) @ S
        out["Seattle A, " + k] = dict(hours_75pct_lit=float(((e[:n] >= 300).mean(axis=0) >= .75).mean()), mean_lux=float(e[:n].mean()), vines_lux=float(e[n:m].mean()), trays_lux=float(e[m:].mean()))
    json.dump(dict(glass_m2={c: {g: round(sum((w[3] - w[2]) * (w[5] - w[4]) for w in CASES[c]["win"] if w[0] == g), 2) for g in groups} for c in CASES},
                   sensors={c: sensors(c)[1] for c in CASES}, checks=out), open(HERE / f"checks{SUF}.json", "w"), indent=1)
    print(json.dumps(out, indent=1))
    q = t[(t.turned_deg == 0) & t.plants]
    print(q.pivot_table(index=["layout", "plants", "shades"], columns="site", values="hours_75pct_lit").round(2).to_string())
    print(t[t.plants & (t.shades == "managed shades") & t.site.isin(["Denver", "Seattle"])].pivot_table(index="layout", columns=["site", "turned_deg"], values="hours_75pct_lit").round(2).to_string())
    print(t[(t.turned_deg == 0) & t.plants & (t.shades == "open")].pivot_table(index="layout", columns="site", values="floor_lit_half_the_time").round(2).to_string())
    c = pd.DataFrame(crop); c["season"] = c.month.map(lambda k: "1 winter" if k in (12, 1, 2) else "3 summer" if k in (6, 7, 8) else "2 spring/fall")
    print(c.pivot_table(index=["layout", "shades", "season"], columns="site", values=["vines_mol", "trays_mol"]).round(1).to_string())


if __name__ == "__main__": main()
