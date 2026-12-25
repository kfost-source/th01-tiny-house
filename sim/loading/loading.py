# SPDX-License-Identifier: GPL-3.0-or-later
"""Does the moving-day load fit into an 8 ft bed under the swinging neck, and what does the rest do in the house? Also sizes the ladder's arm.
Reads plan.yaml; writes results.txt, truck.svg, cab.svg and house.svg. Boxes only: no tie-down points, no springs, nothing measured."""
import math
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parent; P = yaml.safe_load((HERE / "plan.yaml").read_text(encoding="utf-8")); LB = 2.20462


def limit(box):
    """Highest top of a load above the bed floor, at the point of the box farthest from the ball. Pitch and roll together tilt the neck about the ball."""
    n = P["neck"]; r = max(math.hypot(x, y) for x in box[0] for y in box[1]); return P["bed"]["height"] + n["over_rail"] - n["clear"] - n["cover"] - r * math.tan(math.radians(n["tilt_deg"]))


def boxes(place="bed"): return {k: [[a, a + s] for a, s in zip(v["at"], v["size"])] for k, v in P["truck_items"].items() if "at" in v and v.get("place", "bed") == place}


def meet(a, b): return all(p[0] < q[1] - 0.1 and q[0] < p[1] - 0.1 for p, q in zip(a, b))


def truck_faults(bs):
    b = P["bed"]; w = b["wheel_box"]; out = []; h = b["width"] / 2; g = b["between_wheels"] / 2; names = list(bs)
    solid = {"wheel box, driver": [w["x"], [-h, -g], [0, w["height"]]], "wheel box, curb": [w["x"], [g, h], [0, w["height"]]]} | {k: [v[:2], v[2:], [0, 9999]] for k, v in P["keep_out"].items()}
    for i, k in enumerate(names):
        q = bs[k]
        if q[0][0] < b["front"] or q[0][1] > b["front"] + b["length"] or q[1][0] < -h or q[1][1] > h: out.append(f"{k}: outside the bed")
        if q[2][1] > limit(q): out.append(f"{k}: top at {q[2][1]:.0f}, only {limit(q):.0f} allowed")
        out += [f"{k}: in the way of {s}" for s, z in solid.items() if meet(q, z)] + [f"{k}: meets {o}" for o in names[i + 1:] if meet(q, bs[o])]
    return out + not_carried(bs)


def not_carried(bs):
    """What stands on something needs it within 10 mm below, on both sides of its middle."""
    out = []
    for k, q in bs.items():
        if q[2][0] > 0:
            u = [z for o, z in bs.items() if o != k and 0 <= q[2][0] - z[2][1] <= 10 and meet(q[:2], z[:2])]
            if not u or any(not min(z[a][0] for z in u) < sum(q[a]) / 2 < max(z[a][1] for z in u) for a in (0, 1)): out.append(f"{k}: not carried")
    return out


def cab_faults(bs):
    names = list(bs); return [f"{k}: outside the cab's space" for k, q in bs.items() if any(q[a][0] < 0 or q[a][1] > P["cab"]["size"][a] for a in range(3)) or q[0][1] > P["cab"]["size"][0] - (P["cab"]["size"][0] - P["cab"]["width_top"]) * q[2][1] / P["cab"]["size"][2]] + [f"{k}: meets {o}" for i, k in enumerate(names) for o in names[i + 1:] if meet(bs[k], bs[o])] + not_carried(bs)


def house():
    h = P["house"]; stay = [(v["kg"], v["x"], v["z"]) for v in h["stay"].values()]; before = [(*v, 0) for v in h["before"].values()]
    pull = lambda rows: sum(m * (h["axle"] - h["wall"] - x) / h["axle"] for m, x, _ in rows); rear = lambda rows: sum(m for m, x, _ in rows if x > h["length"] - h["rear_zone"])
    return dict(kg=sum(m for m, *_ in stay), rear=rear(stay), rear_before=rear(before), hitch=pull(stay), hitch_before=pull(before), high=sum(m for m, _, z in stay if z > 900), middle=sum(m * x for m, x, _ in stay) / sum(m for m, *_ in stay), axle=h["axle"] - h["wall"])


