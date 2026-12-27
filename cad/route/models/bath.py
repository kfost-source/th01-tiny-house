# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Shower, folding basin, mirror, toilet and linen cabinet in the plan's axes. Sizes: cad/route/bath.yaml. Our own shapes on the plan's outlines, no maker's drawing."""
from math import cos, pi, radians, sin
from build123d import Ellipse, Location, Plane, Polyline, Pos, RectangleRounded, extrude, loft, make_face
from spec import Model
from models.shapes import Group, at_z, box, front, group, pebble, pipe, places, rod, rounded, soft, upright
D = group("bath")


def model(p):
    B, _ = places(D); g = Group("BTH"); it = Group("INT"); an = D["wall_angle"] + 2; x0, x1, y0, y1, _z, zt = B["shower"]; t = D["tray"]; sh = D["sheet"]
    X, Y = x1 - x0 - an, y1 - y0 - an; ox, oy = x0 + an, y0 + an; r = t["rim"]; tray = soft(rounded(X, Y, t["high"], t["corner"]), 6, at_z(t["high"])); well = Pos(r, r, t["high"] - 30) * rounded(X - 2 * r, Y - 2 * r, 40, t["corner"] - 10); well = soft(well, 12, at_z(t["high"] - 30)); dx, dy = D["drain"][0] - ox, D["drain"][1] - oy
    tray = tray - well - rod(t["d"] / 2, 60, (dx, dy, t["high"] - 34)) - rod(26, 60, (dx, dy, -5)); under = box(X - 2 * r, Y - 2 * r, t["high"] - 30 - 2 * t["t"], (r, r, -1)) - rod(t["d"] / 2 + 6, 60, (dx, dy, -2)); tray -= under
    g.add("SHW-4001", "Shower tray with raised rim", tray, [(ox, oy, 0)], "FIN-QO-CERAMIC", kg=3.7, label="CALCULATED"); gr = rod(t["d"] / 2 - 1, 3) - rod(5, 4, (0, 0, -.5))
    for i in range(6):
        a = radians(60 * i); gr -= rod(7, 4, (28 * cos(a), 28 * sin(a), -.5))
    g.add("SHW-4002", "Drain cover, brushed steel", gr, [(ox + dx, oy + dy, t["high"] - 33.9)], "FIN-QO-STEEL", "stainless", points={"middle": (0, 0, 0)})
    zb = t["high"] + 2; wx, wz = D["window"]; s = box(X, sh, zt - zb) - box(2000, sh + 2, 3000, (wx - 10 - ox, -1, wz - 10 - zb)); g.add("SHW-4003", "Wall sheet, sun side", s, [(ox, y0 + an - sh - .2, zb)], "FIN-QO-CERAMIC", kg=s.volume * 1.5e-6, label="ASSUMED"); s = box(sh, Y, zt - zb); g.add("SHW-4004", "Wall sheet, step side", s, [(x0 + an - sh - .2, oy, zb)], "FIN-QO-CERAMIC", kg=s.volume * 1.5e-6, label="ASSUMED")
    c = D["curtain"]; R = c["rail"] / 2; zr = zt - 25; rail = pipe([(0, 0, 0), (x1 - 12 - ox, 0, 0), (x1 - 12 - ox, -(y1 - 12 - oy), 0)], c["rail"], 0, 60); g.add("SHW-4005", "Curtain rail round the corner", rail, [(ox, y1 - 12, zr)], "FIN-QO-DARK", kg=.6, label="ASSUMED", points={"start": (0, 0, 0)})
    n = c["waves"] * 16; pts = [(c["pitch"] * i / 16, c["wave"] * sin(2 * pi * i / 16)) for i in range(n + 1)]      # narrow flat strips: every program gets exactly the same cloth
    cloth = extrude(make_face(Polyline(*pts, *[(a, b + c["t"]) for a, b in pts][::-1], close=True)), zr - R - 2 - c["from_floor"])
    long = pts[-1][0]; g.add("SHW-4006", "Shower curtain, drawn aside", cloth, [Location((ox + 20, y1 - 12, c["from_floor"])), Location((x1 - 12, oy + 20, c["from_floor"])) * Location((0, 0, 0), (0, 0, 90))], "FIN-QO-CURTAIN", kg=.6, label="ASSUMED")
    m = D["mixer"]; bl, bd = m["body"]; mix = soft(rod(bd / 2, bl, axis="x"), 3) + rod(10, 40, (55, 0, 0), "y") + rod(10, 40, (bl - 55, 0, 0), "y") + rod(8, 24, (bl / 2, 0, -bd / 2 - 20)); face = y0 + an
    g.add("SHW-4011", "Shower mixer", mix, [Location((m["x"] + bl, face + 40.2, m["z"])) * Location((0, 0, 0), (0, 0, 180))], "FIN-QO-STEEL", kg=1.6, label="ASSUMED")
    h = D["shower_head"]; mx = m["x"] + bl / 2; bar = rod(10, h["z"] - 1250) + rod(13, 36, (0, -34.8, 30), "y") + rod(13, 36, (0, -34.8, h["z"] - 1290), "y"); g.add("SHW-4012", "Rail for the hand shower", bar, [(mx, face + 35, 1250)], "FIN-QO-STEEL", kg=.7, label="ASSUMED", points={"foot": (0, 0, 0)})
    head = rod(h["d"] / 2, 16) + rod(12, 150, (0, 0, 8), "y") ; head = head - rod(h["d"] / 2 - 6, 2, (0, 0, -1)); g.add("SHW-4013", "Hand shower", head, [Location((mx, face + 62 + 150, h["z"] - 60)) * Location((0, 0, 0), (0, 0, 180))], "FIN-QO-STEEL", kg=.3, label="ASSUMED", points={"middle of the head": (0, 0, 16)})
    hose = pipe([(0, 0, 0), (0, 0, -330), (0, 80, -330), (0, 80, 740)], 13, 0, 39); g.add("SHW-4014", "Shower hose", hose, [(mx, face + 40, m["z"] - bd / 2 - 20.2)], "FIN-QO-STEEL", kg=.35, label="ASSUMED", points={"start": (0, 0, 0)})
    # toilet: foot, bowl, seat and lid, foot pedal
    a = B["toilet"]; w, d = a[3] - a[2], a[1] - a[0]; q = D["toilet"]; cy = (a[2] + a[3]) / 2; bz = q["bowl_z"]; bl_, bw = q["base"]; E = lambda z, cx, rx, ry: Plane((cx, 0, z)) * Ellipse(rx, ry)
    body = loft([E(0, 250, bl_ / 2, bw / 2), E(130, 250, bl_ / 2 - 12, bw / 2 - 16), E(bz - 110, 285, 215, 165), E(bz, 300, 235, 185)]); body -= loft([E(bz - 230, 285, 55, 50), E(bz - 120, 300, 150, 115), E(bz + 1, 305, 195, 145)]); body += Pos(45, -150, 0) * rounded(75, 300, bz + 60, 16, 12) - loft([E(bz - 230, 285, 55, 50), E(bz - 120, 300, 150, 115), E(bz + 1, 305, 195, 145)])
    g.add("TOI-4001", "Toilet, foot and bowl", body, [(a[0], cy, 0)], "FIN-QO-CERAMIC", kg=9.6, label="ASSUMED"); ring = extrude(E(0, 340, 215, 183) - E(0, 345, 150, 108), 16); g.add("TOI-4002", "Toilet seat", soft(ring, 4, at_z(16)), [(a[0], cy, bz + .3)], "FIN-QO-CERAMIC", kg=1.0, label="ASSUMED")
    lid = soft(extrude(E(0, 340, 217, 185), 14), 5, at_z(14)); g.add("TOI-4003", "Toilet lid", lid, [(a[0], cy, bz + 16.6)], "FIN-QO-CERAMIC", kg=1.2, label="ASSUMED"); u, v, k = q["pedal"]; g.add("TOI-4004", "Foot pedal of the toilet", pebble(v, u, k, 5, 4), [(a[0] + 450, cy - u / 2, 30)], "FIN-QO-BLACK", kg=.2, label="ASSUMED")
    # folding basin on the bath wall, shut, and the mirror over it. They look toward the shower
    a = B["basin"]; w, d, h = a[3] - a[2], a[1] - a[0], a[5] - a[4]; k = D["basin"]["wall"]; at = lambda x, y, z: Location((a[0], a[3], a[4])) * Location((0, 0, 0), (0, 0, -90)) * Location((x, y, z)); case = soft(box(w, d - 16, h, (0, 16, 0)), 10, lambda e: e.length > 50 and abs((e @ 0).Y - (e @ 1).Y) > 50) - box(w - 2 * k - 8, d - 16 - k, h - 2 * k - 8, (k + 4, 15, k + 4))
    g.add("FIX-4001", "Basin, housing on the wall", case, [at(0, 0, 0)], "FIN-QO-CERAMIC", kg=4.0, label="ASSUMED"); leaf = soft(box(w, 15, h), 6, lambda e: abs((e @ .5).Y) < 1e-4) + extrude(Plane.XZ.offset(-15) * Pos(w / 2, h / 2) * RectangleRounded(w - 30, h - 50, 40), -55); leaf -= extrude(Plane.XZ.offset(-20) * Pos(w / 2, h / 2) * RectangleRounded(w - 38, h - 58, 36), -60); g.add("FIX-4002", "Basin that folds down, shut", leaf, [at(0, 0, 0)], "FIN-QO-CERAMIC", kg=3.5, label="ASSUMED")
    g.add("FIX-4003", "Pull of the basin", pebble(90, 10, 14, 4, 3), [at(w / 2 - 45, -10.1, h - 50)], "FIN-QO-DARK", "aluminium"); mw, mh, mt = D["mirror"]["size"]; mw = min(mw, w); s = soft(rounded(mw, mh, mt, 30), 1, at_z(mt)); wall = B["bath wall"]; g.add("FIX-4004", "Mirror over the basin", s, [Location((wall[0] - .2, a[3] - (w - mw) / 2 - mw, D["mirror"]["z"])) * Location(Plane((0, 0, 0), x_dir=(0, 1, 0), z_dir=(-1, 0, 0))) * Location((0, -mh, 0))], "FIN-QO-MIRROR", "glass")
    # linen cabinet: door toward the room, top to stand on
    a = list(B["linen cabinet"]); a[1] = D["linen_ends"]; T = D["board"]["t"]; w, d, h = a[1] - a[0], a[3] - a[2] - an, a[5] - a[4]; kg = lambda s: s.volume * 1e-6 / T * D["board"]["kg_m2"]; at = lambda x, y, z: Location((a[1], a[3], a[4])) * Location((0, 0, 0), (0, 0, 180)) * Location((x, y, z)); s = box(T, d - T - 2, h - 18); it.add("STR-4011", "End of the linen cabinet", s, [at(x, T + 2, 0) for x in (0, w - T)], "FIN-QO-PALE", kg=kg(s)); s = box(w - 2 * T, d - T - 2, T); it.add("STR-4012", "Floor of the linen cabinet", s, [at(T, T + 2, z) for z in (30, 220)], "FIN-QO-PALE", kg=kg(s))
    it.add("STR-4013", "Top of the linen cabinet, not slippery", soft(box(w, d, 18), 3, lambda e: at_z(18)(e) and e.length > 50), [at(0, 0, h - 18)], "FIN-QO-BATHFLOOR", kg=1.6, label="ASSUMED"); s = front(w, h - 18 - 4, T, 1.5, (26, 9)); it.add("STR-4014", "Door of the linen cabinet", s, [at(0, 0, 0)], "FIN-QO-PALE", kg=kg(s))
    a = wall; s = soft(box(a[1] - a[0], a[3] - a[2] - an, a[5] - 4), 3, lambda e: upright(e) and (e @ .5).Y > 100); it.add("LIN-4011", "Bath wall", s, [(a[0], a[2] + an, 4)], "FIN-QO-WALL", kg=10, label="ASSUMED")
    return Model("bath", g.parts + it.parts, ("travel", "home"))
