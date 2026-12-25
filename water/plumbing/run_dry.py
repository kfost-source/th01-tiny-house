# SPDX-License-Identifier: GPL-3.0-or-later
"""What stays in each tank after draining when the house leans, and how fast shallow water swings between the inner walls.  python water/plumbing/run_dry.py   writes run_dry.json
The floor is cut into squares of 10 mm. Water stays wherever it would have to climb to reach the drain (a flood from the drain outward). Walls let water through only at their holes on the floor, which must lie in line with the drain. Clean water, no hole blocked."""
import heapq, json, math
from pathlib import Path
import numpy as np
import empties as C
HERE = Path(__file__).parent; D = C.load(); S = .01      # m
LIP = .002                                               # m, edge at drain and holes that water cannot pass (weld, flange), ASSUMED
FILM = .0002                                             # m, wet film and drops, ASSUMED


def left(floor, walls, holes, drain, slope, turn):
    """floor[(i,j)] height; walls: set of squares without floor; holes: squares inside walls that are open; litres that stay when the house leans by slope toward the angle turn."""
    z = {p: h + slope * S * (p[0] * math.cos(turn) + p[1] * math.sin(turn)) for p, h in floor.items() if p not in walls or p in holes}; q = [(z[drain] + LIP, drain)]; lev = {drain: z[drain] + LIP}
    while q:
        l, p = heapq.heappop(q)
        for a in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (p[0] + a[0], p[1] + a[1])
            if n in z and n not in lev: lev[n] = max(l, z[n] + (LIP if n in holes else 0)); heapq.heappush(q, (lev[n], n))
    return sum(lev[p] - z[p] + FILM for p in lev if p not in holes) * S * S * 1000


def tank(x, y, low, along, across, walls_y=(), hole_x=None, hole=.04, step=None):
    """x, y inside sizes in m; low: place of the drain; the floor rises from it by `across` per m of x and `along` per m of y. step: (y from which the floor is higher, its height, its own fall along y; along x it falls like the rest)."""
    nx, ny = round(x / S), round(y / S); di, dj = min(nx - 1, int(low[0] / S)), min(ny - 1, int(low[1] / S)); f = {(i, j): across * abs(i - di) * S + along * abs(j - dj) * S for i in range(nx) for j in range(ny)}
    if step: f = {p: (h if p[1] * S >= step[0] else step[1] + step[2] * (step[0] - p[1] * S) + across * abs(p[0] - di) * S) for p, h in f.items()}
    rows = [round(w / S) for w in walls_y]; w = {(i, j) for i in range(nx) for j in rows}; hx = di if hole_x is None else int(hole_x / S); k = int(hole / S / 2); holes = {(i, j) for j in rows for i in range(hx - k, hx + k)}
    return f, w, holes, (di, dj)


def worst(t, deg): return round(max(left(*t, math.tan(math.radians(deg)), math.pi / 12 * a) for a in range(24)) if deg else left(*t, 0, 0), 1)
def hz(wide, deep): return math.sqrt(9.81 * math.pi / wide * math.tanh(math.pi * deep / wide)) / 2 / math.pi


def tanks(more=1.0, drinking=None):
    """more: the dirty tanks' falls, times today's. drinking: fall of the drinking tank's floor, else the one in plumbing.yaml."""
    fall = drinking or D["water_tanks"]["drinking"]["fall"]; r = D["used_tanks"]["rear"]; b = r["box"]; X, Y = (b[1] - b[0] - 68) / 1000, (b[3] - b[2] - 68) / 1000; y0 = b[2] + 34; w = [(v - y0) / 1000 for v in r["walls_y"]]
    f = D["used_tanks"]["front"]; c = f["box"]; XF, YF = (c[1] - c[0] - 70) / 1000, (c[3] - c[2] - 70) / 1000; yf = c[2] + 35; a, e = ((v - yf) / 1000 for v in f["walls_y"]); d = D["water_tanks"]["drinking"]
    XD = (d["x"][1] - d["x"][0]) / 1000 - .012; low = (d["y_low"][0] - d["y_step"]) / 1000; YD = (d["y_low"][1] - d["y_step"]) / 1000 - .012
    return {"rear dirty": tank(X, Y, (X / 2, sum(w) / len(w)), r["falls"][1] * more, r["falls"][0] * more, w), "front, grey": tank(XF, YF, (XF / 2, a - .05), .02 * more, .04 * more, (a, e)), "front, toilet": tank(XF, e - a, (XF / 2, .05), .02 * more, .04 * more), "drinking": tank(XD, YD, (.02, YD - .02), fall, fall, [(w - d["y_step"] - 6) / 1000 for w in d["walls_y"]], step=(low - .006, .058, fall))}


