# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Holder of the dosing machine, complete from the machine's frame to floor and wall, the same on the road and parked (DEC-089). Sizes: cad/route/dosing_hold.yaml, also read by sim/dosing-hold/frame.py.
Weights: python cad/route/compare.py dosing_hold

The machine sits on four arms under its wheels' steel plates; eight tongues in its open base tubes hold it down, sideways and along the road. Two hollow end bars carry both: at the wall in a shoe, in front on a leg. A sheet braces the legs.
Fitting, in this order: shoes on the wall; bars onto the machine in the open; a table at the wheels' height reaches from the walkway to the wheel cover, a 2.5 mm strip lies on the cover; the machine rolls in, wheels trailing, and the bars slide into the shoes; rods; wheels turned to where they are drawn; legs from the walkway, set against the bars, feet and knees screwed; table lowered and pulled out; sheet. Taking out is the same backwards: the table takes the weight before the legs come off. Table and strip are tools and are not drawn.
work() takes the room of screws, plates and bushes out of the shell. Not drawn: leak tray, plastic strips, welds (sizes: the report). The floor's plates and bushes are the shell's (models/shell_points.py).
"""
import yaml
from build123d import Align, Box, Cone, Cylinder, Location, Plane, Pos, Rectangle, Rot, loft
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
    v, n = s["lead"]; m1, m2 = (Plane(origin=(uc, y, mid), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * Rectangle(W + 2 * q + 2 * o, H + 2 * q + 2 * o) for y, o in ((c + .01, v), (c - n, 0))); ring -= loft([m1, m2])      # the mouth opens, so that a bar that comes a little low slides in
    shoe = pl + ring + rod(R["boss"][0], 1, s["back"] + R["boss"][1], (uc, mid), "y") - rod(R["d"], s["back"] - 2 + .5, 99, (uc, mid), "y"); wb = [(uc + i, mid + j) for i in bx for j in bz]
    for v in wb: shoe -= rod(s["thread"] + .5, -1, 9, v, "y")
    P["shoe"] = one(shoe); P["rod"] = rod(R["d"], s["back"] - 2 + .6, y1 + S8["nut"][1] + 5, (uc, mid), "y"); P["rod nut"] = one(rod(S8["nut"][0], y1, y1 + S8["nut"][1], (uc, mid), "y") - rod(R["d"], y1 - 1, y1 + 20, (uc, mid), "y"))
    n = D["screw"]["wall"]; P["wall screw"] = [one(rod(S8["head"][0], s["back"], s["back"] + S8["head"][1], v, "y") + rod(s["thread"], s["back"] - n + 4, s["back"] + 1, v, "y")) for v in wb]; P["_"] = dict(mid=mid, uc=uc, out=out, ot=ot, wall_bolts=wb, bottom=lo); return P


def P_OUT(): return D["gap"] + D["bar"]["wide"]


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
    add(2132, "Sheet between the legs: brace and kick plate", sheet.clean(), al)
    many(2141, "Screw M8 with nut, bar to leg", "knee screw", ss, True); many(2142, "Screw M6 with nut, sheet to leg", "sheet screw", ss, True); many(2144, "Sleeve in an end bar round a screw", "sleeve", st); many(2146, "Screw M8 into the wall plate", "wall screw", ss)
    v = p["shell"]["wall_skin_inside"]["value"] + .02; q = D["wall_plate"]; (wx, wz, wt), B = q["size"], q["bush"]; cd, ct = B["collar"]; mid = P["_"]["mid"]; at = []
    for n, w, (x, d) in zip((4232, 4231), ("front", "rear"), E):
        W = [(x + d * u, z) for u, z in P["_"]["wall_bolts"]]; c = sum(i for i, _ in W) / 4; s = box((c - wx / 2, c + wx / 2), (-v - wt, -v), (mid - wz / 2, mid + wz / 2)); at += [Location((i, 0, k)) for i, k in W]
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
