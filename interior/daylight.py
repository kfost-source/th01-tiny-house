# SPDX-License-Identifier: GPL-3.0-or-later
"""How well does daylight light the gooseneck interiors? The method of sim/daylight/daylight.py, with the deck over the truck. SIMULATED from ASSUMED geometry.

Run with the toolset loaded:  python interior/daylight.py     needs the weather files, see sim/daylight/daylight.py. Writes daylight.csv and daylight.png.
Meters. x here runs from the nose of the deck to the rear. The bath is closed, garden grown, table up, truck left out.
"""
import subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
sys.argv = [sys.argv[0], "--wall", "137"]; HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent / "sim/daylight"), str(HERE)]
import importlib.util
_s = importlib.util.spec_from_file_location("base_daylight", HERE.parent / "sim/daylight/daylight.py"); Y = importlib.util.module_from_spec(_s); _s.loader.exec_module(Y)  # noqa: E702
import check as K  # noqa: E402
Y.W = Y.SKYDIR / "interior"; Y.W.mkdir(parents=True, exist_ok=True); (Y.W / "sky.rad").write_text(Y.SKY)
F0 = K.F0; D, H, ZD, X0 = K.W / 1000, K.H / 1000, K.D["floor"] / 1000, -F0 / 1000; T, ROOF, PANE = K.WALL / 1000, .122, .88; Y.D, Y.H = D, H
G = ("south", "sky", "other"); OPT = "-ab 7 -ad 4000 -lw 1e-4 -as 0".split(); FINE = "-ab 7 -ad 12000 -lw 2e-5 -as 0".split(); SITES = ("Denver", "Seattle"); base_plane = Y.plane
m3 = lambda q: [(q[0] - F0) / 1000, (q[1] - F0) / 1000, *[c / 1000 for c in q[2:]]]


