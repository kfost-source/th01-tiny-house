# SPDX-License-Identifier: GPL-3.0-or-later
"""The flight that turns over into the house, for both doors: room lying and on the turn, forces, springs, weight. CALCULATED by hand from ASSUMED sections.
  python sim/quick-steps/turnover.py      writes turnover.txt"""
import importlib.util, math
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parent; T = yaml.safe_load((HERE / "turnover.yaml").read_text(encoding="utf-8")); sp = importlib.util.spec_from_file_location("quick_steps_base", HERE / "steps.py"); B = importlib.util.module_from_spec(sp); sp.loader.exec_module(B); P = B.P; G = 9.81
PV = T["pivot"]


def treads(d):
    out = []
    for i, z in enumerate(T[d]["tops"]):
        t = T[d].get("first_tread_t", T["tread_t"]) if i == 0 else T["tread_t"]; a = T["first"] + i * T["go"]; out.append([(a, z), (a + T["deep"], z), (a, z - t), (a + T["deep"], z - t)])
    return out


def gap(d): q = T[d]["x" if d == "front" else "y"]; return q[1] - q[0]
def between_plates(d): return gap(d) - 40 - T["plate"]["t"]      # middle to middle
def line(d): t = T[d]["tops"]; s = math.atan2((t[0] - t[2]) / 2, T["go"]); return s, (math.cos(s), -math.sin(s)), (math.sin(s), math.cos(s))


def beam(d):
    """Side beam through the middle of the lower two treads' sides, upper end 'start' ahead of the second tread's middle, lower end cut level 20 under the last tread."""
    s, u, n = line(d); m = (T["first"] + T["go"] + T["deep"] / 2, T[d]["tops"][1] - 15); h = P["beam"]["h"] / 2; low = T[d]["tops"][2] - T["tread_t"] - 20; back = T[d]["start"]; out = []
    for k in (-h, h): a = (m[0] + n[0] * k, m[1] + n[1] * k); out += [(a[0] - back * u[0], a[1] - back * u[1]), (a[0] + (low - a[1]) / u[1] * u[0], low)]
    return out


def points(d): return [(y, z) for a, b, z in T[d].get("ribs", []) for y in (a, b)] + [p for t in treads(d) for p in t] + beam(d) + [tuple(p) for p in T[d]["plate"]["outline"]]
def turn(p, a): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); x, z = p[0] - PV[0], p[1] - PV[1]; return PV[0] + x * c - z * s, PV[1] + x * s + z * c


def plate_kg(d): o = T[d]["plate"]["outline"]; return abs(sum(x1 * z2 - x2 * z1 for (x1, z1), (x2, z2) in zip(o, o[1:] + o[:1]))) / 2 * T["plate"]["t"] * T[T["plate"]["of"]]["kg_m3"] * 2e-9


def lying(d):
    """Angle at which the flight comes to rest on the floor, and its room then: (along from, to, z from, to)."""
    a = 120
    while min(turn(p, a + 1)[1] for p in points(d)) >= T["rest_z"]: a += 1
    q = [turn(p, a) for p in points(d)]; return a, [round(f(p[i] for p in q)) for i in (0, 1) for f in (min, max)]


def passing(d):
    """Room on the turn: past the floor's edge (floor 145 thick, corner at the wall face), past the guard bar at the rear, and beside the leaf's push bar with the leaf at its usual 90 degrees."""
    far = math.dist(PV, (0, -145)); r = {"floor": min(math.dist(p, PV) for p in points(d) if p[1] < -60) - far}; q = T[d]; m = q["x" if d == "front" else "y"]; r["one_side"] = m[0] - 20 - T["fix_out"] - q["free"][0]; r["other_side"] = q["free"][1] - m[1] - 20 - T["fix_out"]
    if d == "rear":
        near = 1e9
        o = q["plate"]["outline"]; b = beam(d); shapes = [[(t[0], t[1]), (t[2], t[3]), (t[0], t[2]), (t[1], t[3])] for t in treads(d)] + [[(b[0], b[1]), (b[2], b[3]), (b[0], b[2]), (b[1], b[3])], list(zip(o, o[1:] + o[:1]))]
        shapes += [[((a, -204), (a, z)), ((a, z), (b, z)), ((b, z), (b, -204))] for a, b, z in q.get("ribs", [])]
        for sh in shapes:
            for (x1, z1), (x2, z2) in sh:
                for k in range(41):
                    p = (x1 + (x2 - x1) * k / 40, z1 + (z2 - z1) * k / 40)
                    for a in range(0, 181, 2):
                        y, z = turn(p, a / 2); dx = max(q["bar"]["along"][0] - y, 0, y - q["bar"]["along"][1]); dz = max(q["bar"]["z"][0] - z, 0, z - q["bar"]["z"][1]); near = min(near, math.hypot(dx, dz))
        r["guard_bar"] = near
    return r


