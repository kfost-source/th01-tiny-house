# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Garden rack for trays, shelves, vines and lamps, in the plan's axes. Sizes and places: cad/route/garden_rack.yaml. Weights beside the hand list: python cad/route/compare.py garden_rack

Joints, bolts, clips, water outlets and cables have no agreed shape and are not drawn; compare.py adds their weight. Not checked for strength.
"""
import yaml
from build123d import Align, Box, Cylinder, Location, Pos, Rot
from spec import HERE, Model, Part
from models import places, shapes
MIN = (Align.MIN,) * 3
D = yaml.safe_load((HERE / "garden_rack.yaml").read_text(encoding="utf-8"))


def tube(kind, length, axis):
    """Square tube with its low corner at the origin, running along axis x, y or z."""
    a, t = D["tube"][kind]; i = "xyz".index(axis); o = [a] * 3; o[i] = length; n = [a - 2 * t] * 3; n[i] = length + 2; p = [t] * 3; p[i] = -1; return Box(*o, align=MIN) - Pos(*p) * Box(*n, align=MIN)


def pan(l, w, rim, t, lip=0):
    """Open box folded from sheet of thickness t; the lip on top turns inward."""
    s = Box(l, w, rim, align=MIN) - Pos(t, t, t) * Box(l - 2 * t, w - 2 * t, rim, align=MIN)
    return s + (Pos(0, 0, rim - t) * Box(l, w, t, align=MIN) - Pos(lip, lip, rim - t - 1) * Box(l - 2 * lip, w - 2 * lip, t + 2, align=MIN)) if lip else s


def rear(add, post, at, s):
    """Rear end frame's wall upright with its two wall bolts straight through its middle; the lower one carries, the upper one lets the upright slide 5 up and down."""
    q = D["rear_bolts"]; x, off = q["x"], q["stand"]; r = lambda d, a, b, z: Pos(x, (a + b) / 2, z) * Rot(90, 0, 0) * Cylinder(d / 2, b - a); post = Location(at) * post; (so, si), (sw, sh), (wd, wt), (hd, hh) = q["sleeve"], q["slot"], q["washer"], q["head"]; far = at[1] + s; e = .05
    if abs(at[1] - off) > .01 or abs(at[0] + s / 2 - x) > .5: raise SystemExit(f"rear upright of the rack stands at {at}, its bolts at x {x}, {off} off the wall")
    for z in (q["up"],): post -= Pos(x, at[1] + s / 2, z) * Box(sw, s + 2, sh - sw) + r(sw, at[1] - 1, far + 1, z + (sh - sw) / 2) + r(sw, at[1] - 1, far + 1, z - (sh - sw) / 2)
    post -= r(si, at[1] - 1, far + 1, q["low"]); O = [(0, 0, 0)]; steel = ("FIN-QO-STEEL", "stainless"); w, h = q["block"]; k = D["tube"]["small"][1]
    add("SUN-3028", "Wall upright behind the window, rear end frame, with slots for its upper bolt", post, O)
    add("SUN-3031", "Block between wall and rear upright, lower bolt", Pos(x, off / 2, q["low"]) * Box(w, off - 2 * e, h) - r(si, -1, off + 1, q["low"]), O)
    add("SUN-3032", "Round spacer between wall and rear upright, upper bolt", r(q["tube"][0], e, off - e, q["up"]) - r(q["tube"][1], -1, off + 1, q["up"]), O)
    add("SUN-3033", "Sleeve in the rear upright, lower bolt", r(so, at[1] + k + e, far - k - e, q["low"]) - r(si, 0, 99, q["low"]), O, *steel); add("SUN-3034", "Sleeve through the slots of the rear upright, upper bolt", r(so, off, off + 26, q["up"]) - r(si, 0, 99, q["up"]), O, *steel)
    for n, z, y in ((3035, q["low"], far), (3036, q["up"], off + 26)): add(f"SUN-{n}", f"Bolt M6 with washer, rear upright to the wall, {'lower' if n == 3035 else 'upper'}", (r(5.95, -q["into"], y + e + wt + 1, z) + r(wd, y + e, y + e + wt, z) + r(hd, y + e + wt, y + e + wt + hh, z)).clean(), O, *steel)


