# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""The house body and everything in it, from a plan file. No length of a house stands in this script.

python cad/route/build.py house --plan cad/route/plans/dummy-step.yaml

Layers and joints come from params/th01.yaml and the sections in models/joints.py (DEC-027), places and openings from the plan (plan.py checks it).
Parts are described in the plan's axes and moved to the house axes once, so a number in the plan can be found again in the part.
Not drawn, because nobody has settled them: frame and glue strips, doublers at the step, door and hatch frames, ends of trim, seals without a thickness.
"""
from build123d import Align, Box, Location, Pos
import plan as PL
from spec import Model, Part
from models import devices, equipment, joints
from models.joints import FB, FF, FT, GFP, LEG, LEG_IN, PVC, SKIN, T_EDGE, T_FLOOR, T_IN, XPS
MIN = (Align.MIN,) * 3; TOP = 860            # the upper end of a glazing section in models/joints.py: up to there means right across the pane
STRIP = 3.0                                  # closes the edge of a hole in a wall, DEC-027


def box(q, e=0.0): return Pos(q[0] - e, q[2] - e, q[4] - e) * Box(q[1] - q[0] + 2 * e, q[3] - q[2] + 2 * e, q[5] - q[4] + 2 * e, align=MIN)
def common(a, b): return [max(a[i], b[i]) if i % 2 == 0 else min(a[i], b[i]) for i in range(6)]
def volume(q): return max(0, q[1] - q[0]) * max(0, q[3] - q[2]) * max(0, q[5] - q[4])
def bounds(s): b = s.bounding_box(); return [b.min.X, b.max.X, b.min.Y, b.max.Y, b.min.Z, b.max.Z]


def union(boxes):
    s = box(boxes[0])
    for q in boxes[1:]: s = s + box(q)
    return s


def minus(s, others):
    """s without the others. Only touches what really overlaps, because every cut costs time and new edges."""
    b = bounds(s)
    for o in others:
        if volume(common(b, o if isinstance(o, list) else bounds(o))) > 1e-6: s = s - (box(o) if isinstance(o, list) else o)
    return s.clean() if hasattr(s, "clean") else s


def anchor(s): return min((tuple(round(c, 6) for c in (v.X, v.Y, v.Z)) for v in s.vertices()))


class Builder:
    def __init__(self, p, plan):
        self.p, self.plan, self.parts, self.seq, self.notes, self.rest = p, plan, [], {}, [], []; b = plan["body"]; sh = lambda k: p["shell"][k]["value"]
        self.od, self.wc, self.id, self.rc, self.cover = sh("wall_skin_outside"), sh("wall_core"), sh("wall_skin_inside"), sh("roof_core"), sh("wheel_cover")
        self.T, self.R, self.F = self.od + self.wc + self.id, self.od + self.rc + self.id, FB + self.wc + FT
        self.L, self.W, self.H = float(b["length"]), float(b["width"]), float(b["height"]); d = b["deck"]; self.D, self.A = (float(d["floor"]), float(d["front"])) if d else (0.0, 0.0); self.deck = bool(d); self.X0, self.X1 = self.A - self.T, self.L + self.T
        q = d.get("layers") if d else None; self.dk = [q["skins"][0], q["core"], q["skins"][1]] if q else None; self.FD = sum(self.dk) if q else self.F      # the deck may be thinner than the lower floor
        self.home = Location((-plan["coupler_x"], -self.W / 2, b["floor_above_road"])); self.lead = 9 if plan.get("dummy") else 1; self.sections = joints.sections(p)

    # ---- parts
    def add(self, asm, name, mat, shape):
        """One part per solid; a piece that an opening cuts in two becomes two parts, counted from the front."""
        for s in sorted(shape.solids(), key=lambda s: tuple(round(c, 3) for c in s.center())):
            self.seq[asm] = k = self.seq.get(asm, 0) + 1; self.parts.append(Part(f"TH01-SHL-{asm}-{self.lead}{k:03}-A", name, s, mat[1], [self.home], material=mat[0], points={"corner": anchor(s)}))
        return shape

    # ---- walls, floors, roof as boxes: depth d from the weather side, u and v as in the plan
    def at(self, side, d0, d1, u0, u1, v0, v1):
        T, W = self.T, self.W
        return dict(sun=[u0, u1, d0 - T, d1 - T, v0, v1], far=[u0, u1, W + T - d1, W + T - d0, v0, v1], front=[self.X0 + d0, self.X0 + d1, u0, u1, v0, v1], rear=[self.X1 - d1, self.X1 - d0, u0, u1, v0, v1], step=[d0 - T, d1 - T, u0, u1, v0, v1],
                    roof=[u0, u1, v0, v1, self.H + self.R - d1, self.H + self.R - d0], floor=[u0, u1, v0, v1, d0 - self.F, d1 - self.F])[side]

    def wheel_wells(self):
        """Covers over the wheels: what they take from floor and walls, and the covers themselves (DEC-027; ends built like the room side, ASSUMED)."""
        w = self.plan["wheels"]; (x0, x1), o, od, id_, T, W = w["x"], self.cover, self.od, self.id, self.T, self.W; y1, z1 = w["inward"], w["top"]; lo = z1 - o; self.wells = {"skin out": [], "foam": [], "skin in": [], "floor": [], "angle": []}; self.covers = []
        for side in ("sun", "far"):
            q = lambda a, b, c, d, e, f, s=side: [a, b, c, d, e, f] if s == "sun" else [a, b, W - d, W - c, e, f]
            block = lambda e, f=-self.F: q(x0 + e, x1 - e, -T - (0 if e < o else 5), y1 - e, f, z1 - e)
            self.wells["skin out"].append(q(x0 + o, x1 - o, -T - 5, 5 - T, -self.F - 5, lo)); self.wells["foam"].append(q(x0, x1, -T, 0, -self.F, lo + 2)); self.wells["skin in"].append(q(x0, x1, -T, 0, -self.F, z1)); self.wells["floor"].append(q(x0, x1, -T, y1, -self.F, 0)); self.wells["angle"].append(q(x0, x1, -T - 5, y1, -self.F - 5, z1))
            wall = lambda z: q(x0 - 1, x1 + 1, -T - 6, -id_, z, z1 + 1); weather = q(x0 - 1, x1 + 1, -T - 1, od - T, -self.F - 1, z1 + 1); low = -self.F + od
            foam = minus(union([block(id_, low), q(x0, x1, -T + od, -id_, low, lo + 2)]), [block(o - od), wall(lo + 2), weather, q(x0 + o, x1 - o, -T, 0, lo, lo + 2)])
            self.covers.append((side, foam))
            skin = minus(box(block(o - od)), [block(o), q(x0, x1, -T - 6, 0, lo, z1 + 1), weather]); foot = minus(box(block(0, -self.F)), [q(x0 - 1, x1 + 1, -T - 6, y1 + 1, low, z1 + 1), block(o), weather])
            strip = box(q(x0 + o, x1 - o, -T + od, 0, lo, lo + 2)); inner = minus(box(q(x0, x1, -id_, y1, low, z1)), [block(id_)])
            self.covers[-1] += (skin + foot, strip, inner)

    def holes(self):
        """What each opening takes from the wall it is in, and from the angles on both faces."""
        self.hole = {k: [] for k in PL.SIDES}; self.free = []
        for o in self.plan["openings"]:
            e = 2.0 if o["kind"] == "skylight" else STRIP; (u0, u1), (v0, v1), s = o["u"], o["v"], o["side"]; low = -5 if o["kind"] == "door" else v0 - e; t = {"roof": self.R, "floor": self.F}.get(s, self.T)
            self.hole[s].append(self.at(s, -5, t + 5, u0 - e, u1 + e, max(low, 0) if o["kind"] == "door" else low, v1 + e)); self.free += [self.at(s, -5, 0, u0 - e, u1 + e, low - (self.F if o["kind"] == "door" else 0), v1 + e), self.at(s, t, t + LEG_IN + 5, u0 - e, u1 + e, low, v1 + e)]

    def shell(self):
        od, wc, id_, rc, T, F, H, W, L, D, X0, X1, W1 = self.od, self.wc, self.id, self.rc, self.T, self.F, self.H, self.W, self.L, self.D, self.X0, self.X1, self.W + self.T; g, h, deck = self.wells, self.hole, self.deck; fx = wc - FF; FD, TD = self.FD, self.dk[2] if self.dk else FT
        # floors: full width, the walls stand on them
        for asm, name, x0, x1, z, cut in [("FLR", "Floor", -T, X1, 0, g["floor"] + h["floor"])] + ([("NFL", "Deck", X0, -T, D, [])] if deck else []):
            rows, thick = (("outside skin", SKIN, 0, FB), ("foam", XPS, FB, FB + fx), ("firm top foam", PVC, FB + fx, FB + wc), ("top skin", SKIN, FB + wc, F)), F
            if asm == "NFL" and self.dk: a, b, c = self.dk; rows, thick = (("outside skin", SKIN, 0, a), ("firm foam", PVC, a, a + b), ("top skin", SKIN, a + b, a + b + c)), FD
            for n, m, a, b in rows:
                q = [[x0, x1, -T, W1, z - thick + a, z - thick + b]] + ([[-T, od + wc - T, -id_, W + id_, D - TD, D]] if asm == "NFL" and n == "top skin" else []); self.add(asm, f"{name} {n}", m, minus(union(q), cut))
        # long walls run through from end to end; the end walls stand between them and their weather skin closes the long walls' ends
        for s, name in (("sun", "Sun-side wall"), ("far", "Far-side wall")):
            i = 0 if s == "sun" else 1; a = self.at; low = [-T, 0, 0] if deck else [X0, X0 + od, 0]
            out = [a(s, 0, od, low[0], X1, 0, H)] + ([a(s, 0, od, X0, -T, D, H)] if deck else []); foam = [a(s, od, od + wc, -T + od, X1 - od, 0, H)] + ([a(s, od, od + wc, X0 + od, -T + od, D, H), a(s, od, od + wc, -T, -T + od, D - FD, D)] if deck else []); inn = [a(s, od + wc, T, 0, L, 0, H)] + ([a(s, od + wc, T, self.A, 0, D, H)] if deck else [])
            self.add("WLL", f"{name}, outside skin", SKIN, minus(union(out), [g["skin out"][i], *h[s]])); self.add("WLL", f"{name}, foam", XPS, minus(union(foam), [g["foam"][i], *h[s]])); self.add("WLL", f"{name}, inside skin", SKIN, minus(union(inn), [g["skin in"][i], *h[s]]))
        for s, name, asm, z in (("rear", "Rear wall", "WLL", 0), ("front", "Front wall", "NWL" if deck else "WLL", D)):
            self.add(asm, f"{name}, outside skin", SKIN, minus(box(self.at(s, 0, od, od - T, W1 - od, z, H)), h[s])); self.add(asm, f"{name}, foam", XPS, minus(box(self.at(s, od, od + wc, -id_, W + id_, z, H)), h[s])); self.add(asm, f"{name}, inside skin", SKIN, minus(box(self.at(s, od + wc, T, -id_, W + id_, z, H)), h[s]))
        if deck:                                                                     # its foam runs up under the deck's top skin
            a = self.at; self.add("NWL", "Wall under the step, outside skin", SKIN, minus(box(a("step", 0, od, od - T, W1 - od, 0, D - FD)), h["step"])); self.add("NWL", "Wall under the step, foam", XPS, minus(union([a("step", od, od + wc, -id_, W + id_, 0, D - TD), a("step", 0, od, -id_, W + id_, D - FD, D - TD)]), h["step"])); self.add("NWL", "Wall under the step, inside skin", SKIN, minus(box(a("step", od + wc, T, -id_, W + id_, 0, D)), h["step"]))
        for n, m, a, b in (("outside skin", SKIN, 0, od), ("firm foam", PVC, od, od + rc), ("inside skin", SKIN, od + rc, self.R)): self.add("ROF", f"Roof {n}", m, minus(box(self.at("roof", a, b, X0, X1, -T, W1)), h["roof"]))
        for side, foam, skin, strip, inner in self.covers:
            for n, m, s in (("firm foam", PVC, foam), ("outside skin", SKIN, skin), ("strip closing the wall's foot", GFP, strip), ("inside skin", SKIN, inner)): self.add("WHL", f"Wheel cover {side} side, {n}", m, s)

    def angles(self):
        """Glued angles along every edge. Where two meet, the first one runs through and the later one stops at it."""
        FD = self.FD; T, F, H, W, L, D, X0, X1, W1, R, A = self.T, self.F, self.H, self.W, self.L, self.D, self.X0, self.X1, self.W + self.T, self.R, self.A; f, e, i = T_FLOOR, T_EDGE, T_IN; out, inn = [], []; deck = self.deck
        for asm, name, x0, x1, z, ends in [("FLR", "floor", -T, X1, 0, "both")] + ([("NFL", "deck floor", X0, -T, D, "front")] if deck else []):
            F = FD if asm == "NFL" else self.F
            for y, s in ((-T, 1), (W1, -1)): a, b = sorted((y, y - s * f)); c, d = sorted((y - s * f, y + s * LEG)); out.append((asm, f"Outside angle 60 x 60 x 2, {name}, long side", [[x0, x1, a, b, z - F - f, z + LEG], [x0, x1, c, d, z - F - f, z - F]]))
            for x, s in ((x0, 1), (x1, -1))[:2 if ends == "both" else 1]: a, b = sorted((x, x - s * f)); c, d = sorted((x - s * f, x + s * LEG)); out.append((asm, f"Outside angle 60 x 60 x 2, {name}, end", [[a, b, -T, W1, z - F - f, z + LEG], [c, d, -T, W1, z - F - f, z - F]]))
        F = self.F
        for y, s in ((-T, 1), (W1, -1)): a, b = sorted((y, y - s * e)); c, d = sorted((y - s * e, y + s * LEG)); out.append(("ROF", "Outside angle 60 x 60 x 1.5, roof, long side", [[X0, X1, a, b, H - LEG, H + R + e], [X0, X1, c, d, H + R, H + R + e]]))
        for x, s in ((X0, 1), (X1, -1)): a, b = sorted((x, x - s * e)); c, d = sorted((x - s * e, x + s * LEG)); out.append(("ROF", "Outside angle 60 x 60 x 1.5, roof, end", [[a, b, -T, W1, H - LEG, H + R + e], [c, d, -T, W1, H + R, H + R + e]]))
        if deck: out.append(("NWL", "Outside angle 60 x 60 x 2, under the step", [[-T - LEG, -T, -T, W1, D - FD - f, D - FD], [-T - f, -T, -T, W1, D - FD - LEG, D - FD]]))
        for x, s, z0, z1, asm in [(X1, -1, LEG, H - LEG, "WLL"), (X0, 1, D + LEG, H - LEG, "NWL" if deck else "WLL")] + ([(-T, 1, LEG, D - FD, "WLL")] if deck else []):
            for y, t in ((-T, 1), (W1, -1)):                                      # the long leg covers the end of the long wall
                a, b = sorted((x, x - s * e)); c, d = sorted((y - t * e, y + t * (T + LEG))); g, h = sorted((x - s * e, x + s * LEG)); k, m = sorted((y, y - t * e)); out.append((asm, "Outside angle, wall corner", [[a, b, c, d, z0, z1], [g, h, k, m, z0, z1]]))
        ln = LEG_IN; rooms = [(0.0, L, 0.0)] + ([(A, 0.0, D)] if deck else [])
        side = lambda n, x0, x1, z, up: [inn.append((n[0], f"Inside angle 40 x 40 x 2, {n[1]}", [[x0, x1, *sorted((y, y + s * ln)), *sorted((z, z + up * i))], [x0, x1, *sorted((y, y + s * i)), *sorted((z, z + up * ln))]])) for y, s in ((0.0, 1), (W, -1))]
        end = lambda n, x, s, z, up: inn.append((n[0], f"Inside angle 40 x 40 x 2, {n[1]}", [[*sorted((x, x + s * ln)), 0.0, W, *sorted((z, z + up * i))], [*sorted((x, x + s * i)), 0.0, W, *sorted((z, z + up * ln))]]))
        side(("FLR", "floor, long side"), 0.0, L, 0.0, 1); end(("FLR", "floor, end"), 0.0, 1, 0.0, 1); end(("FLR", "floor, end"), L, -1, 0.0, 1)
        if deck: side(("NFL", "deck floor, long side"), A, 0.0, D, 1); end(("NFL", "deck floor, end"), A, 1, D, 1); inn.append(("NWL", "Inside angle 40 x 40 x 2, over the step's edge", [[i - ln, i, 0.0, W, D, D + i], [0.0, i, 0.0, W, D + i - ln, D + i]]))
        side(("ROF", "roof, long side"), A, L, H, -1); end(("ROF", "roof, end"), A, 1, H, -1); end(("ROF", "roof, end"), L, -1, H, -1)
        for x, s, z0, z1 in [(L, -1, 0.0, H), (A, 1, D, H)] + ([(0.0, 1, 0.0, D)] if deck else []):
            for y, t in ((0.0, 1), (W, -1)): inn.append(("WLL", "Inside angle 40 x 40 x 2, wall corner", [[*sorted((x, x + s * ln)), *sorted((y, y + t * i)), z0, z1], [*sorted((x, x + s * i)), *sorted((y, y + t * ln)), z0, z1]]))
        self.inside = []
        for rows, keep in ((out, []), (inn, self.inside)):
            for asm, name, boxes in rows: s = minus(union(boxes), [*keep, *self.free, *self.wells["angle"]]); keep.append(s); self.add(asm, name, GFP, s)

    # ---- windows, skylights, doors: the sections of models/joints.py taken round the hole
    def ring(self, o, add, cut):
        """A section box (depth, distance from the hole's edge) carried round all four sides; one that reaches the end of the section goes right across."""
        (u0, u1), (v0, v1) = o["u"], o["v"]
        def one(q, more=0.0):
            f = lambda e, g=0.0: self.at(o["side"], q[0] - g, q[1] + g, u0 + e, u1 - e, v0 + e, v1 - e)
            s = box(f(q[2] - 400 - more, more)); return s if q[3] >= TOP else s - box(f(q[3] - 400 + more, more + 1))
        s = one(add[0])
        for q in add[1:]: s = s + one(q)
        for q in cut: s = s - one(q)
        return s.clean() if hasattr(s, "clean") else s

    def openings(self):
        for o in self.plan["openings"]:
            k, n, s = o["kind"], o["name"], o["side"]; (u0, u1), (v0, v1) = o["u"], o["v"]
            if k in ("window", "skylight"):
                asm = "WIN" if k == "window" else "SKY"; least = 2 * (460 - 400) + 20
                if min(u1 - u0, v1 - v0) < least: raise SystemExit(f"opening {n}: smaller than its own frame")
                for num, name, mat, add, cut in self.sections[f"{k} edge"]:
                    if joints.STUB not in name: self.add(asm, f"{name} ({n})", mat, self.ring(o, add, cut))
            elif k == "door":
                t = STRIP; a = self.at; self.add("DOR", f"Strip closing the wall's edge ({n})", GFP, box(a(s, 0, self.T, u0 - t, u1 + t, 0, v1 + t)) - box(a(s, -1, self.T + 1, u0, u1, -1, v1)))
                for num, name, mat, add, cut in self.sections["door sill"]:
                    if joints.STUB in name: continue
                    leaf = "oor leaf" in name; e = 5.0 if leaf else 0.0; f = lambda q, m=0.0: a(s, q[0], q[1], u0 + e - m, u1 - e + m, q[2] - self.F, (v1 - e) if "Door leaf" in name else q[3] - self.F)      # 5 mm round the leaf like the windows, ASSUMED; no door frame settled
                    self.add("DOR", f"{name} ({n})", mat, minus(union([f(q) for q in add]), [f(q, 1.0) for q in cut]))
                self.notes.append(f"door {n}: frame, hinges and lock not drawn, nothing agreed")
            else:
                t = {"roof": self.R, "floor": self.F}.get(s, self.T); asm = {"hatch": "DOR", "hole": {"roof": "ROF", "floor": "FLR"}.get(s, "WLL")}[k]; e = STRIP
                self.add(asm, f"Strip closing the edge ({n})", GFP, box(self.at(s, 0, t, u0 - e, u1 + e, v0 - e, v1 + e)) - box(self.at(s, -1, t + 1, u0, u1, v0, v1)))
                if k == "hatch": self.notes.append(f"hatch {n}: leaf and frame not drawn, nothing agreed")

    # ---- what stands in the house
    def blocks(self):
        L = PL.lines(); loose = {q.number: q for q in (*equipment.model(self.p).parts, *devices.model(self.p).parts)}; B = equipment.E["built"]["battery"]; pack = equipment.read("interior/concepts.yaml")["pack"]; self.block_kg = []; self.solid = {}; listed = {q["block"]: q for q in equipment.E["parts"] if "size" in q}
        for q in self.plan["blocks"]:
            c = q["boxes"][0]; shifts = [[0, 0, 0]] + (q.get("more_places") or []); places = lambda own=Location((0, 0, 0)): [self.home * Location(tuple(s)) * own for s in shifts]; drawn = {}
            def put(number, name, shape, own, line, fid="L1", **k):
                at = places(own); st = {}; h = q.get("home")
                if h is not None: st["home"] = [None if h is False else self.home * Location(tuple(a + b for a, b in zip(s, h))) * own for s in shifts]
                if q.get("travel") is False: at = [None] * len(at)
                self.parts.append(Part(number, name, shape, at=at, states=st, fidelity=fid, points={"corner": anchor(shape)}, **k)); m = k["mass"] if "mass" in k else shape.volume * 1e-9 * self.p["materials"][k["material"]]["density"]["value"]; drawn[line] = drawn.get(line, 0) + m * len(at)
            code = lambda n: L["-".join(n.split("-")[1:3])]
            if q["kind"] == "space":
                s = union(q["boxes"]); v = s.volume; touch = [a for a in self.inside if volume(common(bounds(s), bounds(a))) > 1e-6]
                if touch and len(shifts) == 1 and not q.get("home"):
                    thin = [[x[0] + 3, x[1] - 3, x[2] + 3, x[3] - 3, x[4] + 3, x[5] - 3] for x in q["boxes"] if min(x[1] - x[0], x[3] - x[2], x[5] - x[4]) > 6]      # an angle is 2 mm thick: it may take the skin of a block, never run through it
                    if any(volume(common(x, bounds(a))) > 1e-6 and sum(z.volume for z in (box(x) & a).solids()) > 1 for x in thin for a in touch): raise SystemExit(f"block {q['name']}: an inside angle runs through it, not along its face. Move the block clear of the edge")
                    s = minus(s, touch)
                    if v - s.volume > 1: self.notes.append(f"block {q['name']}: notched for the inside angles, {(v - s.volume) / 1000:.0f} cm3")
                if q["name"] in listed: self.notes.append(f"block {q['name']}: drawn as the plan's box, but cad/route/equipment.yaml has a better size; use kind: parts")
                self.solid[q["name"]] = s; put(q["number"], q["name"], s, Location((0, 0, 0)), code(q["number"]), finish=q.get("look") or LOOK[q["number"].split("-")[1]], mass=q["kg"][code(q["number"])] / len(shifts), mass_label=q["label"])
            elif q["kind"] == "battery":
                size = [c[1] - c[0], c[3] - c[2], c[5] - c[4]]; t = pack["wall"]; inner = [z - 2 * t for z in size]; pl, pw, ph = pack["size"]; pg = pack["plug"]; low = Location((c[0], c[2], c[4]))
                ways = [(3, 1, pl, pw, pl * 3 + pg, pw, 0), (1, 3, pl, pw, pl + pg, pw * 3, 0), (3, 1, pw, pl, pw * 3, pl + pg, 90), (1, 3, pw, pl, pw, pl * 3 + pg, 90)]
                fit = next((w for w in ways if w[4] <= inner[0] and w[5] <= inner[1] and 2 * ph <= inner[2]), None)
                if not fit or equipment.read("interior/concepts.yaml")["pack"]["count"] != 6: raise SystemExit(f"block {q['name']}: six packs with room for their plugs do not fit")
                nx, ny, dx, dy, *_ = fit; put(q["number"], "Battery box, closed, wall as one block of tray, foam and barrier", Box(*size, align=MIN) - Pos(t, t, t) * Box(*inner, align=MIN), low, "battery", finish="FIN-SPACE-POWER", mass=B["box_kg"], mass_label="ASSUMED")
                self.parts.append(Part(B["pack_n"], "Battery pack 5.12 kWh, EG4 LifePower4 V2", Box(dx, dy, ph, align=MIN), "FIN-SPACE-POWER", [self.home * low * Location((t + i * dx, t + j * dy, t + k * ph)) for k in (0, 1) for i in range(nx) for j in range(ny)], mass=B["pack_kg"], mass_label="SOURCED", fidelity="L1", supplier="EG4")); drawn["battery"] += 6 * B["pack_kg"]
            else:                                                                    # loose parts from models/equipment.py and models/devices.py, stacked upward from the low corner of the box
                z = c[4]
                for n in q["use"]:
                    if n not in loose: raise SystemExit(f"block {q['name']}: {n} is not a loose part")
                    x = loose[n]; turn = q.get("turn", 0); s = Location((0, 0, 0), (0, 0, 1), turn) * x.shape; b = bounds(s); s = Pos(-b[0], -b[2], -b[4]) * s; l, w, h = b[1] - b[0], b[3] - b[2], b[5] - b[4]
                    if l > c[1] - c[0] + 1 or w > c[3] - c[2] + 1 or z + h > c[5] + 1: raise SystemExit(f"block {q['name']}: {n} with {l:.0f} x {w:.0f} x {h:.0f} mm does not fit in its box")
                    k = dict(material=x.material) if x.material else dict(mass=x.mass, mass_label=x.mass_label)
                    if x.cg: raise SystemExit(f"block {q['name']}: {n} has a typed center of gravity, which this script does not carry over yet")
                    put(n, x.description, s.solids()[0], Location((c[0], c[2], z)), code(n), fid=x.fidelity, finish=x.finish, supplier=x.supplier, **k); z += h
            mid = [sum(volume(b) * (b[i] + b[i + 1]) / 2 for b in q["boxes"]) / sum(volume(b) for b in q["boxes"]) for i in (0, 2, 4)]
            for line in sorted(set(q["kg"]) | set(drawn)): self.block_kg.append((q["name"], line, q["kg"].get(line, 0), drawn.get(line, 0), [None if q.get("travel") is False else [m + d for m, d in zip(mid, s)] for s in shifts]))
        for q in self.plan["blocks"]:
            for i in q.get("inside", []): self.allow(q["name"], i)

    def allow(self, a, b):
        self.rules = getattr(self, "rules", []); by = {q["name"]: q for q in self.plan["blocks"]}; A, B = by[a], by[b]; 
        if A["kind"] != "space" or B["kind"] != "space" or A.get("more_places") or B.get("more_places"): raise SystemExit(f"block {a} inside {b}: only two single spaces can share their room")
        raw = union(A["boxes"]); left = minus(raw, B["boxes"])
        if left.volume > 1: raise SystemExit(f"block {a}: is not inside {b}, {left.volume / raw.volume:.0%} of it sticks out")
        v = sum(z.volume for z in (self.solid[a] & self.solid[b]).solids()); self.rules.append((A["number"], B["number"], 1, v * .999, v * 1.001, f"{a} is planned inside {b}"))


LOOK = {s: f"FIN-SPACE-{l}" for s, l in dict(WAT="WATER", BTH="WATER", PWR="POWER", CLI="CLIMATE", GRW="GARDEN", INT="LIVING", AUT="POWER", SAF="LIVING", CHA="POWER").items()}


def assemble(p, plan):
    plan = PL.load(plan) if not isinstance(plan, dict) else plan; bad = PL.problems(plan)
    if bad: raise SystemExit("PLAN REFUSED\n" + "\n".join(bad))
    b = Builder(p, plan); b.wheel_wells(); b.holes(); b.shell(); b.angles(); b.openings(); b.blocks(); return b


def model(p, plan):
    b = assemble(p, plan); home = any(q.states for q in b.parts); m = Model(b.plan["name"], b.parts, ("travel", "home") if home else ("travel",), getattr(b, "rules", []), whole_house="dummy" not in b.plan); m.builder = b
    if m.whole_house: import house_weights; m.road = house_weights.road(p, b)
    b.notes += [f"look: {x}" for x in PL.wall_strips(b.plan)]
    print("\n".join(f"note: {n}" for n in b.notes)); return m
