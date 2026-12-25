# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Windows and doors in the plan's axes, shut. Sizes: cad/route/openings.yaml. Weights beside the study: python cad/route/compare.py openings

Each is drawn once in its own axes: x along the wall from the hole's edge, y from the wall's weather side into the room, z up from the hole's foot.
Left out: hinges, latches, push bars, gas springs, hollow seals, spacers, the 10 mm taper of the opening side, carbon strips. The bought garden window is only an outline.
"""
import yaml
from build123d import Align, Box, Location, Pos
from spec import HERE, Model, Part
from models import places
MIN = (Align.MIN,) * 3; D = yaml.safe_load((HERE / "openings.yaml").read_text(encoding="utf-8")); O, SL, G = D["own"], D["slot"], D["glass"]
GFP, PVC, XPS, SKIN, EPDM, GLASS = dict(material="glass_fibre_profile", finish="FIN-GFRP-GREY"), dict(material="foam_pvc", finish="FIN-FOAM-FIRM"), dict(material="core", finish="FIN-CORE-RAW"), dict(material="skin", finish="FIN-SKIN-WHITE"), dict(material="rubber", finish="FIN-RUBBER-BLACK"), dict(material="glass", finish="FIN-GLASS")


def slab(w, h, e, y0, y1, low=None):
    """Plate that keeps e from the hole's edges, from depth y0 to y1; low: another distance at the foot."""
    b = e if low is None else low; return Pos(e, y0, b) * Box(w - 2 * e, y1 - y0, h - e - b, align=MIN)


def ring(w, h, e0, e1, y0, y1, low=None):
    """Frame between e0 and e1 from the hole's edges; low: the same pair for the foot."""
    a, b = low or (e0, e1); return slab(w, h, e0, y0, y1, a) - slab(w, h, e1, y0 - 1, y1 + 1, b)


def panes(w, h, e, y, inner, outer="own"):
    """[(name, solid)] from outside to inside, and the depth where the pack ends."""
    out = []
    for n, t in (("outer pane", G["outer"][outer]), ("thin middle pane", G["thin"]), (f"inner pane, {inner}", G["inner"][inner])): out.append((n, slab(w, h, e, y, y + t))); y += t + G["gap"]
    return out, y - G["gap"]


def own(w, h, inner):
    """Our own window or glass door: [(last two digits, name, solid, look)]."""
    f, g, l, t, a, b = O["fixed"], O["gap"], O["leaf"], O["wall"], O["face"], O["face"] + O["deep"]; s = f + g; e = s + l; p = e - O["bite"]; y = a + SL["bead"]; glass, end = panes(w, h, p, y, inner); k = SL["play"]
    slot = ring(w, h, p - k, e + 1, y - k, end + k); foam = ring(w, h, f + g + t, e - t, a + t, b - t) - ring(w, h, p - k - t, e + 1, y - k - t, end + k + t); core = ring(w, h, t, f - t, a + t, b - t); S = D["strip"]
    return [(1, "Fixed frame, glass-fibre sheet", ring(w, h, 0, f, a, b) - core, GFP), (2, "Foam in the fixed frame", core, PVC), (3, "Leaf, glass-fibre sheet, its bead in one piece", ring(w, h, s, e, a, b) - slot - foam, GFP), (4, "Foam in the leaf", foam, PVC),
            (5, "Seal strip, room side", ring(w, h, S["from"], S["to"], b, b + S["t"]), GFP), (6, "Rubber round the glass", ring(w, h, p - k, e, y - k, end + k) - slab(w, h, p, y, end), EPDM)] + [(11 + i, "Glass, " + n, q, GLASS) for i, (n, q) in enumerate(glass)]


