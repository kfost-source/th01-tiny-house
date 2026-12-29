# SPDX-License-Identifier: GPL-3.0-or-later
"""The two steps that stay on the house: place in use, on the turn and folded, forces and weight by hand. CALCULATED from ASSUMED sections.
  python sim/quick-steps/steps.py      writes results.txt"""
import math
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parent; P = yaml.safe_load((HERE / "steps.yaml").read_text(encoding="utf-8")); G = 9.81; F, R = P["front"], P["rear"]; FLOOR = 145


def bm(q): return q.get("beam", P["beam"])
def slope(q): return math.atan2(q["tops"][0] - q["tops"][1], q["go"])
def full(q): return math.degrees(math.pi / 2 + slope(q)) - q["lean"]


def turn(q, p, a):
    """A point (out, z) of the flight after a turn of a degrees about its pivot; 0 is in use."""
    a = math.radians(a); x, z = p[0] - q["pivot"][0], p[1] - q["pivot"][1]; return q["pivot"][0] + x * math.cos(a) - z * math.sin(a), q["pivot"][1] + x * math.sin(a) + z * math.cos(a)


def treads(q):
    return [[(a, z), (a + q["deep"], z), (a, z - P["tread_t"]), (a + q["deep"], z - P["tread_t"])] for a, z in ((q["first"] + i * q["go"], t) for i, t in enumerate(q["tops"]))]


def start(q): i = q.get("joint_tread", 0); return q["first"] + i * q["go"] + q["deep"] / 2, q["tops"][i] - P["tread_t"] / 2


def beam(q):
    """Corners of a side beam: middle line through the middle of every tread's side; upper end 'start' ahead of the first tread's middle, lower end cut level."""
    s = slope(q); u, n = (math.cos(s), -math.sin(s)), (math.sin(s), math.cos(s)); m = start(q); h = bm(q)["h"] / 2; low = q["tops"][-1] - P["tread_t"] - bm(q)["end_under_tread"]; out = []
    for k in (-h, h):
        a = (m[0] + n[0] * k, m[1] + n[1] * k); out += [(a[0] - bm(q)["start"] * u[0], a[1] - bm(q)["start"] * u[1]), (a[0] + (low - a[1]) / u[1] * u[0], low)]
    return out


def length(q): b = beam(q); return max(math.dist(b[0], b[1]), math.dist(b[2], b[3]))
def plate(q): return [tuple(p) for p in q["plate"]["inner"]] + [q["seat"], (q["seat"][0], q["seat"][1] - 20)] if q is F else [q["root"]["pad"], (q["root"]["pad"][0] + 12, q["root"]["pad"][1] - 15), (q["root"]["pad"][0] - 5, q["root"]["pad"][1] - 15)]
def points(q): return [p for t in treads(q) for p in t] + beam(q) + plate(q)
def lowest(q): return P["floor_over_ground"] + min(z for _, z in points(q))


def folded(q):
    pts = [turn(q, p, full(q)) for p in points(q)]; return [round(f(p[i] for p in pts)) for i in (0, 1) for f in (min, max)]


def swing():
    """Front: least room past the floor's edge; to the push bar's flap with the leaf shut; between beam and flap of the leaf at its folding stop, at every angle of the turn."""
    far = max(math.dist(F["pivot"], (F["wall_face"], z)) for z in (0, -FLOOR)); near = min(math.dist(p, F["pivot"]) for p in points(F) if p[1] < -100); flap = F["push_bar"]["y"] - max(turn(F, p, full(F))[0] for p in [p for t in treads(F) for p in t] + beam(F))
    sill = min(math.dist(p, F["pivot"]) for p in points(F) if p[1] >= -100 and p[0] > F["wall_face"]) - math.dist(F["pivot"], (F["wall_face"], 0))
    d = F["door"]; side = lambda stop: F["stringer_x"][0] - P["beam"]["b"] / 2 - max(d["hinge"][0] + (d["thick"] + d["flap"]) * math.sin(math.radians(stop)) + r * math.cos(math.radians(stop)) for r in (d["bar_from_hinge"], d["leaf"])); return dict(floor=near - far, sill=sill, flap=flap, leaf_at_90=side(90), leaf_at_fold=side(d["fold_at"]))


