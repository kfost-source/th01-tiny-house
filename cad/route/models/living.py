# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Loose table and two stools in the plan's axes. Sizes and the warning about the seats: cad/route/living.yaml. On the road everything lies on the rear steps, in the plan's place for it."""
from build123d import Location
from spec import Model
from models.shapes import Group, at_z, box, group, pebble, places, rod, rounded, soft
D = group("living")


def model(p):
    B, _ = places(D); g = Group("INT"); t = D["table"]
    def home(n, name, s, at, road, *a, **k): g.add(f"LNG-{n}", name, s, road, *a, **k); g.parts[-1].states["home"] = [Location(q) for q in at]
    f = B["table and stools, folded"]; fx, fy, fz = f[0] + 5, f[2] + 5, f[4] + .2
    x0, x1, y0, y1, _z, zt = B["table"]; L, W = x1 - x0, y1 - y0; up = t["raised"]; T = t["top"]; ix, iy = t["inset"]; top = rounded(L, W, T, t["corner"]); top = soft(top, 3, lambda e: at_z(0)(e) or at_z(T)(e))
    g.add("LNG-4001", "Table top, oiled oak", top, [Location((fx, fy + T, fz), (90, 0, 0))], "FIN-QO-OAK", "wood"); g.parts[-1].states["home"] = [Location((x0, y0, zt - T + up))]
    H = zt - T + up; r = t["leg"] / 2; legs = [(x0 + x, y0 + y, 0) for x in (ix, L - ix) for y in (iy, W - iy)]; rh, rt = t["rail"]
    home(4002, "Table leg", soft(rod(r, H - rh), 1.5, at_z(0)), legs, [Location((fx, fy + T + 20 + (i + .5) * (2 * r + 4), fz + r), (0, 90, 0)) for i in range(4)], "FIN-QO-DARK", kg=.32, label="ASSUMED", points={"foot": (0, 0, 0)}); home(4003, "Rail under the table top", pebble(rt * 2, W - 2 * iy + 2 * r, rh, 3, 2), [(x0 + x - rt, y0 + iy - r, H - rh) for x in (ix, L - ix)], [Location((fx + W - 2 * iy + 2 * r, fy + T + 20 + i * (2 * rt + 6), fz + 2 * r + 4), (0, 0, 90)) for i in (0, 1)], "FIN-QO-DARK", kg=.35, label="ASSUMED")
    s = D["stool"]; c, b, lr, i = s["cushion"], s["board"], s["leg"] / 2, s["inset"]; q = [B[n] for n in B if n.startswith("stool")]; S = q[0][1] - q[0][0]; hs = q[0][5]; low = [(a[0], a[2]) for a in q]; down = [(f[0] + 5 + i * (S + 8), f[3] - 5 - S) for i in range(len(q))]      # the stools stand side by side on the road
    seat = soft(rounded(S, S, c, s["corner"]), 14, lambda e: at_z(c)(e)); seat = soft(seat, 5, at_z(0)); home(4011, "Seat cushion, moss green wool", seat, [(x, y, hs - c) for x, y in low], [(x, y, fz + hs - c) for x, y in down], "FIN-QO-MOSS", "cushion_foam")
    home(4012, "Seat board, oak", soft(rounded(S - 8, S - 8, b, s["corner"] - 4), 3, lambda e: at_z(0)(e)), [(x + 4, y + 4, hs - c - b) for x, y in low], [(x + 4, y + 4, fz + hs - c - b) for x, y in down], "FIN-QO-OAK", "wood")
    home(4013, "Stool leg", soft(rod(lr, hs - c - b), 1.5, at_z(0)), [(x + a, y + d, 0) for x, y in low for a in (i, S - i) for d in (i, S - i)], [(x + a, y + d, fz) for x, y in down for a in (i, S - i) for d in (i, S - i)], "FIN-QO-DARK", kg=.2, label="ASSUMED", points={"foot": (0, 0, 0)})
    home(4014, "Rung of the stool", rod(7, S - 2 * i - 2 * lr, axis="x"), [(x + i + lr, y + d, s["rung_z"]) for x, y in low for d in (i, S - i)], [(x + i + lr, y + d, fz + s["rung_z"]) for x, y in down for d in (i, S - i)], "FIN-QO-DARK", kg=.08, label="ASSUMED", points={"end": (0, 0, 0)})
    return Model("living", g.parts, ("travel", "home"))