def sink(d, one, down, edge):
    """How far the lowest edge goes down because the plate bends, mm; plate cut into five straight pieces, beam and pads not counted."""
    z = T[d]["arm_z"] + 25; p = [tuple(PV), (-150, 40), (-120, -25), (19, -25), (60, -100), (67 if d == "front" else 240, z)]; s = 0
    for (a, b), (c, e) in zip(p, p[1:]):
        y, v = (a + c) / 2, (b + e) / 2; h = T["plate"]["strip"] if e > -60 else T["plate"]["down"]; s += abs(down * (y - PV[0]) - one * (PV[1] - v)) * math.hypot(c - a, e - b) / (T["laminate"]["E"] * T["plate"]["t"] * h**3 / 12) * (edge - y)
    return s


def joint(d): s, u, n = line(d); m = (T["first"] + T["go"] + T["deep"] / 2, T[d]["tops"][1] - 15); return [(m[0] + k * u[0], m[1] + k * u[1]) for k in T[d]["joint"]]


def thin_tread():
    """First rear tread, 8 thick with two ribs, one foot of 2 kN in the middle of it, carried by one rib alone: breaking factor and sink."""
    L = gap("rear") - 40 - 2 * T["plate"]["t"]; a, b, z = T["rear"]["ribs"][0]; t, h = b - a, -204 - z; m = T["laminate"]; return m["break_mpa"] / (2000 * L / 4 / (t * h**2 / 6)), 2000 * L**3 / 48 / m["E"] / (t * h**3 / 12), L


def bolts_inside(d):
    """Least distance of a joint bolt from the plate's outline, mm; negative when outside."""
    o = T[d]["plate"]["outline"]; r = []
    for y, z in joint(d):
        inside = False; near = 1e9
        for (a, b), (c, e) in zip(o, o[1:] + o[:1]):
            if (b > z) != (e > z) and y < (c - a) * (z - b) / (e - b) + a: inside = not inside
            k = max(0, min(1, ((y - a) * (c - a) + (z - b) * (e - b)) / ((c - a)**2 + (e - b)**2))); near = min(near, math.hypot(y - a - k * (c - a), z - b - k * (e - b)))
        r.append(near if inside else -near)
    return min(r)


def forces(d, N=4000):
    """Two people on the lowest edge. The plate's strip over the sill is summed at its own middle, z -25, at both ends; its leg at the arm."""
    q = T[d]; edge = T["first"] + 2 * T["go"] + T["deep"] - 50; s = .5 + P["load"]["off_middle"] / between_plates(d); lever = PV[1] - q["arm_z"]; push = N * (edge - PV[0]) / lever; one, down = push * s, N * s; pl = T["plate"]; Y = T[pl["of"]]["break_mpa"]
    m = lambda y, z: abs(down * (y - PV[0]) - one * (PV[1] - z)); strip = max(m(y, -25) for y in (-120, 10)) / (pl["t"] * pl["strip"]**2 / 6) + one / pl["t"] / pl["strip"]; leg = m(67 if d == "front" else 240, q["arm_z"] + 25) / (pl["t"] * pl["down"]**2 / 6) + down / pl["t"] / pl["down"]
    over = m(150, -100) / (pl["t"] * 100**2 / 6) + one / pl["t"] / 100 if d == "rear" else 0
    sec = B.box(P["beam"]["b"], P["beam"]["h"], P["beam"]["t"]); sl = line(d)[0]; first_bolt = T["first"] + T["go"] + T["deep"] / 2 + T[d]["joint"][1] * math.cos(sl); arm = edge - first_bolt; w = B.box(*P["cross"]["light"][:1] * 2, P["cross"]["light"][1])["w"]; ew = ({"plate_over_bar": Y / over} if over else {}) | dict(edge=edge, pin_bearing=T["laminate"]["break_mpa"] * pl["pin"] * pl["t"] / math.hypot(one, down), pin_tears_out=T["laminate"]["shear_mpa"] * 2 * (pl["strip"] / 2 - pl["pin"] / 2) * pl["t"] / math.hypot(one, down), sink=sink(d, one, down, edge), pedestal_knm=one * (PV[1]) / 1e6, seat_all=push / 1e3, one_side=one / 1e3, pivot_down=down / 1e3, plate_over_sill=Y / strip, plate_down=Y / leg, beam=P["glass"]["break_mpa"] / (down * arm / sec["w"]), tread_tube=P["glass"]["break_mpa"] / (P["load"]["person"] * gap(d) / 4 / w))
    j = B.joint(B.F, down, arm); return ew | dict(bolt_kn=j["bolt_kn"], bearing=j["bearing"], lowest=P["floor_over_ground"] + min(min(z for _, z in points(d)), T[d]["tops"][2] - T["tread_t"] - T["strong_tube"][0]))


