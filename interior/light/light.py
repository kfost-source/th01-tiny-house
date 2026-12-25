# SPDX-License-Identifier: GPL-3.0-or-later
"""Which paler surface or open part brightens the lower room most?   python interior/light/light.py
Radiance (rtrace from pyradiance, `pip install pyradiance`) under a grey sky and a clear noon in Seattle. SIMULATED from ASSUMED shares.
It ranks changes. Hours a year above 300 lux come from layout's own run with real weather. Reads light.yaml; writes light.csv. The room over the truck is left out: its opening is a wall here."""
import copy, csv, os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, yaml

HERE = Path(__file__).resolve().parent; C = yaml.safe_load((HERE / "light.yaml").read_text(encoding="utf-8")); R = C["room"]; L, D, H = R["length"], R["width"], R["height"]
OPT = "-ab 8 -ad 20000 -lw 1e-5 -as 0 -aa 0".split(); SKIES = {"grey": "-ang 40 -c", "sunny": "3 21 12 +s -a 47.6 -o 122.3 -m 120"}      # both are scaled to 10,000 lux on open ground, so lux / 100 is the daylight factor


def binary(n):
    import pyradiance; p = Path(pyradiance.__file__).parent; os.environ["RAYPATH"] = str(p / "lib"); return str(p / "bin" / n)


def quad(m, n, q): return f"{m} polygon {n}\n0\n0\n12 " + " ".join(f"{c / 1000:.4f}" for p in q for c in p) + "\n"


def plane(f, a, b, c, d, out=0):
    return {"y0": [(a, -out, c), (a, -out, d), (b, -out, d), (b, -out, c)], "yD": [(a, D + out, c), (b, D + out, c), (b, D + out, d), (a, D + out, d)], "x0": [(-out, a, c), (-out, b, c), (-out, b, d), (-out, a, d)], "xL": [(L + out, a, c), (L + out, a, d), (L + out, b, d), (L + out, b, c)], "zH": [(a, c, H + out), (a, d, H + out), (b, d, H + out), (b, c, H + out)], "z0": [(a, c, 0), (b, c, 0), (b, d, 0), (a, d, 0)]}[f]


def side(m, f, a, b, c, d, holes):
    us, vs = sorted({a, b, *(h[i] for h in holes for i in (0, 1))}), sorted({c, d, *(h[i] for h in holes for i in (2, 3))}); s = ""
    for i in range(len(us) - 1):
        for j in range(len(vs) - 1):
            u, v = (us[i] + us[i + 1]) / 2, (vs[j] + vs[j + 1]) / 2
            if not any(h[0] < u < h[1] and h[2] < v < h[3] for h in holes): s += quad(m, f"{f}{i}_{j}", plane(f, us[i], us[i + 1], vs[j], vs[j + 1]))
    return s


def block(m, n, x0, x1, y0, y1, z0, z1):
    p = [(x, y, z) for z in (z0, z1) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]; return "".join(quad(m, f"{n}{k}", [p[i] for i in f]) for k, f in enumerate(((3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))))


def design(base=1, *changes):
    """Everything after the named changes. base 0: layout's shares, 1: Quiet oak today."""
    d = dict(s={k: v[base] for k, v in C["surfaces"].items()}, b=copy.deepcopy(C["boxes"]), w=dict(C["windows"]), p={})
    for n in changes:
        c = C["changes"][n]; d["s"].update(c.get("set", {})); d["w"].update(c.get("window", {})); d["b"].update(c.get("new", {})); d["p"].update(c.get("pass", {}))
        for k, v in c.get("size", {}).items(): d["b"][k] = [v, d["b"][k][1]]
        for k in c.get("drop", []): d["b"].pop(k)
    return d


