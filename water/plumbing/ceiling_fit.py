# SPDX-License-Identifier: GPL-3.0-or-later
"""Tries the new pipes, covers, hoses, can and tank walls of plumbing.yaml in the CAD route's own 3D model of the whole house, in memory only.   TH01_PLAN=cad/route/plans/gooseneck-7400.yaml python water/plumbing/ceiling_fit.py
Needs build123d, about 2 minutes. The drawing holds an older state of the same pieces since house draft 10; those (OWN) are left out, so that the new state meets the house alone."""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent.parent; sys.path[:0] = [str(ROOT / "water/plumbing"), str(ROOT / "cad/route")]
import empties as C, garden_walls as GW, plumbing_points as OP                                         # noqa: E402
import spec                                                                    # noqa: E402
from build123d import Align, Box, Cylinder, Plane, Pos, Vector                  # noqa: E402
from models import house_detail                                 # noqa: E402
D = C.load(); W = D["ceiling_way"]; Q = D["caught_water"]; OFF = (2437, -1073, 845)      # plan's zero in the model
# on purpose: through the worktop and its core (one long hole with a collar), through the cupboard's floor or its rail, and the old outlines that stand for plumbing itself
MEANT = {"kitchen": ("INT-KIT-4001", "INT-KIT-4005"), "water bay": ("WAT-FRS-2003",), "tank wall": ("WAT-FRS-3501", "WAT-FRS-3502", "WAT-FRS-3503"), "tray under the exchanger": ("INT-STR-2002",), "bath wall low": ("INT-STR-4011", "INT-STR-4012", "INT-STR-4013", "INT-STR-4014"), "trap line kitchen 3": ("INT-KIT-4013",), "sheet": ("BTH-SHW-4003", "BTH-SHW-4004"), "hose of the rooms unit": ("WAT-FRS-2003",), "treatment": ("WAT-FRS-2003",), "basin": ("BTH-FIX",),
         "overflow 1": ("SHL-FLR",), "overflow 4": ("SHL-FLR",), "tank vent": ("SHL-ROF", "PWR-SOL-400", "WAT-FRS-2003"), "PS-101": ("WAT-FRS-2003",), "suction": ("WAT-FRS-2003",), "holder": ("WAT-FRS-2003",), "garden way wall": ("SHL-WLL",), "heater outlet": ("SHL-FLR",), "cover front vent": ("INT-STR-2002",), "heater sump": ("WAT-HOT-2001",), "relief pipe": ("WAT-HOT-2001",), "relief drain": ("SHL-FLR", "WAT-WST-2001"), "front vent grey 1": ("SHL-FLR", "INT-STR-2002"), "front vent grey 2": ("INT-STR-2002",), "front vent toilet 1": ("SHL-FLR",), "heater valve": ("WAT-HOT-2001",), "rod of": ("WAT-HOT-2001",)}      # holes of the overflow in the floor and of the vent in the roof; roof panel 4 with its strips has to begin at y 160; the heater's wool box leaves its corner to both frost drains. Further: the linen cabinet gives 60 mm at its end; the shelf over the bath gives the tray its 12 mm; the trap line joins the sink's drain; two short pipes go through the shower's sheets into the corner box; the hose ends inside the water bay's outline


OWN = ("WAT-FRS-36", "WAT-WST-360", "CLI-HPM-366", "CLI-HPM-3678", "WAT-GRY-2002", "CLI-HPM-406", "CLI-HPM-407")      # drawn plumbing; the 25 L tank moves, see heater_bay


def rod(a, b, r): v = Vector(*b) - Vector(*a); return Plane(origin=a, z_dir=v) * Cylinder(r, v.length, align=(Align.CENTER, Align.CENTER, Align.MIN))
def block(x0, x1, y0, y1, z0, z1): return Pos(x0, y0, z0) * Box(x1 - x0, y1 - y0, z1 - z0, align=(Align.MIN,) * 3)


FAN = {"garden fan box (climate, gate3/drying-duct)": (1605, 2105, 835, 955, 2190, 2350), "free air ahead of its grille, 250": (1609, 2039, 955, 1205, 2197, 2343)}      # still missing in the CAD model