def hook():
    """Two cases: ladder hanging free (arm and socket carry everything), or resting on the wall with stand-off legs under the socket."""
    k = P["hook"]; one = k["load"] * k["one_side"]; t, d = k["section"]; w = t * d * d / 6; side = k["side"] * k["arm"] / (d * t * t / 6)
    windy = one + 2 * k["side"] * k["wind_drop"] / k["apart"]; m = windy * k["arm"]; push = windy * k["lean_out"] / k["stand_off"]      # foot not tied: wind turns the ladder about its hooks
    r = dict(one=one, windy=windy, free=one * (k["arm"] + k["lean_out"]) / w, free_wind=windy * (k["arm"] + k["lean_out"]) / w + side, rest=one * k["arm"] / w, tied=one * k["arm"] / w + side, both=m / w + side, push=push, pull=m / k["bolts_apart"] + push, notch=m / k["hook_drop"], pin=(m / k["bearings"] + windy) / (2 * math.pi * k["pin"]["d"] ** 2 / 4))
    r["pin_factor"] = k["pin"]["shear"] / r["pin"]
    for a in ("aluminium", "steel"): r[a] = {c: k[a]["yield"] / r[c] for c in ("free", "free_wind", "rest", "tied", "both")} | dict(kg=2 * t * d * k["length"] * k[a]["rho"])
    return r


def report():
    T = P["truck_items"]; bs = boxes(); f = truck_faults(bs); s = sum(v["kg"] for v in T.values()); bed = sum(v["kg"] for v in T.values() if "place" not in v); cab = sum(v["kg"] for v in T.values() if v.get("place") == "cab"); h = house(); k = hook(); o = sum(P["other_truck_load"].values()); a = P["hook"]
    lines = ["Made by loading.py from plan.yaml. CALCULATED from ASSUMED and SOURCED sizes.", "", "TRUCK", f"faults in the plan: {f or 'none'}"]
    lines += [f"  {n}: {T[n]['kg']} kg, top {q[2][1]:.0f} of {limit(q):.0f} mm allowed, {limit(q) - q[2][1]:.0f} spare" for n, q in bs.items()]
    lines += [f"lowest limit anywhere in the bed: {limit([[-1317, 1175], [-849, 849]]):.0f} mm above its floor", f"in the bed {bed:.1f} kg, in the cab {cab:.1f} kg, covers and straps {s - bed - cab:.1f} kg, together {s:.0f} kg = {s * LB:.0f} lb",
              f"with people and hitch kit {s + o:.0f} kg; a door sticker of {P['sticker']} kg then leaves {P['sticker'] - s - o:.0f} kg = {(P['sticker'] - s - o) * LB:.0f} lb for the hitch load", f"to hold the bed's load at 0.8 g forward: {bed * .8 * 9.81 / 1000:.1f} kN in all, 0.5 g sideways {bed * .5 * 9.81 / 1000:.1f}, 3 g upward {bed * 3 * 9.81 / 1000:.1f} kN",
              f"to hold it by SAF-08, {P['bed_factor']} on yield at 3 g with one fixing open: {bed * 3 * 9.81 * P['bed_factor'] / 1000:.1f} kN upward",
              f"cab: faults {cab_faults(boxes('cab')) or 'none'}; to hold it at 0.8 g {cab * .8 * 9.81 / 1000:.1f} kN, in a crash of {P['cab']['crash']} g {cab * P['cab']['crash'] * 9.81 / 1000:.0f} kN in all, one bag {15 * P['cab']['crash'] * 9.81 / 1000:.1f}", "", "HOUSE",
              f"stays: {h['kg']} kg, of it within a metre of the rear wall {h['rear']} (was {h['rear_before']}, limit {P['house']['rear_limit']}), above 0.9 m {h['high']}, over the truck 0", f"middle of it {h['middle']:.0f} mm from the front wall, axles at {h['axle']}", f"its part of the hitch load {h['hitch']:+.0f} kg; the older plan of 270 kg {h['hitch_before']:+.0f}", f"garden water {P['house']['garden_water'][0]} kg on board, not in these sums, {P['house']['garden_water'][0] * (h['axle'] - P['house']['garden_water'][1]) / P['house']['axle']:+.0f} kg on the hitch", "", "LADDER ARM",
              f"worse side {k['one']:.0f} N, arm of {a['section'][0]} x {a['section'][1]} mm, aluminium {k['aluminium']['kg']:.1f} kg a pair, steel {k['steel']['kg']:.1f}",
              *[f"{w}: {k[c]:.0f} N/mm2, aluminium {k['aluminium'][c]:.1f} times to yield" for w, c in (("hanging free", "free"), ("hanging free in side wind", "free_wind"), (f"resting on the wall {a['stand_off']} mm lower", "rest"), ("the same in side wind, foot tied", "tied"), ("the same in side wind, foot not tied", "both"))],
              f"worst case at rest on the wall: {k['windy']:.0f} N on one arm, pushes {k['push'] / 1000:.1f} kN on the wall, the socket pulls {k['pull'] / 1000:.1f} kN out; in a {a['hook_drop']} mm hook at least {k['notch'] / 1000:.0f} kN of local force; pin {k['pin']:.0f} N/mm2, {k['pin_factor']:.1f} times"]
    return "\n".join(lines) + "\n"