def bought(w, h, wall):
    x = D["bought"]; b = wall - x["room_side"]; a = b - x["deep"]; e = x["fit"] + x["sight"] - x["bite"]; pack = G["outer"]["garden"] + G["thin"] + 2 * G["gap"] + G["inner"]["laminated"]; y = a + (x["deep"] - pack) / 2; glass, end = panes(w, h, e, y, "laminated", "garden")
    return [(1, "Frame of the bought garden window, outline", ring(w, h, x["fit"], x["fit"] + x["sight"], a, b) - slab(w, h, e, y, end), dict(mass=16.65, mass_label="ASSUMED", finish="FIN-SPACE-LIVING", fidelity="L1"))] + [(2 + i, "Glass, " + n, q, GLASS) for i, (n, q) in enumerate(glass)]


def front(w, h):
    x = D["front"]; f, t, b = O["fixed"], O["wall"], O["face"] + O["deep"]; a = O["face"]; s = f + O["gap"]; e = s + O["leaf"]; z = x["sill"]; lo = z + x["under"]; y = b - x["leaf"]; o, i = y + x["skin_out"], b - x["skin_in"]; r = lo + O["leaf"]; S = D["strip"]
    legs = slab(w, h, 0, a, b, z) - slab(w, h, f, a - 1, b + 1, z - 1); hollow = slab(w, h, t, a + t, b - t, z + t) - slab(w, h, f - t, a, b, z)
    sill = Pos(0, a, 0) * Box(w, b - a, z, align=MIN); fill = Pos(t, a + t, t) * Box(w - 2 * t, b - a - 2 * t, z - 2 * t, align=MIN); edge = ring(w, h, s, e, o, i, (lo, r)); inside = ring(w, h, s + t, e - t, o + t, i - t, (lo + t, r - t))
    return [(1, "Fixed frame, glass-fibre sheet", legs - hollow, GFP), (2, "Foam in the fixed frame", hollow, PVC), (3, "Threshold, glass-fibre sheet", sill - fill, GFP), (4, "Foam in the threshold", fill, PVC), (5, "Seal strip, room side", slab(w, h, S["from"], b, b + S["t"], z) - slab(w, h, S["to"], b - 1, b + S["t"] + 1, z - 1), GFP),
            (11, "Leaf, outside skin", slab(w, h, s, y, o, lo), SKIN), (12, "Leaf, edge of glass-fibre sheet", edge - inside, GFP), (13, "Leaf, foam in its edge", inside, PVC), (14, "Leaf, foam", slab(w, h, e, o, i, r), XPS), (15, "Leaf, inside skin", slab(w, h, s, i, b, lo), SKIN)]


def model(p):
    H, body, _ = places.openings(D); sh = lambda k: p["shell"][k]["value"]; T = sh("wall_skin_outside") + sh("wall_core") + sh("wall_skin_inside"); parts = []

    def put(asm, first, names, make):
        """One set of part numbers; two holes of one size share it."""
        sizes = {(H[n]["u"][1] - H[n]["u"][0], H[n]["v"][1] - H[n]["v"][0]) for n in names}
        if len(sizes) != 1: raise SystemExit(f"{names}: no longer one size, they need their own part numbers")
        w, h = sizes.pop(); at = []
        for n in names:
            (u0, u1), z = H[n]["u"], H[n]["v"][0]
            at.append({"sun": Location((u0, -T, z)), "far": Location((u1, body["width"] + T, z), (0, 0, 180)), "rear": Location((body["length"] + T, u0, z), (0, 0, 90))}[H[n]["side"]])
        for k, name, shape, look in make(w, h):
            c = min((tuple(round(q, 6) for q in (v.X, v.Y, v.Z)) for v in shape.vertices())); parts.append(Part(f"TH01-SHL-{asm}-{first + k}-A", f"{name}, {names[0] if len(names) == 1 else 'bed windows'}", shape, at=at, points={"corner": c}, **look))

    put("WIN", 2000, ["garden window"], lambda w, h: bought(w, h, T)); put("WIN", 2100, ["bath window"], lambda w, h: own(w, h, "tempered")); put("WIN", 2200, ["bed window sun side", "bed window door side"], lambda w, h: own(w, h, "laminated"))
    put("DOR", 2000, ["rear glass door"], lambda w, h: own(w, h, "tempered")); put("DOR", 2100, ["front door"], front)
    return Model("openings", parts)
