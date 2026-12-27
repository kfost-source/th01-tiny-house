# SPDX-License-Identifier: GPL-3.0-or-later
"""Hanging steps with level treads: hand sums and a small frame of beams. mm, N. CALCULATED from ASSUMED sections. Run: python sim/door-steps/steps.py     writes results.txt
A flight is two parallelograms. Links of one side: A on the rear crossbars, B on the front ones. Treads stay level at every angle; the ground, or at the stop the slings, holds the angle."""
from math import asin, atan2, cos, degrees, hypot, pi, radians, sin, tan
from pathlib import Path
import numpy as np, yaml
HERE = Path(__file__).resolve().parent; D = yaml.safe_load((HERE / "steps.yaml").read_text(encoding="utf-8"))
T, X, LK, R, H, P = D["treads"], D["crossbar"], D["link"], D["rail"], D["holder"], D["load"]; N, GAP, OVER = T["n"], X["apart"], X["from_edges"]
L = hypot(T["go"], T["rise"]); LEVEL = asin(T["rise"] / L); FIRST = (D["plate"]["pivots_z"] - (T["first_top"] - X["under_top"])) / T["rise"] * L; ALONG = [0, FIRST, FIRST + L, FIRST + 2 * L]; ALL = ALONG[N]; STOP = radians(D["stop"]["angle"]); FOLD = asin((LK["high"] + D["fold_gap"]) / GAP); A0 = D["plate"]["pivots_u"][0]; BOTH = P["side_by_side"]
tube = lambda b, h, t: (b * h ** 3 - (b - 2 * t) * (h - 2 * t) ** 3) / 12 / (h / 2); Zbar = tube(X["side"], X["side"], X["wall"]); area = lambda b, h, t: b * h - (b - 2 * t) * (h - 2 * t); flat = lambda b, h: b * h * h / 6
SIDE = .5 + P["off_middle"] / (2 * LK["v"]); HOLD = .5 + P["off_middle"] / (2 * H["v"])        # share of the worse side: links, holders


def side(th, loads, ground):
    """One side as a plane frame. loads: tread number, N on this side, place from the rear crossbar. Gives bending, pivot forces, sling pull and what the plate's pivots push on the holders (outward, down)."""
    pos = {(k, i): np.array([ALONG[i] * cos(th) + (GAP if k == "B" else 0), -ALONG[i] * sin(th)]) for k in "AB" for i in range(N + 1)}; idx = {q: 3 * j for j, q in enumerate(pos)}; K = np.zeros((24, 24)); F = np.zeros(24)
    a, inertia, E = area(LK["wide"], 50, LK["wall"]), tube(LK["wide"], 50, LK["wall"]) * 25, 17200.; beams = []
    for k in "AB":
        for i in range(N):
            p, q = (k, i), (k, i + 1); d = pos[q] - pos[p]; l = np.hypot(*d); c, s = d / l; x, y = E * a / l, E * inertia / l ** 3
            k0 = np.array([[x, 0, 0, -x, 0, 0], [0, 12 * y, 6 * l * y, 0, -12 * y, 6 * l * y], [0, 6 * l * y, 4 * l * l * y, 0, -6 * l * y, 2 * l * l * y], [-x, 0, 0, x, 0, 0], [0, -12 * y, -6 * l * y, 0, 12 * y, -6 * l * y], [0, 6 * l * y, 2 * l * l * y, 0, -6 * l * y, 4 * l * l * y]])
            t = np.zeros((6, 6)); r = np.array([[c, s, 0], [-s, c, 0], [0, 0, 1]]); t[:3, :3] = t[3:, 3:] = r; j = [*range(idx[p], idx[p] + 3), *range(idx[q], idx[q] + 3)]; K[np.ix_(j, j)] += t.T @ k0 @ t; beams.append((p, q, j, k0 @ t))
    bars = [((("A", i), ("B", i)), 9000.) for i in range(1, N + 1)] + ([] if ground else [((("B", 0), ("A", 1)), 2000.)]); rods = []
    for (p, q), ea in bars:
        d = pos[q] - pos[p]; l = np.hypot(*d); g = np.array([*(-d / l), *(d / l)]); j = [idx[p], idx[p] + 1, idx[q], idx[q] + 1]; K[np.ix_(j, j)] += ea * 1000 / l * np.outer(g, g); rods.append((p, q, j, ea * 1000 / l * g))
    for i, w, e in loads: F[idx["A", i] + 1] -= w * (1 - e / GAP); F[idx["B", i] + 1] -= w * e / GAP
    fixed = [idx[k, 0] + m for k in "AB" for m in (0, 1)] + ([idx[k, N] + 1 for k in "AB"] if ground else []); free = [m for m in range(24) if m not in fixed]; u = np.zeros(24); u[free] = np.linalg.solve(K[np.ix_(free, free)], F[free]); back = K @ u - F
    bend, ends = 0, {q: [] for q in pos}
    for p, q, j, kt in beams: f = kt @ u[j]; bend = max(bend, abs(f[2]), abs(f[5])); ends[p].append((p, q, f[:3])); ends[q].append((p, q, f[3:]))
    pin = {}
    for q in pos:                                                                 # what the pivot passes between link and crossbar: sum of the link's ends there
        s_ = np.zeros(2)
        for p1, q1, f in ends[q]: d = pos[q1] - pos[p1]; c, s = d / np.hypot(*d); s_ += [c * f[0] - s * f[1], s * f[0] + c * f[1]]
        pin[q] = float(np.hypot(*s_))
    pull = next((float(np.dot(g, u[j])) for p, q, j, g in rods if (p, q) == (("B", 0), ("A", 1))), 0.)
    g = pos["A", 1] - pos["B", 0]; first = pin["B", 0]
    return dict(bend=bend, pin=max(pin.values()), sling=pull, at_rest=first, top={k: (-back[idx[k, 0]], -back[idx[k, 0] + 1]) for k in "AB"}, ground=sum(back[idx[k, N] + 1] for k in "AB") if ground else 0.)


