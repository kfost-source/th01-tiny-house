# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""The standard joints of the shell (DEC-027) as 1 m long pieces, beside each other. Positions mean nothing; the weight of a piece is its weight per meter.

Sections follow the chosen builds in sim/shell-joints/joints.py; tests/test_equipment_cad.py compares them point by point. Glue lines are not drawn.
Numbers from 9000 are the cut-off pieces of wall, floor and roof that only show where the joint sits. The others are real joint parts.
A section is drawn as x sideways and y up (from above for corner and power bay); pieces run along the third axis.
"""
from build123d import Align, Box, Location, Pos
from spec import Model, Part
LONG, ARM = 1000.0, 450.0
FB, FT, FF = 1.2, 3.0, 20.0             # floor skins and firm top foam, DEC-016
T_FLOOR, T_EDGE, T_IN = 2.0, 1.5, 2.0   # angle thickness: outside at the floor, outside at roof and corner, inside; sim/shell-joints/step.py weight()
LEG, LEG_IN = 60.0, 40.0
SKIN, XPS, PVC, GFP, GLASS, EPDM = ("skin", "FIN-SKIN-WHITE"), ("core", "FIN-CORE-RAW"), ("foam_pvc", "FIN-FOAM-FIRM"), ("glass_fibre_profile", "FIN-GFRP-GREY"), ("glass", "FIN-GLASS"), ("rubber", "FIN-RUBBER-BLACK")
STUB = "cut-off piece"


def sections(p, bite=30.0):
    """{joint: [(number, name, material, boxes added, boxes cut away)]}, boxes as (x0, x1, y0, y1) in mm."""
    v = lambda k: p["shell"][k]["value"]; od, wc, id_, rc = v("wall_skin_outside"), v("wall_core"), v("wall_skin_inside"), v("roof_core")
    W = od + wc + id_; R = od + rc + id_; F = FB + wc + FT; fx = wc - FF; wt = W + ARM; J = {}
    num = iter(range(9001, 9999)); stub = lambda asm, name, mat, add, cut=(): (f"TH01-SHL-{asm}-{next(num)}-A", f"{name}, {STUB}", mat, add, cut)
    floor = lambda x0, x1: [stub("FLR", "Floor outside skin", SKIN, [(x0, x1, 0, FB)]), stub("FLR", "Floor foam", XPS, [(x0, x1, FB, FB + fx)]), stub("FLR", "Floor firm top foam", PVC, [(x0, x1, FB + fx, FB + wc)]), stub("FLR", "Floor top skin", SKIN, [(x0, x1, FB + wc, F)])]
    wall = lambda y0, y1: [stub("WLL", "Wall outside skin", SKIN, [(0, od, y0, y1)]), stub("WLL", "Wall foam", XPS, [(od, od + wc, y0, y1)]), stub("WLL", "Wall inside skin", SKIN, [(od + wc, W, y0, y1)])]
    inside = lambda n, where, x, y: (n, f"Inside angle 40 x 40 x 2, {where}", GFP, [(x, x + LEG_IN, y, y + T_IN), (x, x + T_IN, y, y + LEG_IN)], ())
    t = T_FLOOR; J["wall to floor"] = [*floor(0, wt), *wall(F, F + ARM), ("TH01-SHL-FLR-0101-A", "Outside angle, wall to floor", GFP, [(-t, 0, -t, F + LEG), (-t, LEG, -t, 0)], ()), inside("TH01-SHL-FLR-0102-A", "wall to floor", W, F)]
    t = T_EDGE; J["wall to roof"] = [stub("ROF", "Roof outside skin", SKIN, [(0, wt, 0, od)]), stub("ROF", "Roof foam", PVC, [(0, wt, od, od + rc)]), stub("ROF", "Roof inside skin", SKIN, [(0, wt, od + rc, R)]), *wall(R, R + ARM),
                                     ("TH01-SHL-ROF-0101-A", "Outside angle, wall to roof", GFP, [(-t, 0, -t, R + LEG), (-t, LEG, -t, 0)], ()), inside("TH01-SHL-ROF-0102-A", "wall to roof", W, R)]
    # corner: the long wall lies along x and runs through, its inside skin stops at the end wall
    J["wall corner"] = [stub("WLL", "Long wall outside skin", SKIN, [(0, wt, 0, od)]), stub("WLL", "Long wall foam", XPS, [(od, wt, od, od + wc)]), stub("WLL", "Long wall inside skin", SKIN, [(W, wt, od + wc, W)]),
                        stub("WLL", "End wall outside skin, closes the long wall's end", SKIN, [(0, od, od, wt)]), stub("WLL", "End wall foam", XPS, [(od, od + wc, od + wc, wt)]), stub("WLL", "End wall inside skin", SKIN, [(od + wc, W, od + wc, wt)]),
                        ("TH01-SHL-WLL-0101-A", "Outside angle, wall corner", GFP, [(-t, 0, -t, W + LEG), (-t, LEG, -t, 0)], ()), inside("TH01-SHL-WLL-0102-A", "wall corner", W, W)]

    def glazed(asm, x, y, high, top):
        """Foam-filled frame from (x, y) with its glass `bite` deep: vacuum pane outside, 12 mm gap, laminated pane inside."""
        g, y0 = x + 24, y + high - bite; slot = (g - 4, g + 26.6, y0 - 3, y + high); vac, lam = (g, g + 6.2, y0, top), (g + 18.2, g + 22.6, y0, top); core = (x + 3, x + 67, y + 3, y0 - 3); N = lambda k: f"TH01-SHL-{asm}-01{k:02}-A"
        return [(N(1), "Glass-fibre frame 70 mm deep", GFP, [(x, x + 70, y, y + high)], [core, slot]), (N(2), "Foam in the frame", XPS, [core], ()), (N(3), "Glazing gasket", EPDM, [slot], [(g, g + 22.6, y0, top)]),
                (N(4), "Vacuum pane 3 + 3 mm", GLASS, [vac], [(g + 3, g + 3.2, y0 + 10, top)]), (N(5), "Laminated pane 4.4 mm", GLASS, [lam], ())], (x, x + 70, y, y + high)

    J["window edge"] = [*wall(0, 397), ("TH01-SHL-WIN-0106-A", "Strip closing the wall's edge", GFP, [(0, W, 397, 400)], ()), *glazed("WIN", 30, 405, 65, 860)[0]]
    # skylight, on its side: outdoors at the left, roof as the wall, curb of 100 mm firm foam standing 80 mm out of the roof
    c, u = v("skylight_curb"), v("skylight_curb_height"); lo = 400 - c; g, frame = glazed("SKY", -u - 24, 380, 65, 860)
    J["skylight edge"] = [stub("ROF", "Roof outside skin", SKIN, [(0, od, 0, 398)]), stub("ROF", "Roof foam", PVC, [(od, od + rc, 0, 398)]), stub("ROF", "Roof inside skin", SKIN, [(od + rc, R, 0, 398)]),
                          ("TH01-SHL-SKY-0106-A", "Skylight curb, firm foam", PVC, [(-u - 24, 0, lo - 2, 380), (-u, 0, 338, 398)], [frame]), ("TH01-SHL-SKY-0107-A", "Curb outside skin", GFP, [(-u - 24, 0, lo - 4, lo - 2), (-2, 0, lo - 64, lo - 2)], ()),
                          ("TH01-SHL-SKY-0108-A", "Curb inside lining", GFP, [(-u, R, 398, 400)], [frame]), *g]
    # wheel cover: 230 mm into the room and 100 mm above the floor; the wall's inside skin stops on top of it
    o = v("wheel_cover"); xw = W + 230; zt = F + 100; lo, xo = zt - o, xw - o
    J["wheel cover"] = [*floor(xw, xw + ARM), stub("WLL", "Wall outside skin", SKIN, [(0, od, lo, zt + ARM)]), stub("WLL", "Wall foam", XPS, [(od, od + wc, lo + 2, zt + ARM)]), stub("WLL", "Wall inside skin", SKIN, [(od + wc, W, zt, zt + ARM)]),
                        ("TH01-SHL-WHL-0101-A", "Wheel cover, 40 mm firm foam", PVC, [(xo + od, xw - id_, od, zt - id_), (W, xw - id_, lo + od, zt - id_), (od + wc, W, lo + 2, zt - id_)], ()),
                        ("TH01-SHL-WHL-0102-A", "Wheel cover outside skin", SKIN, [(xo, xo + od, 0, lo + od), (W, xo + od, lo, lo + od), (xo, xw, 0, od)], ()), ("TH01-SHL-WHL-0103-A", "Wheel cover inside skin", SKIN, [(xw - id_, xw, od, zt), (od + wc, xw, zt - id_, zt)], ()),
                        ("TH01-SHL-WHL-0104-A", "Strip closing the wall's foot", GFP, [(od, W, lo, lo + 2)], ())]
    J["door sill"] = [*floor(0, 550), ("TH01-SHL-DOR-0101-A", "Skirt over the floor's edge", GFP, [(-2, 0, -2, F)], ()), ("TH01-SHL-DOR-0102-A", "Threshold profile", GFP, [(0, 80, F, F + 20)], [(2, 78, F + 2, F + 18)]), ("TH01-SHL-DOR-0103-A", "Threshold foam", PVC, [(2, 78, F + 2, F + 18)], ()),
                      ("TH01-SHL-DOR-0104-A", "Door leaf outside skin", SKIN, [(10, 11, F + 30, F + 400)], ()), ("TH01-SHL-DOR-0105-A", "Door leaf foam", PVC, [(11, 55, F + 30, F + 400)], ()), ("TH01-SHL-DOR-0106-A", "Door leaf inside skin", SKIN, [(55, 56, F + 30, F + 400)], ()), ("TH01-SHL-DOR-0107-A", "Strip under the door leaf", GFP, [(10, 56, F + 28, F + 30)], ())]
    b, l = v("bay_partition"), v("bay_lining"); y1 = 400 + b + 2 * id_
    J["power bay partition"] = [stub("WLL", "Wall outside skin", SKIN, [(0, od, 0, 800 + b)]), stub("WLL", "Wall foam", XPS, [(od, od + wc, 0, 800 + b)]), stub("WLL", "Wall inside skin, bay side", SKIN, [(od + wc, W, 0, 401)]), stub("WLL", "Wall inside skin, room side", SKIN, [(od + wc, W, 400 + b, 800 + b)]),
                                ("TH01-SHL-WLL-0111-A", "Bay partition foam", XPS, [(W, W + 400, 400 + id_, 400 + id_ + b), (od + wc, W, 401, 400 + b)], ()), ("TH01-SHL-WLL-0112-A", "Bay partition skin, bay side", SKIN, [(W, W + 400, 400, 400 + id_)], ()), ("TH01-SHL-WLL-0114-A", "Bay partition skin, room side", SKIN, [(W, W + 400, 400 + id_ + b, y1)], ()), ("TH01-SHL-WLL-0113-A", "Bay lining foam", XPS, [(W, W + l, 0, 400)], ())]
    J["step over the truck"] = [stub("NFL", "Deck outside skin", SKIN, [(-ARM, 0, 0, FB)]), stub("NFL", "Deck foam", XPS, [(-ARM, 0, FB, FB + fx)]), stub("NFL", "Deck firm top foam", PVC, [(-ARM, 0, FB + fx, FB + wc)]), stub("NFL", "Deck top skin", SKIN, [(-ARM, od + wc, FB + wc, F)]),
                                stub("NWL", "Lower front wall outside skin", SKIN, [(0, od, -ARM, 0)]), stub("NWL", "Lower front wall foam, runs up under the deck's top skin", XPS, [(od, od + wc, -ARM, 0), (0, od + wc, 0, FB + wc)]), stub("NWL", "Lower front wall inside skin", SKIN, [(od + wc, W, -ARM, F)]),
                                ("TH01-SHL-NWL-0101-A", "Outside angle 60 x 60 x 2, under the step", GFP, [(-LEG, 0, -2, 0), (-2, 0, -LEG, 0)], ()), ("TH01-SHL-NWL-0102-A", "Inside angle 40 x 40 x 2, over the step's edge", GFP, [(W + 2 - LEG_IN, W + 2, F, F + 2), (W, W + 2, F + 2 - LEG_IN, F + 2)], ())]
    J["frame hold"] = [("TH01-SHL-FLR-0103-A", "Elastic glue strip 50 x 5 on a rail", ("glue", "FIN-GLUE-BLACK"), [(0, 50, 0, 5)], ())]
    return J


def solid(add, cut):
    """Section boxes to one solid: x stays, y goes up (Z), the piece runs along Y."""
    f = lambda q, e=0: Pos(q[0], -e, q[2]) * Box(q[1] - q[0], LONG + 2 * e, q[3] - q[2], align=(Align.MIN,) * 3)
    s = f(add[0])
    for q in add[1:]: s = s + f(q)
    for q in cut: s = s - f(q, 1)
    return s.clean() if hasattr(s, "clean") else s


def model(p, bite=30.0):
    from build123d import Rot
    parts, x = [], 0.0
    for name, rows in sections(p, bite).items():
        q = [b for *_, add, _ in rows for b in add]; x0, x1, y0, y1 = min(b[0] for b in q), max(b[1] for b in q), min(b[2] for b in q), max(b[3] for b in q)
        if name == "wall to roof": place = Location((x - x0, LONG, y1)) * Rot(180, 0, 0)      # turned over: the roof on top
        elif name in ("wall corner", "power bay partition"): place = Location((x - x0, -y0, LONG)) * Rot(-90, 0, 0)      # standing up
        else: place = Location((x - x0, 0, -y0))
        for n, d, (mat, fin), add, cut in rows:
            q = solid(add, cut); parts.append(Part(n, f"{d} ({name})", q, fin, [place], material=mat, points={"section corner": corner(q)}))
        x += x1 - x0 + 400
    s = 400.0; parts.append(Part("TH01-SHL-NWL-0103-A", "Doubler 400 x 400 x 2 on the side wall at the step's corner", Box(s, 2, s, align=(Align.MIN,) * 3), "FIN-SKIN-WHITE", [Location((x, i * 200, 0)) for i in range(4)], material="skin", points={"corner": (0, 0, 0)}))
    return Model("joints", parts)



def corner(s):
    """A corner of the front face that is really there."""
    return tuple(round(c, 6) for c in min(((v.X, v.Y, v.Z) for v in s.vertices() if abs(v.Y) < 1e-6), key=lambda c: (round(c[0], 6), round(c[2], 6))))
