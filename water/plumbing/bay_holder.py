# SPDX-License-Identifier: GPL-3.0-or-later
"""What holds the water treatment in the rear corner: pull on every bolt, bending of the sheets, room to the neighbours.  python water/plumbing/bay_holder.py   writes bay_holder.json
SAF-08 with 1.5 and any one bolt open, solved by sim/interfaces/fixing_points.py as a stiff body. Bending by hand formulas. CALCULATED; weights partly ASSUMED."""
import json, math, sys
from itertools import combinations, product
from pathlib import Path
import empties as C
HERE = Path(__file__).parent; sys.path.insert(0, str(HERE.parent.parent / "sim/interfaces"))
import fixing_points as FP      # noqa: E402
D = C.load(); H = D["water_bay_holder"]; G, SF, UP = 9.81, 1.5, 4.0      # UP: 3 g bump on top of gravity
DENSE = 2.7e-6                  # kg/mm3


def bolts(g): return [(a, 0, z) if g["wall"] == "sun" else (4676, a, z) for a, z in product(g["a"], g["z"])]
def pulls(): return {n: round(FP.solve(bolts(g), g["at"], g["kg"]), 2) for n, g in H["groups"].items()}


def allowed():
    """Shell's 1.2 kN, less beside another plate as in the fixing list: by free distance and by that plate's own load. The harder of the two strips counts for its group."""
    own = pulls(); plates = {n: (q["wall"], (*q["a"], *q["z"]), next(own[m] for m, g in H["groups"].items() if g["wall"] == q["wall"] and any(q["z"][0] < z < q["z"][1] for z in g["z"]))) for n, q in H["wall_plates"].items()}
    others = {n: (q[0], tuple(q[1:]), H["neighbour_bolts"].get(n, (1e9, 1))[0]) for n, q in H["neighbour_plates"].items()}; steps = FP.yaml.safe_load(FP.SRC.read_text(encoding="utf-8"))["near"]["plate"]; o = {}
    for n, (w, q, f) in plates.items():
        near = {m: (round(FP.gap(q, r)), 1 - (1 - FP.left(steps, FP.gap(q, r))) * min(1, k / f)) for m, (v, r, k) in (plates | others).items() if m != n and v == w}; m = min(near, key=lambda k: near[k][1]); o[n] = dict(pull_kn=f, allowed_kn=round(H["limit_kn"] * near[m][1], 2), hardest_neighbour=m, free_mm=near[m][0], share_of_shells_limit=H["shell_share"][n])
    return o


def bending():
    """N/mm2 in the hardest place of each part, 4 g with 1.5 (the arm also 0.8 g forward); one bolt of a sheet open: the load hangs on the next one as on an arm. 6082-T6 yields at 240, beside a weld at 115 (book values). Name: [stress, yield]."""
    g = H["groups"]; P = H["pieces"]; w = lambda b, t: b * t * t / 6; f = lambda kg: kg * G * UP * SF; t = g["pressure tank"]; low = g["pump, lamp, house valve, switches"]; r = g["filter with PS-101"]; tall = lambda q: q["z"][1] - q["z"][0]; thick = lambda n: round(P[n][3])
    pump = 2.4; y = 167; arm = P["pump's arm"]; ht, wd = arm[5] - arm[4], arm[1] - arm[0]; aside = 4475 - (arm[0] + arm[1]) / 2
    one = f(pump) * y / w(wd, ht) + pump * G * .8 * SF * y / w(ht, wd) + math.sqrt(3) * f(pump) * aside / (ht * wd * wd / 3); s = {}
    s["sheet of the pressure tank, one bolt open"] = [f(t["kg"]) * t["at"][1] / tall(t) * max(abs(t["at"][0] - a) for a in t["a"]) / w(80, thick("sheet of the pressure tank")), 240]      # 80 wide at work: careful, the ribs help
    s["the same beside a rib's weld"] = [f(t["kg"]) * t["at"][1] / tall(t) / 2 * 82 / w(80, 5), 115]      # half the pull comes from the far rib, 82 off
    s["a foot of the pressure tank at its root"] = [f(t["kg"]) / 2 * 108 / w(8, 30), 115]; s["rib with 50 of the sheet over it"] = [f(t["kg"]) / 2 * 108 / rib(50), 115]      # both feet carry all weight, bands and straps none
    s["sheet of the lower group, one bolt open"] = [f(low["kg"]) * low["at"][1] / tall(low) * (low["a"][1] - aside_x(arm)) / w(100, 4), 240]; s["pump's arm at its weld"] = [one, 115]; s["pump's back plate"] = [f(pump) * 50 / w(80, 4), 115]
    s["filter's two fingers"] = [f(r["kg"]) * (4671 - r["at"][0]) / w(70, 5), 115]; s["tongue of the switches"] = [f(.4) * 95 / w(35, 3), 115]; return {n: [round(a), b] for n, (a, b) in s.items()}


def aside_x(arm): return (arm[0] + arm[1]) / 2


