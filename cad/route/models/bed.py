# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Bed with slats, mattress, pillows, back cushions, headboard, ledge, two hooded lamps and the clothes cupboard, in the plan's axes. Sizes: cad/route/bed.yaml. Not checked for load or fire."""
from build123d import Location
from spec import Model
from models.shapes import Group, at_y, at_z, box, front, group, places, rod, rounded, soft
D = group("bed")


def model(p):
    B, _ = places(D); g = Group("INT"); add = lambda n, *a, **k: g.add(n, *a, **k); x0, x1, y0, y1, z0, z1 = B["bed"]; L, W = x1 - x0, y1 - y0; b, m = D["base"], D["mattress"]; kg = lambda s, t: s.volume * 1e-6 / t * D["board"]["kg_m2"]; t = b["t"]; sw, st = b["slat"]; h = b["high"]
    side = box(L, t, h); add("BED-4001", "Side board of the bed base", side, [(x0, y, z0) for y in (y0, y1 - t)], "FIN-QO-PALE", kg=kg(side, t)); s = box(t, W - 2 * t, h); add("BED-4002", "End board of the bed base", s, [(x, y0 + t, z0) for x in (x0, x1 - t)], "FIN-QO-PALE", kg=kg(s, t))
    s = box(L - 2 * t, 25, h - st - .2); add("BED-4003", "Bearer under the slats", s, [(x0 + t, y, z0) for y in (y0 + t, (y0 + y1) / 2 - 12.5, y1 - t - 25)], "FIN-QO-OAK", "wood")
    n = b["slats"]; pitch = (L - 2 * t - sw - 10) / (n - 1); add("BED-4004", "Slat, birch", soft(box(sw, W - 2 * t - 2, st), 2, at_z(st)), [(x0 + t + 5 + i * pitch, y0 + t + 1, z0 + h - st) for i in range(n)], "FIN-QO-OAKTYPED", kg=sw * (W - 32) * st * 1e-9 * p["materials"]["plywood"]["density"]["value"])
    mh = z1 - z0 - h; mt = soft(rounded(L - 8, W - 8, mh, m["corner"]), m["edge"], lambda e: at_z(0)(e) or at_z(mh)(e)); add("BED-4005", "Mattress", mt, [(x0 + 4, y0 + 4, z0 + h + .1)], "FIN-QO-LINEN", "cushion_foam")
    hx = D["front_wall_x"]; q = D["headboard"]; hw, hh, ht = q["size"]; hz = z1 + q["above"]; hb = box(ht, hw, hh); gw, gd = q["groove"]
    for i in range(1, q["panels"]): hb -= box(gd + 1, gw, hh + 2, (ht - gd, hw * i / q["panels"] - gw / 2, -1))
    hb = soft(hb, 1.5, lambda e: abs((e @ .5).X - ht) < 1e-4 and e.length > 50); hy = y0 + (W - hw) / 2; add("BED-4011", "Headboard, painted board in three panels", hb, [(hx, hy, hz)], "FIN-QO-PALE", kg=kg(hb, ht)); k = D["ledge"]
    s = soft(rounded(k["deep"], hw, k["t"], 8), 2, at_z(k["t"])); add("BED-4012", "Ledge over the headboard", s, [(hx, hy, hz + hh)], "FIN-QO-PALE", kg=kg(s, k["t"]))
    def puff(a, c, e, r): return soft(rounded(a, c, e, r), e * .42, lambda q: at_z(0)(q) or at_z(e)(q))
    v = D["pillow"]; a, c, e = v["size"]; gap = (W - v["n"] * c) / (v["n"] + 1); pill = [(x0 + 175, y0 + gap + i * (c + gap), z1 + .2) for i in range(v["n"])]; add("BED-4021", "Pillow", puff(a, c, e, 60), pill, "FIN-QO-LINEN", "cushion_foam")
    v = D["cushion"]; a, c, e = v["size"]; back = puff(e, c, a, 60); gap = (W - v["n"] * c) / (v["n"] + 1); lean = [Location((x0 + 158, y0 + gap + i * (c + gap), z1 + .3)) * Location((0, 0, 0), (0, -90, 0)) for i in range(v["n"])]; add("BED-4022", "Back cushion, moss green wool", back, lean, "FIN-QO-MOSS", "cushion_foam")
    v = D["lamp"]; pd, ph, pt = v["plate"][0], v["plate"][1], v["plate"][2]; hr, hl = v["hood"][0] / 2, v["hood"][1]; arm = v["arm"]
    lamp = soft(box(pt, pd, ph, (0, -pd / 2, 0)), 2, lambda e: abs((e @ .5).X - pt) < 1e-4) + rod(6, arm, (pt - 1, 0, ph / 2), "x") + (rod(hr, hl, (pt + arm, 0, ph / 2 - 55)) - rod(hr - 2, hl - 4, (pt + arm, 0, ph / 2 - 56)))
    at = [(hx, y0 - 60 + y, v["z"] + D["ledge"]["t"] + 130) for y in v["y"]]; add("BED-4031", "Hooded lamp at the bed", lamp, at, "FIN-QO-DARK", kg=.4, label="ASSUMED"); add("BED-4032", "Light of the bed lamp", soft(rod(hr - 4, 8), 1.5, at_z(0)), [(x + pt + arm, y, z + ph / 2 - 30) for x, y, z in at], "FIN-QO-LAMPWARM", "polycarbonate", points={"middle": (0, 0, 8)})
    # clothes cupboard: its doors look at the bed, so local x runs toward the sun side
    c = B["clothes shelf"]; q = D["cupboard"]; T = q["t"]; w, d, h = c[3] - c[2] - D["wall_angle"] - 4, c[1] - c[0], c[5] - c[4]; turn = lambda x, y, z: Location((c[0], c[3], c[4])) * Location((0, 0, 0), (0, 0, -90)) * Location((x, y, z)); lift = D["wall_angle"] + 4
    e = box(T, d - T - 2, h - T); add("STR-4001", "End of the clothes cupboard", e, [turn(x, T + 2, 0) for x in (0, w - T)], "FIN-QO-PALE", kg=kg(e, T)); s = soft(box(w, d, T), 1.5, at_y(0)); add("STR-4002", "Top of the clothes cupboard", s, [turn(0, 0, h - T)], "FIN-QO-PALE", kg=kg(s, T))
    s = box(w - 2 * T, d - T - 20, T); f = q["fixed"]; zs = [lift, f, f + (h - T - f) / 2]; add("STR-4003", "Shelf of the clothes cupboard", s, [turn(T, T + 2, z) for z in zs], "FIN-QO-PALE", kg=kg(s, T))
    s = front(w, f - 4, T, 1.5); add("STR-4004", "Fixed front beside the mattress", s, [turn(0, 0, 0)], "FIN-QO-PALE", kg=kg(s, T)); dw = (w - 4) / 2; s = front(dw, h - T - f - 4, T, 1.5, (26, 9)); add("STR-4005", "Door of the clothes cupboard", s, [turn(i * (dw + 4), 0, f) for i in (0, 1)], "FIN-QO-PALE", kg=kg(s, T))
    return Model("bed", g.parts, ("travel", "home"))
