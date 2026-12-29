# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Stairs to the bed in the plan's axes: they rise toward the front, x = 0. Sizes: cad/route/stairs.yaml. Heater and tank inside stay with the plan's blocks."""
from build123d import Location
from spec import Model
from models.shapes import Group, at_z, box, front, group, pipe, places, rod, soft
D = group("stairs")


def model(p):
    B, _ = places(D); g = Group("INT"); add = lambda n, *a, **k: g.add(f"STP-{n}", *a, **k); x0, x1, y0, y1, z0, z1 = B["stairs"]; n = D["treads"]; go = (x1 - x0) / n; up = (z1 - z0) / (n + 1); t = D["tread"]; r = D["riser"]; T = r["t"]; W = y1 - y0 - 4; Y = y0 + 2; sw, sh = t["strip"]; nose = t["nose"]; lw, lh = D["lamp"]
    # a tread stands `nose` before the riser below it and reaches back to the front face of the next riser, so no slot is left; the top one ends at the board before the deck
    def step(L): return soft(box(L, W, t["t"]), 2, lambda e: at_z(t["t"])(e) and abs((e @ .5).X - L) < 1e-4) - box(sw, W + 2, sh, (L - sw - 14, -1, t["t"] - sh))
    L = go + nose - .2; last = go - 3.2; xs = [x1 - go * (i + 1) for i in range(n)]; zs = [z0 + up * (i + 1) for i in range(n)]
    add(4001, "Tread, linoleum on board", step(L), [(x - nose + .1, Y, z - t["t"]) for x, z in zip(xs[:-1], zs)], "FIN-QO-BATHFLOOR", kg=L * W * 1e-6 * 9, label="ASSUMED"); add(4005, "Top tread, linoleum on board", step(last), [(xs[-1] + 3.1, Y, zs[-1] - t["t"])], "FIN-QO-BATHFLOOR", kg=last * W * 1e-6 * 9, label="ASSUMED"); add(4002, "Pale strip at the edge of a tread", box(sw, W, sh), [(x + go - .1 - sw - 14, Y, z - sh) for x, z in zip(xs, zs)], "FIN-QO-LID", kg=.04, label="ASSUMED")
    turn = lambda x, z: Location((x, Y, z)) * Location((0, 0, 0), (0, 0, 90)); h = up - t["t"] - 4; f = front(W, h, T, 1.5, (26, 9)); at = [turn(x1 - nose - go * i, z0 + up * i + 2) for i in range(n)]
    add(4003, "Front of a step, oiled oak, with grip", f, at, "FIN-QO-OAKTYPED", kg=W * h * 1e-6 * (r["kg_m2"] + .58), label="CALCULATED"); f = front(W, h - 1, T, 1.5); add(4004, "Top front, at the edge of the deck", f, [turn(x0 + T + 2.2, z0 + up * n + 2)], "FIN-QO-OAKTYPED", kg=W * h * 1e-6 * (r["kg_m2"] + .58), label="CALCULATED")
    q = B["stair rail, room for it"]; k = D["rail"]; R = k["d"] / 2; y = q[2] + k["from_wall"] - 2; a, b = (q[1] - 90, k["low"]), (q[0] + 90, k["low"] + (q[1] - q[0] - 180) * up / go); rail = pipe([(0, 0, 0), (b[0] - a[0], 0, b[1] - a[1])], k["d"]); s = [rail]
    for i in range(k["brackets"]): u = .1 + .8 * i / (k["brackets"] - 1); s.append(rod(6, y - q[2] + 1.9, ((b[0] - a[0]) * u, -(y - q[2]) - 1.9, (b[1] - a[1]) * u), "y") + rod(18, 4, ((b[0] - a[0]) * u, -(y - q[2]) - 1.9, (b[1] - a[1]) * u), "y"))
    for z in s[1:]: rail += z
    add(4011, "Handrail on the stair wall", rail, [(a[0], y, a[1])], "FIN-QO-DARK", kg=1.6, label="ASSUMED", points={"lower end": (0, 0, 0)})
    add(4021, "Warm lamp strip under a tread's edge", soft(box(lw, W - 60, lh), 1.5, lambda e: at_z(0)(e) and e.length > 50), [(x1 - nose - go * i + .2, Y + 30, z0 + up * (i + 1) - t["t"] - lh) for i in range(1, n)], "FIN-QO-LAMPWARM", "polycarbonate")
    return Model("stairs", g.parts, ("travel", "home"))