def rail():
    """Front handrail: ends in use (y, z), post's length from the beam's middle, reach when folded, share of the worse post for a push at the rail's lower end; the upper end is held by the wall."""
    q = F["rail"]; s = slope(F); u, n = (math.cos(s), -math.sin(s)), (math.sin(s), math.cos(s)); o = F["pivot"]; f = lambda p: (p[0] - o[0]) * n[0] + (p[1] - o[1]) * n[1]; mid = f((F["first"] + F["deep"] / 2, F["tops"][0] - 15)); nose = f((F["first"] + F["deep"], F["tops"][0])); top = nose + q["over_nosing"] * math.cos(s); a, b = q["feet"]
    return dict(ends=[(o[0] + u[0] * k + n[0] * top, o[1] + u[1] * k + n[1] * top) for k in q["from_to"]], post=top - mid, folded_x=q["x"] - (top - nose - q["hinge_over_nosing"]) - q["d"] / 2, folded_y=o[0] - nose - q["hinge_over_nosing"] - q["out"] - q["d"] / 2, folded_z=[o[1] + k for k in q["from_to"]], worse=max(1, (q["from_to"][1] - a) / (b - a)))


def box(b, h, t): i = (b * h**3 - (b - 2 * t) * (h - 2 * t)**3) / 12; return dict(w=i / (h / 2), i=i, a=b * h - (b - 2 * t) * (h - 2 * t))
def share(q): return .5 + P["load"]["off_middle"] / (q["stringer_x"][1] - q["stringer_x"][0])


def bolts(q):
    """The two bolts of the joint, (out, z), and how far each stays from the beam's upper end, mm."""
    s = slope(q); m = start(q); return [(m[0] + k * math.cos(s), m[1] - k * math.sin(s)) for k in P["joint"]["at"]], [k + bm(q)["start"] for k in P["joint"]["at"]]


def rail_end():
    """Front: length of the rail's folding end piece to the door frame, and the room between the leaf's sweeping corner and the rail tube, mm."""
    q, d = F["rail"], F["door"]; return math.dist(rail()["ends"][0], q["socket"]), q["x"] + q["out"] - q["d"] / 2 - d["hinge"][0] - math.hypot(d["leaf"], d["thick"])


def spring_and_rail():
    """Front, across: room between the latch side's spring and the handrail's foot; between that foot and the beam; to the edge of the wall's hole; and the doorway left between the springs, mm."""
    x, b = F["spring"]["x"], F["spring"]["body"] / 2; f = F["rail"]["post"][0] / 2; return dict(spring_to_foot=x[1] - b - F["rail"]["x"] - f, foot_to_beam=F["rail"]["x"] - f - F["stringer_x"][1] - P["beam"]["b"] / 2, spring_to_hole=1946 - x[1] - b, doorway=min(F["door"]["clear_x"][1], x[1] - b) - max(F["door"]["clear_x"][0], x[0] + b))


def joint(q, N, arm):
    """Beam on its steel plate: the moment as a pair of forces on two bolts, the load on top; bearing on both walls with their doublers, to breaking, and shear in the bolt."""
    j = P["joint"]; f = N * arm / (j["at"][1] - j["at"][0]) + N / 2; return dict(bolt_kn=f / 1e3, bearing=P["glass"]["bearing_mpa"] / (f / (j["bolt"] * 2 * (bm(q)["t"] + 2 * j["doubler"]))), bolt_mpa=f / 2 / (math.pi * j["bolt"]**2 / 4))