EDGE = GAP + OVER                                                                 # a load right on a tread's front edge
CASES = {"level ground, 2 kN each on treads 1 and 2": (LEVEL, [1, 2], True), "level ground, 2 kN each on treads 2 and 3": (LEVEL, [2, 3], True), "house sunk 100, treads 1 and 2": (asin((ALL * sin(LEVEL) - 100) / ALL), [1, 2], True), "lower end in the air at the slings, treads 2 and 3": (STOP, [2, 3], False), "lower end in the air, both on tread 3": (STOP, [3, 3], False)}


def cases(share=SIDE): return {n: side(th, [(i, (max(BOTH, share) if on[0] == on[1] and share == HOLD else BOTH if on[0] == on[1] else share) * P["test"], EDGE) for i in on] + [(i, P["own_weight"] / 6, GAP / 2) for i in range(1, N + 1)], g) for n, (th, on, g) in CASES.items()}


def turning(q_u):
    """Both people on the flight in the air, 2 kN each at the front edges: moment about a line at u = q_u, all of it and the worse holder's part."""
    c = lambda i: P["test"] * (A0 + EDGE + ALONG[i] * cos(STOP) - q_u); two, one = c(2) + c(3), 2 * c(3); return max(two, one), HOLD * max(two, one)


def packet():
    """Corners of everything that folds, along the links and across them. The rail's tubes and the foot panels lie under the links' line, between the sockets."""
    c, s = cos(FOLD), sin(FOLD); top, low = X["under_top"], X["side"] / 2; plate = D["plate"]; ptop = top + plate["packer"]; corner = []
    for i, off in enumerate(ALONG):
        t = ptop if i == 0 else top; inner = plate["u"][0] - A0 if i == 0 else -OVER; outer = plate["u"][1] - A0 if i == 0 else GAP + OVER
        corner += [(off, x, z) for x in (inner, outer) for z in (t, t - D["grating"]["t"])] + [(off, x, -low) for x in (-low, low, GAP - low, GAP + low)]
        if i == 0: corner += [(off, plate["third_bar_u"] - A0 + d, ptop - D["grating"]["t"] - 20) for d in (-25, 25)]
        if i in R["posts_on"]: corner += [(off, GAP / 2 + R["post_past_tread_middle"] + d, top - 155) for d in (-30, 30)] + [(off, x, top - 25 - R["cage"]["cheek"][1]) for x in (low, GAP - low)]
    past = D["link"]["past_pivot"]; along = [o + x * c - z * s for o, x, z in corner] + [-past, GAP * c + ALL + past]; across = [x * s + z * c for o, x, z in corner] + [-LK["high"] / 2, GAP * s + LK["high"] / 2]
    under = max(-min(across), LK["high"] / 2 + D["packet"]["tubes_under"]); return dict(angle=degrees(FOLD), length=max(along) - min(along), width=2 * LK["v"] + LK["wide"] + 2 * D["pivot"]["head"], height=max(across) + under)


def bar_gap(th): return (D["plate"]["pivots_z"] - 635) * cos(th) + (9 + A0) * sin(th) - LK["high"] / 2      # between the rear link's lower edge and the guard bar's upper outer corner


def sling_length(th): return hypot(GAP - FIRST * cos(th), FIRST * sin(th))


def stretched():
    """Angle once the slings have given by their stretch."""
    want = sling_length(STOP) * (1 + D["stop"]["stretch"]); th = STOP
    while sling_length(th) < want: th += 1e-4
    return th


def door(which, th):
    """Air between an opening leaf's edge and the rail's upper end or the first post, along u; the leaf hinged on the side away from the rail."""
    q = D["doors"][which]; v0, v1 = R["v"]["socket"], R["v"][which]; foot = D["doors"]["leaf_foot_z"] - T["first_top"] + FIRST * (sin(th) - sin(LEVEL)); low = foot <= R["post"]["jog"][1] + 15; k = R["post"]["knee_side"] / 2; shift = FIRST * (cos(LEVEL) - cos(th)); reach = lambda v: q["wall_u"] + max(0, q["leaf"] ** 2 - (q["hinge_from_middle"] + v) ** 2) ** .5
    post = A0 + GAP / 2 + R["post_past_tread_middle"] + FIRST * cos(LEVEL) - shift; return min([R["starts_u"] - shift - reach(v1 - 19), post - 25 - reach(v1 - 25)] + ([post - k - reach(v0 - k)] if low else []))      # low: the leaf's foot reaches down to the knee


