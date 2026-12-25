# SPDX-License-Identifier: GPL-3.0-or-later
"""Writes places.csv for the drawing: every strengthened place, bolt group, strap point and leg of both finalists, straight from the inputs of the shell model (bodies.yaml). mm.
Run: python sim/deck-shell/places.py
x and room_x: middle, behind the pin or ball, and from the inside of the lower front wall. y from the centre line, minus on the sun side. z above the road. size_1 lies along the house, or across it on the end walls; size_2 is upright (fore and aft on the floor)."""
import copy, csv
import shell_house as H
import roof_anchor as RA

START = copy.deepcopy(H.C)


def rows(body):
    H.C.clear(); H.C.update(copy.deepcopy(START)); H.P, H.F = H.C["planes"], H.C["frame"]; H.SK, H.GL = H.C["skin"], H.C["glue"]; H.use(body); C, P, F = H.C, H.P, H.F; out = []; side = {-1: "sun", 1: "far"}
    def add(kind, where, x, y, z, a="", b="", what=""): out.append([body, kind, where, *(round(v) if isinstance(v, float) else v for v in (x, x - C["house_zero"], y, z, a, b)), what])
    for q in H.patches():
        end = q["wall"] in ("front", "rear"); y = q["s"] if end else {"sun": -1, "far": 1}[q["wall"]] * P["side"]; x = P[q["wall"]] if end else q["s"]
        add("patch", f"{q['wall']} wall, {q['why']}", float(x), float(y), float(q["t"]), q["width"], q["height"], "2 mm more glass fibre inside and outside" + (", PVC foam core" if q["foam"] else "") + "; cut away where the opening or the wall ends")
    ff = C.get("floor_foam")
    if ff:
        for sg in (-1, 1): add("floor core", "floor, front corner", P["front"] + ff[0] / 2, float(sg * F["rail"]["y"]), float(P["floor"]), float(ff[0]), float(2 * ff[1]), "PVC foam core instead of XPS")
    add_b = lambda x, y, z, n, w: [add("bolts", f"{w}, {side[sg]} side", float(x), float(sg * y), float(z), "", "", f"{n} M8 in blind inserts" + ("" if "fixed" in w else ", holes in the metal slotted lengthwise")) for sg in (-1, 1)]
    add_b(C["bolts"]["x"], F["rail"]["y"], P["floor"], C["bolts"]["count"], "rail to floor, fixed place")
    for x, n in zip(C["slots"]["rail_x"], C["slots"]["rail_count"]): add_b(x, F["rail"]["y"], P["floor"], n, "rail to floor")
    for x, n in zip(C["slots"]["neck_x"], C["slots"]["neck_count"]): add_b(x, F["neck"]["y"], P["deck"], n, "neck to deck")
    add_b(P["rear"] + 68, F["rail"]["y"], P["floor"] + C["end_bracket"]["height"] / 2, C["end_bracket"]["bolts"], "bar up the rear wall")
    few = C["straps_few"][3]
    for x in C["straps_x"]:
        for sg in (-1, 1): add("strap point", f"rail, {side[sg]} side", float(x), float(sg * F["rail"]["y"]), float(F["rail"]["z"]), "", "", "21 kN along the strap, 30 to 60 degrees to the ground" + ("; every day" if x in few else "; storm set") + ("; also one strap lengthwise" if x in C["straps"]["ends"].values() else ""))
    for n, (x, y) in C["legs"].items():
        for sg in (-1, 1): add("leg", f"{n}, {side[sg]} side", float(x), float(sg * y), 0., "", "", "40 kN")
    for x in RA.PLACES[body]: add("roof anchor", "roof, centre line between the two rows of panels", float(x), 0., float(P["roof"] + 61), float(RA.LONG), float(RA.WIDE), "aluminium plate 8 mm with one eye, 10 M8 in blind inserts, 2 mm more glass fibre on both faces under it, 700 x 360")
    return out


if __name__ == "__main__":
    with (H.HERE / "places.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow("trailer,kind,where,x,room_x,y,z,size_1,size_2,what".split(",")); [w.writerows(rows(b)) for b in ("short", "bumper")]