def scene(d):
    s = "".join(f"void plastic {k.replace(' ', '_')}\n0\n0\n5 {v} {v} {v} 0 0\n" for k, v in d["s"].items()); q = C["leaf"]; col = q["sends_back"] + q["passes"] + q["gaps"]
    for n, t in (("glazing", C["glazing"]), ("pane", C["pane"])): t *= 1.0895; s += f"void glass {n}\n0\n0\n3 {t} {t} {t}\n"
    s += f"void trans leaf\n0\n0\n7 {col} {col} {col} 0 0 {(q['passes'] + q['gaps']) / col:.4f} {q['gaps'] / (q['gaps'] + q['passes']):.4f}\n"
    for k, t in d["p"].items(): s += f"void trans p{abs(hash(k))}\n0\n0\n7 .92 .92 .92 0 0 {t / .92:.4f} 0\n"
    for f, u, v, m in (("y0", L, H, "wall"), ("yD", L, H, "wall"), ("x0", D, H, "wall"), ("xL", D, H, "wall"), ("zH", L, D, "ceiling"), ("z0", L, D, "floor")): s += side(m, f, 0, u, 0, v, [w[1:] for w in d["w"].values() if w[0] == f])
    for i, w in enumerate(d["w"].values()):
        a, b = plane(*w), plane(*w, R["roof" if w[0] == "zH" else "wall"]); s += quad("glazing", f"g{i}", b) + "".join(quad("reveal", f"r{i}{j}", [a[j], a[(j + 1) % 4], b[(j + 1) % 4], b[j]]) for j in range(4))
    for i, (k, (b, m)) in enumerate(d["b"].items()): s += quad(f"p{abs(hash(k))}", f"b{i}", [(b[0], b[2], b[4]), (b[0], b[3], b[4]), (b[0], b[3], b[5]), (b[0], b[2], b[5])]) if k in d["p"] else block(m.replace(" ", "_"), f"b{i}_", *b)
    v = C["vines"]; s += quad("leaf", "vine", [(v[0], v[2], v[3]), (v[0], v[2], v[4]), (v[1], v[2], v[4]), (v[1], v[2], v[3])]); return s + quad("pane", "film", [(1600, 825, 583), (1600, 825, 1912), (3600, 825, 1912), (3600, 825, 583)])


def points():
    """Free places 750 mm above the floor, every 220 mm, outside the closed bath, the same for every change."""
    b = [q[0] for q in C["boxes"].values()]; return [(x, y, 750) for x in np.arange(110, L, 220) for y in np.arange(150, D, 220) if not (x < 1230 and y < 1640) and not any(q[0] - 20 < x < q[1] + 20 and q[2] - 20 < y < q[3] + 20 and q[4] < 770 and q[5] > 770 for q in b)]


def lux(d, sky, pts):
    with tempfile.TemporaryDirectory() as t:
        t = Path(t); g = subprocess.run([binary("gensky"), *SKIES[sky].split()], capture_output=True, text=True, check=True).stdout + "skyfunc glow gs\n0\n0\n4 1 1 1 0\ngs source sky\n0\n0\n4 0 0 1 180\nskyfunc glow gg\n0\n0\n4 1 1 1 0\ngg source gnd\n0\n0\n4 0 0 -1 180\n"
        (t / "a.rad").write_text(g + scene(d)); (t / "a.oct").write_bytes(subprocess.run([binary("oconv"), str(t / "a.rad")], capture_output=True, check=True).stdout)
        o = subprocess.run([binary("rtrace"), "-h", "-I", *OPT, str(t / "a.oct")], input="\n".join(f"{x / 1000:.4f} {y / 1000:.4f} {z / 1000:.4f} 0 0 1" for x, y, z in [*pts, (2000, 1000, 9000)]), capture_output=True, text=True, check=True).stdout
    e = np.array([[float(c) for c in r.split()] for r in o.splitlines()]) @ [47.4, 119.9, 11.7]; return 1e4 * e[:-1] / e[-1] * C["dirt"]      # the last place stands above the roof


def main(names=None):
    P = points(); b = C["base"]; jobs = {"layout's shares, plan 3": design(0), "layout's shares, plan 3, skylight 2.00": design(0, "1.74 m2 skylight to 2.00"), "Quiet oak, plan 3": design(1), "Quiet oak today": design(1, *b)}; jobs |= {n: design(1, *b, n) for n in C["changes"] if n not in b}
    for n, k in C.get("sets", {}).items(): jobs[n] = design(1, *b, *k)
    with ThreadPoolExecutor(4) as ex: E = {n: ex.map(lambda s, d=d: lux(d, s, P), list(SKIES)) for n, d in jobs.items()}; E = {n: list(v) for n, v in E.items()}
    base = E["Quiet oak today"]; rows = []
    for n, (g, s) in E.items():
        q = [np.percentile(g, 25), np.median(g), g.mean(), np.percentile(s, 25)]; b = [np.percentile(base[0], 25), np.median(base[0]), base[0].mean(), np.percentile(base[1], 25)]
        rows.append([n, *(round(x / 100, 2) for x in q[:3]), *(round(100 * (x / y - 1), 1) for x, y in zip(q, b))])
    with open(HERE / "light.csv", "w", newline="", encoding="utf-8") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(["change", "daylight_factor_that_three_quarters_reach_pct", "median_pct", "mean_pct", "three_quarters_gain_pct", "median_gain_pct", "mean_gain_pct", "sunny_noon_three_quarters_gain_pct"]); w.writerows(rows)
    print(len(P), "places"); [print(f"{r[0]:38}", *r[1:]) for r in rows]


if __name__ == "__main__": main()