def post_gap(th):
    """Air between the front link's upper edge and the post's level piece, which crosses above it. Below that piece the post stands beside the link."""
    inner = GAP / 2 - R["post_past_tread_middle"] + R["post"]["knee_side"] / 2; return R["post"]["jog"][0] + X["under_top"] - inner * tan(th) - LK["high"] / 2 / cos(th)


def moves():
    r = {}; drop = lambda th: ALL * sin(th); r["house may sink"] = drop(LEVEL) - drop(FOLD); r["house may rise before the lower end lifts"] = drop(STOP) - drop(LEVEL); r["foot goes out when the house sinks 100"] = ALL * (cos(asin((drop(LEVEL) - 100) / ALL)) - cos(LEVEL))
    r["foot comes in at the stop"] = ALL * (cos(LEVEL) - cos(STOP)); r["rise and going at the stop"] = (L * sin(STOP), L * cos(STOP)); r["link over the guard bar's corner: level, stop, slings stretched"] = (bar_gap(LEVEL), bar_gap(STOP), bar_gap(stretched()))
    r["leaf clears the rail, worst angle: rear, front"] = tuple(min(door(w, radians(d / 20)) for d in range(360, round(20 * degrees(stretched())) + 1)) for w in ("rear", "front")); r["handrail post over the front link: level, stop, slings stretched"] = (post_gap(LEVEL), post_gap(STOP), post_gap(stretched()))
    r["sling's strand to the notch's frame: stop, slings stretched"] = tuple(D["grating"]["notch"]["clear_deep"] - OVER - strand(t, X["under_top"]) for t in (STOP, stretched())); r["sling's strand to the cage's rear cheek: stop, slings stretched"] = tuple(X["side"] / 2 + R["cage"]["stands_off"] - strand(t, X["side"] / 2) for t in (STOP, stretched())); tip = radians(10); r["front fallen, rear up 290 and tipped 10 degrees: lower end over the ground"] = 290 + (A0 + GAP / 2 + 203) * sin(tip) - (ALL * sin(STOP - tip) - drop(LEVEL)) + T["rise"] * (cos(tip) - 1); return r


def press(mu, weight, th=LEVEL):
    """Force that presses one holder pair up while the house sinks: foot slides outward with friction mu. weight: what rests on the foot, N."""
    k = mu * tan(th); return float("inf") if k >= 1 else k * weight / (1 - k)