def cells(ends, walls, thick):
    """Clear widths in mm between the outer walls (inside faces) and the inner walls (middles)."""
    v = [ends[0]] + [w + s * thick / 2 for w in walls for s in (-1, 1)] + [ends[1]]; return [round(v[i + 1] - v[i]) for i in range(0, len(v), 2)]


def stepped_hz(litres, y0, y1, step=262.0, high=60.0, x=1.098, whole=(66.0, 734.0)):
    """Slowest swing across a part of the drinking tank from y0 to y1 mm, shallow water, floor `high` mm higher below y = step. The level is the same everywhere before it swings. None: hardly any water."""
    lo, hi = 0.0, 400.0
    for _ in range(50):
        m = (lo + hi) / 2; v = ((whole[1] - step) * m + (step - whole[0]) * max(m - high, 0)) * x / 1000; lo, hi = (m, hi) if v < litres else (lo, m)
    n = 160; h = (y1 - y0) / n / 1000; d = [max(lo - (high if y0 + k * h * 1000 < step else 0), 0) / 1000 for k in range(n + 1)]; wet = [k for k in range(n) if (d[k] + d[k + 1]) / 2 > .004]
    if len(wet) < 8: return None
    a = np.zeros((len(wet),) * 2)
    for p in range(len(wet) - 1): c = 9.81 * d[wet[p + 1]] / h / h; a[p, p] += c; a[p + 1, p + 1] += c; a[p, p + 1] -= c; a[p + 1, p] -= c
    m = math.pi * sum(d[k] for k in wet) / len(wet) / (len(wet) * h); return round(float(np.sqrt(np.linalg.eigvalsh(a)[1] * math.tanh(m) / m)) / 2 / math.pi, 2)      # tanh: water that is not so shallow swings slower


def main():
    deg = (0, 1, 2, 3); r = {"stays_l": {n: {f"{g} deg": worst(t, g) for g in deg} for n, t in tanks().items()}, "stays_l_floors_as_before_2_and_1_percent": {n: {f"{g} deg": worst(t, g) for g in deg} for n, t in tanks(.5).items() if n != "drinking"}, "stays_l_drinking_floor_1_percent": {f"{g} deg": worst(tanks(1, .01)["drinking"], g) for g in deg}}
    deep = {"rear dirty": .092, "front, grey": .163}; b, f = D["used_tanks"]["rear"], D["used_tanks"]["front"]; er, ef = (b["box"][2] + 34, b["box"][3] - 34), (f["box"][2] + 35, f["box"][3] - 35); tw, (p, q) = f["wall_mm"], f["walls_y"]
    front = lambda one, two: cells((ef[0], p - tw / 2), one, tw) + cells((q + tw / 2, ef[1]), two, tw)
    wide = {"rear dirty": {"two walls, before": cells(er, [860, 1290], 4), "three walls": cells(er, [741, 960, 1290], 4), "four walls, taken": cells(er, b["walls_y"], 4)}, "front, grey": {"today": front([], []), "one more wall": front([690], []), "two more walls, taken": front([690], [1510])}}
    r["cells_mm"] = wide; r["swings_a_second"] = {n: {k: {f"{int(s * 100)}% full": [round(hz(c / 1000, deep[n] * s), 2) for c in v] for s in (.1, .25, .5)} for k, v in w.items()} for n, w in wide.items()}
    parts = {"no wall, today": [(66, 734)], "one wall at y 440": [(66, 438), (442, 734)], "one wall at the step, y 264": [(66, 262), (266, 734)], "walls at the step and y 510": [(66, 262), (266, 508), (512, 734)]}
    r["swings_a_second"]["drinking"] = {k: {f"{l} L": [stepped_hz(l, *c) for c in v] for l in (5, 20, 50, 100)} for k, v in parts.items()}
    full = [c * .57 * .163 for c in front([], [])]; r["behind_a_blocked_hole_l"] = {"front, grey, far side": round(full[1]), "rear, end cells": [round(sum(c) / 1000 * .592 * .092 * 1000) for c in (wide["rear dirty"]["four walls, taken"][:2], wide["rear dirty"]["four walls, taken"][3:])]}
    r["kg_per_wall"] = {"rear dirty": round(.607 * .112 * 4 * .95, 2), "front, grey": round(.57 * .19 * 5 * .95, 2), "drinking": round(1.098 * .30 * 4 * .95, 2)}
    (HERE / "run_dry.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8"); return r


if __name__ == "__main__":
    r = main(); [print(k, n, v) if k != "swings_a_second" else [print(n, a, b) for a, b in v.items()] for k, w in r.items() for n, v in w.items()]
