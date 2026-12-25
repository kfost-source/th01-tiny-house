# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Entrance cupboard, control cabinet, stair wall with coat hooks, breaker panel, main switch, extinguisher and the two indoor climate units, in the plan's axes. Sizes: cad/route/fixtures.yaml."""
import math
from build123d import Location, Plane, Polyline, Pos, Rot, extrude, make_face
from spec import Model
from models.ladder_parts import D as LADDER
from models.shapes import Group, at_z, box, front, group, pipe, places, rod, rounded, soft, tray
D = group("fixtures"); BACK = (0, 0, 180)      # a front that looks toward the far wall


def cupboard(g, b):
    q = D["cupboard"]; x0, x1, y0, y1, z0, z1 = b; t = q["board"]; d = q["door"]; leg, th = D["angle"]; notch = lambda s: s - box(t + 2, leg + 1, th, (-1, -1, -.01)) - box(t + 2, th, leg + 1, (-1, -.01, -1)); W, L, H = x1 - x0, y1 - y0 - d - 1, z1 - z0; kg = lambda a: round(a * 1e-6 * q["kg_m2"], 2); s = LADDER["sunk"]; e = s["t"] + 1; v = [s["slot"][c] for c in "xyz"]
    room = lambda o: box(v[0][1] + e - x0 + 5, v[1][1] - v[1][0] + 2 * e, v[2][1] - v[2][0] + 2 * e, (-5 - (o[0] - x0), v[1][0] - e - o[1], v[2][0] - e - o[2]))      # the closed box behind the sunk grab bar
    g.add("STR-4101", "Entrance cupboard, side toward the bath", notch(box(t, L, H)) - room((x0, y0, z0)), [(x0, y0, z0)], "FIN-QO-PALE", kg=kg(L * H)); g.add("STR-4102", "Entrance cupboard, side toward the garden", notch(box(t, L, H)), [(x1 - t, y0, z0)], "FIN-QO-PALE", kg=kg(L * H))
    w = W - 2 * t; at = [(x0 + t, y0, z) for z in (*q["shelves"], z1 - t)]; g.add("STR-4103", "Entrance cupboard, shelf or top", box(w, L, t), at, "FIN-QO-PALE", kg=kg(w * L)); g.add("STR-4104", "Entrance cupboard, floor", box(w, L - leg - 1, t), [(x0 + t, y0 + leg + 1, z0)], "FIN-QO-PALE", kg=kg(w * L))
    G = q["gap"]; w = W - 2 * G; lo = z0 + 12; h = q["split"] + t - lo - G; low = front(w, h, d, 1.5, (24, 11)); o = q["louvre"]
    for i in range(o["n"]): low -= box(w - 2 * o["side"], d + 2, o["high"], (o["side"], -1, o["from"] - lo + i * o["step"]))
    g.add("STR-4105", "Louvred door before the dryer's place, place open", low, [Location((x1 - G, y1, lo), BACK)], "FIN-QO-PALE", kg=kg(w * h)); up = lo + h + G; h = z1 - up - G; tall = front(w, h, d, 1.5); tall -= box(14, 11, 420, (-1, -1, 300)); g.add("STR-4106", "Tall door of the entrance cupboard, grip in its edge", tall, [Location((x1 - G, y1, up), BACK)], "FIN-QO-PALE", kg=kg(w * h))


def cabinet(g, b):
    q = D["cabinet"]; x0, x1, y0, y1, z0, z1 = b; z0 -= q["down"]; y0 += D["angle"][1]; z1 -= D["angle"][1]; W, H, t, d = x1 - x0, z1 - z0, q["sheet"], q["door"]; face = y1 - q["back"]; L = face - y0 - d - 1; V = q["vent"]
    g.add("CTL-4001", "Control cabinet, sheet housing", box(W, L, H) - box(W - 2 * t, L, H - 2 * t, (t, t, t)), [(x0, y0, z0)], "FIN-QO-ENAMEL", "steel")
    door = front(W - 4, H - 4, d, 2); sw, sh = q["screen"]; door -= box(sw, 4, sh, ((W - 4 - sw) / 2, -1, H - 150))
    for z in (28, H - 4 - 28 - (V["n"] - 1) * V["step"] * .5):
        for i in range(V["n"] if z == 28 else 0): door -= box(W - 4 - 2 * V["side"], d + 2, V["high"], (V["side"], -1, z + i * V["step"]))
    g.add("CTL-4002", "Control cabinet, door with air slots", door, [Location((x1 - 2, face, z0 + 2), BACK)], "FIN-QO-PALE", kg=3, label="ASSUMED"); g.add("CTL-4003", "Screen of the control cabinet", box(sw - 1, 2.8, sh - 1), [Location((x0 + (W + sw - 1) / 2, face, z0 + 2 + H - 149.5), BACK)], "FIN-QO-BLACK", kg=.1, label="ASSUMED")
    knob = rod(11, 9.5, axis="y") - box(4, 3, 24, (-2, 7.5, -12)); g.add("CTL-4004", "Turn lock of the control cabinet", knob, [(x1 - 26, face + .2, z0 + H * .45)], "FIN-QO-STEEL", "stainless")