def new():
    o = []; f = W["foam_mm"]
    for n, big in (("cold", W["outside_mm"]["h"] / 2 + f), ("cold_kitchen", W["outside_mm"]["t"] / 2 + f), ("hot", W["outside_mm"]["t"] / 2)):      # hot: foam over the aisle only
        for i, (a, b) in enumerate(zip(W[n], W[n][1:])): o.append((f"{n} {i + 1}" + (" water bay" if n == "cold" and i == 0 else "") + (" kitchen" if n != "cold" and b[2] == 470 else "") + (" bath wall low" if max(a[2], b[2]) < 400 and max(a[0], b[0]) < 1200 else ""), rod(a, b, big + (f if n == "hot" and min(a[2], b[2]) > 2200 and min(a[1], b[1]) >= 960 else 0))))
    for n, p in Q["hoses"].items(): o += [(f"hose of the {n} {i + 1} kitchen", rod(a, b, 7)) for i, (a, b) in enumerate(zip(p, p[1:]))]
    k = D["corner_drain"]; o += [("tray under the exchanger", block(*Q["exchanger_tray"]["box"])), ("box of the corner drain", block(*k["box"])), ("outlets of the corner drain", block(70, 118, 72, 112, k["outlet_z"], k["box"][4]))] + [(f"stub {v} through the sheet", rod(a, b, r)) for v, r in (("DV-110", 7.95), ("DV-111", 6.35)) for a, b in zip(k["ways"][v], k["ways"][v][1:])]
    for n, k in D["indoor_funnels"].items(): z = k["rim_z"]; o.append((f"funnel {n}", block(*k["box"], z - 40, z)))
    o += [(f"cover {n}", block(*b)) for n, b in W["covers"].items()]; c = W["channel"]; o += [(f"channel end {n}", block(*b)) for n, b in c["ends"].items()] + [("channel cap", block(*c["cap"]))]
    for i, (a, b) in enumerate(c["lines"]):                                     # in six steps, as it slopes
        h = c["wide"] / 2; along = abs(a[0] - b[0]) > abs(a[1] - b[1]); k = 6
        for j in range(k): u = [a[m] + (b[m] - a[m]) * j / k for m in range(3)]; v = [a[m] + (b[m] - a[m]) * (j + 1) / k for m in range(3)]; o.append((f"channel {i + 1}.{j + 1}", block(min(u[0], v[0]) - (0 if along else h), max(u[0], v[0]) + (0 if along else h), min(u[1], v[1]) - (h if along else 0), max(u[1], v[1]) + (h if along else 0), min(u[2], v[2]) - c["under"], max(u[2], v[2]) + c["over"])))
    for n, (x, y) in W["air_inlets"].items(): o.append((f"air inlet {n}", block(x - 25, x + 25, y - 25, y + 25, 2358.5, 2422)))      # 50 mm in both sizes by the maker's sheet, on a tee
    for n, k in D["indoor_funnels"].items(): x, y = k["at"]; o.append((f"frost valves {n}", block(x - 20, x + 20, y - 20, y + 20, k["outlet_z"], k["outlet_z"] + 75))); o += [(f"trap line {n} {i + 1}", rod(a, b, 20)) for i, (a, b) in enumerate(zip(k["line"], k["line"][1:]))]
    p = Q["hoses"]["rooms unit"]; o += [(f"gutter {i + 1}", block(4395, 4415.5, min(a[1], b[1]), max(a[1], b[1]), min(a[2], b[2]) - 9, max(a[2], b[2]) + 7)) for i, (a, b) in enumerate(zip(p[1:3], p[2:3]))]
    for n in GW.BOXES: x0, x1, y0, y1 = GW.BOXES[n][0] + 6, GW.BOXES[n][3] - 6, GW.inside(n)[3] - 2.5, GW.inside(n)[3] + 2.5; o.append((f"tank wall {n}", block(x0, x1, y0, y1, GW.inside(n)[2], GW.WALL["top"])))
    P = D["places"]; K = D["corner_drain"]; H = D["heater_bay"]; b = OP.boxes()
    o += [(f"treatment {n}", block(*q)) for n, q in b["water bay"].items() if not n.startswith(("rooms hose", "AC-101"))] + [("treatment AC-101", Pos(4547, 113, 560) * Cylinder(103, 335, align=(Align.CENTER, Align.CENTER, Align.MIN)))]
    o += [(f"stairs {n}", block(*b["heater bay"][n])) for n in ("buttons", "coil", "mixer group")] + [("collar sun wall sheet", block(118, 138, .1, 39, 130, 370)), ("collar front wall sheet", block(.1, 39, 108, 128, 130, 370))]
    for n in ("basin", "kitchen_tap"): o += [(f"tap pipe {n} {k} {i + 1}", rod(p, q, 6.35)) for k, w in P[n].items() for i, (p, q) in enumerate(zip(w, w[1:]))]
    o += [(f"treatment pipe {i + 1}", rod(p, q, 7.95)) for i, (p, q) in enumerate(zip(P["water_bay"]["AC-103"]["line"], P["water_bay"]["AC-103"]["line"][1:]))]
    x0, x1, y0, y1, z0, z1 = P["tray_in_the_water_bay"]; o.append(("treatment tray", block(x0, x1, y0, y1, z0, z0 + 1))); o += [(f"tape front corner {i + 1}", block(*b)) for i, b in enumerate(P["front_corner_tape"])]; k = H["vessel_AC_104"]; o.append(("heater bay vessel", Pos(*k["at"], k["z"][0]) * Cylinder(k["across"] / 2, k["z"][1] - k["z"][0], align=(Align.CENTER, Align.CENTER, Align.MIN))))
    for n, w, r in (("overflow", D["rear_tank_overflow"]["way"], 16), ("tank vent", D["rear_tank_vent"]["way"], 16), ("suction", P["suction_way"], 9.5), ("heater outlet", D["heater_outlet"]["pipe"], 20), ("relief drain", D["heater_outlet"]["second_way"]["pipe"], 16), ("relief pipe", D["heater_outlet"]["relief_pipe"]["way"], 9), ("front vent grey", D["front_tank_vent"]["grey"], 16), ("front vent toilet", D["front_tank_vent"]["toilet"], 16)): o += [(f"{n} {i + 1}", rod(p, q, r)) for i, (p, q) in enumerate(zip(w, w[1:]))]
    h = D["heater_outlet"]; h2 = D["heater_bay"]; o += [("heater sump", block(*h["sump"]["box"]))] + [("overflow cap", rod((*D["rear_tank_overflow"]["cap"]["at"], 205), (*D["rear_tank_overflow"]["cap"]["at"], 335), 20)), ("gauge plate", block(*D["gauge_valves"]["AC-101"]["plate"]))] + [(f"rod of {n}", rod((x, y, z + 75), (x, y, h["rods"]["to_z"]), 5)) for n, (x, y, z) in h["valves"].items()] + [(f"entry pipe {n}", block(*b["heater bay"][f"entry pipe {n}"])) for n in ("cold", "hot")] + [("relief funnel", block(*h2["relief_funnel"]["box"])), ("entry pipes on to the bay", block(*b["heater bay"]["entry pipes to the bay"]))] + [(f"heater valve {n}", rod((x, y, z), (x, y, z + 75), 20)) for n, (x, y, z) in h["valves"].items()] + [("cover front vent", block(*D["front_tank_vent"]["cover"])), ("PS-101", block(*next(g["box"] for g in D["guards"] if g["id"] == "PS-101")))]
    g = D["garden_way"]; w = g["wall"]; o += [("garden way funnel", block(*g["funnel"]["box"])), ("garden way pan", block(*g["pan"]["box"])), ("garden way port", block(*g["can_line"]["port"])), *((f"garden way can line {i}", rod(a, b, 8)) for i, (a, b) in enumerate(zip(g["can_line"]["way"], g["can_line"]["way"][1:]))), ("garden way wall", rod((w["x"], w["y_in"], w["z_in"]), (w["x"], w["y_out"], w["z_out"]), w["sleeve_mm"] / 2))] + [(f"garden way line {n}", rod(*g["lines"][n], g["lines"]["outside_mm"] / 2)) for n in g["loops"]]
    o += [(f"holder {n}", block(*q)) for n, q in D["water_bay_holder"]["pieces"].items()]
    return o


