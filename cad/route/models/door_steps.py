# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Steps at the rear glass door and at the front door, version 2: treads that stay level on hinged links, hung in jaws on holders at the trailer frame, in the plan's axes. Sizes: sim/door-steps/steps.yaml; what is only chosen: cad/route/door_steps.yaml. Design stage, load test and trials still ahead.
Own axes of a flight: u outward from the holder's outer face, v along the wall from the middle between the holders, z over the road. The same parts are placed at the angle of level ground (home) and folded in their packet (road)."""
import math
import yaml
from build123d import Cylinder, Kind, Location, Plane, Polyline, Pos, extrude, make_face, offset
from spec import ROOT, Model
from models import trailer
from models.shapes import Group, box, group, places, rod
D = group("door_steps"); S = yaml.safe_load((ROOT / "sim/door-steps/steps.yaml").read_text(encoding="utf-8")); F = trailer.F; X0, Y0, FLOOR = 2437, 1073, 845
C = D["chosen"]; T, X, L, V, R, H, W = S["treads"], S["crossbar"], S["link"], S["pivot"], S["rail"], S["holder"], S["foot"]; CG = R["cage"]; P = S["plate"]
GAP, N, EDGE, TOP = X["apart"], T["n"], X["from_edges"], X["under_top"]; PITCH = math.hypot(T["go"], T["rise"]); LEVEL = math.asin(T["rise"] / PITCH); FIRST = (P["pivots_z"] - T["first_top"] + TOP) / T["rise"] * PITCH; ALONG = [0] + [FIRST + i * PITCH for i in range(N)]
FOLD = math.asin((L["high"] + S["fold_gap"]) / GAP); A0, Z0 = P["pivots_u"][0], P["pivots_z"]; HALF = T["free_between_links"] / 2; END = HALF + V["tie"]; OUT = END + L["wide"]      # crossbar's end, link's inner and outer face
POST = GAP / 2 + R["post_past_tread_middle"]


def bx(u, v, z): return box(u[1] - u[0], v[1] - v[0], z[1] - z[0], (u[0], v[0], z[0]))
def hand(v, h): return sorted((v[0] * h, v[1] * h))
def at(level, th, u=0, v=0, z=0):
    """A point fixed to plate (0) or tread (1 to 3): u and z from the pivot of its rear crossbar, turned with nothing, because treads stay level."""
    return Location((A0 + ALONG[level] * math.cos(th) + u, v, Z0 - ALONG[level] * math.sin(th) + z))