def front(N=4000):
    py, pz = F["pivot"]; sy, sz = F["seat"]; edge = F["first"] + (len(F["tops"]) - 1) * F["go"] + F["deep"] - 50; s = share(F); push = N * (edge - py) / (pz - sz); one, down = push * s, N * s; pl = F["plate"]; Y = P["steel"]["yield_mpa"]; b = P["beam"]; sec = box(b["b"], b["h"], b["t"])
    m = lambda y, z: abs(down * (y - py) - one * (pz - z)); sill = m(F["wall_face"] + 10, pz) / (pl["t"] * pl["over_sill"]**2 / 6) + one / pl["t"] / pl["over_sill"]; leg = m(pl["down_y"], sz + 25) / (pl["t"] * pl["down"]**2 / 6) + down / pl["t"] / pl["down"]
    first_bolt = bolts(F)[0][1][0]; arm = edge - first_bolt; side = P["load"]["rail"] * (rail()["ends"][1][0] - py) / (F["stringer_x"][1] - F["stringer_x"][0])
    return dict(edge=edge, seat_all=push / 1e3, seat_one=one / 1e3, pivot_out=one / 1e3, pivot_down=down / 1e3, rail_adds=side / 1e3, plate_over_sill=Y / sill, plate_down=Y / leg, plate_arm=Y / (down * (edge - pl["down_y"] - pl["down"] / 2) / (pl["t"] * pl["lug"][1]**2 / 6)), beam=P["glass"]["break_mpa"] / (down * arm / sec["w"]), cross_bar=Y / (one * abs(F["arm_x"][0] - F["stringer_x"][0]) / box(*F["bar"])["w"]), sinks=down * arm**3 / 3 / P["glass"]["E"] / sec["i"] / .8, **joint(F, down, arm))


def rear(N=4000):
    px, pz = R["pivot"]; deep = pz - R["root"]["pad"][1]; edge = R["first"] + R["go"] + R["deep"] - 50; s = share(R); push = N * (edge - px) / deep; b = bm(R); sec = box(b["b"], b["h"], b["t"]); down = N * s; arm = edge - bolts(R)[0][1][0]
    y = sum(R["stringer_x"]) / 2 + P["load"]["off_middle"]; tube = (y - 340) / 1466; mid = sum(R["bar"]["x"]) / 2; Y = P["steel"]["yield_mpa"]; q = R["rail"]
    return dict(edge=edge, pivot_and_pad=push * s / 1e3, down=down / 1e3, root=Y / (push * s * deep / (R["root"]["t"] * deep**2 / 6)), beam=P["glass"]["break_mpa"] / (down * arm / sec["w"]), bar_twist=N * (edge - mid) / 1e6, crush_tube=Y / (N * tube * (edge - 4793) / box(80, 80, 3.5)["w"]),
                rail_post=P["alu"]["yield_mpa"] / (P["load"]["rail"] * q["high"] / box(*q["post"])["w"]), sinks=down * arm**3 / 3 / P["glass"]["E"] / sec["i"] / .8, **joint(R, down, arm))


def treads_and_rail():
    c = P["cross"]; w = lambda k: box(c[k][0], c[k][0], c[k][1])["w"]; q = rail(); m = P["load"]["rail"] * q["post"] * q["worse"]; g = P["glass"]["break_mpa"]
    return dict(light_tube=g / (P["load"]["person"] * 666 / 4 / w("light")), light_tube_rear=g / (P["load"]["person"] * 540 / 4 / w("light")), rail_on_strong_tubes=g / (m / 2 / w("strong")), front_post=P["alu"]["yield_mpa"] / (m / box(*F["rail"]["post"])["w"]))