def build(name):
    c = K.get(name); L = (c["length"] - F0) / 1000; ZD = c.get("deck_floor", K.D["floor"]) / 1000; paint = c.get("paint", {})      # paint: share of light sent back, by box or surface name
    def plane(f, u0, u1, v0, v1):
        if f == "xL": return [(L, u0, v0), (L, u0, v1), (L, u1, v1), (L, u1, v0)]
        if f == "xs": return [(X0, u0, v0), (X0, u1, v0), (X0, u1, v1), (X0, u0, v1)]
        return base_plane(f, u0, u1, v0, v1)
    Y.plane = plane; fc = dict(south=("south", "y0"), far=("other", "yD"), front=("other", "x0"), rear=("other", "xL")); win = []
    for g in c["glass"]: a, b = [(u - F0) / 1000 if g[0] in ("south", "far") else u / 1000 for u in g[1:3]]; win.append((*fc[g[0]], a, b, g[3] / 1000, g[4] / 1000))
    s = c["skylight"]; win.append(("sky", "zH", (s[0] - F0) / 1000, (s[1] - F0) / 1000, s[2] / 1000, s[3] / 1000))
    def wall(mat, f, u, v): return Y.wall(mat, f, u, v, [w[2:] for w in win if w[1] == f and u[0] <= (w[2] + w[3]) / 2 <= u[1]])
    r = "".join((wall("wall", f, (0, X0), (ZD, H)) if X0 else "") + wall("wall", f, (X0, L), (0, H)) for f in ("y0", "yD")) + wall("wall", "x0", (0, D), (ZD, H)) + (wall("wall", "xs", (0, D), (0, ZD)) if X0 else "") + wall("wall", "xL", (0, D), (0, H)) + wall("ceiling", "zH", (0, L), (0, D)) + wall("floor", "z0", (X0, L), (0, D))
    r += Y.quad("floor", "deck", [(0, 0, ZD), (X0, 0, ZD), (X0, D, ZD), (0, D, ZD)]) if X0 else ""; boxes = {}
    for k, x in c["boxes"].items():
        if x["box"][5] <= 0 or x.get("outside") or "inside" in x or x.get("later") or x.get("mode") == "road" or x["kind"] in ("bath", "rail") or k in ("garden tanks", "drinking water", "water treatment", "catch tank"): continue
        q = m3(x["box"])
        if k.startswith(("garden top", "garden rear end")): continue      # clear film; the front one is part of the pane below, which runs to the ceiling
        if k == "garden glass front":      # glass, already drawn as the pane at the trays' edge; here only its frames: 4 posts 60 wide, a rail at the top, sizes ASSUMED
            f_ = "p_front" if k in paint else "cabinet"; n_ = [q[0] + (q[1] - q[0] - .06) * i / 3 for i in range(4)]
            r += "".join(Y.box(f_, f"post{i}", a, a + .06, q[2], q[3], .72, H) for i, a in enumerate(n_)) + "".join(Y.box(f_, f"rail{i}", a + .06, n_[i + 1], q[2], q[3], q[5] - .04, q[5]) for i, a in enumerate(n_[:3])); continue
        if k == "shelf over the bath" and x.get("store"): q[5] = q[4] + .15                                     # low baskets, light passes over them
        if k == "root trays, vines above": r += Y.box("soil", "crop", *q[:4], q[4], .95) + Y.quad("pane", "gfront", [(q[0], q[3], .72), (q[0], q[3], H), (q[1], q[3], H), (q[1], q[3], .72)]); boxes[k] = q; continue
        r += Y.box("p_" + "".join(z for z in k if z.isalnum()) if k in paint else "wall" if x["kind"] == "wall" else "cabinet", "b" + "".join(z for z in k if z.isalnum()), *q); boxes[k] = q
    b = m3([*c["bath_door"], 0, 2100]); r += Y.box("wall", "bathdoor", *b); v = c["vines"]; vx = [(z - F0) / 1000 for z in v[:2]]; y, z0, z1 = [z / 1000 for z in v[2:]]
    r += Y.quad("leaf", "vine", [(vx[0], y, z0), (vx[0], y, z1), (vx[1], y, z1), (vx[1], y, z0)]); mats = "".join(f"void plastic {n}\n0\n0\n5 {q} {q} {q} 0 0\n" for n, q in (Y.REFL | {m_: paint[m_] for m_ in Y.REFL if m_ in paint} | {"p_front": paint.get("garden glass front", .6)} | {"p_" + "".join(z for z in k_ if z.isalnum()): q_ for k_, q_ in paint.items()}).items())
    for n, tv in (("glazing", Y.TVIS), ("pane", PANE)): mats += f"void glass {n}\n0\n0\n3 " + " ".join([f"{tv * 1.0895:.4f}"] * 3) + "\n"
    col = Y.LEAF_REFL + Y.LEAF_THROUGH + Y.GAP; mats += f"void trans leaf\n0\n0\n7 {col} {col} {col} 0 0 {(Y.LEAF_THROUGH + Y.GAP) / col:.4f} {Y.GAP / (Y.GAP + Y.LEAF_THROUGH):.4f}\n"; tag = name[0]; (Y.W / f"{tag}.mat").write_text(mats); off = dict(y0=(0, -T, 0), yD=(0, T, 0), x0=(-T, 0, 0), xL=(T, 0, 0), zH=(0, 0, ROOF))
    for g in G:
        t = r
        for i, w in enumerate(win):
            a = plane(*w[1:]); o = [tuple(p + e for p, e in zip(q, off[w[1]])) for q in a]; t += Y.quad("glazing" if w[0] == g else "closed", f"win{i}", o) + "".join(Y.quad("wall", f"rev{i}_{j}", [a[j], a[(j + 1) % 4], o[(j + 1) % 4], o[j]]) for j in range(4))
        (Y.W / f"{tag}_{g}.rad").write_text(t)
    back = c["bath_door"][0] > 3000 and X0 > 0; bath = [z / 1000 for z in c["bath_x"]] if "bath_x" in c else ((c["bath_door"][0] - F0) / 1000 if back else X0, L if back else (1230 - F0) / 1000); P, zone, step = [], [], .22
    for x in np.arange(step / 2, L, step):
        for y_ in np.arange(step / 2 + .04, D, step):
            deck = x < X0; z = ZD + .45 if deck else .75
            if not deck and bath[0] < x < bath[1] and (back or y_ < 1.6): continue
            if any(q[0] - .02 < x < q[1] + .02 and q[2] - .02 < y_ < q[3] + .02 and q[5] > z + .02 and q[4] < z + .02 for q in boxes.values()): continue
            P.append((x, y_, z, 0, 0, 1)); zone.append("deck" if deck else "room")
    t = m3([*c["trays"], 0, 0]); P += [(vx[0] + (vx[1] - vx[0]) * (i + .5) / 6, y - .01, z0 + (z1 - z0) * (j + .5) / 3, 0, -1, 0) for i in range(6) for j in range(3)]; zone += ["vines"] * 18
    P += [(t[0] + (t[1] - t[0]) * (i + .5) / 6, t[2] + (t[3] - t[2]) * (j + .5) / 4, .97, 0, 0, 1) for i in range(6) for j in range(4)]; zone += ["trays"] * 24; return np.array(P), np.array(zone)