def rib(wide):
    """Weaker section modulus of a rib 8 x 10.8 on a strip of the 5 mm sheet, mm3."""
    d = 10.8; a, b = wide * 5, 8 * d; m = (a * 2.5 + b * (5 + d / 2)) / (a + b); i = wide * 125 / 12 + a * (m - 2.5) ** 2 + 8 * d ** 3 / 12 + b * (5 + d / 2 - m) ** 2; return i / (5 + d - m)


def bands():
    """Upward jump: 2 g net with 1.5 on ONE of the two straps over the top, two legs. Off the wall and along: 0.5 and 0.8 g with 1.5 on one band. No grip counted."""
    q = H["over_the_top"]; b = H["band"]; kg = H["groups"]["pressure tank"]["kg"]; up = kg * G * 2 * SF; out = kg * G * .8 * SF; return dict(upward_n=round(up), one_strap_n_mm2=round(up / 2 / q["wide"] / q["thick"]), outward_n=round(out), one_band_n_mm2=round(out / 2 / b["wide"] / b["thick"]))


def room():
    """mm to every neighbour and between bolts, plates and the water parts: under zero they overlap."""
    d = lambda p, q: round(max(max(p[i] - q[i + 1], q[i] - p[i + 1]) for i in (0, 2, 4)), 1); near = {}
    for n, q in H["pieces"].items(): m = min(H["neighbours"], key=lambda k: d(q, H["neighbours"][k])); near[n] = [d(q, H["neighbours"][m]), m]
    plates = {n: (q["wall"], (*q["a"], *q["z"])) for n, q in H["wall_plates"].items()}; other = {n: (q[0], tuple(q[1:])) for n, q in H["neighbour_plates"].items()}
    edge = min(min(v - lo, hi - v) for g in H["groups"].values() for q in H["wall_plates"].values() if q["wall"] == g["wall"] for z in g["z"] if q["z"][0] < z < q["z"][1] for v, lo, hi in [(a, *q["a"]) for a in g["a"]] + [(z, *q["z"])])
    return dict(piece_to_nearest_neighbour=near, machine_ends_before_the_first_plate_mm=min(q["a"][0] for q in H["wall_plates"].values() if q["wall"] == "sun") - max(q[2] for q in H["neighbour_plates"].values() if q[0] == "sun" and q[2] < 4400), plates={f"{a} / {b}": round(FP.gap(p, q)) for (a, (v, p)), (b, (w, q)) in [*combinations(plates.items(), 2), *((x, y) for x in plates.items() for y in other.items())] if v == w and FP.gap(p, q) < 163}, bolt_to_plate_edge_mm=edge, plates_end_before_the_corner_angle_mm=4636 - max(q["a"][1] for q in H["wall_plates"].values() if q["wall"] == "sun"))


def weight():
    v = lambda q: math.prod(q[i + 1] - q[i] for i in (0, 2, 4)) * DENSE; p = {n: (q["a"][1] - q["a"][0]) * (q["z"][1] - q["z"][0]) * q["t"] * DENSE for n, q in H["wall_plates"].items()}
    return dict(holder_kg=round(sum(map(v, H["pieces"].values())), 2), bands_straps_rubber_kg=.4, bolts_and_bushes_kg=round(12 * .02, 2), wall_plates_kg=round(sum(p.values()), 2))


def lines():
    """For interfaces/fixing-points.yaml, which the shared numbers' thread keeps: two old lines go, three come at the end of items, with two plates."""
    p = pulls(); g = H["groups"]; o = ["  bay strip: {size: [220, 80], thick: 3, kg: .14, kn: .66, holds: 2, edge: true}      # shell e58747bc: 0.64 uses 0.97 of the limit, SIMULATED", "  bay rear: {size: [150, 130], thick: 4, kg: .21, kn: 1.2, holds: 4, edge: true}"]
    for n, q in g.items(): sun = q["wall"] == "sun"; o.append(f'  - {{n: "Water treatment, {n}", by: "Plumbing, Shell", wall: {q["wall"]}, plate: {"bay strip" if sun else "bay rear"}, {"x: [4520]" if sun else "y: [155]"}, z: {q["z"] if sun else [505]}, kn: {p[n]}, place: drawn, why: "water_bay_holder in water/plumbing/plumbing.yaml: M6 at {"x" if sun else "y"} {q["a"][0]:,} and {q["a"][1]:,}, z {q["z"][0]} and {q["z"][1]}; {q["kg"]} kg with all water, though it rides drained"}}')
    return o


def main(): r = dict(pull_on_the_hardest_bolt_kn=pulls(), plates=allowed(), bending_n_mm2=bending(), bands=bands(), room=room(), weight=weight(), lines_for_the_fixing_list=lines()); (HERE / "bay_holder.json").write_text(json.dumps(r, indent=1, ensure_ascii=False) + "\n", encoding="utf-8"); return r


if __name__ == "__main__": print(json.dumps(main(), indent=1, ensure_ascii=False))