def model(p):
    B, _ = places.blocks(D); parts = []; T, L = D["sheet"], D["liner"]; s, b = D["tube"]["small"][0], D["tube"]["big"][0]; R = D["tube"]["thin"][0]

    def add(n, name, shape, at, finish="FIN-ALU-MILL", material="aluminium", **k):
        if "mass" not in k: k["material"] = material
        parts.append(Part(f"TH01-GRW-{n}-A", name, shape, finish, [a if isinstance(a, Location) else Location(a) for a in at], points={"corner": k.pop("corner", (0, 0, 0))}, **k))

    def shelf(n, name, l, w, rim, at, ribs, along):
        """ribs: places along the long way, under the floor, across the short way."""
        add(f"SHV-{n + 1}", f"Pan, {name}", pan(l, w, rim, T, D["lip"]), at); li = pan(l - 2 * T, w - 2 * T, rim - 2 * T, L)
        add(f"SHV-{n + 2}", f"Liner, {name}", li, [(x + T, y + T, z + T) for x, y, z in at], "FIN-LINER-WHITE", "polyethylene")
        add(f"SHV-{n + 3}", f"Rib under the pan, {name}", tube("thin", along[1], along[0]), [(x + (r if along[0] == "y" else 0), y + (r if along[0] == "x" else 0), z - R) for x, y, z in at for r in ribs])

    t = D["trays"]; a = B["root trays, vines above"][0]; e = a + t["length"]; F = t["wall_to_front"]; w0 = t["wall"]; at = [(a + t["first"], t["y"], t["z"])]; gap = t["deep"] / (t["ribs"] + 1)
    c = t["short"]      # the leaf tray starts so much later, room for the gutter's drain and three small tubes (reports/gate-3/garden-pipes.md)
    shelf(3003, "leaf tray, shorter at its front", t["along"] - c, t["deep"], t["rim"], [(at[0][0] + c, *at[0][1:])], [gap * (i + 1) - R / 2 for i in range(t["ribs"])], ("x", t["along"] - c))
    # ---- root tray in one piece, leaning to its front corner on the walkway side, on a flat bar, three ribs across and eight packers
    q = D["root_tray"]; small = s; on = shapes.tilted(q); l, w = (q[k][1] - q[k][0] for k in "xy"); cyl = lambda x, y, r: Pos(x - q["x"][0], y - q["y"][0], 0) * Cylinder(r, 60); sp = q["spout"]; v0, v1 = (v - q["x"][0] for v in sp["x"]); z0 = q["rim"] - sp["deep"]
    s = pan(l, w, q["rim"], T, D["lip"]) - Pos(v0, w - D["lip"] - 1, z0) * Box(v1 - v0, D["lip"] + 2, 20, align=MIN) + Pos(v0, w - T, z0 - T) * Box(v1 - v0, sp["to_y"] - q["y"][1] - q["tilt"] * z0 + T, T, align=MIN); li = pan(l - 2 * T, w - 2 * T, q["rim"] - 2 * T, L) - Pos(v0 - T, w - 20, z0 - T) * Box(v1 - v0, 30, 20, align=MIN)
    for x, y in q["outlets"]: s -= cyl(x, y, q["outlet_r"]); li -= Pos(-T, -T, 0) * cyl(x, y, q["outlet_r"])
    add("SHV-3001", "Pan, root tray in one piece, with a spout", s, [on]); add("SHV-3002", "Liner, root tray", li, [on * Location((T, T, T))], "FIN-LINER-WHITE", "polyethylene")
    bw, bt = q["bar"]; bar = Box(l, bw, bt, align=MIN); y0 = w - bw
    for x, y in q["outlets"]: bar -= Pos(0, -y0, 0) * cyl(x, y, q["outlet_r"])
    add("SHV-3007", "Flat bar under the root tray's front edge", bar, [on * Location((0, y0, -bt))]); r0, r1 = (v - q["y"][0] for v in q["ribs_y"]); rib = tube("thin", r1 - r0, "y") - Pos(-1, y0 - r0 - .2, R - bt) * Box(R + 2, 200, bt + 1, align=MIN)
    add("SHV-3003", "Rib under the root tray, from rail to rail", rib, [on * Location((x - q["x"][0] - R / 2, r0, -R)) for x in q["ribs_x"]]); body = on * Pos(-50, -50, 0) * Box(l + 100, w + 100, 200, align=MIN); lower = on * Pos(-50, y0, -bt) * Box(l + 100, bw + 50, 200, align=MIN)
    s = small
    for i, x in enumerate(q["packers_x"]):
        for k, (y0_, y1_, off, side) in enumerate(((F - b, q["y"][1], lower, "front"), (0, D["tube"]["small"][0], body, "back"))):
            c = q["packer"]; lo = (x - c / 2, y0_, t["z"]); p_ = Location(tuple(-v for v in lo)) * (Pos(*lo) * Box(c, y1_ - y0_, 120, align=MIN) - off); p_ = min(p_.solids(), key=lambda v: v.bounding_box().min.Z); add(f"SHV-{3041 + i + 4 * k}", f"Packer {i + 1} between {side} rail and root tray", p_, [lo], "FIN-LINER-WHITE", "polyethylene")
    add("SHV-3011", "Front rail", tube("big", e - a, "x"), [(a, F - b, t["z"] - b)]); add("SHV-3012", "Foot under the front rail", tube("big", t["z"] - b, "z"), [(x, F - b, 0) for x in (a + v for v in t["feet"])]); add("SHV-3013", "Back rail on the wall", tube("small", e - a, "x"), [(a, 0, t["z"] - s)])
    high = t["top"] - s - t["z"]; ends = (a, e - s)
    add("SUN-3021", "Front post beside the window", tube("small", high, "z"), [(x, F - s, t["z"]) for x in ends]); add("SUN-3022", "Wall upright beside the window", tube("small", high, "z"), [(ends[0], w0, t["z"])]); rear(add, tube("small", high, "z"), (ends[1], w0, t["z"]), s); add("SUN-3023", "Tie from wall upright to front post", tube("small", F - w0 - 2 * s, "y"), [(x, w0 + s, z) for x in ends for z in D["ties_z"]])
    add("SUN-3024", "Lamp rail between the front posts", tube("small", e - a - 2 * s, "x"), [(a + s, F - s, z) for z in D["lamp_rails_z"]]); add("SUN-3027", "Top rail for the vines' strings", tube("small", e - a, "x"), [(a, D["top_rail_y"], t["top"] - s)])
    g = D["vine_gutter"]; l = g["length"]; gx = a + g["from"]; u = lambda w, h, k: Box(l, w, h, align=MIN) - Pos(-1, k, k) * Box(l + 2, w - 2 * k, h, align=MIN)
    add("SUN-3025", "Vine gutter, folded sheet", u(g["deep"], g["high"], T), [(gx, 0, g["z"])]); add("SUN-3026", "Liner of the vine gutter", u(g["deep"] - 2 * T, g["high"] - T, L), [(gx, T, g["z"] + T)], "FIN-LINER-WHITE", "polyethylene")

    k, th = D["ledge"]; ledge = lambda w, left: Pos(0, 0, k - th) * Box(k, w, th, align=MIN) + Pos(0 if left else k - th, 0, 0) * Box(th, w, k, align=MIN); lamps = []; lx, ly, lz = D["lamp"]["size"]
    hi, lo = B["stacked shelves"], B["low shelves"]      # one hangs on the sun-side wall, the other on the far wall
    for n, q, x0, y0, front in ((3100, D["high"], hi[0], hi[2], None), (3200, D["low"], lo[0], lo[3] - D["low"]["deep"], "feet")):
        x1 = x0 + q["length"]; px = (x0 + x1 - q["along"]) / 2; W = q["deep"]; low, top = q["posts"]; name = "high shelves" if n == 3100 else "low shelves"; gap = q["along"] / (q["ribs"] + 1); both = (x0, x1 - s)
        shelf(n, name, q["along"], W, q["rim"], [(px, y0, z) for z in q["z"]], [gap * (i + 1) - R / 2 for i in range(q["ribs"])], ("y", W))
        if front: add(f"SHV-{n + 13}", f"Front upright down to the floor, {name}", tube("small", top, "z"), [(x, y0, 0) for x in both]); add(f"SHV-{n + 11}", f"Upright on the wall, {name}", tube("small", top - low, "z"), [(x, y0 + W - s, low) for x in both])
        else: add(f"SHV-{n + 11}", f"Front upright, {name}", tube("small", top - low, "z"), [(x, y0 + W - s, low) for x in both]); add(f"SHV-{n + 13}", f"Upright on the wall, {name}", tube("small", q["wall_posts_end"] - low, "z"), [(x, y0, low) for x in both])
        add(f"SHV-{n + 12}", f"Rung, {name}", tube("small", W - 2 * s, "y"), [(x, y0 + s, z) for x in both for z in (q["tie"], *[v - s for v in q["z"]])])
        add(f"SHV-{n + 4}", f"Ledge angle, {name}", ledge(W, True), [(x0 + s, y0, z - k) for z in q["z"]]); parts.append(Part(f"TH01-GRW-SHV-{n + 5}-A", f"Ledge angle, other end, {name}", ledge(W, False), "FIN-ALU-MILL", [Location((x1 - s - k, y0, z - k)) for z in q["z"]], material="aluminium", points={"corner": (k, 0, k)}))
        lamps += [((x0 + x1 - lx) / 2, y0 + W * f - ly / 2, z + q["lamp_up"]) for z in q["z"] for f in (1 / 3, 2 / 3)]
    lamps += [(a + s + 60 + (e - a - 2 * s - 120 - lx) * (i % 2), F - s - (i // 2 + 1) * (ly + 20), z - lz) for z in D["lamp_rails_z"] for i in range(D["lamp"]["on_rail"])]
    add("LED-3301", "Plant lamp 27 W, outline", Box(lx, ly, lz, align=MIN), lamps, "FIN-SPACE-GARDEN", mass=D["lamp"]["kg"], mass_label=D["lamp"]["label"], fidelity="L1")
    return Model("garden_rack", parts)
