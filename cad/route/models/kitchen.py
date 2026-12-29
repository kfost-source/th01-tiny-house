# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Kitchen row with real fronts, worktop, sink, tap, hob, refrigerator, hood and drawers, in the plan's axes. Sizes: cad/route/kitchen.yaml.

Every part has its own axes and stands at a place taken from the plan's blocks, so a new floor plan moves it. Visible faces look toward y = 0.
Drawn shut, as on the road; state "home" is the same, state "open" shows the doors of refrigerator and sink and the top drawer under the hob open, the others stay shut. Not checked for strength, fire or water.
"""
from build123d import Location, Plane, Polyline, Pos, RectangleRounded, Rot, extrude, fillet, make_face
from spec import Model, swing
from models import outdoor_units
from models.ceiling_water import worktop_hole
from models.shapes import Group, at_z, box, front, group, pipe, places, rod, rounded, soft, tray, upright
D = group("kitchen")


def model(p):
    B, _ = places(D); g = Group("INT"); add = lambda n, *a, **k: g.add(f"KIT-{n}", *a, **k)
    T, gap, grip, r = D["board"]["t"], D["gap"], D["grip"], D["board"]["edge"]; W = D["wheel_cover"]; ang = D["wall_angle"] + 2
    kg = lambda s, m2=D["board"]["kg_m2"] + D["board"]["finish_kg_m2"], t=T: s.volume * 1e-6 / t * m2      # a board weighs by its area
    steel = p["materials"]["stainless"]["density"]["value"] * 1e-9
    st = {}                                                     # part number: places when open

    def board(n, name, s, at, finish="FIN-QO-FIREPALE", **k): add(n, name, s, at, finish, kg=kg(s), **k)

    # ---- worktop: one steel sheet over hob block, refrigerator and sink, folded down in front, on a board that cannot burn
    a, b, c = B["worktop, one piece"], B["worktop beside the sink"], B["kitchen"]; w = D["worktop"]; x0, x1, x2 = a[0], a[1], c[1]; yf, ys, yb = a[2], b[2], a[3]; top = a[5]; t = w["sheet"]; lx, ly = x2 - x0, yb - yf; step, back = x1 - x0, ys - yf
    fire = B["fire board behind the hob"]; F = lambda e=0, u=0: [(e, e), (step - e, e), (step - e, back + e), (lx - e, back + e), (lx - e, ly - ang), (lx - ang, ly - ang), (lx - ang, ly - u), (e, ly - u)]
    cr = w["corner"]
    def plate(q, z, h, cr=0):
        """cr rounds the two upright corners that stand into the aisle."""
        f = make_face(Polyline(*q, close=True)); return Pos(0, 0, z) * extrude(fillet([v for v in f.vertices() if any(abs(v.X - a) + abs(v.Y - b) < 1e-4 for a, b in q[:2])], cr) if cr else f, h)
    sheet = plate(F(), 0, w["lip"], cr) - plate(F(t), -1, w["lip"] - t + 1, cr - t)            # a flat pan upside down, then the lips at wall and corner are taken away
    sheet -= box(lx + 2, ang + 2, w["lip"] - t, (-1, ly - ang - 1, 0))
    k = D["sink"]; sx, sy = k["opening"]; ox, oy = lx - k["from_end"] - sx, back + k["from_front"]; hole = lambda o, z, h: Pos(ox + sx / 2, oy + sy / 2, z) * extrude(RectangleRounded(sx + 2 * o, sy + 2 * o, k["corner"] + o), h)
    tapx, tapy = ox + sx / 2, oy + sy + 38; sheet -= hole(0, -1, w["lip"] + 2); sheet -= rod(14, w["lip"] + 2, (tapx, tapy, -1))
    v = worktop_hole(); v = [v[0] - x0, v[1] - x0, v[2] - yf, v[3] - yf]; way = box(v[1] - v[0] + .2, v[3] - v[2] + .2, 200, (v[0] - .1, v[2] - .1, -50)); sheet -= way      # pipes and hose go down behind the sink
    sheet = soft(sheet, 1.0, lambda e: at_z(w["lip"])(e) and e.length > 100 and (e @ .5).Y < back + 1 and (e @ .5).X > 1 )
    add(4001, "Worktop, one brushed steel sheet with turned-down lip", sheet, [(x0, yf, top - w["lip"])], "FIN-QO-STEEL", "stainless", points={"wall corner": (0, ly, w["lip"] - 1)})
    core = plate(F(t + .3), 0, w["core"], cr - t - .3) - hole(k["rim"] + 1, -1, w["core"] + 2) - rod(18, w["core"] + 2, (tapx, tapy, -1)) - way
    cut = c[0] + T / 2 - x0      # the two cores meet over the end of the sink cupboard
    for n, name, piece, m2 in ((4002, "Core of the worktop near the hob, mineral board, not chosen", core & box(cut - .1, 2000, 100, (0, -1, -1)), w["mineral_kg_m2"]), (4005, "Core of the worktop at the sink, light board, not chosen", core & box(2000, 2000, 100, (cut + .1, -1, -1)), w["light_kg_m2"])):
        piece = piece.solids()[0]; add(n, name, piece, [(x0, yf, top - t - w["core"])], "FIN-QO-BOARDRAW", kg=piece.volume * 1e-6 / w["core"] * m2, label="ASSUMED")
    sz, sh = D["strip"]["size"]; z = top - t - w["core"] - sh
    for n, l, q in ((4003, step - 40, (x0 + 20, yf + D["strip"]["back"])), (4004, lx - step - 60, (x0 + step + 20, ys + D["strip"]["back"]))): add(n, "Warm lamp strip under the lip" + ("" if n == 4003 else ", sink side"), soft(box(l, sz, sh), 2, lambda e: at_z(0)(e) and e.length > 50), [(*q, z)], "FIN-QO-LAMPGLASS", "glass")      # glass, not plastic: closer than 560 mm to the pan

    # ---- sink, waste, trap, tap
    e, h = k["wall"], k["deep"]; X, Y = sx + 2 * k["rim"], sy + 2 * k["rim"]; ctr = Pos(X / 2, Y / 2, 0)
    bowl = ctr * extrude(RectangleRounded(sx, sy, k["corner"]), h); bowl = fillet(bowl.edges().filter_by(lambda q: at_z(0)(q)), 18); inner = ctr * Pos(0, 0, e) * extrude(RectangleRounded(sx - 2 * e, sy - 2 * e, k["corner"] - e), h); inner = fillet(inner.edges().filter_by(lambda q: at_z(e)(q)), 17)
    rim = ctr * Pos(0, 0, h - e) * extrude(RectangleRounded(X, Y, k["corner"] + k["rim"]), e); bowl = (bowl + rim) - inner - ctr * rod(k["waste"] / 2 - 12, 40, (0, 0, -20))
    sinkat = (x0 + ox - k["rim"], yf + oy - k["rim"], top - t - h); add(4011, "Sink bowl, pressed steel, welded under the worktop", bowl, [sinkat], "FIN-QO-STEEL", "stainless")
    q = k["waste"] / 2; mid = (sinkat[0] + X / 2, sinkat[1] + Y / 2); waste = rod(q, 2.0, (0, 0, e)) + rod(q - 12.5, 34, (0, 0, -32)) - rod(q - 14.5, 40, (0, 0, -34))
    for i in range(-3, 4): waste += box(2 * (q - 14), 3, 2, (-(q - 14), i * 8 - 1.5, e)) & rod(q - 13, 2, (0, 0, e))
    add(4012, "Strainer and waste of the sink", waste, [(*mid, sinkat[2])], "FIN-QO-STEEL", "stainless", points={"middle of the waste": (0, 0, e + 2)})
    d = D["drain"]; a_, b_ = d["x"], d["y"]; mx_, my_ = mid; z_ = sinkat[2] - 32.2; way = [(0, 0, 0), (0, 0, d["bend_z"][0] - z_), (a_ - mx_, b_ - my_, d["bend_z"][1] - z_), (a_ - mx_, b_ - my_, .2 - z_)]; drain = pipe(way, d["pipe"], d["wall"], 50) + (rod(d["trap"][0] / 2, d["trap"][1], (0, 0, d["trap"][2] - z_)) - rod(d["pipe"] / 2 - d["wall"], d["trap"][1] + 2, (0, 0, d["trap"][2] - z_ - 1)))
    add(4013, "Drain pipe of the sink with upright dry trap, to the hole in the floor", drain, [(*mid, z_)], "FIN-QO-PIPE", "polyethylene", points={"inlet": (0, 0, 0)})
    a_ = D["tap"]; (br, bh), (cr, ch) = a_["base"], a_["body"]; tb = a_["tube"]; R = a_["reach"] / 2
    neck = pipe([(0, 0, bh), (0, 0, a_["up"]), (0, -2 * R, a_["up"]), (0, -2 * R, a_["up"] - 95)], tb, 0, R - .5)
    tap = soft(rod(br, bh), 1.5, at_z(bh)) + soft(rod(cr, ch, (0, 0, 0)), 2, at_z(ch)) + neck + rod(tb / 2 + 1.5, 16, (0, -2 * R, a_["up"] - 95)) + rod(9, 24, (cr - 4, 0, ch - 28), "x"); tap -= rod(7.5, 6, (0, -2 * R, a_["up"] - 96))
    add(4014, "Tap with swan neck", tap, [(x0 + tapx, yf + tapy, top)], "FIN-QO-STEEL", "stainless", points={"foot": (0, 0, 0)})
    lever = soft(box(9, a_["lever"], 6), 2.5, lambda e: e.length > 20); add(4015, "Lever of the tap", lever, [(x0 + tapx + cr + 20.1, yf + tapy - a_["lever"] + 8, top + ch - 19)], "FIN-QO-STEEL", "stainless")

    # ---- cupboard under the sink: two ends, floor, rails, door, plinth, feet
    X0, X1, Y0, Y1 = c[:4]; foot = D["plinth"]["foot"]; under = top - w["lip"] - 4; Yb = Y1 - ang; dep = Yb - (Y0 + T + 2); H = top - t - w["core"]; Xr = X1 - t - .4      # the ends carry the worktop: up to its core, and inside its rear lip
    end = lambda hh, y=dep: soft(box(T, y, hh), 1, lambda e: upright(e) and abs((e @ 0).Y) < 1e-4)
    notch = box(T + 2, 30, sh + 2, (-1, -1, H - foot - sh - 1)); board(4021, "End of the sink cupboard", end(H - foot) - notch, [(X0, Y0 + T + 2, foot)]); hy, hz = outdoor_units.D["end_board"]["at"]; board(4029, "End of the sink cupboard at the rear wall, with a hole for the warm trays' drain", end(H - foot) - notch - rod(outdoor_units.D["end_board"]["hole"] / 2, T + 2, (-1, hy - Y0 - T - 2, hz - foot), "x"), [(Xr - T, Y0 + T + 2, foot)]); iw = Xr - X0 - 2 * T      # room for the lamp strip
    dn = D["drain"]; board(4022, "Floor of the sink cupboard, on the feet, with a hole for the drain", box(iw, dep, T) - rod(dn["d"] / 2, T + 2, (dn["x"] - X0 - T, dn["y"] - Y0 - T - 2, -1)), [(X0 + T, Y0 + T + 2, foot)]); board(4023, "Rail at the wall, sink cupboard", box(iw, T, 90), [(X0 + T, Yb - T, z) for z in (300, 520)])
    lo = D["plinth"]["high"] + gap; lw = (X1 - X0 - 2 * gap) / 2; leaf = [(X0 + gap / 2 + i * (lw + gap), Y0, lo) for i in (0, 1)]; door = front(lw, under - lo, T, r, grip); board(4024, "Door under the sink, one of two leaves", door, leaf)      # two small leaves: one wide door would stand in front of the rear exit
    st["TH01-INT-KIT-4024-A"] = [swing(Location(leaf[0]), (X0 + gap / 2, Y0, 0), (0, 0, -1), D["door_open"], 1)[-1], swing(Location(leaf[1]), (X1 - gap / 2, Y0, 0), (0, 0, 1), D["door_open"], 1)[-1]]
    cup, cd = D["hinge"]["cup"]; al, aw, ah = D["hinge"]["arm"]; hin = rod(cup / 2, cd, (0, 0, 0), "y") + box(al, 3, aw, (-10, cd, -aw / 2)) + box(12, al - 12, aw, (al - 22, cd, -aw / 2))
    # Hinges stand inside the cupboard only: the door is one block without cup holes until the inserts of the board are designed.
    hin = hin - rod(cup / 2 + 1, cd - .1, (0, -.1, 0), "y"); add(4025, "Hinge, arm on the cupboard's end", hin, [(Xr - T - 48.2, Y0 + T + 2 - cd + .1, z) for z in (lo + 110, under - 110)] + [Location((X0 + T + 48.2, Y0 + T + 2 - cd + .1, z)) * Location((0, 0, 0), (0, 180, 0)) for z in (lo + 110, under - 110)], "FIN-QO-ZINC", kg=D["hinge"]["kg"], label="ASSUMED")
    plinth = lambda l: box(l, 12, D["plinth"]["high"] - 4)
    footp = soft(rod(16, 6) + rod(9, foot - 5, (0, 0, 5)) , 1.2, at_z(0)); feet = [(X0 + 40, Y0 + 125), (X1 - 60, Y0 + 125), (X0 + 40, Yb - 40), (X1 - 60, Yb - 40)]

    # ---- cupboard under the hob: three drawers between the fire wall and the sink cupboard
    f = B["fire wall beside the fridge"]; o = B["hob block"]; hx0, hx1 = o[0], o[1]
    wall = soft(box(f[1] - f[0], Yb - f[2], H), 1, lambda e: upright(e) and abs((e @ 0).Y) < 1e-4); wall -= box(100, 400, W["top"] + 4, (-20, Y1 - W["inward"] - 4 - f[2], -1)); add(4030, "Wall beside the refrigerator, must not burn, board not chosen", wall, [(f[0], f[2], 0)], "FIN-QO-FIREPALE", kg=4 * wall.volume / ((f[1] - f[0]) * (Y1 - f[2]) * f[5]), label="ASSUMED")
    hw = hx1 - hx0; n = 3; z0 = lo; fh = (under - z0 - (n - 1) * gap) / n; fz = [z0 + i * (fh + gap) for i in range(n)]; dr = D["drawer"]; sl, sH = D["slide"]
    face = front(hw - gap, fh, T, r, grip); board(4031, "Drawer front under the hob", face, [(hx0 + gap / 2, Y0, z) for z in fz])
    bw = hw - 2 * (sl + 1); full = Yb - Y0 - T - 20; short = Y1 - W["inward"] - 12 - Y0 - T
    db = lambda ww, dd, hh: tray(ww, dd, hh, dr["t"]); dkg = lambda ww, dd, hh: (ww * dd + 2 * (ww + dd) * hh) * 1e-6 * dr["kg_m2"]
    add(4032, "Drawer box under the hob, folded steel", tray(bw, full, dr["side"], 1.0, 6), [(hx0 + sl + 1, Y0 + T, z + 30) for z in fz[1:]], "FIN-QO-STEEL", "stainless"); add(4033, "Lowest drawer box, shorter at the wheel cover", db(bw, short, dr["side"]), [(hx0 + sl + 1, Y0 + T, fz[0] + 30)], "FIN-QO-OAK", kg=dkg(bw, short, dr["side"]))
    slide = lambda l: box(sl - 1, l, sH) - box(sl, l + 2, sH - 12, (3, -1, 6)); add(4034, "Drawer slide", slide(full - 10), [(hx0 + .5, Y0 + T + 4, z + 60) for z in fz[1:]] + [Location((hx1 - .5, Y0 + T + 4 + full - 10, z + 60)) * Location((0, 0, 0), (0, 0, 180)) for z in fz[1:]], "FIN-QO-ZINC", kg=.6, label="ASSUMED")
    add(4035, "Drawer slide, short", slide(short - 10), [(hx0 + .5, Y0 + T + 4, fz[0] + 60), Location((hx1 - .5, Y0 + T + 4 + short - 10, fz[0] + 60)) * Location((0, 0, 0), (0, 0, 180))], "FIN-QO-ZINC", kg=.4, label="ASSUMED")
    out = lambda at, y: [Location((0, -y, 0)) * (q if isinstance(q, Location) else Location(q)) for q in at]
    board(4026, "Plinth, recessed, under hob and sink", plinth(X1 - ang - hx0 - 4), [(hx0 + 2, Y0 + D["plinth"]["back"], 2)], finish="FIN-QO-DARK"); add(4027, "Adjustable foot", footp, [(*q, 0) for q in feet], "FIN-QO-PIPEDARK", "polyethylene", points={"middle of the foot": (0, 0, 0)})

    d = D["drain"]; bx, by_ = d["cover"]; y9 = Y0 + D["plinth"]["back"] - .2; cv = box(bx, y9 - by_, 66) - box(bx - 6, y9 - by_ + 1, 70, (3, 3, -1)); board(4028, "Small box of the plinth round the drain pipe", cv, [(d["x"] - bx / 2, by_, 2)], finish="FIN-QO-DARK")

    # ---- refrigerator, our own drawing on the published outer size
    q = B["fridge"]; v = D["fridge"]; ai, dt = v["air"], v["door"]; fw, fd, fh_ = q[1] - q[0] - 2 * ai, q[3] - q[2] - ang - 4, q[5] - q[4] - ai; at = (q[0] + ai, q[2], q[4]); vh = 46
    body = soft(box(fw, fd - dt - 6, fh_, (0, dt + 6, 0)), 3, lambda e: upright(e)); body -= box(fw - 40, 60, vh - 14, (20, dt, 6)); body -= box(fw - 50, fd - dt - 70, fh_ - 110, (25, dt, 85))
    add(4041, "Refrigerator, cabinet", body, [at], "FIN-QO-CERAMIC", kg=v["kg"] * .72, label="ASSUMED")
    bt_, by = 9, Y1 - W["inward"] - 8; bh2 = q[4] - bt_ - .2; b0 = q[2] + 40; base = box(fw, Yb - b0, bt_, (0, 0, bh2)); base += box(T, by - b0, bh2) + box(T, by - b0, bh2, (fw - T, 0, 0)) + box(fw, T, bh2)
    add(4046, "Base of the refrigerator, in front of the wheel cover", base, [(at[0], b0, 0)], "FIN-QO-DARK", kg=(fw * (Yb - b0) + 2 * (by - b0) * bh2 + fw * bh2) * 1e-6 * D["board"]["kg_m2"], label="ASSUMED")
    dh = fh_ - vh - 2; dor = soft(box(fw, dt, dh), 6, lambda e: abs((e @ 0).Y) < 1e-4 and abs((e @ 1).Y) < 1e-4); dor -= extrude(RectangleRounded(v["rail"][0], v["rail"][1], 14), 17).moved(Location((36, -.5, dh - 120), (-90, 0, 0)))
    da = (at[0], at[1], at[2] + vh); add(4042, "Refrigerator door, steel front", dor, [da], "FIN-QO-FIREPALE", kg=v["kg"] * .24, label="ASSUMED")
    seal = box(fw - 24, 6, dh - 24) - box(fw - 52, 8, dh - 52, (14, -1, 14)); add(4043, "Door seal of the refrigerator", soft(seal, 2, lambda e: e.length > 100 and abs((e @ 0).Y - 6) < 1e-4 and abs((e @ 1).Y - 6) < 1e-4), [(da[0] + 12, da[1] + dt, da[2] + 12)], "FIN-QO-SEAL", "rubber")
    pull = soft(rounded(v["rail"][0] - 6, v["rail"][1] - 6, 3, 11), .8, at_z(3)); add(4044, "Grip plate of the refrigerator door", pull, [Location((36 + da[0] - (v["rail"][0] - 6) / 2, da[1] + 16.4, da[2] + dh - 120 - (v["rail"][1] - 6) / 2)) * Location((0, 0, 0), (90, 0, 0))], "FIN-QO-DARK", "aluminium")
    grille = box(fw - 44, 4, vh - 18)
    for i in range(int((fw - 80) // 12)): grille -= box(6, 6, vh - 30, (20 + i * 12, -1, 6))
    add(4045, "Air grille under the refrigerator door", grille, [(at[0] + 22, at[1] + dt + 8.95, at[2] + 9.95)], "FIN-QO-DARK", "aluminium"); axis = (da[0] + fw - dt / 2, da[1] + dt / 2, 0)      # as far in as the door is thick, so the open door stays in front of its own cabinet
    for m, pl in (("4042", da), ("4043", (da[0] + 12, da[1] + dt, da[2] + 12)), ("4044", None)):
        o_ = next(z for z in g.parts if z.number == f"TH01-INT-KIT-{m}-A"); st[o_.number] = [swing(o_.at[0], axis, (0, 0, 1), 90, 1)[-1]]

    # ---- hob on the worktop
    L, M, N = D["hob"]["size"]; fr, fh2 = D["hob"]["foot"]; gl = D["hob"]["glass"]; hx, hy = D["pan_x"] - L / 2, yf + 45; hk = D["hob"]["kg"]
    case = soft(rounded(L - 8, M - 8, N - gl - fh2, 14), 3, at_z(0))
    for i in range(9): case -= box(6, 40, 26, (60 + i * 21, M - 30, 30))
    case -= box(150, 5, 34, ((L - 8) / 2 - 75, -1, 26)); add(4051, "Hob, housing with air slots", case, [(hx + 4, hy + 4, top + fh2)], "FIN-QO-BLACK", kg=hk - 1.7, label="ASSUMED")
    zone, ring = D["hob"]["zone"], .4; cx, cy = L / 2, M - 45 - zone / 2; glass = soft(rounded(L, M, gl, 16), 1.2, at_z(gl))
    groove = lambda rr, ww, dd: (rod(rr, dd, (cx, cy, gl - dd)) - rod(rr - ww, dd, (cx, cy, gl - dd))); glass -= groove(zone / 2, 2, ring); keys = [(cx + (i - 2) * 38, 46) for i in range(5)]
    for x, y in keys: glass -= rod(8, ring, (x, y, gl - ring)) - rod(6.6, ring, (x, y, gl - ring))
    add(4052, "Hob glass", glass, [(hx, hy, top + N - gl)], "FIN-QO-HOBGLASS", "glass"); add(4053, "Printed ring on the hob glass", rod(zone / 2, ring) - rod(zone / 2 - 2, ring), [(hx + cx, hy + cy, top + N - ring)], "FIN-QO-MARK", "glass", points={"middle": (0, 0, 0)})
    add(4054, "Printed key on the hob glass", rod(8, ring) - rod(6.6, ring), [(hx + x, hy + y, top + N - ring) for x, y in keys], "FIN-QO-MARK", "glass", points={"middle": (0, 0, 0)}); add(4055, "Foot of the hob", rod(fr, fh2), [(hx + x, hy + y, top) for x in (40, L - 40) for y in (40, M - 40)], "FIN-QO-SEAL", "rubber", points={"middle": (0, 0, 0)})

    # ---- wall behind the hob, hood, duct
    q = list(B["fire board behind the hob"]); q[1] = max(q[1], D["pan_x"] + D["no_burn"]); u = D["hood_outlet"]; bw_, bt, bh_ = q[1] - q[0], 10, q[5] - ang - .2 - q[4]; en = box(bw_, bt, bh_) - rod(u["d"] / 2 + 2, bt + 2, (u["x"] - q[0], -1, u["z"] - q[4]), "y"); add(4061, "Wall behind the hob, white enamelled steel on board", en, [(q[0], q[3] - bt, q[4])], "FIN-QO-ENAMEL", kg=12.0, label="ASSUMED")
    q = list(B["hood"]); v = D["hood"]; up_ = max(0, top + D["hob"]["size"][2] + v["above_hob"] - q[4]); q[4] += up_; q[5] += up_; Lh, Mh, Nh = q[1] - q[0], q[3] - q[2] - .5, q[5] - q[4]; s = v["sheet"]; low = v["edge"]
    solid = lambda i: extrude(Plane.YZ * make_face(Polyline((i, 0 if not i else -1), (i, low - i * .4), (Mh * .45, Nh - i), (Mh - i, Nh - i), (Mh - i, 0 if not i else -1), close=True)), Lh - 2 * i).moved(Location((i, 0, 0)))
    dx, dy = u["x"] - q[0], Mh - 90; fx, fy, fz_ = v["filter"]; px = [(Lh / 2 - fx - 10), (Lh / 2 + 10)]; plate_ = box(Lh - 2 * s, Mh - 2 * s, s, (s, s, 12))
    for x in px: plate_ -= box(fx - 16, fy - 16, 4, (x + 8, 48, 11))
    hood = (soft(solid(0), 2, lambda e: abs((e @ .5).Y) < 1e-3) - solid(s)) + plate_ - rod(u["d"] / 2 - 1, 20, (dx, dy, Nh - 10)); add(4062, "Hood, folded steel", hood, [(q[0], q[2], q[4])], "FIN-QO-STEEL", kg=v["kg"] - 1.2, label="ASSUMED")
    fil = box(fx, fy, v["filter"][2])
    for i in range(v["slots"]): fil -= box(fx - 40, 14, 3, (20, 22 + i * (fy - 44) / v["slots"], -1)); fil -= box(fx - 40, 14, 3, (20, 22 + i * (fy - 44) / v["slots"] + 8, v["filter"][2] - 2))
    add(4063, "Grease filter of the hood", fil, [(q[0] + x, q[2] + 40, q[4] + 13.1) for x in px], "FIN-QO-ALU", kg=.4, label="ASSUMED"); add(4064, "Lamp of the hood", soft(rod(24, 6), 1, at_z(0)), [(q[0] + x, q[2] + 28, q[4] + 5.9) for x in (130, Lh - 130)], "FIN-QO-LAMPGLASS", "glass", points={"middle": (0, 0, 6)})
    dz = u["z"] - q[5]; duct = pipe([(0, 0, .2), (0, 0, dz), (0, q[2] + Mh + 9.5 - (q[2] + dy), dz)], u["d"], .8, 62) if q[2] + Mh + 9.5 - (q[2] + dy) > 62 else None
    add(4065, "Duct from the hood to the wall", duct, [(q[0] + dx, q[2] + dy, q[5])], "FIN-QO-STEEL", "stainless", points={"start": (0, 0, .2)})

    # ---- pull-out for pots and the food drawers toward the entrance
    q = B["pots pull-out"]; pw, pd, ph = q[1] - q[0], q[3] - q[2], q[5] - q[4]; face = front(pw - gap, ph - gap, T, r, grip); board(4071, "Front of the pull-out for pots", face, [(q[0] + gap / 2, q[2], q[4] + gap / 2)])
    bk = tray(pw - 40, pd - T - 50, 110, 1.2, 12); lev = [z for z in (30, 400) if z + 110 < ph - 20]; add(4072, "Basket of the pull-out, folded steel", bk, [(q[0] + 20, q[2] + T, q[4] + z) for z in lev], "FIN-QO-STEEL", "stainless"); rw = 17.6; left, right = q[0] - 2, q[1] - 1.5 - rw; bars = box(rw, pd - T - 60, 20); add(4073, "Runner of the pull-out", bars, [(x, q[2] + T + 5, q[4] + z + 30) for x in (left, right) for z in lev], "FIN-QO-ZINC", kg=.7, label="ASSUMED")
    q = list(B["food drawers"]); d = B["pots pull-out"][2] - q[2]; q[2], q[3] = q[2] + d, q[3] + d; q[3] = min(q[3], B["pots pull-out"][3], B["kitchen"][3] - ang); assert q[3] - q[2] >= 400, "too little depth left for the food drawers"      # flush with the pull-out below, no edge at hip height; no deeper than the pull-out, cables may rise behind
    dh = (q[5] - q[4] - 3 * gap / 2) / 2; at = [(q[0] + gap / 2, q[2], q[4] + gap / 2 + i * (dh + gap)) for i in (0, 1)]; at[1] = (at[1][0], at[1][1], q[5] - gap / 2 - dh + gap / 2 - 0) if at[1][2] + dh > q[5] else at[1]
    dh -= gap; at = [(q[0] + gap / 2, q[2], q[4] + 2 + i * (dh + gap)) for i in (0, 1)]; board(4081, "Front of a food drawer, metal", front(pw - gap, dh, T, r, grip), at)
    add(4082, "Food drawer, folded steel", tray(pw - 40, q[3] - q[2] - T - 10, dh - 50, 1.0, 6), [(x + 18, y + T, z + 12) for x, y, z in at], "FIN-QO-STEEL", "stainless"); add(4083, "Runner of a food drawer", box(rw, q[3] - q[2] - T - 20, 20), [(u, y + T + 5, z + 30) for u in (left, right) for x, y, z in at], "FIN-QO-ZINC", kg=.5, label="ASSUMED")
    z0 = B["pots pull-out"][4]; add(4084, "Steel side that carries the drawers, hung under the power bay", box(1.5, q[3] - q[2] - T - 2, B["power bay"][4] - z0), [(q[1] - 1.5, q[2] + T + 2, z0)], "FIN-QO-STEEL", "stainless")      # the other runners sit on bay panel 1

    # ---- fire blanket in its case
    q = B["fire blanket"]; s = soft(rounded(q[1] - q[0], q[3] - q[2] - 2, q[5] - q[4], 5), 2, at_z(q[5] - q[4])); add(4091, "Fire blanket in its case", s, [(q[0], q[2], q[4])], "FIN-QO-SAFETY", kg=1.0, label="ASSUMED"); add(4092, "Pull tab of the fire blanket", soft(box(12, 2, 45), .6, upright), [(q[0] + x, q[2] - 2.1, q[4] - 20) for x in (18, 50)], "FIN-QO-BLACK", kg=.01, label="ASSUMED"); add(4093, "Glued bracket of the fire blanket", box(q[1] - q[0] - 10, 1.8, 120), [(q[0] + 5, q[3] - 1.9, q[4] + 60)], "FIN-QO-STEEL", "stainless")

    # ---- housing of the power bay: two ends, floor and two closed panels. What stands inside is not decided and not drawn
    q = B["power bay"]; w, h = q[1] - q[0], q[5] - q[4]; dd = q[3] - ang - q[2] - T - 2; lin = lambda n, *a, **k: g.add(f"LIN-{n}", *a, **k)
    for n, x, fin, name in ((4001, q[0], "FIN-QO-FIREPALE", "toward the entrance"), (4002, q[1] - T, "FIN-QO-ENAMEL", "toward the hob")): s = end(h, dd); lin(n, f"End of the power bay's housing, {name}", s, [(x, q[2] + T + 2, q[4])], fin, kg=kg(s) * 1.6, label="ASSUMED")
    s = box(w - 2 * T, dd, T); lin(4003, "Floor of the power bay's housing", s, [(q[0] + T, q[2] + T + 2, q[4])], "FIN-QO-FIREPALE", kg=kg(s) * 1.6, label="ASSUMED")
    fx = D["bay"]["fixed"]; dw = (w - fx - 2 * gap) / 2; hd = h - D["bay"]["rail"]; dm, deep, inset = D["bay"]["screw"]; sc = [(x, z) for z in (inset, hd / 2, hd - inset) for x in (inset, dw - inset)]; at = [(q[0] + i * (dw + gap), q[2], q[4]) for i in (0, 1)]
    s = front(dw, hd, T, r) - [rod(dm / 2 + .3, deep, (x, -.01, z), "y") for x, z in sc]; lin(4004, "Closed panel of the power bay, comes off only with the power off", s, at, "FIN-QO-FIREPALE", kg=kg(s) * 1.6, label="ASSUMED"); lin(4007, "Head of a screw that stays in the panel", rod(dm / 2, deep - .6, axis="y") - box(1.2, 1.5, dm + 2, (-.6, -.5, -dm / 2 - 1)), [(a[0] + x, a[1] + .3, a[2] + z) for a in at for x, z in sc], "FIN-QO-STEEL", "stainless")
    s = box(w - fx - gap, T, h - hd - gap); lin(4006, "Fixed rail over the panels of the power bay", s, [(q[0], q[2], q[4] + hd + gap)], "FIN-QO-FIREPALE", kg=kg(s) * 1.6, label="ASSUMED")
    s = soft(box(fx, T, h), D["bay"]["corner"], lambda e: upright(e) and abs((e @ 0).X - fx) < 1e-4 and abs((e @ 0).Y) < 1e-4); lin(4005, "Fixed strip of the power bay for the fire blanket, corner rounded", s, [(q[1] - fx, q[2], q[4])], "FIN-QO-FIREPALE", kg=kg(s) * 1.6, label="ASSUMED")

    pulled = {"4031": 300, "4032": 300, "4033": 0, "4071": 0}      # top drawer of the hob cupboard stands open in state "open"
    for q in g.parts:
        if q.number in st: q.states["open"] = st[q.number]
    for m, i in (("4031", 2), ("4032", 1)):
        q = next(z for z in g.parts if z.number == f"TH01-INT-KIT-{m}-A"); q.states["open"] = [Location((0, -pulled[m], 0)) * a if j == i else a for j, a in enumerate(q.at)]
    return Model("kitchen", g.parts, ("travel", "home", "open"))
