# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""The custom gooseneck mount: two cross-beams on the truck's frame, four posts through the bed floor, two channels lengthwise and a trolley with the 2 5/16 in ball. The joint of the beams to the frame is not designed.
Two locked places: 50 mm ahead of the axle for the road, 380 behind it for tight turns at walking speed. CONCEPT: hand sums only (hitch_sums.py), the truck's frame is a guess."""
from shapes_t import *
ROAD, YARD, BALL_Z, BALL_D = 50, -380, 1085, 58.74
TRAVEL = ROAD - YARD                                   # house axes: the trolley moves +X, to the rear
CH = dict(y=(105, 155), z=(900, 990), web=10, fl=12, f=(-690, 300))      # channels, open toward each other
BEAMS = (230, -580)
PIN = 30
SY = 66                                                # the screw runs beside the nut of the ball


def parts():
    """{name: (shape, finish, copies on both sides, moves with the trolley)}"""
    o = {}; add = lambda n, s, fin="HITCH", both=0, moves=0: o.__setitem__(n, (one(s), fin, both, moves))
    y0, y1 = CH["y"]; z0, z1 = CH["z"]; f0, f1 = CH["f"]; w, t = CH["web"], CH["fl"]
    for i, f in enumerate(BEAMS):
        b = box((f - 50, f + 50), (-556, 556), (756, 856), 8, Axis.Y) - box((f - 42, f + 42), (-600, 600), (764, 848)); add(f"Cross-beam under the bed {i + 1}", b)
        foot = box((f - 90, f + 90), (466, 554), (744.1, 755.9)); holes = [Pos(BALL - f - k, 510, 750) * Cylinder(8.5, 60) for k in (-70, 70)]; add(f"Foot of cross-beam {i + 1} on the frame rail", foot - holes[0] - holes[1], "HITCH", 1)
        for j, k in enumerate((-70, 70)): add(f"Bolt M16, foot {i + 1}.{j + 1}, joint to the frame not designed", Pos(BALL - f - k, 510, 761) * extrude(RegularPolygon(13.8, 6), 10) + Pos(BALL - f - k, 510, 752.6) * Cylinder(8, 17) , "ZINC", 1)
        p = box((f - 30, f + 30), (100, 160), (856.1, 887.9)); add(f"Post through the bed floor {i + 1}", p, "HITCH", 1)
        add(f"Plate on the post {i + 1}", box((f - 46, f + 46), (72, 188), (888, 899.9), 6, Axis.Z), "HITCH", 1)
    chan = box((f0, f1), (y0, y1), (z0, z1)) - box((f0 - 1, f1 + 1), (y0 - 1, y1 - w), (z0 + t, z1 - t))
    pins = [f + k for f in (ROAD, YARD) for k in (-80, 80)]
    for f in pins: chan = chan - rod((f, 60, 945), (f, 220, 945), PIN / 2 + .5)
    add("Channel, lengthwise", chan, "HITCH", 1)
    for n, a, b in (("front", f1 + .1, f1 + 12), ("rear", f0 - 12, f0 - .1)):
        add(f"End plate, {n}", box((a, b), (-165, 165), (z0, z1), 6, Axis.X) - rod((a - 5, SY, 930), (b + 5, SY, 930), 11.3), "HITCH")
    # trolley
    zi = (z0 + t + 1.5, z1 - t - 1.5); body = box((ROAD - 130, ROAD + 130), (-143.5, 143.5), zi) - box((ROAD - 200, ROAD + 200), (-88, 88), (z0, z1 - 40)); body = body + box((ROAD - 130, ROAD + 130), (-103, 103), (zi[1] - 30, 1012)); body = soft(body, [e for e in body.edges().filter_by(Axis.Z) if e.center().Z > 990], 18)
    for f in (ROAD - 80, ROAD + 80): body = body - rod((f, -200, 945), (f, 200, 945), PIN / 2 + .5)
    seat = Pos(0, 0, 900) * Cylinder(25.5, 400); add("Trolley", body - seat, "HITCHACCENT", 0, 1)
    shank = Pos(0, 0, 940) * Cylinder(25, 144, align=(Align.CENTER, Align.CENTER, Align.MIN)); shank = Pos(0, 0, 908) * Cylinder(25, 104.1, align=(Align.CENTER, Align.CENTER, Align.MIN)); coll = Pos(0, 0, 1012.1) * Cylinder(38, 10, align=(Align.CENTER, Align.CENTER, Align.MIN)); neck = Pos(0, 0, 1022) * Cylinder(21, 50, align=(Align.CENTER, Align.CENTER, Align.MIN)); ball = Pos(0, 0, BALL_Z) * Sphere(BALL_D / 2) - Pos(0, 0, BALL_Z + 38) * Box(80, 80, 20)
    add("Ball 2 5/16 in with its shank, quenched and tempered steel", shank + coll + neck + ball, "CHROME", 0, 1); add("Nut under the ball, M50", Pos(0, 0, 912) * extrude(RegularPolygon(43, 6), 34.4) - Pos(0, 0, 900) * Cylinder(25.1, 200), "ZINC", 0, 1)
    for s, n in ((1, "right"), (-1, "left")):
        for k, d in (("front", 80), ("rear", -80)): add(f"Lock pin 30, {n} {k}", rod((ROAD + d, s * 90, 945), (ROAD + d, s * 178, 945), PIN / 2) + rod((ROAD + d, s * 178, 945), (ROAD + d, s * 190, 945), 22), "ZINC", 0, 1)
    scr = rod((f0 - 30, SY, 930), (f1 + 18, SY, 930), 11) + rod((f0 - 52, SY, 930), (f0 - 30, SY, 930), 16); [add(f"Thrust collar of the screw, {n}", rod((a, SY, 930), (b, SY, 930), 19) - rod((a - 1, SY, 930), (b + 1, SY, 930), 11.05), "ZINC") for n, a, b in (("outside", f0 - 24, f0 - 12.1), ("inside", f0, f0 + 12))]; add("Screw that moves the trolley", scr, "ZINC"); add("Nut of the screw on the trolley", box((ROAD - 40, ROAD + 40), (48.5, 83.5), (912, 946.5), 4, Axis.X) - rod((ROAD - 60, SY, 930), (ROAD + 60, SY, 930), 11.3), "HITCHACCENT", 0, 1)
    for i, k in enumerate((-1, 1)):                 # rings for the safety chains, welded to the outer face of the fixed channels, not to the trolley
        plate = box((-655, -525), sorted((k * 155, k * 167)), (912, 978), 5, Axis.Y); ring = Pos(BALL + 590, k * 167, 945) * Torus(34, 10) & box((-700, -480), sorted((k * 160, k * 260)), (900, 1000)); add(f"Ring for a safety chain {i + 1}, on the channel", plate + ring, "ZINC")
    add("Socket for the lamps' plug", box((-640, -600), (430, 490), (985, 1045), 6, Axis.X) + box((-630, -610), (450, 470), (896.1, 986)), "DARK")
    return {k: v for k, v in o.items() if v}


if __name__ == "__main__":
    import json; from pathlib import Path
    W = Path(__file__).resolve().parents[2] / "_scratch/truck/view"; [f.unlink() for f in W.glob("hitch_*.stl")]; L = []; i = 0
    for n, (s, fin, both, mv) in parts().items():
        print(f"{n:42s} {s.is_valid} {len(s.solids())}", [round(x) for x in (*s.bounding_box().min, *s.bounding_box().max)])
        for q in [s, flip(s)] if both else [s]: f = W / f"hitch_{i:02d}.stl"; i += 1; export_stl(q, str(f), tolerance=.3, angular_tolerance=.14); L.append([f.name, "ALLOY" if "HITCH" in fin else "STEEL"])
    (W / "hitch.json").write_text(json.dumps(L))
