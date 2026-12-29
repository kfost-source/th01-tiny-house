# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Hard points inside the shell: garden floor plates on their bushes with a strip of stronger foam, wall plates behind the rear wall's outer skin for the outdoor units, saddle and box for the roof leads. Plan axes. Sizes and sources: cad/route/shell_points.yaml. PROVISIONAL, design stage.

house_detail calls work(): each part takes its room out of the shell.
"""
import importlib.util
import math
from build123d import Line, Plane, Pos, RectangleRounded, Rot, ThreePointArc, Wire, extrude, make_face
from spec import ROOT, Model
from models import outdoor_units
from models.ceiling_water import cube, one, straight
from models.shapes import Group, group, pipe, rod
D = group("shell_points"); A0 = (0, 0, 0)
_s = importlib.util.spec_from_file_location("floor_points", ROOT / "garden/floor_points.py"); FP = importlib.util.module_from_spec(_s); _s.loader.exec_module(FP)


def floor_bolts():
    """{plate: [(x, y)]} of every bolt of garden/floor_points.py, each once."""
    out = {n: [] for n in FP.PLATES}
    for g in FP.G:
        for x, y in g[2]:
            n = [n for n, R in FP.PLATES.items() if any(a <= x <= b and c <= y <= d for a, b, c, d in R)]
            if len(n) != 1: raise SystemExit(f"bolt {x}, {y} of {g[0]} sits in {len(n)} floor plates")
            if (x, y) not in out[n[0]]: out[n[0]].append((x, y))
    return out


def fuse(boxes):
    s = cube(boxes[0])
    for b in boxes[1:]: s = s + cube(b)
    return one(s.clean())


def floor(g):
    q = D["floor"]; top = q["top"] - .02; b = q["bush"]; (cd, ct) = b["collar"]; plates = []; at = {t: [] for t in q["thick"].values()}
    for n, R in FP.PLATES.items():
        t = q["thick"][n]; s = fuse([[*r, top - t, top] for r in R])
        for x, y in floor_bolts()[n]: s = s - rod(b["d"] / 2 + .05, 30, (x, y, -20))
        at[t] += floor_bolts()[n]; s = one(s); plates.append(s); g.add(f"FLR-420{n}", f"Plate {n} under the floor's top skin at garden and dosing machine, {t} mm, provisional", s, [A0], "FIN-ALU-MILL", "aluminium")
    for i, (t, P) in enumerate(at.items()):      # from the plate's upper face down, the collar under the plate
        s = rod(b["d"] / 2, b["long"], (0, 0, -b["long"])) + rod(cd / 2, ct, (0, 0, -t - ct - .05)) - rod(b["thread"] / 2, b["long"] + 2, (0, 0, -b["long"] - 1)); g.add(f"FLR-421{i + 1}", f"Bush M8 with a collar in a floor plate of {t} mm", s, [(x, y, top) for x, y in P], "FIN-QO-STEEL", "stainless")
    k = q["strip"]; s = cube([*k["box"][:5], k["box"][5] - .02])
    for p in plates: s = s - p
    for v in g.parts:
        if "Bush" in v.description:
            for a in v.at: s = s - rod(b["d"] / 2 + .05, b["long"] + .1, (a.position.X, a.position.Y, top - b["long"] - .1)) - rod(cd / 2 + .05, 9, (a.position.X, a.position.Y, top - 9))
    s = one(s); g.add("FLR-4205", "Strip of PVC foam of 80 kg/m3 in the floor over the rail, provisional", s, [A0], "FIN-FOAM-FIRM", kg=round(s.volume * k["kg_m3"] * 1e-9, 3), label="ASSUMED")


def wall(g):
    q = D["wall"]; x0, x1 = q["x"]; b = q["bush"]; cd, ct = b["collar"]; bolts = outdoor_units.wall_bolts(); x1 -= .02
    for i, (side, P) in enumerate(q["plates"].items()):
        for j, r in enumerate(P):
            s = cube([x0, x1, *r]); at = [(y, z) for y, z in bolts if r[0] < y < r[1] and r[2] < z < r[3]]
            if len(at) != 1: raise SystemExit(f"wall plate {side} {j + 1}: {len(at)} bolts")
            s = s - rod(b["d"] / 2 + .05, 20, (x0 - 5, *at[0]), "x"); g.add(f"WLL-42{i}{j + 1}", f"Plate behind the rear wall's outer skin, outdoor units, {side} {j + 1}, provisional", s, [A0], "FIN-ALU-MILL", "aluminium")
    s = rod(b["d"] / 2, b["long"], (-b["long"], 0, 0), "x") + rod(cd / 2, ct, (x0 - x1 - ct - .05, 0, 0), "x") - rod(b["thread"] / 2 + .05, 30, (-20, 0, 0), "x"); g.add("WLL-4221", "Bush M8 with a collar in a wall plate of the outdoor units", s, [(x1, y, z) for y, z in bolts], "FIN-QO-STEEL", "stainless")


def inner(g):
    """Plates behind the inner skin with bushes M6."""
    q = D["inner"]; b = q["bush"]; cd, ct = b["collar"]; skin = .8; e = q["gap"]; at = {}
    for i, (name, v) in enumerate(q["plates"].items()):
        u0, u1, z0, z1 = v["box"]; t = v["t"]; sun = v["wall"] == "sun"; far = skin + e; bolts = v["bolts"]
        s = cube([u0, u1, -far - t, -far, z0, z1]) if sun else cube([4676 + far, 4676 + far + t, u0, u1, z0, z1])
        for u, z in bolts:
            if not (u0 < u < u1 and z0 < z < z1): raise SystemExit(f"plate {name}: bolt {u}, {z} lies outside")
            s = s - (rod(b["d"] / 2 + .05, 40, (u, -30, z), "y") if sun else rod(b["d"] / 2 + .05, 40, (4670, u, z), "x")); at.setdefault((sun, t), []).append((u, z))
        g.add(f"WLL-{4261 + i if i < 9 else 4282 + i}", f"Plate behind the inner skin: {name}, provisional", one(s), [A0], "FIN-ALU-MILL", "aluminium")
    for i, ((sun, t), P) in enumerate(at.items()):
        ax = "y" if sun else "x"; o = lambda n: (0, n, 0) if sun else (n, 0, 0); far = skin + e + t + .05
        s = rod(b["d"] / 2, b["long"], o(-b["long"]), "y") + rod(cd / 2, ct, o(-far - ct), "y") - rod(b["thread"] / 2 + .05, 40, o(-20), "y") if sun else rod(b["d"] / 2, b["long"], (0, 0, 0), "x") + rod(cd / 2, ct, o(far), "x") - rod(b["thread"] / 2 + .05, 40, o(-20), "x")
        g.add(f"WLL-427{i + 1}", f"Bush M6 with a collar in a plate of {t} mm behind the {'sun wall' if sun else 'rear wall'}'s inner skin", s, [(u, 0, z) if sun else (4676, u, z) for u, z in P], "FIN-QO-STEEL", "stainless")


def door_stay(g):
    """Plate, sleeves, bolts and foot that hold the glass door's stay to the rear wall."""
    q = D["door_stay"]; P = q["bolts"]; e = D["inner"]["gap"]; skin = .8; a, b = 4676 + skin + e, 4813; t = q["plate"]["t"]; f = q["foot"]; (sd, sw), (hd, hh), (nw, nh) = q["sleeve"], q["head"], q["nut"]; r = 4.05; at = [(0, y, z) for y, z in P]
    s = cube([a, a + t, *q["plate"]["box"]]); foot = cube([b + .05, b + f["t"], *f["box"]]) - cube([b, b + f["over_angle"][1], *f["box"][:2], 0, f["over_angle"][0]])
    for y, z in P: s = s - rod(r, 40, (a - 9, y, z), "x") - rod(hd / 2 + .1, hh + .1, (a, y, z), "x"); foot = foot - rod(r, 40, (b - 9, y, z), "x")
    g.add("WLL-4281", "Plate behind the inner skin for the stay of the glass door, provisional", one(s), [A0], "FIN-ALU-MILL", "aluminium"); g.add("WLL-4282", "Foot outside for the stay of the glass door, glued and sealed, provisional", one(foot), [A0], "FIN-ALU-MILL", "aluminium")
    g.add("WLL-4283", "Sleeve round a bolt of the door's stay, from plate to foot", rod(sd / 2, b - a - t - .1, (a + t + .05, 0, 0), "x") - rod(sd / 2 - sw, 200, (a, 0, 0), "x"), at, "FIN-ALU-MILL", "aluminium"); end = b + f["t"] + .05 + nh + 1
    g.add("WLL-4284", "Bolt M8 of the door's stay, head sunk into the plate", rod(4, end - a - .05, (a + .05, 0, 0), "x") + rod(hd / 2, hh, (a + .05, 0, 0), "x"), at, "FIN-QO-STEEL", "stainless")
    g.add("WLL-4285", "Lock nut M8 of the door's stay", rod(nw / 2, nh, (b + f["t"] + .05, 0, 0), "x") - rod(r, 30, (b, 0, 0), "x"), at, "FIN-QO-STEEL", "stainless")


