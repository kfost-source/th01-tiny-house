# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Hollow ducts, tapers and silencers round the air exchanger. Plan axes. PROVISIONAL: places are the plan's, walls and tapers chosen: cad/route/air_ducts.yaml."""
from build123d import Face, Polyline, loft
from spec import Model
from models import places as holes
from models.ceiling_water import cube, one
from models.shapes import Group, group
D = group("air_ducts"); A0 = [(0, 0, 0)]


def ring(axis, at, a, b):
    """Rectangle square to x or y at a place; a, b: its two sides (y or x, then z)."""
    (u0, u1), (z0, z1) = a, b; P = [(u0, z0), (u1, z0), (u1, z1), (u0, z1)]; return Face(Polyline(*[(at, u, z) if axis == "x" else (u, at, z) for u, z in P], close=True).wire())


def inset(r, t): return r[0] + t, r[1] - t


def taper(axis, sections, t):
    """Hollow duct through sections (place, side, height); open at both ends."""
    s = i = None
    for (p, a, b), (q, c, d) in zip(sections, sections[1:]):
        o = loft([ring(axis, p, a, b), ring(axis, q, c, d)]); n = loft([ring(axis, p, inset(a, t), inset(b, t)), ring(axis, q, inset(c, t), inset(d, t))]); s = o if s is None else s + o; i = n if i is None else i + n
    return one(s - i)


def shelf(whole):
    """The plan's block of the shelf over the bath becomes its board; ducts that hang deeper than its top are let in."""
    B = holes.blocks(D)[0]; s = whole & cube([-9, 1999, -9, 1999, 2000, 2100 + D["shelf"]])
    for n in ("used air duct to the outlet", "used air duct, from the exchanger"): b = B[n]; s = s - cube([v + (-.1 if i % 2 == 0 else .1) for i, v in enumerate(b)])
    return one(s)