def weights():
    g, st, al = (P[k]["kg_m3"] * 1e-9 for k in ("glass", "steel", "alu")); a = lambda q: box(bm(q)["b"], bm(q)["h"], bm(q)["t"])["a"]; tb = lambda k: box(P["cross"][k][0], P["cross"][k][0], P["cross"][k][1])["a"]; tr = lambda q: len(q["tops"]) * q["deep"] * q["wide"] * 1e-6 * P["grating_kg_m2"]; dbl = lambda q: 2 * 4 * 300 * (bm(q)["h"] - 6) * 6 * g; pl = F["plate"]
    f = {"landing and three treads, grating": tr(F), "their cross tubes": (4 * tb("light") + 4 * tb("strong")) * 640 * g, "two beams with doublers and bolts": 2 * length(F) * a(F) * g + dbl(F) + .9, "two steel plates from pivot to seat": 2 * pl["t"] * (270 * pl["over_sill"] + 340 * pl["down"] + pl["lug"][0] * pl["lug"][1]) * st, "cross bar at the seats": 666 * box(*F["bar"])["a"] * st,
         "pivots, cranks, hinge plates on the floor, bolts": 2 * (6 * 80 * 200 * st + 1.0), "handrail: two posts, rail tube, hinged feet with locks, end piece with pin, lifting springs": 2 * (rail()["post"] + 60) * box(*F["rail"]["post"])["a"] * al + 4.1, "two gas springs with mounts on the wall": 2 * 1.4, "catches up and down, contacts, red handle inside with cables": 2.4, "sleeves, pads, lips of the slots, screws": 1.6}
    h = {"two fixed arms on the frame with seats and catches, trailer's figure": 11.2}
    r = {"fixed tread over the bar": 274 * 480 * 1e-6 * P["grating_kg_m2"] + 1.0, "two treads, grating": tr(R), "their cross tubes": 4 * 540 * tb("light") * g, "two beams with doublers and bolts": 2 * length(R) * a(R) * g + dbl(R) + .9, "two steel roots": 2 * R["root"]["t"] * (150 * 210 + 110 * 90) * st, "pivots": .8, "two hooks over the guard bar, trailer's figure": 3.0,
         "fixed handrail post, its foot and rail": 920 * box(*R["rail"]["post"])["a"] * al + 1.6, "folding rail with its strut": 1.5, "catches up and down, contacts, cable": 1.8, "coil springs, push spring, damper": 1.6, "sleeves, pads, screws": .8}
    return f, h, r


def moving(q):
    """Weight that turns, kg."""
    f, _, r = weights(); w, out = (f, ("pivots,", "two gas", "catches", "sleeves")) if q is F else (r, ("fixed", "two hooks", "catches", "coil", "sleeves", "pivots")); return sum(v for k, v in w.items() if not k.startswith(out))


def gravity(q):
    """[(degrees, moment in Nm that wants to bring the flight down)], the middle of weight taken as the middle of the treads, 30 lower; and the arm of a hand at the lowest edge, m."""
    t = treads(q); c = (sum((a[0][0] + a[1][0]) / 2 for a in t) / len(t) - q["pivot"][0], sum(a[0][1] - 30 for a in t) / len(t) - q["pivot"][1]); kg = moving(q)
    return [(a, kg * G * (c[0] * math.cos(math.radians(a)) - c[1] * math.sin(math.radians(a))) / 1e3) for a in (full(q) * i / 14 for i in range(15))], math.dist((q["first"] + (len(t) - 1) * q["go"] + q["deep"], q["tops"][-1]), q["pivot"]) / 1e3


def front_springs():
    """Weakest pair of gas springs with at most hand_n for the hand from -20 to a hot day (0.86, 1, 1.1 of the force) and at least seat_nm left that press the flight on its seats: (force of each, anchor, crank, angle, lengths, hand N, least on the seats Nm)."""
    c = F["spring"]; t, arm = gravity(F); best = None
    for ay in range(c["anchor_y"][0], c["anchor_y"][1] + 1, 30):
        for az in range(c["anchor_z"][0], c["anchor_z"][1] + 1, 30):
            dx, dz = ay - F["pivot"][0], az - F["pivot"][1]
            for r in range(c["radius"][0], c["radius"][1] + 1, 10):
                for a0 in range(-180, 180, 10):
                    pos = [(r * math.cos(math.radians(a0 + a)), r * math.sin(math.radians(a0 + a))) for a, _ in t]; n = [math.hypot(x - dx, z - dz) for x, z in pos]
                    if min(n) < 150 or max(n) > 1.6 * min(n) or min(z for _, z in pos) + F["pivot"][1] < c["pin_low"]: continue
                    lev = [(x * (z - dz) - z * (x - dx)) / k / 1e3 for (x, z), k in zip(pos, n)]; d = sum(v * v for v in lev); f0 = sum(m * v for (_, m), v in zip(t, lev)) / d
                    if f0 <= 0: continue
                    for part in (.8, .85, .9, .95, 1.0):
                        f = f0 * part; hand = max(abs(m - k * f * v) for (_, m), v in zip(t, lev) for k in (.86, 1, 1.1)) / arm; seat = min(t[0][1] - k * f * lev[0] for k in (.86, 1, 1.1)); drop = min(m - 1.1 * f * v for (a, m), v in zip(t, lev) if a <= full(F) - c["drop_from"]) - c["friction_nm"]
                        if hand <= c["hand_n"] and seat >= c["seat_nm"] and drop >= c["drop_nm"] and (best is None or f / 2 < best[0]): best = (f / 2, (ay, az), r, a0, (min(n), max(n)), hand, seat, drop, max(-(t[-1][1] - k * f * lev[-1]) for k in (.86, 1, 1.1)) + c["friction_nm"])
    return best


