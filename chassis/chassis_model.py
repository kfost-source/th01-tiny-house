# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""3D model of the chassis around the floor plan, with a clash check for every axle place. Level L2: right shapes and places, no bolts or bends.

Run with the toolset loaded:  python chassis/chassis_model.py     writes cad/chassis/chassis.step and chassis/model.json
"""
import itertools, json, math, sys
from build123d import Axis, Box, Compound, Cylinder, Plane, Pos, Rot, export_step, import_step, section as cut_section
from frame_loads import C, HERE, K, ROOT, columns, plate_ends
F, W = C["frame"], C["wheel"]; H = F["hanger"]; S = F["sections"]; top = F["top"]; X0 = K.X0 * 1000; YC = K.W / 2; FL = K.FLOOR * 1000; RHO = {k: v["rho"] for k, v in C["materials"].items()}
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
        for k, x in enumerate(F["outrigger"]["x"]): p[f"TH01-CHA-FRM-003{4 * (n - 1) + k + 1}-A outrigger"] = across(x - c5["b"] / 2, *sorted((s * (i + b + .5), s * F["outrigger"]["reach"])), c5)
    for k, q in enumerate(F["cross"].values()):
        f = -1 if list(F["cross"])[k] == "legs end" else 1; e = i - 20; g = across(q["x"], -e, e, c5) + across(q["x"], -e, e, c5, -1) if q["n"] == 2 else across(q["x"] - f * c5["b"] / 2, -e, e, c5, f); p[f"TH01-CHA-FRM-004{k + 1}-A cross-member"] = g; pair = q["n"] == 2; short = list(F["cross"])[k] in F["clip"]["short"]
        for m, s in enumerate((-1, 1)):                                # clip angle: one leg on the rail web, one on the back of the cross-member's web; under the front pair it is a plain gusset
            L, tk = F["clip"]["leg_cross"], F["clip"]["t"]; Lr = F["clip"]["leg"]; xa = q["x"] - f * c5["b"] / 2; w = i - (H["t"] if short else 0); tk = F["clip"]["t_short"] if short else tk; z0, z1 = F["clip"]["z_short"] if short else (bot + 12, top - c5["d"] if pair else top - 12)
            g = blk(q["x"] - tk / 2, q["x"] + tk / 2, *sorted((s * w, s * (w - L))), z0, z1) if pair else blk(*sorted((xa - f * tk, xa)), *sorted((s * w, s * (w - L))), z0, z1) + blk(*sorted((xa - f * tk, min(xa - f * (tk - Lr), x1))), *sorted((s * w, s * (w - tk))), z0, z1)
            if short:                                                  # its twin inside the channel, on the other face of the web
                xw = xa + f * c5["tw"]; g += blk(*sorted((xw, xw + f * tk)), *sorted((s * w, s * (w - L))), top - c5["d"] + c5["tf"] + 1, top - c5["tf"] - 1) + blk(*sorted((xw + f * tk, xw + f * Lr)), *sorted((s * w, s * (w - tk))), z0, z1)
            p[f"TH01-CHA-FRM-005{2 * k + m + 2 if 2 * k + m + 2 < 10 else chr(56 + 2 * k + m - 0)}-A clip angle"] = g
    xb = F["battery_beam"]; g = c5["b"] / 2 + 1; p["TH01-CHA-FRM-0051-A battery beam"] = Pos(xb["x"][0] + g, xb["y"] - c5["b"] / 2 + 5, top) * chan(xb["x"][1] - xb["x"][0] - 2 * g, c5, 1)
    q = K.boxes(K.CHOSEN)["battery box"]["box"]; xa, xb_, ya, yb, zb = X0 + q[0], X0 + q[1], q[2] - YC, q[3] - YC, q[4] + FL; tk = F["tray"]["t"]        # the tray is the outer skin of the battery box
    p["TH01-CHA-FRM-0061-A battery tray"] = blk(xa, xb_, ya, yb, zb, zb + tk) + blk(xa, xb_, ya, ya + tk, zb, F["tray"]["up"]) + blk(xa, xb_, yb - tk, yb, zb, F["tray"]["up"])
    h, u = F["tray"]["rib"]; n = F["tray"]["ribs"]
    for m in range(n): x = xa + (m + .5) * (xb_ - xa) / n; p["TH01-CHA-FRM-0061-A battery tray"] += blk(x, x + h, ya + tk, yb - tk, zb + tk, zb + tk + u) + blk(x, x + u, ya + tk, yb - tk, zb + tk + u, zb + tk + h)
    return p


def gear(axle, up=0):
    """Axle tubes, arms and tyres as envelopes. up: wheel travel."""
    p = {}; t, r = F["tube"], W["tyre"]; g = K.C["under_floor"]["gap"]; i, b = F["rail"]["inside"], S["C10"]["b"]; bot = top - S["C10"]["d"]
    for n, a in enumerate((axle - g / 2, axle + g / 2)):
        x = a - W["arm"]; p[f"TH01-CHA-AXL-000{n + 1}-A axle tube"] = blk(x - t["half"], x + t["half"], -i - b, i + b, t["z"] - t["half"], t["z"] + t["half"])
        for m, s in enumerate((-1, 1)):
            hx = blk(*columns(x)[1], *sorted((s * i, s * (i - H["t"]))), H["clamp"][0], H["patch"][1]) - blk(x - H["notch"], x + H["notch"], *sorted((s * (i + 1), s * (i - H["t"] - 1))), 0, t["z"] + t["half"] + 4); ang = lambda c: any(abs(c - (F["cross"][k]["x"] - S["C5"]["b"] / 2)) < 60 for k in F["clip"]["short"])
            p[f"TH01-CHA-AXL-005{2 * n + m + 1}-A top bolts"] = Compound([Pos(c, s * ((i - H["t"] - 11 - (F["clip"]["t_short"] if ang(c) else 0)) + (i + S["C10"]["tw"] + F["web_plate"]["t"] + 20)) / 2, z) * Rot(90, 0, 0) * Cylinder(15, 37 + S["C10"]["tw"] + F["web_plate"]["t"] + (F["clip"]["t_short"] if ang(c) else 0)) for c in columns(x)[0] for z in C["joints"]["hanger_z"]])      # room for heads, washers and nuts
            p[f"TH01-CHA-AXL-001{2 * n + m + 1}-A hanger"] = hx
            p[f"TH01-CHA-AXL-004{2 * n + m + 1}-A web plate"] = blk(*plate_ends(x), *sorted((s * (i + S["C10"]["tw"]), s * (i + S["C10"]["tw"] + F["web_plate"]["t"]))), bot + S["C10"]["tf"], top - S["C10"]["tf"])
            p[f"TH01-CHA-AXL-002{2 * n + m + 1}-A tyre"] = Pos(a, s * W["y"], W["z"] + up) * Rot(90, 0, 0) * Cylinder(r[0] / 2, r[1]); p[f"TH01-CHA-AXL-003{2 * n + m + 1}-A arm"] = blk(x - 40, a + 40, *sorted((s * (i + b + 5), s * (W["y"] - r[1] / 2 - 5))), t["z"] - 40, t["z"] + 40 + up)
    return p


def cross_bolts():
    """Room for heads and nuts of the M12 bolts through the cross-members' webs, clear of the angle's leg on the rail web."""
    j = C["joints"]["cross"]; out = {}
    for k, q in F["cross"].items():
        short = k in F["clip"]["short"]; t = F["clip"]["t_short" if short else "t"]; f = -1 if k == "legs end" else 1; w = q["x"] if q["n"] == 2 else q["x"] - f * S["C5"]["b"] / 2
        for s in (-1, 1):
            face = F["rail"]["inside"] - (H["t"] if short else 0) - t
            for n in (0, 1):
                y = F["rail"]["inside"] - j[2] - (n - .5) * j[1]; assert face - y >= 12 and F["rail"]["inside"] - 20 - y >= 19.5, k      # nut clear of the angle, hole clear of the web's end
                for z in (-j[0] / 2, j[0] / 2): out[f"bolt {k} {s} {n} {z}"] = Pos(w, s * y, top - S["C5"]["d"] / 2 + z) * Rot(0, 90, 0) * Cylinder(12, 60 if short else 50)
    return out


def exhaust():
    """Shielded exhaust of the backup heater: out of the bottom of its housing, under the sun-side rail, out behind the wheels. Rules in DEC-017."""
    e = F["exhaust"]; q = K.boxes(K.CHOSEN)["backup heater"]["box"]; y0 = (q[2] + q[3]) / 2 - YC; zt = q[4] + FL; pipe = lambda r: Pos(e["x"], y0, (e["z"] + zt) / 2) * Cylinder(r, zt - e["z"]) + Pos(e["x"], (y0 + e["out"]) / 2, e["z"]) * Rot(90, 0, 0) * Cylinder(r, y0 - e["out"])
    return pipe(e["shield"]), Pos(e["x"], (y0 + e["out"]) / 2, e["z"]) * Rot(90, 0, 0) * Cylinder(e["shield"] + e["air"] - .5, y0 - e["out"])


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
    ax = K.v("layout", "axle_x"); lo, hi = K.C["under_floor"]["adjust"]; fr, ho = frame(), house(); pipe, air = exhaust(); ex = {"TH01-CLI-EXH-0001-A shielded exhaust": pipe}; bad = {"frame in itself": clashes(fr), "frame and house": [c for c in clashes(fr, ho) if "tray" not in c[0] or c[1] != "battery box"], "cross-member bolts": [c for c in clashes(cross_bolts(), {**fr, **gear(ax)}) if "cross-member" not in c[1] and "clip angle" not in c[1]] + clashes(cross_bolts(), ho), "exhaust and frame": clashes(ex, fr), "exhaust and house": clashes(ex, ho), "50 mm of air round the exhaust": clashes({"air": air}, {**fr, "floor": ho["floor"]})}
    for n, a, up in (("axles as planned", ax, 0), ("planned, wheels 100 mm up", ax, 100), ("axles forward, wheels up", ax - lo, 100), ("axles back, wheels up", ax + hi, 100)):
        g = gear(a, up); bad[f"{n}: running gear and house"] = clashes(g, ho); bad[f"{n}: running gear and frame"] = [c for c in clashes(g, fr) if not ("top bolts" in c[0] and ("rail" in c[1] or "clip angle" in c[1]))]; bad[f"{n}: running gear and exhaust"] = clashes(g, ex)
    kg = {k: v.volume * 1e-9 * RHO["aluminium"] for k, v in fr.items()}; m = sum(kg.values()); cx = sum(v.center().X * kg[k] for k, v in fr.items()) / m; low = min(v.bounding_box().min.Z for v in fr.values())
    g = gear(ax); al = {**fr, **g, **ex}; hk = {n: round(sum(v.volume for k, v in g.items() if n in k) * 1e-9 * RHO[mt], 1) for n, mt in (("hanger", "steel"), ("web plate", "aluminium"))}
    for k, v in al.items(): v.label = k
    OUT = ROOT / "cad/chassis/chassis.step"; OUT.parent.mkdir(parents=True, exist_ok=True); export_step(Compound(label="TH-01 chassis, concept", children=list(al.values())), str(OUT)); back = import_step(str(OUT)); v0 = sum(x.volume for x in al.values()); n0 = sum(len(x.solids()) for x in al.values())
    grp = {}
    for k, v in kg.items(): grp[k.split(" ", 1)[1]] = round(grp.get(k.split(" ", 1)[1], 0) + v, 1)
    print(f"{len(al)} parts, {n0} solids written, {len(back.solids())} read back, volume match {back.volume / v0:.6f}"); print(f"drawn frame metal {m:.0f} kg: {grp}; centre {cx:.0f} mm behind the ball; lowest frame part {low:.0f} mm above the road; moves with the axles, kg: {hk}; exhaust lowest {pipe.bounding_box().min.Z:.0f}; rear end {max(v.bounding_box().max.X for v in fr.values()):.0f} mm")
    n = 0
    for k, v in bad.items(): print(f"clashes, {k}: {v or 'none'}"); n += len(v)
    (HERE / "model.json").write_text(json.dumps(dict(kg=grp, with_axles_kg=hk, metal=round(m, 1), centre_x=round(cx), lowest=round(low), clashes=bad), indent=1), encoding="utf-8", newline="\n"); sys.exit(bool(n) or len(back.solids()) != n0 or abs(back.volume / v0 - 1) > 1e-6)