def edge(p):
    """Skins at the door side: (y of the wall's outer face, z of the roof's outer face, how far the edge angle stands proud, foot of its leg)."""
    H = 2440; sh = lambda k: p["shell"][k]["value"]; return 2146 + 137, H + .8 + sh("roof_core") + 1.2, 1.5, H - 60


def saddle_solids(p):
    """(cut out of the shell, saddle with box, gland tube, [leads], cover)."""
    q = D["leads"]; Y, Z, a, leg = edge(p); X = q["x"]; w, wi = (v / 2 for v in q["wide"]); R, dp, t = q["bend"], q["deep"], q["t"]; b = q["box"]; z0, z1 = b["z"]; top, out = Z + a, Y + a; yb = Y - dp      # face of the saddle: along the angle's upper face, round, then down at yb
    pl = Plane(origin=(X, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)); c = (yb - R, top - R); s2 = math.sqrt(.5)
    def region(off, half, y_from, z_to, grow):
        """Everything outside the saddle's face moved inward by off, as wide as 2 half."""
        r = R - off; e = [Line((y_from, top - off), (c[0], top - off)) if y_from < c[0] - .01 else None, ThreePointArc((c[0], c[1] + r), (c[0] + r * s2, c[1] + r * s2), (c[0] + r, c[1])), Line((c[0] + r, c[1]), (c[0] + r, z_to)), Line((c[0] + r, z_to), (out + grow, z_to)), Line((out + grow, z_to), (out + grow, top + grow)), Line((out + grow, top + grow), (y_from, top + grow)), Line((y_from, top + grow), (y_from, top - off))]
        return extrude(pl.offset(-half) * make_face(Wire([v for v in e if v is not None])), 2 * half)
    block = lambda off, y1: Pos(X, y1, (z0 + z1) / 2) * Rot(90, 0, 0) * extrude(RectangleRounded(b["x"] - 2 * off, z1 - z0 - 2 * off, b["corner"] - off), y1 - (Y - b["deep"]) - off); y_edge = Y - 60 + .02
    cut = region(t, w, y_edge, z1 - 5, 0) + block(0, out); inside = region(0, wi, y_edge - 1, z1 - 5, 9) + block(t, out + 9); L = q["lap"]; f, sd, al = L["t"], L["side"], L["along"]; g = q["gland"]; tz = lambda y: g["z"] + (g["at_y"] - y) * math.tan(math.radians(g["rise_deg"])); ends = [(X, y, tz(y)) for y in (Y - b["deep"] + 9, g["to_y"])]
    laps = [cube([X - w - sd, X + w + sd, y_edge - al, y_edge - .02, Z, Z + f])] + [cube([u, v, y_edge - .02, out + f, top, top + f]) for u, v in ((X - w - sd, X - wi), (X + wi, X + w + sd))] + [cube([u, v, out, out + f, leg, top + f]) for u, v in ((X - w - sd, X - wi), (X + wi, X + w + sd))]
    body = cut - inside; bx = b["x"] / 2; low = cube([X - bx - sd, X + bx + sd, Y, Y + f, z0 - sd, leg - .02]) - block(t, out + 9); ribs = [cube([u, v, y_edge - .02, out + .01, top - t, top + f]) & (region(t, w, y_edge, z1 - 5, 9)) for u, v in ((X - w, X - wi), (X + wi, X + w))]
    s = body
    for v in [laps[0], *ribs, *laps[1:], low]: s = s + v
    s = s - inside; hole = straight((X, Y - b["deep"] - 5, tz(Y - b["deep"] - 5)), (X, Y - b["deep"] + 6, tz(Y - b["deep"] + 6)), g["tube"][1] / 2); s = s - hole; tube = one(straight(*ends, g["tube"][0] / 2) & cube([X - 99, X + 99, 2000, Y - b["deep"], 2000, 2600])); bore = straight((X, Y - b["deep"] + 15, tz(Y - b["deep"] + 15)), (X, g["to_y"] - 5, tz(g["to_y"] - 5)), g["tube"][1] / 2)
    k = q["lead"]; r = k["d"] / 2; yl = yb + r + .15; leads = []; zt = top + r + 1.95
    for i in range(k["n"]): x = X + (i - (k["n"] - 1) / 2) * k["pitch"]; leads.append(pipe([(x, k["from_y"], zt), (x, yl, zt), (x, yl, tz(yl)), (x, g["to_y"] - 6, tz(g["to_y"] - 6))], k["d"], 0, R + r + .15))
    c_ = q["cover"]; cover = cube([X - bx - sd, X + bx + sd, out + f + .1, out + f + .1 + c_["t"], *c_["z"]]); return cut, one(s), one(tube - bore), leads, cover, tube