def svg(w, h, body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Arial, sans-serif" font-size="13"><rect width="{w}" height="{h}" fill="#fff"/>{"".join(body)}</svg>\n'
def box(x, y, w, h, fill, stroke="#333", more=""): return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" fill="{fill}" stroke="{stroke}" {more}/>'
def text(x, y, s, more=""): return f'<text x="{x:.0f}" y="{y:.0f}" {more}>{s}</text>'


def draw_truck():
    b = P["bed"]; s = 0.36; X = lambda x: 40 + (x - b["front"]) * s; Y = lambda y: 90 + (y + b["width"] / 2) * s; o = [text(40, 26, "Truck bed from above, cab on the left", 'font-size="18" font-weight="bold"'), text(40, 48, "Nothing higher than 43 cm (17 in). DRAFT, never tried"), text(40, 80, "DRIVER'S SIDE"), text(40, Y(850) + 20, "CURB SIDE"), box(X(b["front"]), Y(-b["width"] / 2), b["length"] * s, b["width"] * s, "#f4f4f0")]
    for y in (-b["width"] / 2, b["between_wheels"] / 2): o.append(box(X(b["wheel_box"]["x"][0]), Y(y), 1000 * s, (b["width"] - b["between_wheels"]) / 2 * s, "#bbb"))
    for x0, x1, y0, y1 in P["keep_out"].values(): o.append(box(X(x0), Y(y0), (x1 - x0) * s, (min(y1, 849) - y0) * s, "#f7c9c4", "#b03020", 'stroke-dasharray="6 4"'))
    o += [text(X(120), Y(-60), "KEEP EMPTY", 'font-weight="bold" fill="#8a1c10"'), text(X(120), Y(0), "the coupler comes in here", 'fill="#8a1c10"'), text(X(-300), Y(480), "KEEP EMPTY", 'font-weight="bold" fill="#8a1c10"'), text(X(-300), Y(540), "for work on the chains;", 'fill="#8a1c10"'), text(X(-300), Y(600), "too far for an arm: open", 'fill="#8a1c10"'), f'<circle cx="{X(0):.0f}" cy="{Y(0):.0f}" r="9" fill="#333"/>', text(X(-45), Y(75), "ball")]
    o.append(f'<path d="M{X(-350):.0f} 84V{Y(850) + 6:.0f}" stroke="#333" stroke-dasharray="8 4"/>'); o += [text(X(-360), 80, "open to the sky", 'text-anchor="end"'), text(X(-335), 80, "under the house's neck")]; key = []
    for i, (n, q) in sorted(enumerate(boxes().items(), 1), key=lambda e: e[1][1][2][0]):
        (x0, x1), (y0, y1), (z0, z1) = q; up = z0 > 0; o.append(box(X(x0), Y(y0), (x1 - x0) * s, (y1 - y0) * s, "none" if up else "#cfe3f2", "#1f5f8b", 'stroke-dasharray="3 3"' if up else "")); o.append(text(X(x0) + (690 if n.startswith("two bed") else 5), Y(y0) + (275 if n.startswith("spare") else 60 if n.startswith(("two levelling", "four pads")) else 40 if n.startswith("shore") else 16), str(i), 'font-weight="bold"')); key.append((i, f"{i}  {n}, {P['truck_items'][n]['kg']} kg"))
    key = [k for _, k in sorted(key)] + ["In the cab: " + n + f", {v['kg']} kg" for n, v in P["truck_items"].items() if v.get("place") == "cab"]
    return svg(1420, 760, o + [text(970, 100 + 24 * i, k) for i, k in enumerate(key)])


def draw_cab():
    w, d, _ = P["cab"]["size"]; s = 0.3; o = [text(40, 26, "Truck cab from above, behind the front seats", 'font-size="18" font-weight="bold"'), text(40, 48, "Rear bench taken out, cargo plate bolted in. DRAFT, never tried"), text(40, 80, "FRONT SEATS"), box(40, 90, w * s, d * s, "#f4f4f0"), text(40, 110 + d * s, "BACK WALL")]; key = []
    for i, (n, q) in sorted(enumerate(boxes("cab").items(), 1), key=lambda e: e[1][1][2][0]):
        up = q[2][0] > 0; x, y = 40 + q[0][0] * s, 90 + q[1][0] * s; o += [box(x, y, (q[0][1] - q[0][0]) * s, (q[1][1] - q[1][0]) * s, "none" if up else "#cfe3f2", "#1f5f8b", 'stroke-dasharray="3 3"' if up else ""), text(x + (40 if up else 6), y + 18, i, 'font-weight="bold"')]; key.append((i, f"{i}  {n}, {P['truck_items'][n]['kg']} kg" + (", on top" if up else "")))
    return svg(860, 430, o + [text(550, 100 + 24 * i, k) for i, (_, k) in enumerate(sorted(key))])


def draw_house():
    h = P["house"]; s = 0.11; X = lambda x: 40 + (x + h["wall"]) * s; o = [text(40, 26, "House from the side, front on the left", 'font-size="18" font-weight="bold"'), text(40, 48, "Belongings that stay, in kg. DRAFT, never tried")]
    top, fl = 80, 330; o += [box(X(-2450), top, 2450 * s, 151, "#f7c9c4", "#b03020"), box(X(0), top, h["length"] * s, fl - top, "#f4f4f0"), text(X(-2000), top + 70, "OVER THE TRUCK:", 'font-weight="bold" fill="#8a1c10"'), text(X(-2000), top + 90, "add nothing", 'fill="#8a1c10"')]
    o += [f'<circle cx="{X(h["axle"] - h["wall"] + d):.0f}" cy="{fl + 32}" r="26" fill="#777"/>' for d in (-420, 420)]; o.append(box(X(h["length"] - h["rear_zone"]), top, h["rear_zone"] * s, fl - top, "none", "#b03020", 'stroke-dasharray="6 4"')); key = []
    for i, (n, v) in enumerate(h["stay"].items(), 1):
        r = 9 + v["kg"] ** .5; o += [f'<circle cx="{X(v["x"]):.0f}" cy="{fl - 14 - v["z"] * s:.0f}" r="{r:.0f}" fill="#cfe3f2" stroke="#1f5f8b"/>', text(X(v["x"]), fl - 9 - v["z"] * s, i, 'text-anchor="middle" font-weight="bold"')]; key.append(f"{i}  {n}: {v['kg']} kg. {v['what'][0].upper() + v['what'][1:]}")
    return svg(1180, 640, o + [text(40, 420 + 24 * i, k) for i, k in enumerate(key + [f"Dashed: the last metre at the rear wall, {house()['rear']} kg here, never more than {h['rear_limit']} kg (provisional)"])])


if __name__ == "__main__":
    r = report(); print(r)
    for n, t in {"results.txt": r, "truck.svg": draw_truck(), "house.svg": draw_house(), "cab.svg": draw_cab()}.items(): (HERE / n).write_text(t, encoding="utf-8", newline="\n")
