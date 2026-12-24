# SPDX-License-Identifier: GPL-3.0-or-later
"""3D model of the chassis around the floor plan, with a clash check for every axle place. Level L2: right shapes and places, no bolts or bends.

Run with the toolset loaded:  python chassis/chassis_model.py     writes cad/chassis/chassis.step and chassis/model.json
"""
import itertools, json, math, sys
from build123d import Axis, Box, Compound, Cylinder, Plane, Pos, Rot, export_step, import_step, section as cut_section
from frame_loads import C, HERE, K, ROOT
F, W = C["frame"], C["wheel"]; S = F["sections"]; top = F["top"]; X0 = K.X0 * 1000; YC = K.W / 2; FL = K.FLOOR * 1000; RHO = {k: v["rho"] for k, v in C["materials"].items()}
blk = lambda a, b, c, d, e, f: Pos((a + b) / 2, (c + d) / 2, (e + f) / 2) * Box(b - a, d - c, f - e)


def chan(L, s, side=1):
    """Channel along x from 0 to L, back of the web at y = 0, flanges toward +y (side 1) or -y, top at z = 0."""
    d, b, tf, tw = (s[k] for k in ("d", "b", "tf", "tw")); y = lambda q: sorted((0, side * q)); return blk(0, L, *y(tw), -d, 0) + blk(0, L, *y(b), -tf, 0) + blk(0, L, *y(b), -d, -d + tf)


def across(x, y0, y1, s, side=1):
    """The same along y, back of the web at x."""
    return Pos(x, y0, top) * Rot(0, 0, 90) * chan(y1 - y0, s, -side)


def frame():
    r, l, p = F["rail"], F["leg"], {}; i, (x0, x1) = r["inside"], r["x"]; tw = S["C10"]["tw"]; b = S["C10"]["b"]; c5 = S["C5"]; bot = top - S["C10"]["d"]
    for n, s in ((1, -1), (2, 1)):
        p[f"TH01-CHA-FRM-000{n}-A rail"] = Pos(x0, s * i, top) * chan(x1 - x0, S["C10"], s)
        dy, dx = l["y"][1] - l["y"][0], l["x"][1] - l["x"][0]; p[f"TH01-CHA-FRM-001{n}-A tongue leg"] = Pos(l["x"][0], s * l["y"][0], l["top"]) * Rot(0, 0, s * math.degrees(math.atan2(dy, dx))) * chan(math.hypot(dx, dy), S["C8"], -s)
        p[f"TH01-CHA-FRM-002{n}-A slide plate"] = blk(*F["slide"]["x"], *sorted((s * i, s * (i + b))), bot - F["slide"]["t"], bot)
        for k, x in enumerate(F["outrigger"]["x"]): p[f"TH01-CHA-FRM-003{4 * (n - 1) + k + 1}-A outrigger"] = across(x - c5["b"] / 2, *sorted((s * (i + b + .5), s * F["outrigger"]["reach"])), c5)
    for k, q in enumerate(F["cross"].values()):
        g = across(q["x"], -i, i, c5) + across(q["x"], -i, i, c5, -1) if q["n"] == 2 else across(q["x"] - c5["b"] / 2, -i, i, c5); p[f"TH01-CHA-FRM-004{k + 1}-A cross-member"] = g
    xb = F["battery_beam"]; g = c5["b"] / 2 + 1; p["TH01-CHA-FRM-0051-A battery beam"] = Pos(xb["x"][0] + g, xb["y"] - c5["b"] / 2 + 5, top) * chan(xb["x"][1] - xb["x"][0] - 2 * g, c5, 1)
    q = K.boxes(K.CHOSEN)["battery box"]["box"]; ya, yb, zb = q[2] - YC, q[3] - YC, q[4] + FL; wb = xb["y"] - c5["b"] / 2 + 5
    for n, x in enumerate((X0 + q[0] + 280, X0 + q[1] - 280)): p[f"TH01-CHA-FRM-006{n + 1}-A battery sling"] = blk(x - 30, x + 30, -i, wb, zb - 5, zb) + blk(x - 30, x + 30, -i, -i + 5, zb, 660) + blk(x - 30, x + 30, wb - 5, wb, zb, 660)
    return p