def weights():
    g = D["grating"]; w = T["free_between_links"]; gf = 1.9e-6; k = {}
    k["plate and three gratings"] = w * (3 * T["deep"] + D["plate"]["u"][1] - D["plate"]["u"][0]) * 1e-6 * g["kg_m2"]; k["eight crossbars"] = 8 * area(38, 38, X["wall"]) * w * gf; k["third bar under the plate"] = area(20, 50, 4) * w * gf; k["four links"] = 4 * area(LK["wide"], 50, LK["wall"]) * (ALL + 2 * LK["past_pivot"]) * gf; k["16 pivots with plugs and bushings"] = 16 * (pi * D["pivot"]["d"] ** 2 / 4 * 75 * 7.9e-6 + 25 * 25 * 70 * 2.7e-6 + .02)
    k["foot panels with runners"] = 2 * D["foot"]["kg"]; k["rail, two posts"] = (2 * area(50, 50, R["post"]["wall"]) * R["post"]["long"] + pi * (19 ** 2 - 15 ** 2) * R["long"]) * gf; k["eight tie bars"] = 8 * .23 * .04 * .005 * 2700; q = R["post"]; b, h = R["cage"]["cheek"]; k["two steel knees of the rail"] = 2 * area(q["knee_side"], q["knee_side"], q["knee_wall"]) * (q["jog"][1] + 150 + q["into_post"] + (R["v"]["rear"] + R["v"]["front"]) / 2 - R["v"]["socket"]) * 7.85e-6; k["two sockets with cages"] = 2 * ((2 * (R["cage"]["cheek_v"][1] - R["cage"]["cheek_v"][0]) * (b + R["cage"]["rear_cheek"]) / 2 * h + 2 * 122 * 8 * 60 + area(50, 50, R["cage"]["socket_wall"]) * 150) * 2.7e-6 + 4 * .15 + (96 * 74 - 42 ** 2) * 10 * 2.7e-6 + (60 ** 2 - 48 ** 2) * 40 * 2.7e-6 + 2 * 20 * 38 * 24 * 2.7e-6 + 2 * 25 * 25 * 40 * 2.7e-6); k["four slings, clips, quick pins"] = 2.2; k["four bands on the posts, two knee frames"] = 4 * (58 ** 2 - 50 ** 2) * 60 * 7.85e-6 + .2; k["fillers in the first tread's rear crossbar and the plate's front one"] = 2 * 25 ** 2 * 485 * 2.7e-6; q = LK["filler"]; k["fillers in the four links"] = 4 * q["size"][0] * q["size"][1] * (q["up"] + q["down"]) * 2.7e-6
    k["one flight, all of it"] = sum(k.values()); a, b = H["arm"]; top = (.355 * a * b * 1e-6 + 5e-5) * 7850
    k["two rear holders with pins"] = 2 * ((2 * .236 * .05 + .072 * .087 * .75) * .008 * 7850 + top) + 1.6; k["two front arms with pins"] = 2 * (((60 ** 2 - 48 ** 2) * 672e-9 + 2 * .09 * .205 * .006) * 7850 + top) + 1.2; k["doubler on the rail"] = .3 * .28 * .01 * 2700
    k["front base plates 5 thicker"] = 2 * .16 * .27 * .005 * 7850; G = D["landing"]; b, p, q, r, e = (G[n] for n in ("beam", "post", "sleeve", "rail", "arm_end")); k["sleeves and deeper arm ends for the landing's rail, a door"] = 2 * (area(q["side"], q["side"], q["wall"]) * q["long"] + (e["u"][1] - e["u"][0]) * (e["z"][1] - e["z"][0] - H["arm"][1]) * H["arm"][0] - q["side"] ** 2 * H["arm"][0]) * 7.85e-6
    for n, more in (("rear", 0), ("front", 1)): k[f"landing's rail, {n} set, loose"] = (area(b["side"], b["side"], b["wall"]) * (r["v"][n] - 25 - b["inner_v"]) + area(50, 50, 4) * 160) * 7.85e-6 + area(40, 40, 4) * 1000 * 2.7e-6 + pi * (19 ** 2 - 15 ** 2) * (r["u"][1] - r["u"][0]) * 1.9e-6 + .6
    k["HOUSE, rear steps and what the frame gains, 30 counted so far"] = k["one flight, all of it"] + k["two rear holders with pins"] + k["sleeves and deeper arm ends for the landing's rail, a door"] + k["doubler on the rail"] + k["front base plates 5 thicker"]; k["TRUCK, front steps, 41 counted so far"] = k["one flight, all of it"] + k["two front arms with pins"] + k["sleeves and deeper arm ends for the landing's rail, a door"]; k["TRUCK, both sets of the landing's rail on top"] = k["landing's rail, rear set, loose"] + k["landing's rail, front set, loose"]; return k


def frame():
    """What the flight asks of guard bar, holders, arms and sleeves. Lines keep the formulas of sim/gooseneck/fittings.py."""
    S, A = 345., 240.; out = []; row = lambda n, s, fy=S, ask=1.5: out.append((n, s, fy, fy / s, ask)); m, one = (q + s_ for q, s_ in zip(turning(-45), (P["person"] * 252 + P["own_weight"] * 375, HOLD * (P["person"] * 252 + P["own_weight"] * 375))))
    row("rear: guard bar, twist, tube 100 x 72 x 6, all at one end", 3 ** .5 * m / (2 * 66 * 94 * 6)); end = m + 4000 * (7408 - 7230) + 1334 * (7453 + D["plate"]["u"][1] - 7230); row("rear: one arm 12 x 100 at the rail's end, 79% on it, a third person on the plate", HOLD * end / flat(12, 100)); row("rear: the same, all on one arm", end / flat(12, 100))
    pull = one / 66; row("rear holder: leg 50 x 8 beside the pin's hole of 26", pull / (24 * 8)); row("rear holder: pin of 25 under the bar, bent, lever 16", pull * 16 / (pi * 25 ** 3 / 32), 640.); row("rear holder: post of two flats 50 x 8", one / (80 * 50 * 8))
    top = max((c["top"] for c in cases(HOLD).values()), key=lambda t: -t["B"][1]); lift = max(0., max(v[1] for v in top.values())); push = max(-v[1] for v in top.values()) + HOLD * P["person"]; arm = flat(*H["arm"]); w_, t_ = H["lip"]
    row("holder arm 12 x 72 under the front jaw, pressed, a third person on the plate's edge", push * (A0 + GAP) / arm); row("holder arm's inner end, 2 kN at the plate's inner edge", 2000 * (180 - 81) / arm); row("jaw's upper lip, lifted by the rear crossbar", lift * 20 / flat(w_, t_), 500.); row("jaw's upper lip with a sling gone, lift from flight3d.py", D["stop"]["fault_lift"] * 20 / flat(w_, t_), 500.)
    b, t = H["latch_bar"]; row("latch, 1 kN outward on one, lever 25", 25000 / flat(b, t)); w_, foot = D["foot"]["wheel"], D["foot"]; load = foot["on_one"]; drag = foot["drag"] * load; tilt = load * (foot["panel_v"][0] - w_["v"]); high = T["first_top"] - 2 * T["rise"] - X["under_top"]; ax = tilt + drag * w_["d"] / 2
    row("wheel axle, one wheel takes all of a side and is dragged sideways", ax / (pi * w_["axle"] ** 3 / 32), 450); row("axle pressing in its boss", 6 * ax / (w_["axle"] * foot["boss"] ** 2) + 4 * load / (w_["axle"] * foot["boss"]), 105); row("foot panel over 120, the same", (tilt + drag * (high - 15)) / flat(120, foot["panel"][2]), 105); row("foot panel's screw M10, one alone against the head's edge, the same", (tilt + drag * high) / 15 / 58, 600)
    y = D["front"]["outer_face_y"]; at = lambda q: turning(q - y)[1] + HOLD * (P["person"] * (y + D["plate"]["u"][1] - q) + P["own_weight"] * (y + 330 - q)); row("front, a third person on the plate and the own weight in all rows: arm 60 x 60 x 6 at the sleeve's mouth, y 960", at(960) / tube(60, 60, 6)); row("front: post, two plates 90 x 6", at(y - 45) / flat(12, 90)); row("front: sleeve 75 x 75 x 6 at the base plate", at(743) / tube(75, 75, 6))
    mm = at(725); pull = mm / 234; bp = D["front"]["base_plate_t"]; row(f"front: base plate 160 x {bp}", pull * 79.5 / flat(160, bp)); t2 = D["front"]["doubler_t"]; row("front: rail's web beside the bolts, over 240, with the 10 mm doubler", .8 * pull * 29.5 * 3.7 / (20 * (7.4 ** 3 + t2 ** 3)), A); row("front: the doubler itself", .8 * pull * 29.5 * t2 / 2 / (20 * (7.4 ** 3 + t2 ** 3)), A); a, b = 240, 345; row("front: rail's flanges bent by the twist, floor left out", mm / 293 * a * b / (a + b) / flat(11.9, 102), A)
    return out, dict(rear_kNm=m / 1e6, one_holder_kNm=one / 1e6, twist_in_rail_kNm=mm / 1e6, lift_kN=lift / 1000, push_kN=push / 1000)