def near(a, b): return all(getattr(a.min, k) < getattr(b.max, k) and getattr(b.min, k) < getattr(a.max, k) for k in "XYZ")
def shared(a, b): r = a.intersect(b); r = [] if r is None else r if isinstance(r, (list, tuple)) else [r]; return sum(getattr(q, "volume", 0) for q in r)


def main():
    parts = []
    for q in house_detail.model(spec.load()).parts:
        for i, at in enumerate(q.at or []):
            if at is not None and not q.number[5:].startswith(OWN): s = Pos(-OFF[0], -OFF[1], -OFF[2]) * (at * q.shape); parts.append((q.number[5:17] + " " + q.description, s, s.bounding_box()))
    parts += [(n, block(*b), block(*b).bounding_box()) for n, b in FAN.items()]; N = [(n, s, s.bounding_box()) for n, s in new()]; hits, meant = [], []
    for n, s, b in N:
        for m, t, c in parts:
            if near(b, c) and (v := shared(s, t)) > 1: (meant if any(k in n and m.startswith(w) for k, ws in MEANT.items() for w in ws) else hits).append((n, m[:70], round(v)))
    kind = lambda n: "pipe" if n.startswith(("cold", "hot")) else "hose" if n.startswith(("hose", "gutter")) else n.split()[0]; box = ("cover", "channel", "gutter")      # drawn solid round their pipes
    own = [(a, b, round(v)) for i, (a, s, x) in enumerate(N) for b, t, y in N[i + 1:] if not (a.startswith(box) or b.startswith(box)) and not (kind(a) == kind(b) == "hose") and (a.split()[0] != b.split()[0] or a.startswith(("air", "cold", "hot", "frost")) and kind(a) != "pipe") and near(x, y) and (v := shared(s, t)) > 1]
    print(len(parts), "parts in the house,", len(N), "new pieces;", len(meant), "overlaps on purpose:"); [print("   ", *h, "mm3") for h in meant]
    print("among themselves:", own); print("RESULT:", "FAIL" if hits else "PASS", len(hits), "overlaps"); [print("   ", *h, "mm3") for h in hits]
    (C.HERE / "ceiling_fit.json").write_text(json.dumps(dict(parts=len(parts), new=len(N), meant=meant, among_themselves=own, overlaps=hits), indent=1) + "\n", encoding="utf-8"); return bool(hits)


if __name__ == "__main__": sys.exit(main())