def gear(axle, up=0):
    """Axle tubes, arms and tyres as envelopes. up: wheel travel."""
    p = {}; t, r = F["tube"], W["tyre"]; g = K.C["under_floor"]["gap"]; i, b = F["rail"]["inside"], S["C10"]["b"]; bot = top - S["C10"]["d"] - F["slide"]["t"]
    for n, a in enumerate((axle - g / 2, axle + g / 2)):
        x = a - W["arm"]; p[f"TH01-CHA-AXL-000{n + 1}-A axle tube"] = blk(x - t["half"], x + t["half"], -i - b, i + b, t["z"] - t["half"], t["z"] + t["half"])
        for m, s in enumerate((-1, 1)):
            p[f"TH01-CHA-AXL-001{2 * n + m + 1}-A bracket"] = blk(x - 75, x + 75, *sorted((s * i, s * (i + b))), t["z"] + t["half"], bot)
            p[f"TH01-CHA-AXL-002{2 * n + m + 1}-A tyre"] = Pos(a, s * W["y"], W["z"] + up) * Rot(90, 0, 0) * Cylinder(r[0] / 2, r[1]); p[f"TH01-CHA-AXL-003{2 * n + m + 1}-A arm"] = blk(x - 40, a + 40, *sorted((s * (i + b + 5), s * (W["y"] - r[1] / 2 - 5))), t["z"] - 40, t["z"] + 40 + up)
    return p


def house():
    """What the chassis has to miss: the boxes under the floor and the floor itself with its wheel openings."""
    ax = K.v("layout", "axle_x") - X0; e = K.wheel_space(ax); w = K.C["wheel"]; T = K.WALL; p = {}
    for k, x in K.boxes(K.CHOSEN).items():
        q = x["box"]
        if q[5] <= 0: p[k] = blk(q[0] + X0, q[1] + X0, q[2] - YC, q[3] - YC, q[4] + FL, q[5] + FL)
    fl = blk(X0 - T, X0 + K.L + T, -YC - T, YC + T, top, FL)
    for s in (-1, 1): fl = fl - blk(e[0] + X0 + w["cover"], e[1] + X0 - w["cover"], *sorted((s * (YC - w["inward"] + w["cover"]), s * (YC + T + 1))), top - 1, FL + 1)
    p["floor"] = fl
    for s, n in ((-1, "sun"), (1, "far")): p[f"wheel cover, {n} side"] = blk(e[0] + X0, e[1] + X0, *sorted((s * (YC - w["inward"]), s * YC)), FL + w["top"] - w["cover"], FL + w["top"])
    return p


def clashes(a, b=None):
    out = []; prs = itertools.product(a.items(), b.items()) if b else itertools.combinations(a.items(), 2)
    for (n, x), (m, y) in prs:
        i = x & y; v = sum(z.volume for z in i.solids()) if i else 0
        if v > 1: out.append((n, m, round(v)))
    return out


if __name__ == "__main__":
    ax = K.v("layout", "axle_x"); lo, hi = K.C["under_floor"]["adjust"]; fr, ho = frame(), house(); bad = {"frame in itself": clashes(fr), "frame and house": clashes(fr, ho)}
    for n, a, up in (("axles as planned", ax, 0), ("planned, wheels 100 mm up", ax, 100), ("axles forward, wheels up", ax - lo, 100), ("axles back, wheels up", ax + hi, 100)):
        g = gear(a, up); bad[f"{n}: running gear and house"] = clashes(g, ho); bad[f"{n}: running gear and frame"] = clashes(g, fr)
    kg = {k: v.volume * 1e-9 * RHO["steel" if "sling" in k else "aluminium"] for k, v in fr.items()}; m = sum(kg.values()); cx = sum(v.center().X * kg[k] for k, v in fr.items()) / m; low = min(v.bounding_box().min.Z for v in fr.values())
    g = gear(ax); al = {**fr, **g}
    for k, v in al.items(): v.label = k
    OUT = ROOT / "cad/chassis/chassis.step"; OUT.parent.mkdir(parents=True, exist_ok=True); export_step(Compound(label="TH-01 chassis, concept", children=list(al.values())), str(OUT)); back = import_step(str(OUT)); v0 = sum(x.volume for x in al.values()); n0 = sum(len(x.solids()) for x in al.values())
    grp = {}
    for k, v in kg.items(): grp[k.split(" ", 1)[1]] = round(grp.get(k.split(" ", 1)[1], 0) + v, 1)
    print(f"{len(al)} parts, {n0} solids written, {len(back.solids())} read back, volume match {back.volume / v0:.6f}"); print(f"drawn frame metal {m:.0f} kg: {grp}; centre {cx:.0f} mm behind the ball; lowest frame part {low:.0f} mm above the road; rear end {max(v.bounding_box().max.X for v in fr.values()):.0f} mm")
    n = 0
    for k, v in bad.items(): print(f"clashes, {k}: {v or 'none'}"); n += len(v)
    (HERE / "model.json").write_text(json.dumps(dict(kg=grp, metal=round(m, 1), centre_x=round(cx), lowest=round(low), clashes=bad), indent=1), encoding="utf-8", newline="\n"); sys.exit(bool(n) or len(back.solids()) != n0 or abs(back.volume / v0 - 1) > 1e-6)
