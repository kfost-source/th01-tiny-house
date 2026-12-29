# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Hinges, latches, push bars, red flaps, handles and gas springs on the escape windows and doors, in the plan's axes. Sizes: cad/route/hardware.yaml. Drawn shut.

Every opening is drawn once with its hinge at x = 0 and mirrored when the hinge stands at the other end of the hole.
"""
import math
from build123d import Location, Plane, mirror
from models import openings, places, shapes
from models.shapes import Group, box, pipe, rod
from spec import Model
D = shapes.group("hardware"); GRIP = "FIN-QO-DARK"


def cube(x0, x1, y0, y1, z0, z1): return box(x1 - x0, y1 - y0, z1 - z0, (x0, y0, z0))


def one(s):
    v = s.solids()
    if len(v) != 1: raise ValueError(f"{len(v)} solids")
    return v[0]


def hinge(face):
    """(half on the fixed frame with the pin, half on the leaf); face: how deep the leaf's outer face lies."""
    q = D["hinge"]; (x, y), r, h = q["pin"], q["knuckle"] / 2, q["high"]; a, b = q["middle"]; u, v = q["arm"]; g = .5
    ends = [cube(4, 12, y, 30, lo, hi) + rod(r, hi - lo, (x, y, lo)) for lo, hi in ((0, a - g), (b + g, h))]; frame = ends[0] + ends[1] + cube(1, 29, 27, 30, 0, h) + rod(q["pin_d"] / 2, h, (x, y, 0))
    leaf = cube(4, 12, y, v, a, b) + rod(r, b - a, (x, y, a)) + cube(4, 66, u, v, a, b) + cube(38, 66, u, face, 0, h) - rod(q["pin_d"] / 2 + .1, h, (x, y, 0)); return one(frame), one(leaf)


def latch(w, more):
    """(latch on the leaf, its claw, striker on the fixed frame) at the hole's far edge w; more: depth of the slide under it."""
    q, s = D["latch"], D["striker"]; x1 = w - q["strip_edge"] - q["free"]; x0 = x1 - q["wide"]; m = x0 + q["body"]; H, y = q["high"], 100; back = y + q["deep"] + more; bar0 = s["y"] + more; bar1 = bar0 + s["t"]
    body = cube(x0, m, y, back, 0, H) + cube(m - 1, x1, y, y + q["base"] + more, 0, H); claw = cube(m, x1 - 2, bar1 + .1, back, 6, H - 6); strike = cube(w - q["strip_edge"] - s["past"], w - s["to"], bar0, bar1, 0, H) + cube(w - q["strip_edge"] + 2, w - s["to"], s["y"], bar1, 0, H)
    return one(body), one(claw), one(strike)


def bar_arm(x0, y0, x1, y1, wide, z, t, r):
    """Flat arm from its pivot (x0, y0) to the bar's pin (x1, y1); one pin goes up into the carrier, the other down into the bar."""
    a, b = (x1 - x0), (y1 - y0); long = math.hypot(a, b); s = box(long, wide, t, (0, -wide / 2, 0)) + rod(wide / 2, t) + rod(wide / 2, t, (long, 0, 0)) + rod(r, t + 4, (0, 0, 0)) + rod(r, 10 + t, (long, 0, -10))
    return Location((x0, y0, z), (0, 0, math.degrees(math.atan2(b, a)))) * s


def flap_hinge(flap, x, ya, za, own, edge):
    """Gives flap and holder five knuckles by turns round an axis along x at (ya, za); edge: y up to which the holder's plate reaches. Returns both; the pin sits in the holder."""
    k = D["flap"]["knuckle"] / 2; r = D["flap"]["pin"] / 2; n = 5; step = (x[1] - x[0]) / n
    for i in range(n):
        a, b = x[0] + i * step + (.3 if i else 0), x[0] + (i + 1) * step - (.3 if i < n - 1 else 0); eye = rod(k, b - a, (a, ya, za), "x"); room = rod(k + .4, b - a + .6, (a - .3, ya, za), "x")
        if i % 2: flap = flap + eye + cube(a, b, ya - 1.5, ya + 1.5, za - 6, za) - rod(r + .1, b - a + 2, (a - 1, ya, za), "x"); own = own - room
        else: flap = flap - room; own = own + eye + cube(a, b, edge - 2, ya, *((za - 1.5, za + 1.5) if abs(ya - edge) > 3.9 else (za, za + 7)))
    return flap, own + rod(r, x[1] - x[0], (x[0], ya, za), "x")


