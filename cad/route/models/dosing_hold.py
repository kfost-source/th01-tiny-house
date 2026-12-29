# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Holder of the dosing machine, complete from the machine's frame to floor and wall, the same on the road and parked (DEC-089). Sizes: cad/route/dosing_hold.yaml, also read by sim/dosing-hold/frame.py.
Weights: python cad/route/compare.py dosing_hold

The machine sits on four arms under its wheels' steel plates; eight tongues in its open base tubes hold it down, sideways and along the road. Two hollow end bars carry both: at the wall in a shoe, in front on a leg. A sheet braces the legs.
Fitting, in this order: shoes on the wall; bars onto the machine in the open; a table at the wheels' height reaches from the walkway to the wheel cover, a 2.5 mm strip lies on the cover; the machine rolls in, wheels trailing, and the bars slide into the shoes; rods; wheels turned to where they are drawn; legs from the walkway, set against the bars, feet and knees screwed; table lowered and pulled out; sheet. Taking out is the same backwards: the table takes the weight before the legs come off. Table and strip are tools and are not drawn.
work() takes the room of screws, plates and bushes out of the shell. Not drawn: strips and shims on the tongues, welds (sizes: the report). The floor's plates and bushes are the shell's (models/shell_points.py).
"""
import yaml
from build123d import Align, Box, Cone, Cylinder, Location, Plane, Pos, Rectangle, Polygon, Rot, Vector, extrude, loft
from spec import HERE, Model, Part, corner
from models import places
from models import shapes as _finishes  # noqa: F401  (brings in the finishes)
MIN = (Align.MIN,) * 3; MID = (Align.CENTER, Align.CENTER, Align.MIN)
D = yaml.safe_load((HERE / "dosing_hold.yaml").read_text(encoding="utf-8")); FIT = .02      # mm left between parts that are welded or pressed together, so that no two share room
TURN = {"x": Rot(0, 90, 0), "y": Rot(-90, 0, 0), "z": Rot(0, 0, 0)}


def box(u, y, z): return Pos(u[0], y[0], z[0]) * Box(u[1] - u[0], y[1] - y[0], z[1] - z[0], align=MIN)
def rod(d, a, b, at, axis):
    """Round bar from a to b along an axis; at: its two other coordinates in the order x y z."""
    p = dict(x=(a, *at), y=(at[0], a, at[1]), z=(*at, a))[axis]; return Pos(*p) * TURN[axis] * Cylinder(d / 2, b - a, align=MID)


def one(s):
    v = s.solids()
    if len(v) != 1: raise SystemExit(f"{len(v)} pieces where one was meant")
    return v[0]


def ends():
    """[(x of the tubes' end, outward direction)] front first, function from the machine's y to the plan's, height of the wheels' ground."""
    b = places.blocks(D)[0]["dosing machine"]; m = D["machine"]; return [(b[0] + m["reach"]["x"] - t, d) for t, d in ((910, -1), (20, 1))], lambda y: b[2] + m["reach"]["y"] - y, b[4]


def pieces():
    """Everything in the holder's own axes: u outward from the tubes' end, y and z of the plan. {name: solid or list of solids}."""
    _, Y, z0 = ends(); m, b, t, a, l, k, s = (D[n] for n in ("machine", "bar", "tongue", "arm", "leg", "knee", "shoe")); mid = z0 + m["tubes"]["z"] + m["tubes"]["high"] / 2; g = D["gap"]; W, H, w = b["wide"], b["high"], b["wall"]; out = g + W; uc = g + W / 2; y0, y1 = b["y"]; lo, hi = mid - H / 2, mid + H / 2; P = {}
    ty = sorted(Y(y + m["tubes"]["wide"] / 2) for y in m["tubes"]["y"]); f0, f1, ft = l["flange"]; ot = out + ft; hole = lambda d: d + .5; S8, S6 = D["screw"]["M8"], D["screw"]["M6"]; R = D["rod"]
    plates = [box((-t["in"], out), (y + v, y + v + t["plate"]), (mid - t["high"] / 2, mid + t["high"] / 2)) - rod(R["d"] + 1, y - 20, y + 20, (uc, mid), "y") for y in ty for v in (-t["across"] / 2, t["across"] / 2 - t["plate"])]
    ay = [(Y(q[1]), Y(q[0])) for q in a["y"]]; at = z0 + a["under"] - FIT; arm = lambda y: box((-a["to"], out), y, (at - a["high"], at)) + box((g, out), (sum(y) / 2 - a["head"] / 2, sum(y) / 2 + a["head"] / 2), (at - a["high"], at))
    P["arm"] = [one(arm(y).clean()) for y in ay]; P["plate"] = plates
    P["block"] = [box((-t["block"], g - FIT), (y - t["across"] / 2 + t["plate"] + FIT, y + t["across"] / 2 - t["plate"] - FIT), (mid - t["high"] / 2, mid + t["high"] / 2)) for y in ty]
    bar = box((g, out), (y0, y1 - b["cap"]), (lo, hi)) - box((g + w, out - w), (y0 - 1, y1), (lo + w, hi - w))
    for y in ty:
        for v in (-t["across"] / 2, t["across"] / 2 - t["plate"]): bar -= box((g - 1, out + 1), (y + v - FIT, y + v + t["plate"] + FIT), (mid - t["high"] / 2 - FIT, mid + t["high"] / 2 + FIT))
    for q in k["at"]: bar -= rod(k["sleeve"] + 2 * FIT, g - 1, out + 1, q, "x")
    P["bar"] = one(bar); P["cap"] = one(box((g, out), (y1 - b["cap"] + FIT, y1), (lo, hi)) - rod(hole(R["d"]), y1 - 9, y1 + 1, (uc, mid), "y"))
    P["pad"] = [one(box((.5, g - FIT), (y - t["pad"][0] / 2, y + t["pad"][0] / 2), v)) for y in ty for v in ((mid + t["high"] / 2 + FIT, mid + t["high"] / 2 + 2.5), (mid - t["high"] / 2 - 2.5, mid - t["high"] / 2 - FIT))]
    A, F = D["apron"], D["foot"]; fl = box((out + FIT, ot), (f0, f1), (F["size"][2], l["top"]))
    for d, pts in ((k["bolt"], k["at"]), (A["bolt"], [(A["bolt_y"], z) for z in A["at"]])):
        for q in pts: fl -= rod(hole(d), out - 1, ot + 1, q, "x")
    P["flange"] = one(fl); P["web"] = box((ot, ot + l["web"][2]), l["web"][:2], (F["size"][2], l["web_top"]))
    P["sleeve"] = [one(rod(k["sleeve"], g, out, q, "x") - rod(hole(k["bolt"]), g, out, q, "x")) for q in k["at"]]
    def screw(d, S, a_, b_, q): return one(rod(S["head"][0], a_ - S["head"][1], a_, q, "x") + rod(d, a_ - 1, b_ + S["nut"][1] + 1, q, "x") + rod(S["nut"][0], b_, b_ + S["nut"][1], q, "x"))
    P["knee screw"] = [screw(k["bolt"], S8, g, ot, q) for q in k["at"]]; P["sheet screw"] = [screw(A["bolt"], S6, out - A["t"], ot, (A["bolt_y"], z)) for z in A["at"]]
    T, q, c = s["t"], s["play"], s["grip"] + s["back"]; bx, bz, ex, ez = s["plate"]; pl = box((uc + bx[0] - ex, uc + bx[1] + ex), (0, s["back"]), (mid + bz[0] - ez, max(mid + bz[1], hi + q + T) + ez)); ring = box((g - q - T, out + q + T), (0, c), (lo - q - T, hi + q + T)) - box((g - q, out + q), (s["back"], c + 1), (lo - q, hi + q))
    v, n = s["lead"]; m1, m2 = (Plane(origin=(uc - o / 2, y, mid - o / 2), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * Rectangle(W + 2 * q + o, H + 2 * q + o) for y, o in ((c + .01, v), (c - n, 0))); ring -= loft([m1, m2])      # the mouth opens, so that a bar that comes a little low slides in
    shoe = pl + ring + rod(R["boss"][0], 1, s["back"] + R["boss"][1], (uc, mid), "y") - rod(R["d"], s["back"] - 2 + .5, 99, (uc, mid), "y"); wb = [(uc + i, mid + j) for i in bx for j in bz]
    v = D["shoe_cut"]; shoe -= Pos(out + q + T, s["back"], hi + q + T) * Rot(0, 45, 0) * Pos(0, 50.02, 0) * Box(2 ** .5 * v, 100, 2 ** .5 * v)
    for v in wb: shoe -= rod(s["thread"] + .5, -1, 9, v, "y")
    P["shoe"] = one(shoe); P["rod"] = rod(R["d"], s["back"] - 2 + .6, y1 + S8["nut"][1] + 5, (uc, mid), "y"); P["rod nut"] = one(rod(S8["nut"][0], y1, y1 + S8["nut"][1], (uc, mid), "y") - rod(R["d"], y1 - 1, y1 + 20, (uc, mid), "y"))
    n = D["screw"]["wall"]; P["wall screw"] = [one(rod(S8["head"][0], s["back"], s["back"] + S8["head"][1], v, "y") + rod(s["thread"], s["back"] - n + 4, s["back"] + 1, v, "y")) for v in wb]; P["_"] = dict(mid=mid, uc=uc, out=out, ot=ot, wall_bolts=wb, bottom=lo); return P


def P_OUT(): return D["gap"] + D["bar"]["wide"]


def small(add, al, ss):
    """Leak tray with its rails, bracket of the drain valve, sleeve on the return pipe. In the plan's own axes."""
    T, A, V = D["tray"], D["apron"], D["valve"]; pe = ("FIN-QO-LID", "polyethylene"); S = D["screw"]["M6"]; lip, inner = A["z"][0], A["y"] - A["lip"]; (x0, x1), (y0, y1), (z0, z1), t = T["x"], T["y"], T["z"], T["t"]
    add(2151, "Leak tray under the machine, coated inside", box((x0, x1), (y0, y1), (z0, z1)) - box((x0 + t, x1 - t), (y0 + t, y1 - t), (z0 + t, z1 + 1)), al)
    w, h, k = T["rail"]; a, b = T["rail_y"]; hy, hk = T["hook"]; top = z0 - FIT; low = top - h; cover = 172 + FIT; sy = T["screw_y"]; at = [Location((x, 0, 0)) for x in T["rail_x"]]; c = (-w / 2, w / 2); flat = (-8, 8)
    rail = box(c, (a, b), (low, top)) - box((-w / 2 + k, w / 2 - k), (a - 1, b + 1), (low + k, top + 1)) + box(c, (a, y0 - FIT), (low, cover + hk)) + box(c, (hy, y0 - FIT), (cover, cover + hk)) + box(c, (y0 - 1, y0 + 11), (z1 + FIT, cover + hk)) - rod(6.5, low - 1, low + 9, (0, sy), "z")
    add(2152, "Rail under the leak tray; its hook lies on the wheel cover and holds the tray's back edge down", rail.clean(), al, at)
    add(2153, "Keeper over a rail's hook, glued to the wheel cover", box((-31, 31), (hy - .5, hy + 39.5), (cover, cover + hk + 2)) - box((-w / 2 - .3, w / 2 + .3), (0, 999), (cover - 1, cover + hk + FIT)), al, at)
    clip = z1 + FIT; add(2154, "Holder of the tray's front edge", (box(flat, (y1 - 8, sy + 9), (clip, clip + 2)) + box(flat, (y1 + FIT, y1 + 2), (z1 - 14, clip + 2)) - rod(6.5, clip - 1, clip + 3, (0, sy), "z")).clean(), al, at)
    tube = lambda u, v: rod(11, u, v, (0, sy), "z") - rod(6.5, u - 1, v + 1, (0, sy), "z")
    add(2155, "Spacer between rail and tray holder", tube(low + k + S["nut"][1] + FIT, clip - FIT), al, at); add(2156, "Spacer between tray holder and sheet", tube(clip + 2 + FIT, lip - FIT), al, at)
    add(2157, "Screw M6 that hangs a rail from the sheet, its nut fixed in the rail", rod(S["head"][0], lip + A["t"] + FIT, lip + A["t"] + S["head"][1], (0, sy), "z") + rod(6, low + .3, lip + A["t"] + 1, (0, sy), "z") + rod(S["nut"][0], low + k + FIT, low + k + S["nut"][1], (0, sy), "z"), ss, at)
    strip = box((x0 + 5, x1 - 5), (240, y0 + 8), (cover, cover + 1))
    for x in T["rail_x"]: strip -= box((x - w / 2 - .4, x + w / 2 + .4), (0, 999), (0, 999))
    for i, s in enumerate(sorted(strip.solids(), key=lambda q: q.center().X)): add(2158 + i if i < 2 else 2150, f"Drip strip glued on the wheel cover's edge, part {i + 1}", s, al)
    add(2168, "Block glued under the leak tray beside a rail", box((-5, 5), (-20, 20), (z0 - 5, z0 - FIT)), al, [Location((T["rail_x"][0] + i * (w / 2 + 5.3), 450, 0)) for i in (-1, 1)])
    (a, b), (c0, c1), z, t, e = V["x"], V["y"], V["z"], V["t"], V["lip"]; m = (a + b) / 2; zz = z + t - FIT; hang = lip - FIT; r = c1
    s = box((a, b), (c0, r), (z, zz)) + box((a, a + t), (c0, r), (z, z + e)) + box((b - t, b), (c0, r), (z, z + e)) + box((a, b), (r - t, r), (z, hang)) + box((a, b), (r - t, A["y"]), (hang - t, hang)); q = [(m + i * 20, 705) for i in (-1, 1)]; u = [(m, v) for v in (545, 619)]
    for v in q: s -= rod(5.5, hang - 9, hang + 1, v, "z")
    for v in u: s -= rod(4.5, z - 1, z + 9, v, "z")
    add(2161, "Bracket under the sheet for the drain's shutoff valve", s.clean(), al); g = V["strap"] / 2; vy, vz = (554 - FIT, 610 + FIT), 250 + FIT
    s = box((m - g, m + g), (vy[0] - 1.5, vy[1] + 1.5), (zz + FIT, vz + 1.5)) - box((m - g - 1, m + g + 1), vy, (0, vz)) + box((m - g, m + g), (vy[0] - 16, vy[0]), (zz + FIT, zz + 1.5)) + box((m - g, m + g), (vy[1], vy[1] + 16), (zz + FIT, zz + 1.5))
    for v in u: s -= rod(4.5, z - 1, z + 9, v, "z")
    add(2162, "Strap over the drain's shutoff valve", s.clean(), al)
    bolt = lambda d, H, N, lo, hi: rod(H[0], hi + FIT, hi + H[1], (0, 0), "z") + rod(d, lo - N[1] - 1, hi + 1, (0, 0), "z") + rod(N[0], lo - N[1], lo - FIT, (0, 0), "z")
    add(2163, "Screw M5 with nut, bracket to sheet", bolt(5, (9.5, 2.8), (9, 5), hang - t, lip + A["t"]), ss, [Location((*v, 0)) for v in q])
    add(2164, "Screw M4 with flat nut, strap to bracket", rod(7.6, zz + 1.5 + FIT, zz + 3.7, (0, 0), "z") + rod(4, z - 2.4, zz + 2, (0, 0), "z") + rod(8, z - 2.2, z - FIT, (0, 0), "z"), ss, [Location((*v, 0)) for v in u])
    from models import garden_pipes as G
    n = D["sleeve"]; L = G.lines()[n["n"]]; o = G.D["tubes"][L[2]][0]; pts = L[4][3:7] if len(L[4]) > 6 else L[4]; G.D["tubes"]["_sleeve"] = (o + 2 * n["t"] + 2 * FIT, o + 2 * FIT)
    try: s = G.tube("_sleeve", L[3], pts)
    finally: del G.D["tubes"]["_sleeve"]
    s = s & box(n["x"], (0, 60), (380, 460)); add(2165, "Sleeve round the garden's return pipe over the front shoe", max(s.solids(), key=lambda v: v.volume), pe)

    e, k = T["t"], D["liner"]; dr = G.lines()["drain"][3]; L_ = (dr[0][1][1], dr[1][1][1]), dr[1][1][2]; i = e + FIT; a, b, c, d = x0 + i, x1 - i, y0 + i, y1 - i; f = z0 + e + FIT
    q, h = D["flap"], z1 + FIT; liner = box((a, b), (c, d), (f, z1 - FIT)) - box((a + k, b - k), (c + k, d - k), (f + k, z1 + 1)) + box((a, a + k), (c, d), (f, h + k / 2))
    side = Plane(origin=(0, c, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * Polygon((a + k, h), (a + k, h + k), (q["to_x"], h + k + q["rise"]), (q["to_x"], h + q["rise"]), align=None)
    add(2166, "Sheet lying in the leak tray against scratches, with a flap under the outlets", (liner + extrude(side, -(d - c))).clean(), pe)
    q = D["tape"]; w, o, f = q["wide"], q["inset"], f + k + FIT; g = f + q["thick"]; a, b, c, d = a + o, b - o, c + o, d - o; y = (c + d) / 2
    add(2167, "Leak tape in the tray, one length; wiring chooses it", box((a, b), (c, d), (f, g)) - box((a + w, b - w), (c + w, d - w), (f - 1, g + 1)) + box((a + 1, b - 1), (y - w / 2, y + w / 2), (f, g)), pe)
    q = D["outer_hose"]; o, i = q["tube"]; A, B = L_[0]; C = L_[1]; u = Vector(*B) - Vector(*A); s0 = Vector(*A) + u * q["from"]; last = Vector(*B) + (Vector(*C) - Vector(*B)) * ((q["to_x"] - B[0]) / (C[0] - B[0])); own = G.D["tubes"]["feed"][0]
    G.D["tubes"]["_outer"] = (o, i)
    try: add(2171, "Second hose round the drain's upper part, ends over the leak tray", G.tube("_outer", G.D["bend"], [tuple(s0), B, tuple(last)]), pe)
    finally: del G.D["tubes"]["_outer"]
    ring = lambda r, r1, at, way, n: Plane(origin=at, z_dir=way) * (Cylinder(r, n, align=MID) - Pos(0, 0, -1) * Cylinder(r1, n + 2, align=MID)); r1 = own / 2 + FIT
    seal = ("FIN-QO-SEAL", "rubber"); lead = lambda end, way: ring(i / 2 - FIT, r1, end - way.normalized() * 12, way, 6) & Plane(origin=end - way.normalized() * 13, z_dir=way) * (Cylinder(r1 + 1.2, 8, align=MID) + Box(i + 2, 3, 8, align=MID) + Box(3, i + 2, 8, align=MID))
    b = D["boot"]; ro, t = b["outlet"] / 2, b["wall"]; bx = b["x"]; way = u.normalized(); long = (s0 - Vector(*A)).length + b["over"]; run = lambda r, n: Plane(origin=A, z_dir=u) * Cylinder(r, n, align=MID); on = (A[1], A[2])
    add(2172, "Boot over the machine's outlet, the elbow and the second hose's top", rod(2 * (ro + t), *bx, on, "x") + run(o / 2 + FIT + t, long) - rod(2 * ro, bx[0] + t, bx[1] + 1, on, "x") - run(o / 2 + FIT, long + 1), seal)
    add(2173, "Star that keeps the upper second hose off the drain and lets water pass", lead(last, last - Vector(*B)), seal)
    pts = dr[2][1]; a, b = Vector(*C), Vector(*pts[1]); s1 = Vector(*B) + (a - Vector(*B)) * ((q["low_x"] - B[0]) / (C[0] - B[0])) if q["low_x"] < C[0] else a + (b - a) * ((q["low_x"] - C[0]) / (b.X - C[0])); foot = Vector(b.X, b.Y, q["low_z"])
    G.D["tubes"]["_outer"] = (o, i)
    try: add(2174, "Second hose round the drain's lower part, open over the leak tray", G.tube("_outer", dr[2][0], [tuple(s1), tuple(b), tuple(foot)]), pe)
    finally: del G.D["tubes"]["_outer"]
    add(2175, "Plug that closes the lower second hose over the coupling", ring(i / 2 - FIT, r1, foot, Vector(0, 0, 1), q["plug"]), seal); add(2176, "Star that keeps the lower second hose off the drain and lets water pass", lead(s1, s1 - b), seal)
    q = D["bead"]; add(2177, "Bead of sealant on the wheel cover's edge beside the tray", box(q["x"], q["y"], (cover, cover + q["high"])), seal)


def model(p):
    E, _, _ = ends(); P = pieces(); parts = []; F = D["foot"]; x0 = places.blocks(D)[0]["dosing machine"][0]; st, al, ss = ("FIN-STEEL-ZINC", "steel"), ("FIN-ALU-MILL", "aluminium"), ("FIN-QO-STEEL", "stainless"); half = Rot(0, 0, 180)
    def put(s, x, d): return s.moved(Location((x, 0, 0))) if d > 0 else s.mirror(Plane.YZ).moved(Location((x, 0, 0)))
    def add(n, name, shape, look, at=None, g="GRW-DOS", **k): parts.append(Part(f"TH01-{g}-{n}-A", name, one(shape), look[0], at or [Location()], material=look[1], points={"corner": corner(shape)}, **k))
    def many(n, name, key, look, turned=False):
        """Equal pieces at both ends as one solid. turned: the front ones are turned half round (the piece has two different ends, but equal sides); otherwise it is its own mirror image."""
        L = P[key] if isinstance(P[key], list) else [P[key]]; mids = [q.bounding_box().center() for q in L]; c = mids[0]; at = [Location((x + d * v.X, v.Y, v.Z)) * (half if turned and d < 0 else Location()) for x, d in E for v in mids]; add(n, name, L[0].moved(Location((-c.X, -c.Y, -c.Z))), look, at)
    def pair(n, name, key, look): [add(i, f"{name}, {w} end", put(P[key], x, d), look) for i, w, (x, d) in zip(n, ("front", "rear"), E)]
    pair((2106, 2101), "End bar, hollow", "bar", st); many(2105, "Cap of an end bar, under the rod's nut", "cap", st); many(2102, "Strip above and below a tongue, meets the tube's end", "pad", st); many(2107, "Block between the plates of a tongue", "block", st); many(2103, "Plate of a tongue, in the machine's base tube", "plate", st, True); many(2104, "Arm under a wheel's steel plate, a T cut from one plate, carries the machine", "arm", st, True)
    many(2111, "Leg in front of the machine, plate", "flange", st); many(2112, "Leg in front of the machine, rib", "web", st); fx, fy, ft = F["size"]; foot = box((0, fx), (0, fy), (0, ft - FIT)); sd, sh = F["sink"]; pts = [(fx / 2 + i * F["bolts"][0] / 2, fy / 2 + j * F["bolts"][1] / 2) for i in (-1, 1) for j in (-1, 1)]
    csk = lambda v, z, c=0: rod(8 + c, z - D["screw"]["floor"], z, v, "z") + Pos(*v, z - sh) * Cone(4 + c / 2, sd / 2 + c / 2, sh, align=MID)
    for v in pts: foot -= csk(v, ft - FIT, .5)
    fat = [Location((x0 + u - fx / 2, F["y"] - fy / 2, 0)) for u in F["x"]]; add(2114, "Foot plate of a leg", foot, st, fat); s = csk((0, 0), ft - FIT - .1); add(2147, "Countersunk screw M8 into the floor plate, flush", s, ss, [a * Location((*v, 0)) for a in fat for v in pts])
    pair((2122, 2121), "Shoe on the wall", "shoe", st); many(2131, "Rod M8 inside an end bar, pulls it into its shoe", "rod", ss); many(2145, "Nut on the rod, turned from the walkway", "rod nut", ss)
    A = D["apron"]; a, b = E[0][0] - P_OUT(), E[1][0] + P_OUT(); y, t, (z0, z1), lip = A["y"], A["t"], A["z"], A["lip"]; sheet = box((a, b), (y - t, y), (z0, z1)) + box((a, b), (y - lip, y), (z0, z0 + t)) + box((a, b), (y - lip, y), (z1 - t, z1))
    for x in (a, b - t):
        sheet += box((x, x + t), (y - t - A["side"] - 12, y), (z0, z1))
        for z in A["at"]: sheet -= rod(A["bolt"] + .5, x - 1, x + t + 1, (A["bolt_y"], z), "x")
    q = D["valve"]["x"]
    for d, v in [(6.5, (x, D["tray"]["screw_y"])) for x in D["tray"]["rail_x"]] + [(5.5, (sum(q) / 2 + i * 20, 705)) for i in (-1, 1)]: sheet -= rod(d, z0 - 1, z0 + 9, v, "z")      # rails of the leak tray, bracket of the drain valve
    add(2132, "Sheet between the legs: brace and kick plate", sheet.clean(), al)
    many(2141, "Screw M8 with nut, bar to leg", "knee screw", ss, True); many(2142, "Screw M6 with nut, sheet to leg", "sheet screw", ss, True); many(2144, "Sleeve in an end bar round a screw", "sleeve", st); many(2146, "Screw M8 into the wall plate", "wall screw", ss)
    small(add, al, ss)
    v = p["shell"]["wall_skin_inside"]["value"] + .02; q = D["wall_plate"]; (wx, wz, wt), B = q["size"], q["bush"]; cd, ct = B["collar"]; mid = P["_"]["mid"]; at = []
    for n, w, (x, d) in zip((4232, 4231), ("front", "rear"), E):
        W = [(x + d * u, z) for u, z in P["_"]["wall_bolts"]]; c = sum(i for i, _ in W) / 4; s = box((c - wx / 2, c + wx / 2), (-v - wt, -v), q["z"]); at += [Location((i, 0, k)) for i, k in W]
        for i in W: s -= rod(B["d"] + .1, -30, 1, i, "y")
        add(n, f"Plate behind the wall's inner skin, dosing machine, {w} end, provisional", s, al, g="SHL-WLL")
    s = rod(B["d"], -v - B["long"], -v, (0, 0), "y") + rod(cd, -v - wt - ct - .05, -v - wt - .05, (0, 0), "y") - rod(8, -40, 1, (0, 0), "y"); add(4241, "Bush M8 with a collar in a wall plate of the dosing machine, provisional", s, ss, at, g="SHL-WLL")
    return Model("dosing_hold", parts, ("travel", "home"))


def work(keep, parts):
    """Take the room of the wall plates, bushes and all screws out of the shell's own parts (inner skin, foam, floor). keep: the shell; parts: this group's."""
    tools = [(s, s.bounding_box()) for q in parts if q.number[5:12] == "SHL-WLL" or q.number[13:17] in ("2146", "2147") for s in (q.shape.moved(a) for a in q.at if a)]; fill = [(b, b.bounding_box()) for q in parts if q.number.endswith("4241-A") for a in q.at for b in [rod(13, -15, 0, (a.position.X, a.position.Z), "y")]]
    for q in keep:
        if q.number[5:8] != "SHL" or q.number[5:12] == "SHL-WLL" and q.number[13:15] == "42" or "Bush" in q.description: continue
        for s, c in tools + (fill if "foam" in q.description else []):
            b = q.shape.bounding_box()
            if all(getattr(b.min, k) < getattr(c.max, k) - .001 and getattr(c.min, k) < getattr(b.max, k) - .001 for k in "XYZ"):
                left = (q.shape - s).solids(); whole = max(left, key=lambda v: v.volume)
                if sum(v.volume for v in left) - whole.volume > 60: raise SystemExit(f"{q.number} {q.description}: a screw or plate cuts it into pieces")
                q.shape = whole