def leads(g, p):
    cut, s, tube, L, cover, _ = saddle_solids(p); k = Group("PWR"); g.add("ROF-4201", "Saddle and box for the roof leads at the roof's edge, moulded glass fibre, provisional", s, [A0], "FIN-QO-LID", kg=round(s.volume * 1820e-9, 3), label="CALCULATED"); g.add("ROF-4202", "Tube of the roof leads' gland through wall and foam, rises 10 degrees to the power bay", tube, [A0], "FIN-GFRP-GREY", "glass_fibre_profile"); q = D["leads"]; gl = q["gland"]
    tz = lambda y: gl["z"] + (gl["at_y"] - y) * math.tan(math.radians(gl["rise_deg"])); a, b = 2165, 2185; seal = straight((q["x"], b, tz(b)), (q["x"], a, tz(a)), gl["tube"][1] / 2 - .05)
    for v in L: seal = seal - v
    g.add("ROF-4203", "Seal of the roof leads' gland, four holes", one(seal), [A0], "FIN-QO-SEAL", "rubber"); g.add("ROF-4204", "Cover over the roof leads on the wall, open slot at its foot", cover, [A0], "FIN-SKIN-WHITE", kg=round(cover.volume * 2700e-9, 3), label="CALCULATED")
    for i, v in enumerate(L): k.add(f"SOL-420{i + 1}", f"Roof lead {i + 1} of 4 over the saddle into the power bay, 1 x 10 mm2, end pieces", v, [A0], "FIN-QO-BLACK", kg=.08, label="ASSUMED")
    return k.parts


