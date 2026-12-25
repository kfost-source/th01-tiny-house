# SPDX-License-Identifier: GPL-3.0-or-later
"""What stays in each tank after draining when the house leans, and how fast shallow water swings between the inner walls.  python water/plumbing/run_dry.py   writes run_dry.json
The floor is cut into squares of 10 mm. Water stays wherever it would have to climb to reach the drain (a flood from the drain outward). Walls let water through only at their holes on the floor."""
import heapq, json, math
from pathlib import Path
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
    """x, y inside sizes in m; low: place of the drain; the floor rises from it by `across` per m of x and `along` per m of y. step: (y from which the floor is higher, its height, its own fall)."""
    nx, ny = round(x / S), round(y / S); di, dj = min(nx - 1, int(low[0] / S)), min(ny - 1, int(low[1] / S)); f = {(i, j): across * abs(i - di) * S + along * abs(j - dj) * S for i in range(nx) for j in range(ny)}
    if step: f = {p: (h if p[1] * S >= step[0] else step[1] + step[2] * (step[0] - p[1] * S)) for p, h in f.items()}
    rows = [round(w / S) for w in walls_y]; w = {(i, j) for i in range(nx) for j in rows}; hx = di if hole_x is None else int(hole_x / S); k = int(hole / S / 2); holes = {(i, j) for j in rows for i in range(hx - k, hx + k)}
    return f, w, holes, (di, dj)


def worst(t, deg): return round(max(left(*t, math.tan(math.radians(deg)), math.pi / 12 * a) for a in range(24)) if deg else left(*t, 0, 0), 1)
def hz(wide, deep): return math.sqrt(9.81 * math.pi / wide * math.tanh(math.pi * deep / wide)) / 2 / math.pi


def tanks(more=1.0, drinking=None):
    """more: the dirty tanks' falls, times today's. drinking: fall of the drinking tank's floor, else the one in plumbing.yaml."""
    fall = drinking or D["water_tanks"]["drinking"]["fall"]; r = D["used_tanks"]["rear"]; b = r["box"]; X, Y = (b[1] - b[0] - 68) / 1000, (b[3] - b[2] - 68) / 1000; y0 = b[2] + 34; w = [(v - y0) / 1000 for v in r["walls_y"]]
    f = D["used_tanks"]["front"]; c = f["box"]; XF, YF = (c[1] - c[0] - 70) / 1000, (c[3] - c[2] - 70) / 1000; yf = c[2] + 35; a, e = ((v - yf) / 1000 for v in f["walls_y"]); d = D["water_tanks"]["drinking"]
    XD = (d["x"][1] - d["x"][0]) / 1000 - .012; low = (d["y_low"][0] - d["y_step"]) / 1000; YD = (d["y_low"][1] - d["y_step"]) / 1000 - .012
    return {"rear dirty": tank(X, Y, (X / 2, sum(w) / 2), .01 * more, .02 * more, w), "front, grey": tank(XF, YF, (XF / 2, a - .05), .01 * more, .02 * more, (a, e)), "front, toilet": tank(XF, e - a, (XF / 2, .05), .01 * more, .02 * more), "drinking": tank(XD, YD, (.02, YD - .02), fall, fall, step=(low, .058, .02))}


def main():
    r = {"stays_l": {n: {f"{g} deg": worst(t, g) for g in (0, 1, 2)} for n, t in tanks().items()}, "stays_l_floors_twice_as_steep": {n: {f"{g} deg": worst(t, g) for g in (0, 1, 2)} for n, t in tanks(2).items() if n != "drinking"}, "stays_l_drinking_floor_1_percent": {f"{g} deg": worst(tanks(1, .01)["drinking"], g) for g in (0, 1, 2)}}
    deep = {"rear dirty": .092, "front, grey": .163, "drinking": .30}; wide = {"rear dirty": {"two walls, today": [322, 426, 395], "three walls": [205, 285, 270, 340], "four walls": [205, 215, 225, 235, 220]}, "front, grey": {"today": [520, 424], "one more wall": [270, 246, 424], "two more walls": [270, 246, 200, 220]}, "drinking": {"no wall, today": [690], "one wall": [310, 375], "two walls": [200, 230, 250]}}
    r["swings_a_second"] = {n: {k: {f"{int(s * 100)}% full": [round(hz(b / 1000, deep[n] * s), 2) for b in v] for s in (.1, .25, .5)} for k, v in w.items()} for n, w in wide.items()}
    r["kg_per_wall"] = {"rear dirty": round(.607 * .112 * 4 * .95, 2), "front, grey": round(.57 * .19 * 5 * .95, 2), "drinking": round(1.098 * .30 * 4 * .95, 2)}
    (HERE / "run_dry.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8"); return r


if __name__ == "__main__":
    r = main(); [print(k, n, v) if k != "swings_a_second" else [print(n, a, b) for a, b in v.items()] for k, w in r.items() for n, v in w.items()]