def model(p):
    B = holes.blocks(D)[0]; g = Group("CLI"); t, e, n = D["wall"], D["gap"], D["neck"]; X, Y, Z = (lambda b: tuple(b[:2])), (lambda b: tuple(b[2:4])), (lambda b: tuple(b[4:])); b = {k: list(v) for k, v in B.items()}; pz = D["port"]["z"]
    look = "FIN-QO-ZINC"; add = lambda num, words, s, w, f=look: g.add(f"HPM-{num}", words, one(s), A0, f, kg=w, label="ASSUMED")
    core = lambda b, t: cube([v + (t if i % 2 == 0 else -t) for i, v in enumerate(b)])
    # fresh, cold air: wall, over the stairs, preheater, exchanger's front side
    f, q = b["flat duct over the stairs"], b["cold duct, taper"]; top = f[3]; add(4501, "Flat duct over the stairs, from the air intake", taper("y", [(q[3] + e, X(f), Z(f)), (top - e, X(f), Z(f))], t), 1.0)
    add(4502, "Taper from the flat duct to the preheater", taper("y", [(q[2] + e, (114, q[1]), Z(q)), (q[3], X(f), Z(f))], t), .1)
    s, k, c = b["straight duct"], b["cold duct, bend"], b["cold duct to the exchanger"]; add(4503, "Straight duct behind the preheater", taper("y", [(s[2] + e, X(s), Z(s)), (s[3] - e, X(s), Z(s))], t), 1.0); add(4504, "Cold duct, rises over the used-air silencer", taper("y", [(k[2] + e, X(k), Z(k)), (k[3], X(s), Z(s))], t), .2)
    z = (c[4], pz[1]); out = cube([*X(c)[:1], c[1] - n - 5, *Y(c), *Z(c)]) + loft([ring("x", c[1] - n - 5, (c[2] + 5, 848), Z(c)), ring("x", c[1] - e, (c[2] + 5, 848), z)]); inn = core([c[0], c[1] - n - 5, *c[2:]], t) + cube([k[0] + t, k[1] - t, c[3] - 5, c[3] + 5, c[4] + t, c[5] - t]) + loft([ring("x", c[1] - n - 7, (c[2] + 5 + t, 848 - t), inset(Z(c), t)), ring("x", c[1] + 1, (c[2] + 5 + t, 848 - t), inset(z, t))]); add(4505, "Cold duct, turns to the exchanger", out - inn, .5)
    # used air: bath, silencer, exchanger, outlet
    w = D["shell"]; q = b["silencer for used air"]; add(4506, "Silencer for used air, soft wall", cube([*q[:2], q[2] + e, q[3], *q[4:]]) - cube([q[0] + w, q[1] - w, q[2] - 1, q[3] + 1, q[4] + w, q[5] - w]), 1.0, "FIN-QO-SEALTYPED"); k = b["used air to the exchanger"]; edge = k[1] - n
    out = cube([k[0], edge, *k[2:]]) + cube([edge - 1, k[1] - e, *Y(k), pz[0], k[5]]); inn = core([k[0], edge, *k[2:]], t) + cube([edge - 5, k[1] + 1, k[2] + t, k[3] - t, pz[0] + t, k[5] - t]) + cube([q[0] + w, q[1] - w, k[3] - 5, k[3] + 5, k[4] + t, k[5] - w]); add(4507, "Used air, turns into the exchanger", out - inn, .3)
    k, q = b["used air duct, from the exchanger"], b["used air duct to the outlet"]; low = (pz[0], k[5]); add(4508, "Used air from the exchanger, taper with a straight end", taper("y", [(k[2] + e, X(k), Z(k)), (k[3] - n, X(k), low), (k[3] - e, X(k), low)], t), .2)
    neck = (52, 188); nz = (q[4] + 7, q[5] - 17); out = cube(q) + cube([*neck, e, q[2] + 1, *nz]); inn = core(q, t) + cube([k[0] + t, k[1] - t, q[3] - 5, q[3] + 5, q[4] + t, q[5] - t]) + cube([neck[0] + t, neck[1] - t, -1, q[2] + 5, nz[0] + t, nz[1] - t]); add(4509, "Used air duct to the outlet slot in the wall", out - inn, 1.0)
    # fresh air: exchanger, lined duct, silencer to the bed
    k, q, m = b["fresh air, from the exchanger"], b["fresh air duct to the silencer"], b["silencer to the bed"]; low = (k[4] + 2, pz[1]); way = lambda t: [(k[2] + e, X(k), Z(k)), (k[3] - n, X(k), low), (k[3] - e, X(k), low)]; add(4510, "Fresh air from the exchanger, sheet of the taper", taper("y", way(t), t), .1)
    r = D["lining"]; soft_ = lambda s: [(y, inset(a, t + e), inset(c, t + e)) for y, a, c in s]; add(4517, "Soft lining of that taper, air may touch it", taper("y", soft_(way(t)), r - t - e), .1, "FIN-QO-SEALTYPED")
    door = lambda t: cube([k[0] + t, k[1] - t, q[3] - r - 5, q[3] + 5, q[4] + t, q[5] - t]); open_ = lambda t: cube([m[0] + max(t, w), m[1] - max(t, w), q[3] - r - 5, q[3] + 5, m[4] + max(t, w), q[5] - max(t, 6)])
    add(4511, "Fresh air duct to the bed's silencer, thin sheet", cube(q) - core(q, t) - door(t) - open_(t), .5); add(4512, "Soft lining all round inside the fresh air duct and both its turns, ahead of the silencer", core(q, t + e) - core(q, r) - door(r) - open_(r), .7, "FIN-QO-SEALTYPED")
    add(4513, "Silencer to the bed, soft wall", cube([*m[:2], m[2] + e, *m[3:]]) - cube([m[0] + w, m[1] - w, m[2] - 1, m[3] + 1, m[4] + w, m[5] - w]), 1.0, "FIN-QO-SEALTYPED")
    v, o = D["rest"], b["used air duct to the outlet"]
    for j, x in enumerate(v["x"]): g.add(f"HPM-{4514 + j}", "Rubber strip that carries the fresh air duct on the used air duct", cube([*x, o[2] + 10, o[3] - 10, o[5] + e, o[5] + v["t"] + e]), A0, "FIN-QO-SEAL", "rubber")
    for j, a in enumerate(D["stands"]): s = cube([*a[:4], a[4] + e, a[5] - e]); g.add(f"HPM-{4521 + j}", "Foam block that carries a duct on the shelf over the bath", s, A0, "FIN-FOAM-FIRM", kg=round(max(.001, s.volume * 8e-8), 3), label="ASSUMED")
    return Model("air_ducts", g.parts, ("travel", "home"))
