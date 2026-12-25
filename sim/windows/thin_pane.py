# SPDX-License-Identifier: GPL-3.0-or-later
"""Garden window: the thin middle pane, and the window after its seal has failed. Each by two plate methods: plate.py (sums of shapes) and plate_grid.py (grid of points).
python sim/windows/thin_pane.py            writes thin-pane.md
python sim/windows/thin_pane.py --check    says whether thin-pane.md is up to date"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
import plate, side_wind as S, windows as W
from plate_grid import Grid
from scipy.optimize import least_squares
OUT = Path(__file__).with_name("thin-pane.md"); P = W.PICK["garden"]; G = W.C["glass"][P[2]]; A, B = (v / 1e3 for v in W.pane(P)); HALF = (G["gap"]) / 2e3; SEALED = W.C["height"]["factory"]
OUTER, THIN = G["outer"][0], G["thin"]; INNER = {"loose": (G["inner"][0], 2), "glued stiff": (sum(G["inner"]), 1)}; LOAD = {True: np.geomspace(.3, 350, 36), False: np.geomspace(20, 14000, 36)}; PLAIN = 23.3      # MPa, plain glass for a short gust, ASTM E1300, from memory
WEATHER = [("sea level, -10 °C", 0, -30, -10), ("sea level, -30 °C", 0, -50, -30), ("sea level, mild", 0, 0, 20), ("2,600 m, 10 °C, strong sun", 2600, 40, 10)]
WIND = [("no wind", 0), ("road", 1.17), ("truck a lane apart", 1.52), ("truck very close", 1.80), ("storm on the window", -1.01), ("the same, a window open", -1.45)]


def shapes(t):
    p = plate.Plate(A, B, t / 1e3); out = [(0, 0, 0, 0)]
    for q in LOAD[t == THIN]: s = p.solve(q).stress()[0]; out.append((q, p.mean_bulge(), p.top_bulge(), s))
    return np.array(out).T


def curves(method):
    grid = Grid(A, B); return {t: shapes(t) if method == "shapes" else grid.curve(t / 1e3, LOAD[t == THIN]) for t in (OUTER, THIN, *(v[0] for v in INNER.values()))}


def read(c, t, q, row): v = np.interp(abs(q), c[t][0], c[t][row]); return v if row == 3 else np.sign(q) * v


def three(c, height, warm, pull, inner):
    """Both halves of the gap closed, each with its own gas. Pressures over the outside air at rest; bulge outwards counts plus. Gives middle pane: pressure on it, top bulge, stress; and the room left beside it, mm."""
    t, n = INNER[inner]; gas = W.air(SEALED) * HALF * (1 + warm / 293); here = W.air(height)
    def off(x):
        o, m, i = read(c, OUTER, pull + x[0], 1), read(c, THIN, x[1] - x[0], 1), -read(c, t, x[1] / n, 1)
        return (here + x[0]) * (HALF + o - m) / gas - 1, (here + x[1]) * (HALF + m - i) / gas - 1
    best = min((least_squares(off, (g - pull / 2, g - pull / 2 + d), x_scale=100, xtol=1e-14, ftol=1e-14, gtol=1e-14) for g in (0, -1500, 1500) for d in (-20, 20)), key=lambda r: r.cost); assert best.cost < 1e-10, best
    x = best.x; assert abs(x[1] - x[0]) <= LOAD[True][-1]; o, m, i = read(c, OUTER, pull + x[0], 2), read(c, THIN, x[1] - x[0], 2), -read(c, t, x[1] / n, 2)
    return x[1] - x[0], m * 1e3, read(c, THIN, x[1] - x[0], 3), min(HALF + o - m, HALF + m - i) * 1e3


def wind(height, t, share): return .5 * S.density(height, t) * S.RULE ** 2 * share


def broken(c, share, t, pane):
    """Seal gone and the wind on one pane alone: stress, and how many times this wind brings it to its limit."""
    thick, n = (OUTER, 1) if pane == "outer" else INNER["loose"]; q = abs(wind(0, t, share)) / n; top = W.C["stress_mpa"]; return read(c, thick, q, 3), np.interp(top, c[thick][3], c[thick][0]) / q


def report():
    both = {m: curves(m) for m in ("shapes", "grid")}; pair = lambda f, k=0: " / ".join(f"{f(c):.{k}f}" for c in both.values())
    o = ["# Garden window: thin middle pane, failed seal", "", f"Written by `python sim/windows/thin_pane.py`. CALCULATED; two numbers are the two plate methods, sums of shapes / grid of points. Glass sealed at {SEALED:,} m, panes {OUTER} | {THIN} | {G['inner'][0]} + {G['inner'][1]} mm.", "",
         "## Middle pane, both halves of the gap closed", "", "Worse of loose and stiffly glued inner sheets. Pull in MPa.", "", "| Air | Wind | Largest pull | the same at twice the wind | Least room to its neighbours, mm |", "| --- | --- | --- | --- | --- |"]
    for n, h, k, t in WEATHER:
        for name, s in WIND:
            f = lambda times, c: [three(c, h, k, times * wind(h, t, s), i) for i in INNER]
            o.append(f"| {n} | {name} | {pair(lambda c: max(x[2] for x in f(1, c)))} | {pair(lambda c: max(x[2] for x in f(2, c)))} | {pair(lambda c: min(x[3] for x in f(1, c)), 1)} |")
    o += ["", f"Plain glass takes about {PLAIN} MPa in a short gust (ASTM E1300, from memory).", "", "## Seal failed, the wind on one pane alone, sea level", "", "Outer pane alone: the leak goes to the room. Inner pair alone: the leak goes outdoors.", "", "| Air | Wind | Outer pane: MPa | times until its limit | Inner pair, loose: MPa | times until its limit |", "| --- | --- | --- | --- | --- | --- |"]
    for t in (20, -10, -30):
        for name, s in WIND[1:]: o.append(f"| {t} °C | {name} | " + " | ".join(pair(lambda c: broken(c, s, t, p)[j], j) for p in ("outer", "inner") for j in (0, 1)) + " |")
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    text = report()
    if "--check" in sys.argv: ok = OUT.read_text(encoding="utf-8") == text; print("thin-pane.md ok" if ok else "thin-pane.md is old"); sys.exit(not ok)
    OUT.write_text(text, encoding="utf-8", newline="\n"); print(text)