def stair_wall(g, b, h):
    q = D["wall"]; x0, x1, y0, y1, z0, z1 = b; leg, th = D["angle"]; x0 += th; t = q["trim"]; L, T, H = x1 - x0, y1 - y0, z1 - z0; g.add("LIN-4101", "Stair wall, board", box(L - t, T, H - t) - box(leg + 1, T + 2, th, (-1, -1, -.01)), [(x0, y0, z0)], "FIN-QO-WALL", kg=round((L - t) * (H - t) * 1e-6 * q["kg_m2"], 1), label="ASSUMED")
    g.add("LIN-4102", "Oak edge at the end of the stair wall", soft(box(H - t, T, t), 5, lambda e: at_z(0)(e) and abs((e @ 1 - e @ 0).X) > 50), [Location((x1, y0, z0), (0, -90, 0))], "FIN-QO-OAK", "wood"); g.add("LIN-4103", "Oak edge on top of the stair wall", soft(box(L, T, t), 4, lambda e: at_z(t)(e) and abs((e @ 1 - e @ 0).X) > 50), [(x0, y0, z1 - t)], "FIN-QO-OAK", "wood")
    q = D["hooks"]; w, d, hh = q["rail"]; x = h[0] + (h[1] - h[0] - w) / 2; z = q["top"] - hh; g.add("STR-4111", "Oak rail for the coat hooks", soft(box(w, d, hh), 4, lambda e: abs((e @ 0).Y) < 1e-3 and abs((e @ 1).Y) < 1e-3), [(x, y0 - d, z)], "FIN-QO-OAK", "wood"); r = q["d"]; o = q["out"]
    hook = pipe([(0, -1, 0), (0, -o * .55, -4), (0, -o * .75, 26)], r, 0, 12) + pipe([(0, -1, -26), (0, -o * .8, -40), (0, -o, 2)], r, 0, 14) + box(16, 4, 50, (-8, -4, -36)); hook -= box(40, 20, 80, (-20, 0, -50)); g.add("STR-4112", "Coat hook with two arms", hook, [(x + w * (i + .5) / q["n"], y0 - d, z + hh / 2 + 6) for i in range(q["n"])], "FIN-QO-DARK", "aluminium")


def breaker(g, b):
    q = D["panel"]; x0, x1, y0, y1, z0, z1 = b; x1 += q["back"]; W, H = y1 - y0, z1 - z0; c = q["cover"]; turn = (0, 0, -90)      # a front that looks toward the lower front wall
    g.add("DST-4001", "Breaker panel, housing", box(x1 - x0 - c, W - 16, H - 16), [(x0 + c, y0 + 8, z0 + 8)], "FIN-QO-ENAMEL", kg=q["kg"] - 1.6, label="ASSUMED"); f = front(W, H, c - .5, 3) - box(W - 56, 6, H - 120, (28, -1, 60)); g.add("DST-4002", "Breaker panel, cover", f, [Location((x0, y1, z0), turn)], "FIN-QO-FIREPALE", kg=1, label="ASSUMED")
    lid = front(W - 59, H - 123, 4.6, 1) - box(40, 3, 14, ((W - 99) / 2, -1, H - 123 - 13)); g.add("DST-4003", "Breaker panel, flap that opens by hand", lid, [Location((x0 + .2, y1 - 29.5, z0 + 61.5), turn)], "FIN-QO-PALE", kg=.6, label="ASSUMED")


def main_switch(g, b):
    q = D["switch"]; x0, x1, y0, y1, z0, z1 = b; W, H, T = x1 - x0, z1 - z0, y1 - y0; p = q["plate"]; r = q["disc"]; mid = lambda y: (x0 + W / 2, y, z0 + H * .46)
    g.add("STR-4121", "Yellow plate of the main switch", rounded(W, H, p, 10), [Location((x0, y1, z0), (90, 0, 0))], "FIN-QO-YELLOW", kg=.4, label="ASSUMED"); grip = rod(r, T - p - .2, axis="y") - box(12, 1.6, 2 * r + 2, (-6, -.6, -r - 1)); g.add("STR-4122", "Place of the main switch's handle, red; the handle itself is not drawn", grip, [mid(y0 + .1)], "FIN-QO-SAFETY", kg=q["kg"] - .4, label="ASSUMED")