def grating(u, v):
    """Plate with square openings and as wide a rim as is left; low corner at the origin."""
    g = S["grating"]; t, bar, step = g["t"], g["bars"], g["mesh"]; gap = step - bar; n, m = int((u - 2 * bar - gap) // step) + 1, int((v - 2 * bar - gap) // step) + 1; a, b = (u - (n - 1) * step - gap) / 2, (v - (m - 1) * step - gap) / 2
    return box(u, v, t) - [box(gap, gap, t + 2, (a + i * step, b + j * step, -1)) for i in range(n) for j in range(m)]


def tread(i, h):
    """Origin at the pivot of its rear crossbar. Knee opening on the rail's side of treads 1 and 3, sling notches at the rear edge of tread 1."""
    t = S["grating"]["t"]; s = Pos(-EDGE, -HALF, TOP - t) * grating(T["deep"], 2 * HALF); z = [TOP - t, TOP]; far = [z[0] - 1, z[1] + 1]; f = 6
    if i in R["posts_on"]: c = R["v"]["socket"] * h; s = s + bx([POST - 25 - f, POST + 25 + f], [c - 25 - f, c + 25 + f], z) - bx([POST - 25, POST + 25], [c - 25, c + 25], far)
    if i == 1:
        q = S["grating"]["notch"]; a, b = q["v"]; d = -EDGE + q["clear_deep"]
        for k in (1, -1): s = s + bx([-EDGE, d + f], hand([a - f, b + f], k), z) - bx([-EDGE - 1, d], hand([a, b], k), far)
    return s


def tube(half, side, wall, long): return bx([-side / 2, side / 2], [-long / 2, long / 2], [-half, half]) - bx([-side / 2 + wall, side / 2 - wall], [-long / 2 - 1, long / 2 + 1], [-half + wall, half - wall])
def bores(s, vs, d, z=0): return s - [rod(d / 2, 400, (-200, v, z), "x") for v in vs]


def cage(h):
    """Cheeks, webs, socket, top plate, collar and spacer blocks as one welded piece. Origin at the pivot of the tread's rear crossbar."""
    e = X["side"] / 2; t, high = CG["cheek"]; z1 = TOP - S["grating"]["t"]; z = [z1 - high, z1]; r = e + CG["stands_off"]; back = r + CG["rear_cheek"]; front = GAP - e; v0, v1 = CG["cheek_v"]; c = R["v"]["socket"]; q = CG["socket_side"] / 2; w = CG["socket_wall"]; k, tall = CG["collar"]; low = TOP - 150; cap = [z1 - CG["cap"], z1]; y = lambda a, b: hand([a, b], h)
    s = bx([r, back], y(v0, v1), z) + bx([front - t, front], y(v0, v1), z) + bx([back, front - t], y(224, v1), cap)
    for a, b in ((c - q - CG["web"], c - q), (c + q, v1)): s += bx([back, front - t], y(a, b), [z[0], cap[0]])
    s += bx([POST - q, front - t], y(c - q, c + q), [low, cap[0]]) - bx([POST + q, front], y(c - q - 1, c + q + 1), [low - 1, z[0]])      # the socket, filled out to the front cheek over the cage's height
    s += bx([POST - q - CG["rear_wall_pad"], POST - q], y(c - q, c + q), [cap[0] - 60, cap[0]]) + bx([POST - q - k, POST + q + k], y(c - q - k, c + q + k), [low, low + tall]); s -= bx([POST - q + w, POST + q - w], y(c - q + w, c + q - w), [low - 1, z1 + 1])
    a, b, g = CG["spacer"]
    for v in CG["bolts_v"]: s += bx([e, r], y(v - g / 2, v + g / 2), [-b / 2, b / 2])
    d = CG["bolt"]["d"]
    for v in CG["bolts_v"]: s -= rod((d + 1) / 2, a + .5, (e - .5, v * h, 0), "x"); s -= rod(d / 2, 12, (r, v * h, 0), "x"); s -= rod(d / 2, t + 1, (front - t - .5, v * h, 0), "x")
    return s


def cage_bolt(long):
    """Head at negative u, washer plate, shaft; origin where the washer lies on the crossbar."""
    b = CG["bolt"]; w, high, t = b["washer"]; af, hh = b["head"]; r = af / 2 / math.cos(math.pi / 6); six = extrude(Plane.YZ * make_face(Polyline(*[(r * math.cos(math.pi / 3 * i), r * math.sin(math.pi / 3 * i)) for i in range(6)], close=True)), hh)
    return bx([-t, 0], [-w / 2, w / 2], [-high / 2, high / 2]) + Pos(-t - hh, 0, 0) * six + rod(b["d"] / 2, long + t, (-t, 0, 0), "x")


def knee(door, h):
    """Upright in the socket, level piece over the tread, upright in the post. Origin: tread's top, middle of the post."""
    q = R["post"]; a, t = q["knee_side"] / 2, q["knee_wall"]; v = (R["v"]["socket"] - R["v"][door]) * h; j0, j1 = q["jog"]; up = j1 + q["into_post"]; s = c = None
    for e, more in ((a, 0), (a - t, 1)):
        g = a - e; b = bx([-e, e], [v - e, v + e], [-150 - more, j1 - g]) + bx([-e, e], sorted((v - math.copysign(e, -v), math.copysign(e, -v))), [j0 + g, j1 - g]) + bx([-e, e], [-e, e], [j0 + g, up + more]); s, c = (b, None) if more == 0 else (s, b)
    return s - c


def sling():
    """Tight loop round the plate's front crossbar and the first tread's rear one, level ground. Origin at the pivot of the plate's rear crossbar."""
    e = X["side"] / 2; a = (GAP, 0); b = (FIRST * math.cos(LEVEL), -FIRST * math.sin(LEVEL)); pts = [(x + i * e, z + j * e) for x, z in (a, b) for i in (-1, 1) for j in (-1, 1)]
    def turn(o, p, q): return (p[0] - o[0]) * (q[1] - o[1]) - (p[1] - o[1]) * (q[0] - o[0])
    hull = []
    for run in (sorted(pts), sorted(pts, reverse=True)):
        part = []
        for p in run:
            while len(part) > 1 and turn(part[-2], part[-1], p) <= 1e-9: part.pop()
            part.append(p)
        hull += part[:-1]
    f = make_face(Polyline(*hull, close=True)); w = S["stop"]["wide"]; ring = offset(f, S["stop"]["thick"], kind=Kind.ARC) - f; return Pos(0, w / 2, 0) * extrude(Plane.XZ * ring, w)


def holder_top():
    """Arm with two jaws, mouths outward. Origin: outer face of the holder, its middle; z over the road."""
    t, high = H["arm"]; j = C["jaw"]; e = X["side"] / 2; z = H["arm_z"][1]; w, lip = H["lip"]; s = bx(H["arm_u"], [-t / 2, t / 2], H["arm_z"])
    for u in P["pivots_u"]: s += bx([u - e - j["back"], u + e], [-w / 2, w / 2], [z - j["floor"], z]) + bx([u - e - j["back"], u - e], [-w / 2, w / 2], [z - j["floor"], z + X["side"] + lip]) + bx([u - e - j["back"], u - e - j["back"] + 10 + j["lip_over"]], [-w / 2, w / 2], [z + X["side"], z + X["side"] + lip])
    return s


def model(p):
    B, _ = places(D); g = Group("INT"); G = F["steps_at_the_doors"]; b = F["rear_guard"]["bar"]["box"]; h = D["holder"]; (w, t), z = h["bar"], h["leg_z"]; o = h["play"]; gfrp = ("FIN-GFRP-GREY", "glass_fibre_profile"); zinc = ("FIN-STEEL-ZINC", "steel"); alu = ("FIN-ALU-MILL", "aluminium"); inox = ("FIN-QO-STEEL", "stainless"); poly = ("FIN-QO-PIPEDARK", "polyethylene")
    face = b[1] + o + t - X0; ys = [Y0 + v for v in G["rear"]["holder_y"]]; mid = sum(ys) / 2; half = H["v"]; fx = [v - X0 for v in G["front"]["holder_x"]]; fm = sum(fx) / 2; fy = Y0 + S["front"]["outer_face_y"]
    if max(abs((v[1] - v[0]) / 2 - half) for v in (fx, ys)) > .01: raise ValueError("the holders of frame and steps stand differently far apart")
    doors = {"rear": Location((face, mid, -FLOOR)), "front": Location((fm, fy, -FLOOR), (0, 0, 90))}; K = D["packet"]
    low = L["high"] / 2 + S["packet"]["tubes_under"]; reach = (A0 - P["u"][0]) * math.cos(FOLD) + (P["top"] - Z0) * math.sin(FOLD)      # the plate's inner edge reaches farther forward than the links
    fold = Location((K["x0"] + reach, K["middle_y"], K["floor"] + low)) * Location((0, 0, 0), (0, -math.degrees(FOLD), 0)) * Location((-A0, 0, -Z0))
    def home(n, name, s, at, look, road=None, **k): g.add(f"STP-{n}", name, s, road or [None] * len(at), *look, **k); g.parts[-1].states["home"] = at
    def fly(n, name, s, places, look, only=None, road=True, **k):
        """places(th): where the part stands in the flight's own axes at an angle."""
        ds = [d for d in doors if only in (None, d)]; home(n, name, s, [doors[d] * a for d in ds for a in places(LEVEL)], look, [fold * a if d == "rear" and road else None for d in ds for a in places(FOLD)], **k)
    mid0 = dict(points={"middle": (0, 0, 0)}); turn = lambda k: Location((0, 0, 0), (0, 0, 180 if k else 0))

    # ---- holders at the rear, over the guard bar
    inner = -(b[1] - b[0]) - 2 * o - 2 * t; s = holder_top() + bx([-t, 0], [-w / 2, w / 2], z) + bx([inner, inner + t], [-w / 2, w / 2], z); q = D["pin"]; inner += t; s -= rod(h["hole"] / 2, 200, (inner - t - 20, 0, q["z"]), "x"); top = B["top plate at the glass door"]
    lay = [Location((top[0] + 8 - H["arm_u"][0], top[2] + 5 + i * 280 + 758, top[5] + w / 2), (90, 0, 0)) for i in (0, 1)]      # on the road they lie flat on the landing plate, on the two crates (DEC-084)
    home(4301, "Holder over the rear guard bar with two jaws", s, [doors["rear"] * Location((0, v, 0)) for v in (-half, half)], zinc, lay)
    home(4302, "Pin under the guard bar, 25", rod(q["d"] / 2, -inner + t + 2 * q["past"], axis="x"), [doors["rear"] * Location((inner - t - q["past"], v, q["z"])) for v in (-half, half)], zinc, [a * Location((inner - t - q["past"], 0, q["z"])) for a in lay], **mid0)
    q = C["latch"]; e = X["side"] / 2; lw, lt = H["latch_bar"]; z1 = H["arm_z"][1]; s = bx([0, lt], [-lw / 2, lw / 2], q["high"]) - bx([-1, lt + 1], [-q["slot"] / 2, q["slot"] / 2], [q["high"][0] - 1, z1 + .2]); u = A0 + e + .2
    home(4303, "Latch behind the plate's rear crossbar, hinge, spring and flag still to be drawn", s, [d * Location((u, v, 0)) for d in doors.values() for v in (-half, half)], zinc, [a * Location((u, 0, 0)) for a in lay] + [None, None])

    # ---- arms at the front door, in the sleeves that stay on the frame
    a = D["arm"]; e, r = a["side"] / 2, a["y"][1] - a["y"][0]; pw, pt = a["plates"]; tz = a["z"]; zt = C["arm_plates_top"]; s = bx([-r, 0], [-e, e], [tz - e, tz + e]) - bx([-r - 1, 1], [-e + a["wall"], e - a["wall"]], [tz - e + a["wall"], tz + e - a["wall"]])
    for v in ([-e - pt, -e], [e, e + pt]): s += bx([-pw, 0], v, [tz - e, zt])
    s += bx([-pw, 0], [-e - pt, e + pt], [zt - C["arm_cap"], zt]) + holder_top(); u = Y0 + a["pin"][1] - fy; s -= rod(a["pin"][0] / 2 + .3, 200, (u, -100, tz), "y")
    home(4311, "Arm of the front steps with two jaws, rides in the truck", s, [doors["front"] * Location((0, v, 0)) for v in (-half, half)], zinc); home(4312, "Pin through sleeve and arm, 16", rod(a["pin"][0] / 2, 95, axis="y"), [doors["front"] * Location((u, v - 47.5, tz)) for v in (-half, half)], zinc, **mid0)

    # ---- plate, treads and what lies under them
    kg = lambda deep: round(deep * 2 * HALF * 1e-6 * S["grating"]["kg_m2"], 2); u0, u1 = P["u"]; up = P["top"] - S["grating"]["t"] - Z0
    fly(4321, "Landing plate of the steps, open grating", grating(u1 - u0, 2 * HALF), lambda th: [at(0, th, u0 - A0, -HALF, up)], gfrp[:1], kg=kg(u1 - u0), label="ASSUMED")
    e = X["side"] / 2; pk = P["packer"]
    for n, k, u in ((4322, "rear", 0), (4323, "front", GAP)): v = C["packers"][k]; fly(n, f"Packer between plate and its {k} crossbar", bx([-e, e], [-v, v], [e, e + pk]), lambda th, u=u: [at(0, th, u)], gfrp)
    s = bx([-25, 25], [-HALF, HALF], [-10, 10]) - bx([-21, 21], [-HALF - 1, HALF + 1], [-6, 6]); fly(4324, "Third bar under the plate's inner edge", s, lambda th: [at(0, th, P["third_bar_u"] - A0, 0, up - 10)], gfrp)
    fly(4331, "Second tread of the steps, open grating", tread(2, 1), lambda th: [at(2, th)], gfrp[:1], kg=kg(T["deep"]), label="ASSUMED")
    for k, (d, side) in enumerate(D["hands"].items()):
        for i in (1, 3): fly(4332 + 2 * k + (i == 3), f"{'First' if i == 1 else 'Third'} tread of the steps, {d} door's hand", tread(i, side), lambda th, i=i: [at(i, th)], gfrp[:1], d, kg=kg(T["deep"]), label="ASSUMED")
        fly(4336 + k, f"Cage with the rail's socket, {d} door's hand", cage(side), lambda th: [at(i, th) for i in R["posts_on"]], alu, d)
    plain = tube(e, X["side"], X["wall"], 2 * HALF); fly(4341, "Crossbar of the steps", plain, lambda th: [at(i, th, u) for i in (0, 2) for u in (0, GAP)], gfrp); bv = CG["bolts_v"]; bd = CG["bolt"]["d"] + .5
    drilled = bores(plain, bv, bd)
    def both(n, name, s, places, look, road=True, **k):
        """Parts that fit either hand, turned half round about their own upright line for the other one."""
        g_home, g_road = [], []
        for d, side in D["hands"].items(): g_home += [doors[d] * a for a in places(LEVEL, side)]; g_road += [fold * a if d == "rear" and road else None for a in places(FOLD, side)]
        home(n, name, s, g_home, look, g_road, **k)
    both(4342, "Crossbar of the steps with the cage's bolt holes", drilled, lambda th, h: [at(i, th, u) * turn(h < 0) for i in R["posts_on"] for u in (0, GAP)], gfrp)
    pl = 25; long = 70; plug = lambda hole: (lambda s: bores(s, [bv[1] - HALF], bd) if hole else s)(bx([-pl / 2, pl / 2], [-long, 0], [-pl / 2, pl / 2]) - rod(V["d"] / 2, V["into_plug"], (0, -V["into_plug"], 0), "y"))
    everywhere = [(i, u) for i in range(N + 1) for u in (0, GAP)]
    both(4343, "Plug in a crossbar's end", plug(False), lambda th, h: [at(i, th, u, k * HALF) * turn(k < 0) for i, u in everywhere for k in (1, -1) if not (i in R["posts_on"] and k == h)], alu); both(4344, "Plug in a crossbar's end, bored for the cage's bolt", plug(True), lambda th, h: [at(i, th, u, h * HALF) * turn(h < 0) for i in R["posts_on"] for u in (0, GAP)], alu)
    s = bores(bx([-pl / 2, pl / 2], [-20, 20], [-pl / 2, pl / 2]), [0], bd); both(4345, "Filler in a crossbar at the cage's inner bolt", s, lambda th, h: [at(i, th, u, h * bv[0]) for i, u in ((1, GAP), (3, 0), (3, GAP))], alu); r = HALF - long
    both(4346, "Filler bar over the whole first rear crossbar", bores(bx([-pl / 2, pl / 2], [-r, r], [-pl / 2, pl / 2]), [bv[0]], bd), lambda th, h: [at(1, th) * turn(h < 0)], alu)

    # ---- links, pivots, tie bars, slings
    q = L["past_pivot"]; a, c, t = L["high"] / 2, L["wide"], L["wall"]; s = bx([-q, ALONG[N] + q], [0, c], [-a, a]) - bx([-q - 1, ALONG[N] + q + 1], [t, c - t], [-a + t, a - t]) - [rod(V["sleeve"] / 2, c + 2, (x, -1, 0), "y") for x in ALONG]
    fly(4351, "Link of the steps", s, lambda th: [at(0, th, u, v) * Location((0, 0, 0), (0, math.degrees(th), 0)) for u in (0, GAP) for v in (END, -OUT)], gfrp)
    sides = lambda th, levels, v: [at(i, th, u, k * v) * turn(k < 0) for i in levels for u in (0, GAP) for k in (1, -1)]; shaft = rod(V["d"] / 2, OUT - HALF + V["into_plug"], (0, HALF - V["into_plug"] - OUT, 0), "y") + rod(C["head_d"] / 2, V["head"], axis="y"); q = C["screw"]
    fly(4352, "Pivot of the steps, 18", shaft, lambda th: sides(th, range(N), OUT), inox); fly(4353, "Pivot of the lowest level, bored for the foot's screw", shaft - rod(q["d"] / 2, q["into"] + 1, (0, V["head"] - q["into"], 0), "y"), lambda th: sides(th, (N,), OUT), inox)
    fly(4354, "Sleeve in a link, 26", rod(V["sleeve"] / 2, c, axis="y") - rod(V["d"] / 2, c + 2, (0, -1, 0), "y"), lambda th: sides(th, range(N + 1), END), poly)
    s = bx([-25, GAP + 25], [0, V["tie"]], [-20, 20]) - [rod(V["d"] / 2 + .15, 20, (x, -5, 0), "y") for x in (0, GAP)]; fly(4355, "Tie bar between two pivots of a level", s, lambda th: [at(i, th, 0, v) for i in range(N + 1) for v in (HALF, -END)], alu)
    q = S["stop"]; fly(4356, "Sling that stops the steps, drawn tight", sling(), lambda th: [at(0, th, 0, k * v) for v in (q["v"], q["v_second"]) for k in (1, -1)], ("FIN-QO-BLACK",), road=False, kg=.3, label="ASSUMED")

    # ---- foot panels, off on the road
    q = W["wheel"]; pu, ph, pt = W["panel"]; v0 = W["panel_v"][0]; axle = q["d"] / 2 - (Z0 - ALONG[N] * math.sin(LEVEL)); under = 5 - (Z0 - ALONG[N] * math.sin(LEVEL)); r = C["boss_d"] / 2; s = bx([GAP / 2 - pu / 2, GAP / 2 + pu / 2], [0, pt], [under, under + ph])
    for u in q["u"]: s = s + rod(r, W["boss"], (u, 0, axle), "y") - rod(q["axle"] / 2, 99, (u, -1, axle), "y") - rod(C["screw"]["d"] / 2 + .3, 99, (u, -1, 0), "y")
    pan = lambda th: [at(N, th, 0, v0), at(N, th, GAP, -v0) * turn(1)]; own = lambda dv, z, th: [a * Location((u, dv, z)) for a in pan(th) for u in q["u"]]
    fly(4361, "Foot panel of the steps", s, pan, alu, road=False); a = q["v"] - q["wide"] / 2 - v0
    fly(4362, "Wheel of the foot, 80", rod(q["d"] / 2, q["wide"], axis="y") - rod(q["axle"] / 2, 99, (0, -1, 0), "y"), lambda th: own(a, axle, th), poly, road=False); fly(4363, "Axle of a foot wheel, 16", rod(q["axle"] / 2, W["boss"] - a, axis="y"), lambda th: own(a, axle, th), inox, road=False, **mid0)
    q2 = C["screw"]; s = rod(q2["d"] / 2, q2["into"] + pt + .5, (0, -q2["into"] - .5, 0), "y") + rod(q2["head"][0] / 2, q2["head"][1], (0, pt, 0), "y"); fly(4364, "Captive screw of the foot, M10", s, lambda th: own(0, 0, th), inox, road=False)

    # ---- handrail
    q = CG["bolt"]; r1 = e + CG["stands_off"] + 12
    both(4371, "Bolt of a cage, 16, rear, with its washer plate", cage_bolt(e + r1), lambda th, h: [at(i, th, -e, h * v) for i in R["posts_on"] for v in bv], inox); both(4372, "Bolt of a cage, 16, front, with its washer plate", cage_bolt(2 * e + CG["cheek"][0]), lambda th, h: [at(i, th, GAP + e, h * v) * turn(1) for i in R["posts_on"] for v in bv], inox)
    q = R["post"]; f = q["jog"][1]; pt = C["post_top"]; a = q["side"] / 2; ring = C["ring"]; rr = R["d"] / 2; over = R["over_edge"]; y0 = K["middle_y"]
    post = bx([-a, a], [-a, a], [f, pt]) - bx([-a + q["wall"], a - q["wall"]], [-a + q["wall"], a - q["wall"]], [f - 1, pt + 1]); post -= rod(ring["bolt"] / 2 + .2, 99, (0, -50, ring["bolt_z"]), "y"); bh, bt = q["band"]; band = bx([-a - bt, a + bt], [-a - bt, a + bt], [0, bh]) - bx([-a, a], [-a, a], [-1, bh + 1])
    flat = lambda x, y, way: Plane(origin=(x, y0 + y, K["floor"] + a + bt + .1), x_dir=(0, 0, 1), z_dir=(way, 0, 0)).location      # a post with its knee lying on the floor, z of its own axes along the packet
    lying = [flat(K["x0"] + 230, -271, 1), flat(K["x0"] + 1189, -77, -1)]; slope = Location((0, 0, 0), (0, math.degrees(LEVEL), 0)); tw, tv, tl = ring["tongue"]
    clamp = rod(rr + ring["wall"], ring["long"], (-ring["long"] / 2, 0, 0), "x").moved(slope) + bx([-tw / 2, tw / 2], [-tv / 2, tv / 2], [-rr - 1 - tl, -rr - 1]); clamp -= rod(rr, 200, (-100, 0, 0), "x").moved(slope); clamp -= rod(ring["bolt"] / 2, 99, (0, -50, ring["bolt_z"] - over), "y")
    units = lambda d, dz=0: [doors[d] * at(i, LEVEL, POST, R["v"][d] * D["hands"][d], TOP + dz) for i in R["posts_on"]]; road = lambda l, dz: [a * Location((0, 0, dz)) for a in l] + [None, None]
    home(4373, "Post of the handrail", post, units("rear") + units("front"), gfrp, road(lying, 0)); up = [f, f + C["band_up"]]; home(4374, "Steel band round a post", band, units("rear", up[0]) + units("rear", up[1]) + units("front", up[0]) + units("front", up[1]), zinc, [a * Location((0, 0, z)) for z in up for a in lying] + [None] * 4)
    for k, d in enumerate(D["hands"]): home(4375 + k, f"Steel knee of the handrail, {d} door", knee(d, D["hands"][d]), units(d), zinc, lying if d == "rear" else None)
    start = (R["starts_u"] - A0 - (ALONG[1] * math.cos(LEVEL) + POST)) / math.cos(LEVEL); s = rod(rr, R["long"], (start, 0, 0), "x") - rod(rr - R["wall"], R["long"] + 2, (start - 1, 0, 0), "x"); rx = K["x0"] + 400; ry = y0 - 23; rz = K["floor"] + rr + ring["wall"] + .2
    first = lambda d: units(d, over)[0]; home(4377, "Handrail of the steps", s, [first(d) * slope for d in doors], gfrp, [Location((rx - start, ry, rz)), None])
    lie = [Location((rx + x, ry, rz)) * Location((0, 0, 0), (90, 0, 0)) * Location((0, 0, 0), (0, -math.degrees(LEVEL), 0)) for x in (330, 560)]      # turned on the rail so that the tongues lie level
    home(4378, "Clamp ring between handrail and post", clamp, units("rear", over) + units("front", over), alu, lie + [None, None]); home(4379, "Bolt of a clamp ring, 10", rod(ring["bolt"] / 2, 2 * a + 8, axis="y"), [a_ * Location((0, -a - 4, ring["bolt_z"] - over)) for d in doors for a_ in units(d, over)], inox, road([l * Location((0, -a - 4, ring["bolt_z"])) for l in lying], 0), **mid0)
    return Model("door_steps", g.parts, ("travel", "home"))