def road():
    """SAF-08 with 1.5 on top, all of it on one catch: kN across at the catch 1,050 (front) and 600 (rear) over the pivot, the weight's middle at two thirds of that; kN up and down at both pivots together."""
    return {n: dict(one_catch=moving(q) * G * g * 1.5 * 2 / 3 / 1e3, pivots_down=moving(q) * G * 4 * 1.5 / 1e3, pivots_up=moving(q) * G * 2 * 1.5 / 1e3) for n, q, g in (("front", F, .5), ("rear", R, .8))}


def one_spring_dead():
    """Front: the hand's most with one gas spring empty and the other at -20 degrees, N."""
    f, (ay, az), k, a0 = front_springs()[:4]; t, arm = gravity(F); dx, dz = ay - F["pivot"][0], az - F["pivot"][1]; out = []
    for a, m in t: x, z = k * math.cos(math.radians(a0 + a)), k * math.sin(math.radians(a0 + a)); out.append(abs(m - .86 * f * (x * (z - dz) - z * (x - dx)) / math.hypot(x - dx, z - dz) / 1e3) / arm)
    return max(out)


def rear_drop():
    """Coil springs slack at upright: the hand's most, N; the least moment that still brings the flight down once it has turned 10 degrees, friction taken off; and what a push spring must give at the start."""
    t, arm = gravity(R); k = R["spring"]; net = [(a, m - k["torque_nm"] * (1 - a / full(R))) for a, m in t]; return dict(hand=max(m + k["friction_nm"] for _, m in net) / arm, least=min(m for a, m in net if a <= full(R) - 9) - k["friction_nm"], start=net[-1][1] - k["friction_nm"])


def under(N=4000):
    """Front, the form that folds away under the floor: each tread's frame at its root, the links and pins, two people on the lowest edge, share of the worse side; and its weight. First sums."""
    u, st = P["under"], P["steel"]["kg_m3"] * 1e-9; edge = u["inner"][-1] + u["deep"][-1] - 50; one = N * share(F); out = {}; L = u["link"]
    for i, (y, (h, t, long)) in enumerate(zip(u["inner"], u["frame"])):
        m = one * (edge - y - L["spacing"][i] / 2); f = m / L["spacing"][i] + one / 2; out[f"frame_{i + 1}"] = P["steel"]["yield_mpa"] / (m / (t * h**2 / 6)); out[f"link_{i + 1}_kn"] = f / 1e3; out[f"pin_{i + 1}_mpa"] = f / (math.pi * L["pin"]**2 / 4)
    kg = sum(2 * h * t * long * st for h, t, long in u["frame"]) + 12 * (L["b"] * L["t"] * L["long"] * st + .15) + sum(u["deep"]) * F["wide"] * 1e-6 * P["grating_kg_m2"] + sum(u["other_kg"].values()); return dict(edge=edge, **out, weight=kg)


def under_mount(N=4000):
    """Form D: what the worse side plate gets at its outer edge; the links of tread 1 if both catches are lost; and the room between the storm strap and the treads in use, at its flattest and steepest."""
    u = P["under"]; q = u["plate"]; edge = u["inner"][-1] + u["deep"][-1] - 50; out = {}
    for n, off in (("usual", P["load"]["off_middle"]), ("one_edge", q["one_edge"])): s = .5 + off / (q["x"][1] - q["x"][0]); out |= {f"share_{n}": s, f"hook_{n}_kn": N * s * (edge - q["y"]) / (q["hook_z"] - q["heel_z"]) / 1e3, f"down_{n}_kn": N * s / 1e3}
    room = []
    for a in u["strap"]["angles"]:
        t = math.radians(a)
        for y, top, d in zip(u["inner"], u["tops"], u["deep"]):
            for yy, z in ((y, top - 110), (y + d, top - 110)): room.append((z - (u["strap"]["z"] - (yy - u["strap"]["y"]) / math.tan(t))) * math.sin(t) - u["strap"]["d"] / 2)
    return dict(edge=edge, **out, strap_room=min(room))