def rail():
    """Handrail: 890 N sideways at its upper end, 900 over the tread. The cage turns the push into a pair of forces on each crossbar at its two bolts. The front one, nearer the socket, gets the lever rule's share."""
    fb, kb = D["ask"]["glass_bending"]; q, cage = R["post"], R["cage"]; post = A0 + GAP / 2 + R["post_past_tread_middle"] + FIRST * cos(LEVEL); force = 890 * (1 + max(0, post - R["starts_u"]) / (2 * T["go"])); top = R["over_edge"]; out = []
    row = lambda n, s, lim, ask: out.append((n, s, lim, lim / s, ask)); knee = tube(q["knee_side"], q["knee_side"], q["knee_wall"])
    row("rail post at the knee's end, 890 N sideways at the rail's upper end", force * (top - q["jog"][1]) / tube(50, 50, q["wall"]), fb, kb); row("knee, steel 38 x 38 x 3, at the weld, same push", force * (top - q["jog"][0]) / knee, 345., 1.5); row("knee at the socket's mouth", force * top / knee, 345., 1.5)
    e = force * (top - q["jog"][1]); hold = q["into_post"]; row("knee's end pressing in the post's hollow", 6 * (e + force * hold / 2) / (38 * hold ** 2), D["ask"]["glass_bearing"][0], kb)
    m = force * (top + X["under_top"]) * (GAP / 2 + R["post_past_tread_middle"]) / GAP; b, h = cage["cheek"]; row("cage's front cheek, aluminium, beside a weld", m / flat(b, h) / HOLED, 105., 1.5); near, far = cage["bolts_v"]; half = LK["v"]; w = P["person"] * EDGE / GAP
    at = lambda v, p: w * (half - max(v, p)) * (half + min(v, p)) / (2 * half)                                  # bending at v from a person at p
    push = lambda v: m * abs((half + v) / (2 * half) - max(0, v - near) / (far - near))
    pair, bolt = m / (far - near), cage["bolt"]; along = .85 * 890 * (top + X["under_top"]) / GAP * (R["v"]["socket"] - near) / (far - near); hole = 1 - 2 * X["wall"] * (bolt["d"] + .5) ** 3 / 12 / (Zbar * X["side"] / 2)
    for n, p in (("pushed sideways", pair), ("pushed along the flight, 0.85 of it on one post as flight3d.py finds", along)): out.append((f"cage's bolt of 16, clamped, rail {n}: pull it needs to keep from tipping, N, against the least that 28 Nm gives", p, bolt["pull"][0], bolt["pull"][0] / p, 1.5)); out.append((f"cage's bolt of 16 if it came loose, rail {n}, {p:.0f} N", bolt_stress(p), bolt["yield"], bolt["yield"] / bolt_stress(p), 1.5)); row(f"crossbar's walls against that bolt", p / (bolt["d"] * 2 * X["wall"]), *D["ask"]["glass_bearing"])
    a, b_, w_ = cage["spacer"]; row("rear spacer block's weld, along the flight", along * (a + X["side"] / 2) / flat(w_, b_), 105., 1.5); d_, l_ = bolt["insert"]; row("thread insert's shear in the aluminium beside a weld, from the most that 28 Nm gives", bolt["pull"][1] / (pi * d_ * l_), 105 / 3 ** .5, 1.5)
    mouth = force * (top + X["under_top"]) / 120; t_ = cage["cap"]; row("socket's mouth: top plate and web of 8 beside the knee", mouth * 42 / 8 / (t_ * 12 ** 2 / 6 + (60 - t_) * cage["web"] ** 2 / 6), 105., 1.5); c_, tall = cage["collar"]; row("socket's lower end with its collar", mouth * 42 / 12 / (tall * (cage["socket_wall"] + c_) ** 2 / 6), 105., 1.5)
    row("socket's rear wall under the top plate, along the flight, 120 MPa at 4 thick by the reader's sum", 120 * 4 * 4 / (cage["socket_wall"] + cage["rear_wall_pad"]) ** 2, 105., 1.5); high, thick = q["band"]; edge = lambda x: (6 * e / hold ** 2 + 4 * force / hold) * (1 - x / (.55 * hold)); row("steel band round the post's foot", (edge(0) + edge(high)) / 2 * high * 42 / 8 / (high * thick ** 2 / 6), 355., 1.5); row("post's wall across its fibres, above the band, knee pressing near the corners", edge(high) * 1.4 * 6 / q["wall"] ** 2, 70., kb); row("rail head's bolt of 10, sheared once", force / (pi * 25), 270., 1.5); row("crossbar at the cage's inner bolt, the push alone", push(near) / Zbar / hole, fb, kb); row("crossbar, the push and a person of 1,334 N on the edge, worst place", max(push(v) + at(v, p) for v in range(-160, far + 1, 4) for p in range(-165, 166, 5)) / Zbar / hole, fb, kb); return out


