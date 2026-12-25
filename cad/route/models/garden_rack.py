# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Garden rack for trays, shelves, vines and lamps, in the plan's axes. Sizes and places: cad/route/garden_rack.yaml. Weights beside the hand list: python cad/route/compare.py garden_rack

Joints, bolts, clips, water outlets and cables have no agreed shape and are not drawn; compare.py adds their weight. Not checked for strength.
"""
import yaml
from build123d import Align, Box, Location, Pos
from spec import HERE, Model, Part
from models import places
MIN = (Align.MIN,) * 3
D = yaml.safe_load((HERE / "garden_rack.yaml").read_text(encoding="utf-8"))


def tube(kind, length, axis):
    """Square tube with its low corner at the origin, running along axis x, y or z."""
    a, t = D["tube"][kind]; i = "xyz".index(axis); o = [a] * 3; o[i] = length; n = [a - 2 * t] * 3; n[i] = length + 2; p = [t] * 3; p[i] = -1; return Box(*o, align=MIN) - Pos(*p) * Box(*n, align=MIN)


def pan(l, w, rim, t, lip=0):
    """Open box folded from sheet of thickness t; the lip on top turns inward."""
    s = Box(l, w, rim, align=MIN) - Pos(t, t, t) * Box(l - 2 * t, w - 2 * t, rim, align=MIN)
    return s + (Pos(0, 0, rim - t) * Box(l, w, t, align=MIN) - Pos(lip, lip, rim - t - 1) * Box(l - 2 * lip, w - 2 * lip, t + 2, align=MIN)) if lip else s


def model(p):
    B, _ = places.blocks(D); parts = []; T, L = D["sheet"], D["liner"]; s, b = D["tube"]["small"][0], D["tube"]["big"][0]; R = D["tube"]["thin"][0]

    def add(n, name, shape, at, finish="FIN-ALU-MILL", material="aluminium", **k):
        if "mass" not in k: k["material"] = material
        parts.append(Part(f"TH01-GRW-{n}-A", name, shape, finish, [Location(a) for a in at], points={"corner": (0, 0, 0)}, **k))

    def shelf(n, name, l, w, rim, at, ribs, along):
        """ribs: places along the long way, under the floor, across the short way."""
        add(f"SHV-{n + 1}", f"Pan, {name}", pan(l, w, rim, T, D["lip"]), at); li = pan(l - 2 * T, w - 2 * T, rim - 2 * T, L)
        add(f"SHV-{n + 2}", f"Liner, {name}", li, [(x + T, y + T, z + T) for x, y, z in at], "FIN-LINER-WHITE", "polyethylene")
        add(f"SHV-{n + 3}", f"Rib under the pan, {name}", tube("thin", along[1], along[0]), [(x + (r if along[0] == "y" else 0), y + (r if along[0] == "x" else 0), z - R) for x, y, z in at for r in ribs])

    t = D["trays"]; a = B["root trays, vines above"][0]; e = a + t["length"]; F = t["wall_to_front"]; w0 = t["wall"]; at = [(a + t["first"] + i * t["step"], t["y"], t["z"]) for i in range(3)]; gap = t["deep"] / (t["ribs"] + 1)
    c = t["short"]      # the leaf tray starts so much later, room for the gutter's drain and three small tubes (reports/gate-3/garden-pipes.md)
    shelf(3003, "leaf tray, shorter at its front", t["along"] - c, t["deep"], t["rim"], [(at[0][0] + c, *at[0][1:])], [gap * (i + 1) - R / 2 for i in range(t["ribs"])], ("x", t["along"] - c))
    shelf(3000, "root trays", t["along"], t["deep"], t["rim"], at[1:], [gap * (i + 1) - R / 2 for i in range(t["ribs"])], ("x", t["along"]))
    add("SHV-3011", "Front rail", tube("big", e - a, "x"), [(a, F - b, t["z"] - b)]); add("SHV-3012", "Foot under the front rail", tube("big", t["z"] - b, "z"), [(x, F - b, 0) for x in (a + v for v in t["feet"])]); add("SHV-3013", "Back rail on the wall", tube("small", e - a, "x"), [(a, 0, t["z"] - s)])
    high = t["top"] - s - t["z"]; ends = (a, e - s)
    add("SUN-3021", "Front post beside the window", tube("small", high, "z"), [(x, F - s, t["z"]) for x in ends]); add("SUN-3022", "Wall upright beside the window", tube("small", high, "z"), [(x, w0, t["z"]) for x in ends]); add("SUN-3023", "Tie from wall upright to front post", tube("small", F - w0 - 2 * s, "y"), [(x, w0 + s, z) for x in ends for z in D["ties_z"]])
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