def bead(g):
    q = D["bead"]; x, (y0, y1), z, (w, h) = q["x"], q["y"], q["z"] + .05, q["size"]; g.add("WHL-4001", "Bead glued along the rear edge of the wheel cover, sun side, so that water runs to the dosing machine's tray", cube([x - w, x, y0, y1, z, z + h]), [A0], "FIN-QO-SEAL", "rubber")


def parts(p):
    g = Group("SHL"); floor(g); wall(g); inner(g); door_stay(g); bead(g); more = leads(g, p); return g.parts + more


def work(p, keep, more=()):
    """Take the room of every hard point out of the shell's parts (and of the low strip under the roof panels' wire ends); returns the new parts, plan axes."""
    new = parts(p); cut, _, _, L, _, tube = saddle_solids(p); q = D["leads"]["gland"]; more_ = [v & cube([0, 9999, q["to_y"] - 9, q["to_y"] + 2, 0, 2440]) for v in L]
    def bush(q): return [q.shape.moved(a) for a in q.at]
    inside = [s for q in new if q.number[5:14] in ("SHL-FLR-4", "SHL-WLL-4") for s in bush(q)]; b = D["floor"]["bush"]["thread"] / 2
    fill = [rod(b + .1, D["floor"]["bush"]["long"] + 1, (*v, D["floor"]["top"] - D["floor"]["bush"]["long"] - .9)) for P in floor_bolts().values() for v in P]      # room for the bolts in the bushes
    wall_ = [rod(D["wall"]["bush"]["thread"] / 2 + .3, 30, (D["wall"]["x"][1] - 12, y, z), "x") for y, z in outdoor_units.wall_bolts()]; q = D["inner"]["bush"]; wall_ += [rod(q["thread"] / 2 + .05, 11, (u, -10.5, z), "y") if v["wall"] == "sun" else rod(q["thread"] / 2 + .05, 11, (4675.5, u, z), "x") for v in D["inner"]["plates"].values() for u, z in v["bolts"]]; tools = [(s, s.bounding_box()) for s in inside + wall_ + [cut, tube, *more_]]; low = [(s, s.bounding_box()) for s in fill]
    for q in keep:
        if q.number[5:8] != "SHL": continue
        for s, c in tools + (low if "foam" in q.description else []):
            a = q.shape.bounding_box()
            if all(getattr(a.min, k) < getattr(c.max, k) - .001 and getattr(c.min, k) < getattr(a.max, k) - .001 for k in "XYZ"):
                left = q.shape - s; whole = one(left)
                if left.volume - whole.volume > 60: raise SystemExit(f"{q.number} {q.description}: a hard point cuts it into pieces, {left.volume - whole.volume:.0f} mm3 loose")
                q.shape = whole
    k = Group("SHL"); B = {n: v for n, v in D["blocks"].items() if n != "kg_m3"}
    for i, (n, v) in enumerate(B.items()):
        q = [q for q in keep if q.description == v["foam"]]
        if len(q) != 1: raise SystemExit(f"foam block {n}: {len(q)} parts are called {v['foam']}")
        c = cube(v["box"]); s = one(q[0].shape & c); q[0].shape = one(q[0].shape - c); k.add(f"WLL-425{i + 1}", f"Block of PVC foam of 80 kg/m3 in the wall, {n}, provisional", s, [A0], "FIN-FOAM-FIRM", kg=round(s.volume * D["blocks"]["kg_m3"] * 1e-9, 3), label="ASSUMED")
    return new + k.parts


def split_strip(q, p):
    """The low strip on the roof that holds the wires' ends: the one the leads cross becomes two pieces. Returns the extra parts."""
    x = D["leads"]["x"]; w = D["leads"]["wide"][0] / 2 + .3
    for i, a in enumerate(q.at):
        b = q.shape.moved(a).bounding_box()
        if b.min.X < x - w and b.max.X > x + w and b.min.Y > 2200:
            g = Group("PWR"); q.at = q.at[:i] + q.at[i + 1:]
            for k, (u, v) in enumerate(((b.min.X, x - w), (x + w, b.max.X))): g.add(f"SOL-421{k + 1}", f"Low strip on the roof that holds the wires' ends, piece {('before', 'behind')[k]} the roof leads", cube([u, v, b.min.Y, b.max.Y, b.min.Z, b.max.Z]), [A0], "FIN-GFRP-GREY", "glass_fibre_profile")
            return g.parts
    raise SystemExit("no low strip where the roof leads cross")


def model(p): return Model("shell_points", parts(p), ("travel", "home"))