def extinguisher(g, b, wall):
    q = D["extinguisher"]; x0, x1, y0, y1, z0, z1 = b; r = q["d"] / 2; h = q["body"]; x, y = x1 - r - 2, (wall[2] + wall[3]) / 2; bw = q["back"]
    can = soft(rod(r, h), 26, at_z(h)); can = soft(can, 6, at_z(0)) + rod(13, 14, (0, 0, h - 1)); g.add("STR-4131", "Extinguisher, red bottle", can, [(x, y, z0)], "FIN-QO-SAFETY", kg=q["kg"] - .35, label="ASSUMED", points={"foot": (0, 0, 0)}); g.add("STR-4132", "Extinguisher, white label", rod(r + .4, 120) - rod(r + .05, 122, (0, 0, -1)) - box(2 * r + 4, 2 * r + 4, 124, (-r - 2, r * .35, -2)), [(x, y, z0 + 130)], "FIN-QO-LINER", kg=.01, label="ASSUMED")
    top = z0 + h + 13.2; head = rod(15, 26) + box(20, 60, 9, (-10, -24, 26)) + box(20, 74, 8, (-10, -28, 52)) + box(20, 12, 34, (-10, -24, 26)); g.add("STR-4133", "Extinguisher, valve with lever", head, [(x, y, top)], "FIN-QO-BLACK", kg=.25, label="ASSUMED", points={"foot": (0, 0, 0)})
    ring = lambda z: rod(r + 2, 22, (x, y, z)) - rod(r + .5, 24, (x, y, z - 1)) + box(x - r - x0, 24, 22, (x0, y - 12, z))
    hold = box(1.6, bw, 300, (x0, y - bw / 2, z0 + 20)) + ring(z0 + 90) + ring(z0 + 262) - rod(r + .5, 400, (x, y, z0 - 1)); hold = hold.solids()
    if len(hold) != 1: raise ValueError("the hook of the extinguisher falls apart")
    g.add("STR-4134", "Extinguisher, holder with two straps", hold[0].moved(Location((-x0, -y, -z0))), [(x0, y, z0)], "FIN-QO-DARK", "aluminium")


def indoor(g, units):
    q = D["indoor"]; b = units[0]; T, L, H = b[1] - b[0] - D["angle"][1], b[3] - b[2], b[5] - b[4]; p = q["panel"]; share = q["flap"]
    side = Polyline((T, 0), (T, H), (p + 14, H), (p, H - 16), (p, 66), (44, 14), (90, 0), close=True); body = extrude(Plane.XZ * make_face(side), -L); body = soft(body, 6, lambda e: abs((e @ 1 - e @ 0).Y) > L * .9 and (e @ .5).X < p + 15 and (e @ .5).Z > H / 2)
    lip = Pos(8, 0, 58) * Rot(0, 52, 0) * box(66, L * share, 34, (6, L * (1 - share) / 2, -17)); body -= lip      # air outlet in the slanted face
    for i in range(7): body -= box(9, L * .9, 12, (p + 34 + 18 * i, L * .05, H - 11))
    at = lambda dx=0, dy=0, dz=0: [(u[0] + dx, u[2] + dy, u[4] + dz) for u in units]
    g.add("HPM-4001", "Indoor climate unit, body", body, at(), "FIN-QO-CERAMIC", kg=q["kg"] - 1.2, label="ASSUMED"); g.add("HPM-4002", "Indoor climate unit, front panel", soft(rounded(L - 4, H - 82, p - .5, 14), 3, at_z(p - .5)), [Location(Plane(origin=(u[0] + p - .3, u[3] - 2, u[4] + 68), x_dir=(0, -1, 0), z_dir=(-1, 0, 0))) for u in units], "FIN-QO-LID", kg=.8, label="ASSUMED")
    flap = Pos(8, 0, 58) * Rot(0, 52, 0) * box(56, L * share - 8, 4, (11, L * (1 - share) / 2 + 4, 6)); lo = flap.bounding_box().min; g.add("HPM-4003", "Indoor climate unit, air flap", Pos(-lo.X, -lo.Y, -lo.Z) * flap, at(lo.X, lo.Y, lo.Z), "FIN-QO-LID", kg=.3, label="ASSUMED")


def model(p):
    B, _ = places(D); I, A, W, C = (Group(s) for s in ("INT", "AUT", "PWR", "CLI")); cupboard(I, B["entrance cupboard"]); cabinet(A, B["control cabinet"]); stair_wall(I, B["stair wall"], B["coat hooks"]); breaker(W, B["breaker panel"]); main_switch(I, B["inside main switch"]); extinguisher(I, B["extinguisher"], B["stair wall"]); indoor(C, [B["climate unit, room"], B["climate unit, garden"]])
    return Model("fixtures", I.parts + A.parts + W.parts + C.parts, ("travel", "home"))