def weights(d):
    g, st, al = (P[k]["kg_m3"] * 1e-9 for k in ("glass", "steel", "alu")); a = B.box(40, 80, 6)["a"]; b = beam(d); L = max(math.dist(b[0], b[1]), math.dist(b[2], b[3])); tb = lambda k: B.box(P["cross"][k][0], P["cross"][k][0], P["cross"][k][1])["a"]; pl = T["plate"]
    w = {"three treads": 3 * T["deep"] * T[d]["wide"] * 1e-6 * P["grating_kg_m2"], "their cross tubes": (2 * tb("light") + 4 * B.box(T["strong_tube"][0], T["strong_tube"][0], T["strong_tube"][1])["a"]) * (T[d]["wide"] + 40) * g, "two beams with doublers and bolts": 2 * L * a * g + 2 * 4 * 300 * 74 * 6 * g + .9, "two laminate plates from pivot to seat": plate_kg(d), "cross bar at the seats": gap(d) * B.box(60, 60, 6)["a"] * g,
         "pivots, cranks, pedestals on the floor, bolts": 2 * (6 * 80 * 200 * al + 1.8), "handrail that lifts off": 5.0, "gas springs with dampers, posts, longer bases, covers, lever": 6.3, "four brackets for the lower tubes": 4 * 150 * 90 * 12 * 1850e-9, "catches in use and lying, contacts": 1.8, "covers, skirts, sleeves": 1.1, "pads, sill lips, mat, red bar": 2.8}
    return w


def gravity(d):
    w = weights(d); t = treads(d); mid = (sum((q[0][0] + q[1][0]) / 2 for q in t) / 3, sum(q[0][1] - 30 for q in t) / 3); b = beam(d); o = T[d]["plate"]["outline"]; cr = [(x1 * z2 - x2 * z1, x1 + x2, z1 + z2) for (x1, z1), (x2, z2) in zip(o, o[1:] + o[:1])]; A = sum(k[0] for k in cr) * 3
    at = {"three treads": mid, "their cross tubes": mid, "two beams": (sum(p[0] for p in b) / 4, sum(p[1] for p in b) / 4), "two laminate plates": (sum(k[0] * k[1] for k in cr) / A, sum(k[0] * k[2] for k in cr) / A), "cross bar": (T[d]["plate"]["outline"][9][0] + 20, T[d]["arm_z"])}
    ms = [(v, at[a]) for k, v in w.items() for a in at if k.startswith(a)]; kg = sum(v for v, _ in ms); c = (sum(v * p[0] for v, p in ms) / kg - PV[0], sum(v * p[1] for v, p in ms) / kg - PV[1]); full = lying(d)[0]
    return kg, [(a, kg * G * (c[0] * math.cos(math.radians(a)) - c[1] * math.sin(math.radians(a))) / 1e3) for a in (full * i / 20 for i in range(21))], math.dist((T["first"] + 2 * T["go"] + T["deep"], T[d]["tops"][2]), PV) / 1e3