def trace(pool, tag, g, P, opt):
    def one(q):
        r = subprocess.run(["rfluxmtx", "-I+", "-faf", *opt, "-", "sky.rad", f"{tag}.mat", f"{tag}_{g}.rad"], cwd=Y.W, input=("\n".join(" ".join(f"{v:.4f}" for v in p) for p in q) + "\n").encode(), capture_output=True)
        if r.returncode: raise RuntimeError(r.stderr.decode()[-800:])
        return Y.readmtx(r.stdout) * Y.DIRT
    return [pool.submit(one, P[i:i + 8]) for i in range(0, len(P), 8)]


def main(out=HERE):
    t0 = time.time(); names = list(K.C["concepts"]); S = {n: build(n) for n in names}; pool = ThreadPoolExecutor(8); print({n[0]: len(S[n][0]) for n in names}, "sensors")
    J = {(n, g): trace(pool, n[0], g, S[n][0], OPT) for n in names for g in G}; DC = {k: np.vstack([f.result() for f in v]) for k, v in J.items()}; print("traced in", round(time.time() - t0), "s")
    n = names[0]; pk = np.arange(0, len(S[n][0]), 12); sky = np.r_[.2, np.ones(2305)] / np.pi; f = sum(np.vstack([x.result() for x in trace(pool, n[0], g, S[n][0][pk], FINE)]) for g in G) @ sky; o = sum(DC[n, g][pk] for g in G) @ sky; print(f"three times the rays: mean {f.mean() / o.mean() - 1:+.1%}, worst point {abs(f / o - 1).max():.1%}")
    rows, maps = [], {}
    for site in SITES:
        d = Y.weather(site); shade = ((d.temp_air > 18) & (d.south > 200)).values; mon = d.local.dt.month.values; days = len(set(d.local.dt.date))
        for rot in (0, 90, 180):
            M = Y.skies(site, d, rot)
            for n in names:
                P, z = S[n]; e = {g: 179 * DC[n, g] @ M for g in G}; e = e["other"] + (e["south"] + e["sky"]) * np.where(shade, .25, 1.0); lit = e >= 300; q = dict(site=site, turned_deg=rot, concept=n)
                for k in ("room", "deck"):
                    s = z == k
                    if s.any(): q |= {f"{k}_hours_75pct_lit": (lit[s].mean(0) >= .75).mean(), f"{k}_winter_hours": (lit[s][:, np.isin(mon, (12, 1, 2))].mean(0) >= .75).mean(), f"{k}_darkest_median_lux": np.median(e[s], 1).min()}
                q["all_hours_75pct_lit"] = (lit[(z == "room") | (z == "deck")].mean(0) >= .75).mean()
                for k in ("vines", "trays"): q[f"{k}_mol_day"] = e[z == k].mean(0).sum() * 3600 / Y.LUX_PER_PPFD / 1e6 / days
                rows.append(q)
                if site == "Seattle" and rot == 0: maps[n] = lit.mean(1)
    r = pd.DataFrame(rows); r.round(3).to_csv(out / "daylight.csv", index=False, lineterminator="\n"); print(r.drop(columns=["site", "turned_deg"]).groupby("concept").min().round(2).T.to_string()); print(r[r.turned_deg == 0].groupby(["concept", "site"])[[k for k in ("vines_mol_day", "trays_mol_day", "room_hours_75pct_lit", "deck_hours_75pct_lit") if k in r]].mean().round(2).to_string())
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; fig, ax = plt.subplots(len(names), 1, figsize=(12, 4.3 * len(names)), squeeze=False); ax = ax[:, 0]
    for a, n in zip(ax, names):
        P, z = S[n]; s = (z == "room") | (z == "deck"); h = a.scatter(P[s, 0] * 1000 + F0, P[s, 1] * 1000, c=100 * maps[n][s], s=190, marker="s", cmap="viridis", vmin=0, vmax=100); a.plot([F0, K.get(n)["length"], K.get(n)["length"], F0, F0], [0, 0, K.W, K.W, 0], "k", lw=1.5); a.plot([0, 0], [0, K.W], "k", lw=1); a.set_aspect("equal"); a.axis("off"); a.set_title(n, loc="left", fontweight="bold"); fig.colorbar(h, ax=a, shrink=.7, label="% of daytime hours at 300 lux")
        for g in K.get(n)["glass"]: u = g[1:3]; a.plot(*((u, [0, 0]) if g[0] == "south" else (u, [K.W] * 2) if g[0] == "far" else ([F0] * 2, u) if g[0] == "front" else ([K.get(n)["length"]] * 2, u)), color="#1f7ab8", lw=6)
    fig.suptitle("Seattle, sun side to the south, shades managed. Truck at the left. Gaps are furniture, garden and bath. SIMULATED from ASSUMED sizes.", fontsize=9); fig.tight_layout(); fig.savefig(out / "daylight.png", dpi=110, facecolor="white"); print(round(time.time() - t0), "s")


if __name__ == "__main__": main()