FILLED = 1 + 25.3 ** 4 / 12 * 69000 / 17200 / (Zbar * X["side"] / 2)                       # what the filler bar adds to a crossbar's stiffness
THIN = 1 - R["cage"]["bolt"]["insert"][0] / R["cage"]["cheek"][1]                              # the same hole for bending over the thin side and for twist
HOLED = 1 - (R["cage"]["bolt"]["insert"][0] / R["cage"]["cheek"][1]) ** 3                     # what a cheek keeps beside the hole for a thread insert, at half its height


def strand(th, z):
    """Outer face of a sling's front strand, from the middle of the first tread's rear crossbar, at height z over that middle. It leans on the lower front corners of both crossbars."""
    lean = (GAP - FIRST * cos(th)) / (FIRST * sin(th)); low = X["side"] / 2; return low + (z + low) * lean + D["stop"]["thick"] * hypot(1, lean)


def bolt_stress(force): return force * R["cage"]["bolt"]["from_middle"] / (pi * R["cage"]["bolt"]["root"] ** 3 / 32)      # cage's bolt, alone from the crossbar's middle to the start of its thread, with no help from the clamped faces


def pivot_stress(force): return force * (LK["wide"] / 2 + D["pivot"]["tie"]) / (pi * D["pivot"]["d"] ** 3 / 32)


def glass():
    out = []; (fb, kb), (fp, kp) = D["ask"]["glass_bending"], D["ask"]["glass_bearing"]; sl = D["pivot"]["sleeve"]; net = tube(LK["wide"], 50, LK["wall"]) - 2 * LK["wall"] * sl ** 3 / 12 / 25
    for n, c in cases().items(): out.append((f"link, {n}", c["bend"] / net, fb, fb / (c["bend"] / net), kb))
    worst = max(cases().values(), key=lambda c: c["pin"])["pin"]; b = worst / (2 * LK["wall"] * sl); out.append(("link's two walls against the pivot, worst case", b, fp, fp / b, kp)); s = pivot_stress(worst); out.append(("pivot of 18, bent from plug to link", s, 600., 600 / s, 1.5))
    z = Zbar; s = P["test"] * EDGE / GAP * T["free_between_links"] / 4 / z; out.append(("front crossbar, 2 kN in the middle of the edge", s, fb, fb / s, kb)); s = P["test"] * OVER / (3 * flat(6.35, 25)); out.append(("grating's edge, 2 kN on three bars", s, fb, fb / s, kb)); s = 2000 * 2 * H["v"] / 4 / (4 * flat(6.35, 25) + tube(50, 20, 4)); n_ = D["grating"]["notch"]; near_, wide_ = n_["clear_deep"] + n_["frame"] / 2 - OVER, n_["wide"] + 2 * n_["frame"]; part = P["test"]; s = part * wide_ / 4 / flat(n_["frame"], 25); out.append(("sling notch's frame, a heel of 2 kN right on it", s, fb, fb / s, kb)); s = part / 2 * near_ * (GAP - near_) / GAP / flat(6.35, 25); out.append(("the bar beside the notch, from that frame", s, fb, fb / s, kb)); out.append(("plate's inner edge, 2 kN in the middle, third bar and four bars of the grating", s, fb, fb / s, kb))
    out += rail()
    c = max(cases().values(), key=lambda c: c["sling"]); w = D["stop"]["working_kg"] * 9.81; v = D["stop"]["v"]; s = (c["at_rest"] * (LK["v"] - H["v"]) + c["sling"] * (H["v"] - v)) / z; out.append(("plate's front crossbar over the holder's jaw, link and sling added", s, fb, fb / s, kb)); s = c["sling"] * (LK["v"] - v) / z / FILLED; out.append(("first tread's rear crossbar at the sling, with its aluminium filler", s, fb, fb / s, kb))
    out.append(("one sling doing a side's work alone, N against its working load", c["sling"], w, w / c["sling"], 1.0)); s = c["sling"] * (LK["v"] - D["stop"]["v_second"]) / z / FILLED; out.append(("outer sling gone, the inner one alone: first tread's rear crossbar", s, fb, fb / s, kb)); n = 69000 / 17200; al = s * n * 25 / 38; out.append(("the same, its aluminium filler", al, 250., 250 / al, 1.5))
    d_, b_, f_ = D["pivot"]["d"], D["foot"]["pin"], D["foot"]; Zp = pi * (d_ ** 4 - b_ ** 4) / 32 / d_; up = f_["on_one"] * (f_["wheel"]["v"] - T["free_between_links"] / 2) / Zp; turn = f_["drag"] * f_["on_one"] * (T["first_top"] - 2 * T["rise"] - X["under_top"]) / Zp; y_ = D["pivot"]["lowest_yield"]
    for n_, al in (("straight down", up + 100), ("dragged sideways, both pivots of the panel share the turning", up + turn / 2 + 100)): out.append((f"lowest pivot, one wheel takes all of a side, the link's own 100 MPa added, {n_}", al, y_, y_ / al, 1.5))
    return out