def springs(d):
    """Weakest pair of PULLING gas springs that helps on both sides of upright: (N each at its shortest, upper eye, crank, angle, lengths, hand N at most from -20 degrees to a hot day, least moment that keeps it in use, least that keeps it lying).
    They stand in the side beams' own strip, inside the circle round the pivot that no beam or tread ever sweeps, so they take no width."""
    c = T["spring"]; _, t, arm = gravity(d); best = None; dx, dz = c["eye"][0] - PV[0], c["eye"][1] - PV[1]; r = c["crank"]; box = lambda p: any(abs(p[0] + (dx - p[0]) * k / 40) < 68 and p[1] + (dz - p[1]) * k / 40 < 35 for k in range(41))      # the pedestal's outer cheek
    for a0 in range(-60, 61, 5):
        pos = [(r * math.cos(math.radians(a0 + a)), r * math.sin(math.radians(a0 + a))) for a, _ in t]; n = [math.hypot(x - dx, z - dz) for x, z in pos]; run = max(n) - min(n)
        if min(n) < run + c["dead"] or min(z for _, z in pos) + PV[1] < 30 or any(box(p) for p in pos): continue
        lev = [(z * (x - dx) - x * (z - dz)) / k / 1e3 * (1 + c["rise"] * (k - min(n)) / run) for (x, z), k in zip(pos, n)]; f0 = sum(m * v for (_, m), v in zip(t, lev)) / sum(v * v for v in lev)
        for part in range(50, 101, 2):
            f = f0 * part / 100; net = [[m - k * f * v for (_, m), v in zip(t, lev)] for k in (.86, 1, 1.1)]; hand = max(abs(m) for e in net for m in e) / arm; use, lie = min(e[0] for e in net), min(-e[-1] for e in net)
            if f0 > 0 and hand <= c["hand_n"] and use >= c["seat_nm"] and lie >= c["lie_nm"] and (best is None or hand < best[5]): best = (f / 2, tuple(c["eye"]), r, a0, (min(n), max(n)), hand, use, lie, max(let_go(t, e) for e in net))
    return best


def let_go(t, net):
    """Hardest landing, J, when the flight is let go anywhere with its springs on: work of the moment left over, toward use and toward lying."""
    w = [(net[i] + net[i + 1]) / 2 * math.radians(t[1][0] - t[0][0]) for i in range(len(net) - 1)]; out = [sum(w[:i]) for i in range(len(w) + 1)]; back = [-sum(w[i:]) for i in range(len(w) + 1)]; return max(out + back)


def sweep(d):
    """Least distance from the pivot to a beam or tread, and to the outside of the spring's eye post, mm."""
    b = beam(d); shapes = [[b[0], b[1], b[3], b[2]]] + [[q[0], q[1], q[3], q[2]] for q in treads(d)]
    return min(math.dist((p[0] + (q[0] - p[0]) * k / 100, p[1] + (q[1] - p[1]) * k / 100), PV) for o in shapes for p, q in zip(o, o[1:] + o[:1]) for k in range(101)), math.dist(T["spring"]["eye"], PV) + 14


def road(d):
    """Lying on the floor, SAF-08 with 1.5 on top, kN on the whole flight; two catches at the foot, one open."""
    w = gravity(d)[0] * G * 1.5 / 1e3; return dict(up=2 * w, forward=.8 * w, sideways=.5 * w, one_catch_up=w)


def report():
    L = []; nums = lambda e: ", ".join(f"{k} {v:.2f}" for k, v in e.items())
    for d in ("front", "rear"):
        a, r = lying(d); z = [0] + T[d]["tops"] + [-P["floor_over_ground"]]; kg, t, arm = gravity(d); L.append(f"{d.upper()}: rises {[i - k for i, k in zip(z, z[1:])]}; lying after {a} degrees, along {r[0]} to {r[1]}, z {r[2]} to {r[3]}; room on the turn: {nums(passing(d))}"); L.append(f"  one person: {nums(forces(d, 2000))}"); L.append(f"  two people: {nums(forces(d))}")
        w = weights(d); L.append(f"  weight {sum(w.values()):.1f} kg: " + ", ".join(f"{k} {v:.1f}" for k, v in w.items())); s = springs(d); L.append(f"  joint bolts {bolts_inside(d):.0f} inside the plate's edge; {gap(d) - 40 - 2 * T['plate']['t']:.0f} free between the plates" + ("; first tread, one foot on one rib: %.1f to breaking, sinks %.1f" % thin_tread()[:2] if d == "rear" else "")); L.append(f"  lying, on the road: {nums(road(d))}"); L.append(f"  turning {kg:.1f} kg, bare hand {max(abs(m) for _, m in t) / arm:.0f} N; " + (f"two gas springs of {s[0]:.0f} N, anchor {s[1]}, crank {s[2]} at {s[3]}, {s[4][0]:.0f} to {s[4][1]:.0f} long: hand {s[5]:.0f} N at most, {s[6]:.0f} Nm hold it in use, {s[7]:.0f} lying; with the lever from outside {s[5] * arm / T['lever'] * 1e3:.0f} N at most" if s else "NO SPRINGS FOUND"))
    return "\n".join(L) + "\n"


if __name__ == "__main__": s = report(); (HERE / "turnover.txt").write_text(s, encoding="utf-8", newline="\n"); print(s)