def report():
    L = []; add = L.append; nums = lambda d: ", ".join(f"{k} {v:.2f}" for k, v in d.items())
    for n, q in (("FRONT", F), ("REAR", R)):
        z = [0] + ([R["fixed_tread"]["top"]] if q is R else []) + q["tops"] + [-P["floor_over_ground"]]; b = folded(q); add(f"{n}: rises {[a - c for a, c in zip(z, z[1:])]}, slope {math.degrees(slope(q)):.1f}, lowest part {lowest(q):.0f} over the ground; folded, turned {full(q):.0f} degrees, {q['out']} {b[0]} to {b[1]} of {q['room'][q['out']]}, z {b[2]} to {b[3]} of {q['room']['z']}")
    r = rail(); e = r["ends"]; add("FRONT turning, room left: " + nums(swing()) + "; across: " + nums(spring_and_rail())); add(f"FRONT handrail from y {e[0][0]:.0f}, z {e[0][1]:.0f} to y {e[1][0]:.0f}, z {e[1][1]:.0f}; post {r['post']:.0f}, worse post takes {r['worse']:.2f}; end piece to the frame {rail_end()[0]:.0f}, leaf passes it by {rail_end()[1]:.0f}; folded to x {r['folded_x']:.0f}, y {r['folded_y']:.0f}, z {r['folded_z'][0]} to {r['folded_z'][1]}")
    for n, fn in (("FRONT", front), ("REAR", rear)):
        for w, N in (("one person, 2 kN", 2000), ("two people, 4 kN", 4000)): add(f"{n} {w}: {nums(fn(N))}")
    add("TREADS AND RAIL: " + nums(treads_and_rail()))
    for n, w in zip(("front", "frame's arms for it", "rear"), weights()): add(f"WEIGHT {n}: {sum(w.values()):.1f} kg"); L.extend(f"  {k}: {v:.1f}" for k, v in w.items())
    for n, q in (("front", F), ("rear", R)): t, arm = gravity(q); add(f"TURNING {n}: {moving(q):.1f} kg, most {max(abs(m) for _, m in t):.0f} Nm, bare hand at the lowest edge {max(abs(m) for _, m in t) / arm:.0f} N, in use {t[0][1]:.0f}, folded {t[-1][1]:.0f} Nm")
    s = front_springs(); add("  front gas springs: " + (f"two of {s[0]:.0f} N, anchors y {s[1][0]}, z {s[1][1]}, crank {s[2]} at {s[3]} degrees, {s[4][0]:.0f} to {s[4][1]:.0f} between pins; hand {s[5]:.0f} N at most from -20 degrees to a hot day, {s[6]:.0f} Nm at least press it on its seats; pushed from inside: {s[8] / (math.dist((F['first'] + 3 * F['go'] + F['deep'], F['tops'][-1]), F['pivot']) / 1e3):.0f} N to start, falls by itself after {F['spring']['drop_from']} degrees with {s[7]:.0f} Nm left at least, friction of 5 taken off" if s else "NONE FOUND")); add("  rear coil springs: " + nums(rear_drop()))
    if s: add(f"  one front spring empty, the other at -20 degrees: hand {one_spring_dead():.0f} N")
    add("UNDER THE FLOOR, front, first sums: " + nums(under()) + "; at the side plates: " + nums(under_mount()))
    for n, d in road().items(): add(f"ROAD {n}: {nums(d)}")
    return "\n".join(L) + "\n"


if __name__ == "__main__": s = report(); (HERE / "results.txt").write_text(s, encoding="utf-8", newline="\n"); print(s)
