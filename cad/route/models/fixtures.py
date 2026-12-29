# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Entrance cupboard, control cabinet, stair wall with coat hooks, breaker panel, reset box, main switch with its start buttons, extinguisher, grip at the top stairs and the two indoor climate units with their leak trays, box of the garden fan, in the plan's axes. Sizes: cad/route/fixtures.yaml."""
import math
from build123d import Location, Plane, Polyline, Pos, Rot, extrude, make_face
from spec import Model
from models.ladder_parts import D as LADDER
from models.shapes import Group, at_z, box, front, group, pebble, pipe, places, rod, rounded, soft, tray
D = group("fixtures"); BACK = (0, 0, 180)      # a front that looks toward the far wall


def cupboard(g, b):
    q = D["cupboard"]; x0, x1, y0, y1, z0, z1 = b; t = q["board"]; d = q["door"]; leg, th = D["angle"]; notch = lambda s: s - box(t + 2, leg + 1, th, (-1, -1, -.01)) - box(t + 2, th, leg + 1, (-1, -.01, -1)); W, L, H = x1 - x0, y1 - y0 - d - 1, z1 - z0; kg = lambda a: round(a * 1e-6 * q["kg_m2"], 2); s = LADDER["sunk"]; e = s["t"] + 1; v = [s["slot"][c] for c in "xyz"]
    room = lambda o: box(v[0][1] + e - x0 + 5, v[1][1] - v[1][0] + 2 * e, v[2][1] - v[2][0] + 2 * e, (-5 - (o[0] - x0), v[1][0] - e - o[1], v[2][0] - e - o[2]))      # the closed box behind the sunk grab bar
    g.add("STR-4101", "Entrance cupboard, side toward the bath", notch(box(t, L, H)) - room((x0, y0, z0)), [(x0, y0, z0)], "FIN-QO-PALE", kg=kg(L * H)); g.add("STR-4102", "Entrance cupboard, side toward the garden", notch(box(t, L, H)), [(x1 - t, y0, z0)], "FIN-QO-PALE", kg=kg(L * H))
    w = W - 2 * t; at = [(x0 + t, y0, z) for z in (*q["shelves"], z1 - t)]; g.add("STR-4103", "Entrance cupboard, shelf or top", box(w, L, t), at, "FIN-QO-PALE", kg=kg(w * L)); g.add("STR-4104", "Entrance cupboard, floor", box(w, L - leg - 1, t), [(x0 + t, y0 + leg + 1, z0)], "FIN-QO-PALE", kg=kg(w * L))
    G = q["gap"]; w = W - 2 * G; lo = z0 + 12; r = q["roller"]; h = z1 - lo - G; shut = box(w, r["slat"], h)
    for i in range(1, int(h // r["pitch"]) + 1): shut -= box(w + 2, 1.5, 3, (-1, -1, i * r["pitch"]))
    g.add("STR-4105", "Rolling front of the entrance cupboard, runs up over the top shelf; no swinging leaf beside the main switch", shut - box(120, 4, 16, ((w - 120) / 2, -1, 30)), [Location((x1 - G, y1, lo), BACK)], "FIN-QO-PALE", kg=round(w * h * 1e-6 * r["kg_m2"], 1), label="ASSUMED")
    k = .05; g.add("STR-4107", "Guide beside the rolling front, plastic", box(G - 2 * k, r["slat"], h), [(x0 + k, y1 - r["slat"], lo), (x1 - G + k, y1 - r["slat"], lo)], "FIN-QO-LID", "polyethylene")
    g.add("STR-4106", "Roller for the front, wound size only a guess", rod(r["d"] / 2, w - 2 * t, axis="x") + rod(6, w - 2 * t + 2 * G - .1, (.05 - G, 0, 0), "x"), [(x0 + G + t, y1 - d - r["d"] / 2 - 3, z1 - t - r["d"] / 2 - 3)], "FIN-QO-ZINC", kg=1, label="ASSUMED", points={"middle": (0, 0, 0)})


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


def reset_box(g, b):
    """Flat box beside the breaker panel for resets, mutes and charge meters: housing and lid, its contents have no agreed parts."""
    q = D["reset"]; x0, x1, y0, y1, z0, z1 = b; W, H = y1 - y0, z1 - z0; t, l = q["wall"], q["lid"]; deep = x1 - x0; turn = (0, 0, -90)
    g.add("DST-4011", "Reset box, plastic housing, glued on", box(deep - l, W, H) - box(deep - l, W - 2 * t, H - 2 * t, (-t, t, t)), [(x0 + l, y0, z0)], "FIN-QO-LID", kg=q["kg"] - .5, label="ASSUMED"); lid = front(W, H, l - .3, 3) - box(60, 3, 14, ((W - 60) / 2, -1, H - 13)); g.add("DST-4012", "Lid of the reset box, plastic, shut", lid, [Location((x0, y1, z0), turn)], "FIN-QO-PALE", kg=.5, label="ASSUMED")
    w, h = q["sign"]; g.add("DST-4013", "Sign on the reset box: both feet inside", box(.8, w, h), [(x0 - .85, y0 + (W - w) / 2, z0 + H / 2 - h / 2)], "FIN-QO-YELLOW", kg=.02, label="ASSUMED")


def main_switch(g, b):
    """On the bath wall, looks toward the garden. Handle above in a collar, START and BOX for each battery half below."""
    q = D["switch"]; x0, x1, y0, y1, z0, z1 = b; W, H = y1 - y0, z1 - z0; f = q["foot"]; c = q["collar"]; zc = z0 + q["handle_z"]; out = x1 - x0; face = Plane(origin=(0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
    g.add("STR-4121", "Housing of the main switch and its start buttons, yellow", soft(box(f, W, H), 4, lambda e: abs((e @ 0).X - f) < 1e-4 and abs((e @ 1).X - f) < 1e-4) - rod(c[0] / 2 + .2, 20, (f - 6, W / 2, zc - z0), "x") - [rod(q["button"] / 2 + .2, 30, (f - 12, y, z - z0), "x") for y, z in spots(b)], [(x0, y0, z0)], "FIN-QO-YELLOW", kg=q["kg"] - .5, label="ASSUMED")
    ring = rod(c[0] / 2, q["collar_out"] + 5.8, axis="x") - rod(c[0] / 2 - c[1], 200, (3, 0, 0), "x"); g.add("STR-4122", "Low collar round the handle, which stands proud of it", ring, [(x0 + f - 5.8, (y0 + y1) / 2, zc)], "FIN-QO-BLACK", kg=.1, label="ASSUMED", points={"middle": (0, 0, 0)})
    knob = rod(9, 24, axis="x") + pebble(q["grip"][0], q["grip"][1], q["grip"][2], 6, 3).moved(Location((20, -q["grip"][1] / 2, -q["grip"][2] / 2))); g.add("STR-4123", "Handle of the main switch, red", knob, [(x0 + f - 2.7, (y0 + y1) / 2, zc)], "FIN-QO-SAFETY", kg=.2, label="ASSUMED", points={"middle": (0, 0, 0)})
    cap = soft(rod(q["button"] / 2, 20, axis="x"), 2, lambda e: abs((e @ 0).X - 20) < 1e-4 and abs((e @ .5).X - 20) < 1e-4); P = spots(b)
    g.add("STR-4124", "START button of a battery half, 22, with its READY lamp", cap, [(x0 + f - 11.8, y0 + y, z) for y, z in P[:2]], "FIN-QO-BUTTON", kg=.05, label="ASSUMED", points={"middle": (0, 0, 0)}); g.add("STR-4125", "BOX button of a battery half, 22", cap, [(x0 + f - 11.8, y0 + y, z) for y, z in P[2:]], "FIN-QO-CERAMIC", kg=.05, label="ASSUMED", points={"middle": (0, 0, 0)})


def button_lid(g, b):
    """Clear lid over the four buttons, hinge not drawn: nobody presses them by chance, everybody sees the lamps."""
    q = D["switch"]; l = q["lid"]; z0, z1 = l["z"]; W = b[3] - b[2] - 2 * l["in"]; x = b[0] + q["foot"] + .1; t = l["wall"]
    g.add("STR-4126", "Clear lid over the START and BOX buttons, shut", soft(box(l["out"], W, z1 - z0), 3, lambda e: abs((e @ 0).X - l["out"]) < 1e-4 and abs((e @ 1).X - l["out"]) < 1e-4) - box(l["out"] - t + 1, W - 2 * t, z1 - z0 - 2 * t, (-1, t, t)), [(x, b[2] + l["in"], z0)], "FIN-QO-LIDCLEAR", kg=.05, label="ASSUMED")


def spots(b):
    """Middles of the four buttons, across the housing and over the floor: both START above, both BOX below, half A on the sun side."""
    q = D["switch"]; mid = (b[3] - b[2]) / 2; return [(mid + d * q["apart"][0] / 2, z) for z in (q["buttons_z"][1], q["buttons_z"][0]) for d in (-1, 1)]


def extinguisher(g, b):
    """On the front face of bay panel 1: the wall is at the high x."""
    q = D["extinguisher"]; x0, x1, y0, y1, z0, z1 = b; r = q["d"] / 2; h = q["body"]; x, y = x0 + r + 2, (y0 + y1) / 2; bw = q["back"]; turn = (0, 0, 180); at = lambda z: Location((x, y, z), turn)
    can = soft(rod(r, h), 26, at_z(h)); can = soft(can, 6, at_z(0)) + rod(13, 14, (0, 0, h - 1)); g.add("STR-4131", "Extinguisher, red bottle", can, [at(z0)], "FIN-QO-SAFETY", kg=q["kg"] - .35, label="ASSUMED", points={"foot": (0, 0, 0)}); g.add("STR-4132", "Extinguisher, white label", rod(r + .4, 120) - rod(r + .05, 122, (0, 0, -1)) - box(2 * r + 4, 2 * r + 4, 124, (-r - 2, r * .35, -2)), [at(z0 + 130)], "FIN-QO-LINER", kg=.01, label="ASSUMED")
    head = rod(15, 26) + box(20, 60, 9, (-10, -24, 26)) + box(20, 74, 8, (-10, -28, 52)) + box(20, 12, 34, (-10, -24, 26)); g.add("STR-4133", "Extinguisher, valve with lever", head, [at(z0 + h + 13.2)], "FIN-QO-BLACK", kg=.25, label="ASSUMED", points={"foot": (0, 0, 0)})
    ring = lambda z: rod(r + 2, 22, (0, 0, z)) - rod(r + .5, 24, (0, 0, z - 1)) + box(x1 - x - r, 24, 22, (r, -12, z)); back = x1 - x
    hold = box(1.6, bw, 300, (back - 1.6, -bw / 2, 20)) + ring(90) + ring(262) - rod(r + .5, 400, (0, 0, -1)); hold = hold.solids()
    if len(hold) != 1: raise ValueError("the hook of the extinguisher falls apart")
    g.add("STR-4134", "Extinguisher, holder with two straps", hold[0], [(x, y, z0)], "FIN-QO-DARK", "aluminium")


def stair_grip(g, b):
    d = D["grip"]["d"]; x0, x1, y0, y1, z0, z1 = b; x, y = x0 + d / 2, (y0 + y1) / 2; f, t = D["grip"]["foot"]; s = rod(d / 2, z1 - z0) - rod(d / 2 - D["grip"]["wall"], z1 - z0 - 8, (0, 0, 4))
    for z in (40, z1 - z0 - 40): s += rod(9, x1 - x - 1, (0, 0, z), "x") - rod(d / 2 - 1, 60, (0, 0, z - 30)) + rod(f / 2, t, (x1 - x - t, 0, z), "x")
    g.add("STP-4401", "Grip at the top stairs, bolted through the bed wall", s, [(x, y, z0)], "FIN-QO-STEEL", "stainless", points={"foot": (0, 0, 0)})


def trays(g):
    """Leak tray with fans under each indoor climate unit, PROVISIONAL: reports/gate-3/gas-leak-fix.md. The pan is open over the fan box, the fans blow straight down."""
    q = D["tray"]; t = q["sheet"]; X0, X1 = q["pan_x"]; f0, f1 = q["fan_x"]; back = D["angle"][1]; lip, low = q["lip"], q["under"]; k = q["fan"]
    for i, (n, u) in enumerate(q["units"].items()):
        (y0, y1), (b0, b1) = u["pan_y"], u["box_y"]; side = -1 if y0 == 0 else 1; y0 += back if y0 == 0 else 0; y1 -= 0 if side < 0 else back; X = X1 - back
        sec = [(X0, lip), (X0, lip - 11), (f0, low), (X, low), (X, low + t), (f0, low + t), (X0 + t, lip - 11 + t), (X0 + t, lip)]; pan = extrude(Plane.XZ * make_face(Polyline(*sec, close=True)), y1 - y0).moved(Location((0, y1, 0)))
        end = extrude(Plane.XZ * make_face(Polyline((X0, lip), (X0, lip - 11), (f0, low), (X, low), (X, lip), close=True)), t)
        pan += end.moved(Location((0, y0 + t, 0))) + end.moved(Location((0, y1, 0))) - box(X - f0 - 2 * t, b1 - b0 - 2 * t, 20, (f0 + t, b0 + t, low - 5))
        case = box(X - f0, b1 - b0, low - q["box_z"]); case -= box(X - f0 - 2 * t, b1 - b0 - 2 * t, 200, (t, t, t)); N = u["fans"]; m = [(k["side"] / 2 + (X - f0 - k["side"]) / 2, (b1 - b0) / (2 * N) * (2 * j + 1)) for j in range(N)]
        case -= [rod(k["hole"] / 2, 10, (x, y, -4)) for x, y in m]; o = lambda s: Pos(-X0, -y0, -low) * s
        g.add(f"HPM-402{1 + 5 * i}", f"Leak tray under the {n} unit, pan sloping to the fans, provisional", o(pan), [(X0, y0, low)], "FIN-QO-ZINC", kg=u["kg"] / 2, label="ASSUMED"); g.add(f"HPM-402{2 + 5 * i}", f"Fan box under the {n} unit's tray", case, [(f0, b0, q["box_z"])], "FIN-QO-ZINC", kg=u["kg"] / 2, label="ASSUMED"); u["at"] = [(f0 + x, b0 + y, q["box_z"] + t + .1) for x, y in m]
    s, h = k["side"], k["high"]; frame = rounded(s, s, h, 8).moved(Location((-s / 2, -s / 2, 0))) - rod(k["hole"] / 2, h + 2, (0, 0, -1)); arm = box(k["hole"] + 4, 8, 3, (-k["hole"] / 2 - 2, -4, h - 3)); frame += arm + Rot(0, 0, 90) * arm + rod(20, 3, (0, 0, h - 3)); at = [a for u in q["units"].values() for a in u["at"]]
    g.add("HPM-4031", "Fan of 140, blows straight down, frame", frame, at, "FIN-QO-BLACK", kg=.13, label="ASSUMED", points={"middle": (0, 0, h)}); wheel = rod(19, h - 6)
    for i in range(7): wheel += Rot(0, 0, 360 / 7 * i) * Pos(16, 0, (h - 6) / 2) * Rot(35, 0, 0) * box(k["hole"] / 2 - 19, 18, 1.6, (0, -9, -.8))
    g.add("HPM-4032", "Fan of 140, wheel", wheel, [(x, y, z + 1.5) for x, y, z in at], "FIN-QO-DARK", kg=.06, label="SOURCED", points={"middle": (0, 0, 0)})


def indoor(g, units):
    q = D["indoor"]; b = units[0]; T, L, H = b[1] - b[0] - D["angle"][1], b[3] - b[2], b[5] - b[4]; p = q["panel"]; share = q["flap"]
    side = Polyline((T, 0), (T, H), (p + 14, H), (p, H - 16), (p, 66), (44, 14), (90, 0), close=True); body = extrude(Plane.XZ * make_face(side), -L); body = soft(body, 6, lambda e: abs((e @ 1 - e @ 0).Y) > L * .9 and (e @ .5).X < p + 15 and (e @ .5).Z > H / 2)
    lip = Pos(8, 0, 58) * Rot(0, 52, 0) * box(66, L * share, 34, (6, L * (1 - share) / 2, -17)); body -= lip      # air outlet in the slanted face
    for i in range(7): body -= box(9, L * .9, 12, (p + 34 + 18 * i, L * .05, H - 11))
    at = lambda dx=0, dy=0, dz=0: [(u[0] + dx, u[2] + dy, u[4] + dz) for u in units]
    g.add("HPM-4001", "Indoor climate unit, body", body, at(), "FIN-QO-CERAMIC", kg=q["kg"] - 1.2, label="ASSUMED"); g.add("HPM-4002", "Indoor climate unit, front panel", soft(rounded(L - 4, H - 82, p - .5, 14), 3, at_z(p - .5)), [Location(Plane(origin=(u[0] + p - .3, u[3] - 2, u[4] + 68), x_dir=(0, -1, 0), z_dir=(-1, 0, 0))) for u in units], "FIN-QO-LID", kg=.8, label="ASSUMED")
    flap = Pos(8, 0, 58) * Rot(0, 52, 0) * box(56, L * share - 8, 4, (11, L * (1 - share) / 2 + 4, 6)); lo = flap.bounding_box().min; g.add("HPM-4003", "Indoor climate unit, air flap", Pos(-lo.X, -lo.Y, -lo.Z) * flap, at(lo.X, lo.Y, lo.Z), "FIN-QO-LID", kg=.3, label="ASSUMED")


def garden_fan(g):
    """Flat box on the garden's front, over the first lift-out panel: three fans that blow into the rooms, two leaves that hang from their upper edge and shut on a rubber seat, their drive behind a wall, grille with slanting fins. PROVISIONAL: reports/gate-3/garden-flap.md, version 2. Shut on the road, open at home."""
    q = D["garden_fan"]; t = q["sheet"]; X0, X1, Y0, Y1, Z0, Z1 = q["box"]; k = D["tray"]["fan"]; s, h = k["side"], k["high"]; zm = q["fans"]["z"]; fy = Y0 + .1; o = lambda v: Pos(-X0, -Y0, -Z0) * v; gx, gz = q["grille"]["x"], q["grille"]["z"]; p0 = q["wall_x"]; put = lambda n, name, v, finish, **m: g.add(f"HPM-{n}", name, v, [(0, 0, 0)], finish, **m)
    cube = lambda x0, x1, y0, y1, z0, z1: box(x1 - x0, y1 - y0, z1 - z0, (x0, y0, z0)); ax, l = q["axle"], q["leaf"]; a = ax["d"] / 2; gl = q["gland"]
    case = cube(X0, X1, Y0, Y1, Z0, Z1) - cube(X0 + t, p0, Y0 - 1, Y1 - t, Z0 + t, Z1 - t) - cube(p0 + t, X1 - t, Y0 - 1, Y1 - t, Z0 + t, Z1 - t) - cube(gx[0] - .2, gx[1] + .2, Y1 - t - 1, Y1 + 1, gz[0] - .2, gz[1] + .2) - [rod(a + .3, 9, (p0 - 4, ax["y"], z), "x") for z in ax["z"]] - rod(gl["d"] / 2 + .1, 9, (p0 - 4, gl["y"], gl["z"]), "x")
    g.add("HPM-2117", "Box of the garden fan on the garden's front, provisional", o(case), [(X0, Y0, Z0)], "FIN-QO-FIREPALE", kg=q["kg"]["box"], label="CALCULATED")
    op = q["seal"]["sheet"]; f = cube(X0, X1, Y0 - .45, Y0 - .05, Z0, Z1) - cube(op[0], op[1], Y0 - 1, Y0, op[2], op[3]); g.add("HPM-4073", "Foam strip between the garden fan's box and its sheet, all round", f, [(0, 0, 0)], "FIN-QO-SEAL", kg=.01, label="ASSUMED")
    frame = rounded(s, s, h, 8).moved(Location((-s / 2, -s / 2, 0))) - rod(k["hole"] / 2, h + 2, (0, 0, -1)); arm = box(k["hole"] + 4, 8, 3, (-k["hole"] / 2 - 2, -4, h - 3)); frame += arm + Rot(0, 0, 90) * arm + rod(20, 3, (0, 0, h - 3)); wheel = rod(19, h - 6)
    for i in range(7): wheel += Rot(0, 0, 360 / 7 * i) * Pos(16, 0, (h - 6) / 2) * Rot(35, 0, 0) * box(k["hole"] / 2 - 19, 18, 1.6, (0, -9, -.8))
    turn = (-90, 0, 0); at = lambda dy: [Location((x, fy + dy, zm), turn) for x in q["fans"]["x"]]; g.add("HPM-4051", "Garden fan of 140, blows into the room, frame", frame, at(0), "FIN-QO-BLACK", kg=.13, label="ASSUMED", points={"middle": (0, 0, h)}); g.add("HPM-4052", "Garden fan of 140, wheel", wheel, at(1.5), "FIN-QO-DARK", kg=.06, label="SOURCED", points={"middle": (0, 0, 0)})
    # seat plate with two windows, one uncut rubber ring round each
    e = q["seat"]; wx = e["windows_x"]; sy, w = q["seal"]["y"], q["seal"]["wide"]; put(4056, "Seat plate of the garden flap, sealed to the box on all sides", cube(X0 + t + .05, p0 - .05, *e["y"], Z0 + t + .05, Z1 - t - .05) - [cube(*wx, e["y"][0] - 1, e["y"][1] + 1, *z) for z in e["windows_z"]], "FIN-QO-ALU", material="aluminium")
    z0, z1 = e["windows_z"]; rise = z1[0] - z0[0]; ring = cube(wx[0] - w, wx[1] + w, *sy, z0[0] - w, z0[1] + w) - cube(*wx, sy[0] - 1, sy[1] + 1, *z0); g.add("HPM-4057", "Rubber lip round a window of the seat, one uncut ring", ring, [(0, 0, 0), (0, 0, rise)], "FIN-QO-SEAL", kg=.04, label="ASSUMED")
    # leaves and axles about the axle: local zero in its middle, at the low end of the leaf
    y, za = ax["y"], ax["z"]; L = l["x"][1] - l["x"][0]; b, c = l["z"][0]; b, c = b - za[0], c - za[0]; f = l["y"][0] - y; leaf = box(L, t, c - b, (0, f, b)) + box(L, l["fold"], t, (0, f, b)); shut = lambda x: [Location((x, y, z)) for z in za]; free = lambda x: [Location((x, y, z), (l["open_deg"], 0, 0)) for z in za]
    g.add("HPM-4053", "Leaf of the garden flap, hangs from its upper edge, shuts on the rubber lip", leaf, shut(l["x"][0]), "FIN-QO-ALU", kg=q["kg"]["leaf"], label="CALCULATED", states={"home": free(l["x"][0])}); g.add("HPM-4058", "Axle of a flap leaf, 6 mm, on the room side", rod(a, ax["x"][1] - ax["x"][0], axis="x"), shut(ax["x"][0]), "FIN-QO-STEEL", "stainless", points={"end": (0, 0, 0)}, states={"home": free(ax["x"][0])})
    # link: an arm on each axle and one on the drive, all in step, joined by one rod
    k = q["link"]; R, W, T = k["arm"], k["wide"] / 2, k["t"]; r = math.radians(k["arm_deg"]); tip = lambda d: (y + R * math.sin(r + math.radians(d)), -R * math.cos(r + math.radians(d))); e_ = k["gap"]; x2 = k["x"] + T + k["rod"] + 2 * e_; blade = lambda hole: rod(W + .7, T, axis="x") + box(T, 2 * W, R, (0, -W, -R)) + rod(W, T, (0, 0, -R), "x") - (rod(hole, T + 2, (-1, 0, 0), "x") if hole else [])
    lean = lambda x, zs, d=0: [Location((x, y, z), (k["arm_deg"] + d, 0, 0)) for z in zs]; G = l["open_deg"]
    g.add("HPM-4059", "Arm on a flap axle", blade(a + .05), lean(k["x"], za), "FIN-QO-ZINC", "steel", states={"home": lean(k["x"], za, G)}); hub = blade(0) + rod(4, q["drive"][0] - .1 - x2, axis="x"); g.add("HPM-4060", "Arm of the spring drive with its shaft", hub, lean(x2, [k["drive_z"]]), "FIN-QO-ZINC", "steel", states={"home": lean(x2, [k["drive_z"]], G)})
    v = za[1] - za[0]; bar = box(k["rod"], 2 * W, v, (0, -W, 0)) + rod(W, k["rod"], axis="x") + rod(W, k["rod"], (0, 0, v), "x") + rod(3, e_ - .02, (.02 - e_, 0, 0), "x") + rod(3, e_ - .02, (.02 - e_, 0, v), "x") + rod(3, e_ - .02, (k["rod"], 0, k["drive_z"] - za[0]), "x"); on = lambda d: [Location((k["x"] + T + e_, tip(d)[0], za[0] + tip(d)[1]))]; g.add("HPM-4062", "Rod that joins the three arms of the flap", bar, on(0), "FIN-QO-ZINC", "steel", states={"home": on(G)})
    d = q["drive"]; g.add("HPM-4054", "Spring drive that shuts the garden's flap, block", soft(cube(0, d[1] - d[0], 0, d[3] - d[2], 0, d[5] - d[4]), 4, lambda e: abs((e @ 1 - e @ 0).Y) > d[3] - d[2] - .01), [(d[0], d[2], d[4])], "FIN-QO-DARK", kg=q["kg"]["drive"], label="SOURCED")
    c = q["switch"]; g.add("HPM-4063", "End switch of a flap leaf, flat contact, outline", box(c[1] - c[0], c[3] - c[2], c[5] - c[4]), [(c[0], c[2], c[4] + u) for u in (0, za[1] - za[0])], "FIN-QO-BLACK", kg=q["kg"]["switch"], label="ASSUMED", level="L1"); g.add("HPM-4064", "Sealed gland for the cables of the garden fans", rod(gl["d"] / 2, 16, axis="x"), [(p0 - 8, gl["y"], gl["z"])], "FIN-QO-SEAL", kg=.01, label="ASSUMED", points={"end": (0, 0, 0)})
    W, H, D_ = gx[1] - gx[0], gz[1] - gz[0], q["grille"]["deep"]; e = q["grille"]["edge"]; pitch, slant = q["grille"]["pitch"], D_ * math.tan(math.radians(q["grille"]["fins_deg"])); s = box(W, D_, H) - box(W - 2 * e, D_ + 2, H - 2 * e, (e, -1, e))
    for i in range(1, int((W - 2 * e - slant) // pitch) + 1): x = e + i * pitch - 5; s += Pos(0, 0, e - .5) * extrude(make_face(Polyline((x, 0), (x + 1, 0), (x + 1 + slant, D_), (x + slant, D_), close=True)), H - 2 * e + 1)
    g.add("HPM-4055", "Grille of the garden fan, fins turned 30 degrees to the rear", s, [(gx[0], Y1 - D_, gz[0])], "FIN-QO-ALU", kg=.2, label="ASSUMED")


def model(p):
    B, _ = places(D); I, A, W, C = (Group(s) for s in ("INT", "AUT", "PWR", "CLI")); cupboard(I, B["entrance cupboard"]); cabinet(A, B["control cabinet"]); stair_wall(I, B["stair wall"], B["coat hooks"]); breaker(W, B["breaker panel"]); reset_box(W, D["reset"]["box"]); main_switch(I, B["inside main switch"]); button_lid(I, B["inside main switch"]); extinguisher(I, B["extinguisher"]); stair_grip(I, B["grip at the top stairs"]); indoor(C, [B["climate unit, room"], B["climate unit, garden"]]); trays(C); garden_fan(C)
    return Model("fixtures", I.parts + A.parts + W.parts + C.parts, ("travel", "home"))