def landing(door="rear"):
    """Handrail of the landing plate: 890 N at the rail, sideways, along or down. Post in a socket at the end of a beam that lies in both holders' sleeves."""
    G, y = D["landing"], D["floor"]; b, p, s, r = G["beam"], G["post"], G["socket"], G["rail"]; f = 890.; z = D["plate"]["top"] + r["over_plate"]; out = []; row = lambda n, v, lim, ask: out.append((n, v, lim, lim / v, ask)); zb = tube(b["side"], b["side"], b["wall"]); zp = tube(p["side"], p["side"], p["wall"])
    skin = lambda a, t: (1 + t * 2 * (a - t) / (a - t) ** 2) / (2 * (a - t) ** 2 * t)                                 # twist's shear at the skin of a square tube, for a moment of 1
    m = f * (z - b["z"]); reach = max(abs(u - p["u"]) for u in r["u"]); foot = f * (z - s["z"][1]); arm = r["v"][door] - H["v"]
    row("beam 40 x 40 x 3, push sideways", m / zb, b["yield"], 1.5); row("beam, push along the flight: twist, and its bending between post and holder", ((f * arm / zb) ** 2 + 3 * (m * skin(b["side"], b["wall"])) ** 2) ** .5, b["yield"], 1.5)
    row("beam, 1,334 N down on the rail's end", ((P["person"] * arm / zb) ** 2 + 3 * (P["person"] * reach * skin(b["side"], b["wall"])) ** 2) ** .5, b["yield"], 1.5)
    row("post 40 x 40 x 4 at the socket's mouth, push at the rail's end, with twist", ((foot / zp) ** 2 + 3 * (f * reach * skin(p["side"], p["wall"])) ** 2) ** .5, p["yield"], 1.5)
    w = r["d"]; zr = pi * (w ** 4 - (w - 2 * r["wall"]) ** 4) / 32 / w; row("rail over its post, 1,334 N down at its end, from the clamp ring's edge", P["person"] * (r["u"][1] - r["clamps_u"][1]) / zr, *D["ask"]["glass_bending"])
    beta, eta = b["side"] / s["side"], b["side"] / s["side"]; hold = b["yield"] * s["wall"] ** 2 * b["side"] * (1 / (2 * eta) + 2 / (1 - beta) ** .5 + eta / (1 - beta)); row("socket's face round the beam's weld, moment in Nm against the formula for tube joints", m / 1000, hold / 1000, 1.5)
    row("post's walls pressing in the socket", 1.5 * foot / (s["z"][1] - p["z"][0]) / (2 * p["wall"] * (s["z"][1] - p["z"][0]) / 3), 160., 1.5); row("pins of 10 at the rail's head, sheared, 40 apart", P["person"] * reach / 40 / (2 * pi * 25), 270., 1.5)
    row("weld between beam and socket, twist of the push along the flight", 3 ** .5 * m / (2 * b["side"] ** 2 * b["wall"]), b["yield"], 1.5)
    q = G["sleeve"]; row("weld of a sleeve in the arm, all the twist on one", 3 ** .5 * m / (2 * q["side"] ** 2 * q["wall"]), 345., 1.5); a, h = H["arm"]; row("holder's arm 12 x 72, all of a push along on one", m / flat(a, h), 345., 1.5)
    e = 205000 * zb * b["side"] / 2; lean = m * (2 * H["v"] / 3 + arm) / e; up = z - s["z"][1]; post = f * up ** 3 / 3 / 69000 / (zp * p["side"] / 2); return out, dict(moment_Nm=m / 1000, each_holder_up_or_down_N=m / (2 * H["v"]), sideways_mm=lean * (z - b["z"]) + post)