def model(p):
    H, body, _ = places.openings(openings.D); sh = lambda k: p["shell"][k]["value"]; T = sh("wall_skin_outside") + sh("wall_core") + sh("wall_skin_inside"); parts = []
    for name, c in D["sets"].items():
        (u0, u1), (v0, v1) = H[name]["u"], H[name]["v"]; w, h = u1 - u0, v1 - v0; side = H[name]["side"]; g = Group("SHL"); face = c.get("out", 30); bed = c.get("bed"); q = D["bar"]
        at = {"sun": Location((u0, -T, v0)), "far": Location((u1, body["width"] + T, v0), (0, 0, 180)), "rear": Location((body["length"] + T, u0, v0), (0, 0, 90))}[side]
        flip = side == "far"; n = [c["first"]]; rows = []      # the hinge stands at the end with the smaller x or y of the plan; the own x of a far opening runs the other way

        def add(words, s, z=(0,), finish="FIN-QO-ZINC", material="steel", **k):
            n[0] += 1; s = one(s); s = one(mirror(s, Plane.YZ).moved(Location((w, 0, 0)))) if flip else s; rows.append((n[0], f"{words}, {name}", s, [at * Location((0, 0, v)) for v in z], finish, material, k))
        a, b = hinge(face); add("Hinge, half on the fixed frame with its pin", a, c["hinges"], "FIN-QO-STEEL", "stainless"); add("Hinge, half on the leaf", b, c["hinges"], "FIN-QO-STEEL", "stainless")
        a, b, s = latch(w, D["slide"] if bed else 0); add("Latch, outline", a, c["latches"], GRIP, "aluminium", level="L1"); add("Claw of a latch, shut on its striker", b, c["latches"], "FIN-QO-STEEL", "stainless"); add("Striker bracket on the fixed frame", s, c["latches"], "FIN-QO-STEEL", "stainless")
        deep = 100 + q["deep"]; inner = D["latch"]["strip_edge"] + 2
        if bed:
            v = D["guard"]; x0, x1 = v["x"]; tube = lambda d, t: cube(x0, x1, 100, 100 + d, 0, v["high"]) - cube(x0 - 1, x1 + 1, 100 + t, 100 + d - t, t, v["high"] - t); z = [k - v["high"] / 2 for k in v["z"]]
            add("Bar across the leaf that holds a sleeper", tube(v["light"], v["wall"][0]), (z[0], z[3]), "FIN-QO-ALU", "aluminium"); add("Strong bar across the leaf, carries the flap", tube(v["strong"], v["wall"][1]), (z[1], z[2]), "FIN-QO-ALU", "aluminium")
            r, f, m = D["ribs"], D["bed_flap"], D["bed_bar"]; y0, y1, z0, z1 = r["window"]; ribs = [cube(x - r["t"] / 2, x + r["t"] / 2, *r["y"], *r["z"]) - cube(x - 9, x + 9, y0, y1, z0, z1) for x in r["x"]]
            for i, s in enumerate(ribs): add(f"Rib {i + 1} under the flap", s, finish="FIN-QO-ALU", material="aluminium")
            t = f["t"]; s = cube(*f["x"], *f["y"], *f["z"]) - cube(f["x"][0] - 1, f["x"][1] + 1, f["y"][0] - 1, f["y"][1] - t, f["z"][0] + t, f["z"][1] - t); s -= cube(r["x"][1] - 3, r["x"][1] + 3, f["y"][0] - 1, f["y"][1] - t, f["z"][0] - 1, f["z"][1] + 1)
            s, own = flap_hinge(s, f["x"], f["y"][1] + 2, f["z"][1] + 1, cube(*f["x"], r["y"][1] + .05, f["y"][1] - 1, f["z"][1] + 5, f["z"][1] + 18), f["y"][1] - 1); add("Red flap over the push bar, lift first", s, finish="FIN-QO-FLAPRED", material="aluminium"); late = ("Holder of the red flap on the ribs, with its hinge pin", own)
            carrier = m["carrier"]; bx, bz = m["x"], m["z"]
        else: bx, mid = c["bar"][:2], c["bar"][2]; bz = [mid - q["high"] / 2, mid + q["high"] / 2]; carrier = [bz[1] + q["arm"]["t"] + .2, bz[1] + q["arm"]["t"] + .2 + q["carrier"][1]]
        t = q["carrier"][0]; m = q["arm"]; r = m["pin"] / 2; pivots = (bx[0] + m["from"][0], bx[1] - m["from"][1]); by = deep - q["t"] / 2; a0 = bz[1] + .1
        s = cube(inner, w - inner, 100, 100 + t, *carrier)
        for x in pivots: s += cube(x - 9, x + 9, 100, m["pivot"] + 6, carrier[0], carrier[0] + 4); s -= rod(r + .1, 9, (x, m["pivot"], carrier[0] - 1))
        add("Carrier of the push bar on the leaf", s, finish="FIN-QO-ALU", material="aluminium")
        s = shapes.soft(cube(*bx, deep - q["t"], deep, *bz), 4, lambda e: abs((e @ 1 - e @ 0).X) > 9)
        for x in pivots: s -= rod(r + .1, 13, (x - m["across"], by, bz[1] - 12))
        add("Push bar, frees all three latches", s, finish="FIN-QO-BARGLOW", material="aluminium")
        arm = bar_arm(pivots[0], m["pivot"], pivots[0] - m["across"], by, m["wide"], a0, m["t"], r)
        if not bed:
            f = D["flap"]; t2, y1 = f["t"], deep + f["gap"]; x0, x1 = bx[0] - f["end"][0] - t2, bx[1] + f["end"][1] + t2; top = carrier[1] + 1; ya, za = y1 + t2 / 2, top + t2 / 2
            own = cube(x0, x1, 100 + t + .05, 100 + t + t2, carrier[0] + 6, top + t2) + cube(x0, x1, 100 + t + .05, y1 - 3, top, top + t2)
            for x in (x0, x1 - t2): own += cube(x, x + t2, 100 + t + .05, y1 - .05, bz[0] + 10, top - 4) + cube(x, x + t2, 100 + t + .05, y1 - 5, top - 5, top + 1)
            s = cube(x0, x1, y1, y1 + t2, bz[0] + f["lip"], top - 3); s, own = flap_hinge(s, (x0, x1), ya, za, own, y1 - 3); add("Red flap over the push bar, lift first", s, finish="FIN-QO-FLAPRED", material="aluminium"); late = ("Holder of the red flap with its hinge pin, its two ends stop the flap", own)
            l = D["latch"]; x = w - l["strip_edge"] - l["free"] - l["wide"]; add("Small red pull of one latch", cube(x - 12, x, 108, 122, 10, 30), c["latches"], "FIN-QO-SAFETY", "", kg=.02, label="ASSUMED")
            k = D["pull"]; x = w - k["edge"]; y = 100 + k["out"]; add("Handle inside, pulls the leaf shut", pipe([(x, 100, 0), (x, y, 0), (x, y, k["long"]), (x, 100, k["long"])], k["d"], 0, 14), (c["pull"],), "FIN-QO-STEEL", "stainless")
        else:
            k = D["release"]; r = k["rod"] / 2; x = w - k["x"]; l = k["loop"]; s = rod(r, k["z"][1] - k["z"][0], (x, k["y"], k["z"][0])); s += [cube(x - 3, x + 16, k["y"] - 3, 100, z + 14, z + 26) for z in c["latches"]]; add("Rod that draws all three latches off the leaf", s)
            add("Red loop, frees a jammed window", pipe([(x, k["y"], k["z"][0]), (x, k["y"], l["z"][0]), (x, l["y"], l["z"][0]), (x - l["wide"], l["y"], l["z"][0]), (x - l["wide"], l["y"], l["z"][1]), (x - 14, l["y"], l["z"][1])], k["rod"], 0, 9), finish="FIN-QO-SAFETY", material="", kg=.06, label="ASSUMED")
        if c.get("spring"):
            k = D["spring"]; (x0, x1), y, r = k["x"], k["y"], k["d"] / 2; z = h - k["below"]; add("Gas spring, outline", rod(r, (x1 - x0) * .6, (x0, y, z), "x") + rod(r / 2, x1 - x0, (x0, y, z), "x"), finish="FIN-QO-DARK", material="aluminium", level="L1")
            cut = rod(r + .1, 60, (x0 - 1, y, z), "x"); add("Bracket of the gas spring on the fixed frame", cube(x0 - 14, x0 + 6, 106, y + 4, z - 14, h - 17) - cut, finish="FIN-QO-ZINC"); cut = rod(r / 2 + .1, 60, (x1 - 40, y, z), "x"); add("Bracket of the gas spring on the leaf", cube(x1 - 10, x1 + 10, 100, y + 4, z - 14, z + 6) - cut, finish="FIN-QO-ZINC")
        if "out" in c:
            k = D["outside"]; e = k["grip"]; x = w - k["x"]; y = face - e["out"]; z0, z1 = e["z"]; add("Handle outside", pipe([(x, face, z0), (x, y, z0), (x, y, z1), (x, face, z1)], e["d"], 0, 16), finish="FIN-QO-STEEL", material="stainless")
            a, b, l = k["lever"]; m = (z0 + z1) / 2; add("Lever behind the outside handle, draws the latches", cube(x - a / 2, x + a / 2, face - 12 - b, face - 12, m - l / 2 + 12, m + l / 2 - 12) + rod(k["stem"] / 2, 13, (x, face - 13, m), "y"), finish="FIN-QO-DARK", material="aluminium"); add("Key cylinder, locks the outside lever alone", rod(k["key"]["d"] / 2, 8, (x, face - 8, k["key"]["z"]), "y"), finish="FIN-QO-STEEL", material="stainless")
        add(late[0], late[1], finish="FIN-QO-ALU", material="aluminium"); add("Arm that carries the push bar, with its two pins", arm, finish="FIN-QO-STEEL", material="stainless")      # last, so that older numbers stay
        rows[-1][3].append(at * Location(((pivots[0] - pivots[1]) if flip else (pivots[1] - pivots[0]), 0, 0)))
        for num, words, s, where, finish, material, k in rows: g.add(f"{c['asm']}-{num}", words, s, where, finish, material, **k)
        parts += g.parts
    return Model("hardware", parts)