def with_landing_push():
    """Two people of 300 lb on the flight in the air, a third on the plate who pushes the landing's rail outward with 890 N, all at once."""
    k = P["person"] / P["test"]; z = D["plate"]["top"] + D["landing"]["rail"]["over_plate"]; y = D["front"]["outer_face_y"]; out = []; low = 585; own = P["own_weight"]
    m = k * turning(-45)[0] + P["person"] * 252 + own * 375 + 890 * (z - low); end = m + (2 * P["person"]) * (7408 - 7230) + P["person"] * (7453 + D["plate"]["u"][1] - 7230)
    s = HOLD * end / flat(12, 100); out.append(("rear: one arm of the guard bar 12 x 100, 79% on it", s, 345., 345 / s, 1.5)); t = D["guard_arm_tube"]; s = end / tube(t[0], t[0], t[1]); out.append((f"rear: the same as a tube {t[0]} x {t[0]} x {t[1]}, all on one", s, 355., 355 / s, 1.5))
    q = 960; m = k * turning(q - y)[1] + HOLD * (P["person"] * (y + D["plate"]["u"][1] - q) + own * (y + 330 - q) + 890 * (z - 547)); s = m / tube(60, 60, 6); out.append(("front: arm 60 x 60 x 6 at the sleeve's mouth", s, 345., 345 / s, 1.5)); return out


def wet():
    """Ohm of a film of 0.1 mm with 6 g of salt a litre (1 S/m), as in reports/gate-2/escape-ladder-design.md. The plate's pivots count as house metal."""
    film = lambda ring, l, n=1: l / 1000 / (n * ring * 1e-7); return {"to a hand or foot at the first tread": film(140, FIRST, 4), "to a hand on the rail, 0.6 m up its post": film(140, FIRST, 4) + film(200, 600), "to the ground": film(140, ALL, 4)}


def report():
    q = ["CALCULATED by steps.py from ASSUMED sections. Design stage: building, load test and trial still to come. Loads: two people, 2 kN each (1.5 times 300 lb), on the front edges, 165 off the middle.", f"rise {T['rise']} and going {T['go']}, plate 60 under the floor; {degrees(LEVEL):.1f} degrees on level ground; slings stop at {D['stop']['angle']}, folded at {degrees(FOLD):.1f}", ""]
    for title, rows in (("GLASS FIBRE AND PIVOTS: stress, limit, factor, asked", glass()), ("FRAME AND HOLDERS: stress, yield, factor, asked", frame()[0]), ("HANDRAIL OF THE LANDING PLATE, rear", landing("rear")[0]), ("THE SAME, front: longer reach", landing("front")[0]), ("PEOPLE OF 300 lb ON FLIGHT AND PLATE AND A PUSH ON THE LANDING'S RAIL AT ONCE", with_landing_push())): q += [title] + [f"  {n}: {s:.0f} of {f:.0f}, {k:.2f} times, {f'{a} asked' if a else 'for information'}{'' if not a or k >= a else '   FAILS'}" for n, s, f, k, a in rows] + [""]
    q += ["SUMS " + ", ".join(f"{k} {v:.2f}" for k, v in {**frame()[1], **{f"landing {n}": x for n, x in landing("front")[1].items()}}.items()), "", "HOW IT MOVES, mm"] + [f"  {k}: {', '.join(f'{x:.0f}' for x in (v if isinstance(v, tuple) else (v,)))}" for k, v in moves().items()]
    q += ["", "SINKING HOUSE: force up on both holders together, N; 1,000 allowed. Friction 0.1 to 0.2: wheels, 0.4 to 0.6: wheels stuck, on the runners"] + [f"  ground {low} lower, {degrees(th):.0f} degrees, {who}: " + ", ".join(f"{press(mu, w, th):.0f} at {mu}" for mu in (.1, .2, .4, .6)) + f"; jams at {1 / tan(th):.2f}" for low in (0, 50, 100, 200) for th in [asin((ALL * sin(LEVEL) + low) / ALL)] for who, w in (("empty", .4 * P["own_weight"]), ("a person on the lowest tread", P["person"] + .4 * P["own_weight"]))] + [""]
    q += ["FOLDED, mm: " + ", ".join(f"{k} {v:.0f}" for k, v in packet().items()), "", "WET WITH SALT, ohm; 24,000 asked"] + [f"  {k}: {v:.0f}" for k, v in wet().items()] + ["", "KG"] + [f"  {k}: {v:.1f}" for k, v in weights().items()]; return "\n".join(q) + "\n"


if __name__ == "__main__": t = report(); (HERE / "results.txt").write_text(t, encoding="utf-8", newline="\n"); print(t)
