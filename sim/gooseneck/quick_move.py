# SPDX-License-Identifier: GPL-3.0-or-later
"""Trailer's part of the design that leaves in about 1 1/2 hours: arms for the steps that turn over into the house, guard bar in a crash, chains, legs, hubs. HAND SUMS from ASSUMED sections.
Run with the toolset loaded: python sim/gooseneck/quick_move.py [prop]     writes quick_move.txt; prop also solves the frame parked on its legs"""
import sys
from math import cos, dist, exp, pi, radians, sin, sqrt
from pathlib import Path
import yaml
import guard_and_clamps as GC
HERE = Path(__file__).resolve().parent; Q = yaml.safe_load((HERE / "quick_move.yaml").read_text(encoding="utf-8")); g = 9.81
Z = lambda b, h, t: (b * h ** 3 - (b - 2 * t) * (h - 2 * t) ** 3) / 6 / h      # of a box, bent up and down


def endless(q, kN_per_MPa):
    """Load at 1 g, kN, that uses up the weld's life in the asked number of lives: random shake, ranges by Rayleigh, two slopes and no damage under the cut-off."""
    n = q["hz"] * q["km"] / q["kmh"] * 3600 * q["lives"]; m1, m2 = q["slopes"]; D = q["kind"] * (2 / 5) ** (1 / m1); cut = D * (5 / 100) ** (1 / m2)
    def damage(V):
        rms = V / kN_per_MPa * q["shake"] * q["more"]; d = 0; step = .01
        for i in range(1, 1000): r = i * step; S = 2 * r * rms; d += 0 if S < cut else n * r * exp(-r * r / 2) * step / (5e6 * (D / S) ** (m1 if S > D else m2))
        return d
    lo, hi = 0., 50.
    for _ in range(40): V = (lo + hi) / 2; lo, hi = (V, hi) if damage(V) < 1 else (lo, V)
    return lo


def front(more=0.):
    """Fixed arm for the flight's pad and shell's strut: push inward, friction at the pad in the worst direction, weight of people on the strut."""
    q = Q["steps"]["front"]; a, p, w, fl = q["arm"], q["plate"], q["web"], q["flange"]; b, h, t = a["wide"], a["high"], a["t"]; free = q["end_y"] - q["web_y"] - p["t"]; N = (q["push"] + more) * 1e3; V = q["strut"] * 1e3; A = b * h - (b - 2 * t) * (h - 2 * t)
    fr = q["friction"] * N * free; at = V * (q["strut_y"] - q["web_y"] - p["t"]); off = N * q["pad_off"]; arm = N / A + max((at + fr) / Z(b, h, t) + off / Z(h, b, t), at / Z(b, h, t) + (fr + off) / Z(h, b, t)); e = (w["clear"] - h - a["gussets"]) / 2; share = p["t"] ** 3 / (p["t"] ** 3 + w["t"] ** 3); M = V * (q["strut_y"] - q["web_y"]); bolt = M / p["rows"] / 2
    plate = (N / 2 * e + fr / w["clear"] * e) * share / (p["wide"] * p["t"] ** 2 / 6) + (bolt + off / p["bolts_apart"] / 2) * p["bolt_from_rib"] / (p["works"] * p["t"] ** 2 / 6); T = N * 275 + M; c, d = fl["from"]; flange = T / fl["apart"] * c * d / (c + d) / (fl["t"] * fl["b"] ** 2 / 6); web = .8 * 2 * bolt * 29.5 / (240 * w["t"] ** 2 / 6)
    r = [("front: arm at its weld", arm, a["beside_weld"]), ("front: plate on the rail's web", plate, a["beside_weld"]), ("front: rail's web beside the bolts, no doubler", web, w["yield"]), ("front: rail's flanges, bent sideways by the twist", flange, w["yield"])]
    kg = 2 * (A * free * 2.7e-6 + p["wide"] * p["high"] * p["t"] * 2.7e-6 + 2 * 8 * a["gussets"] / 2 * 60 * 2.7e-6 + q["small_kg"]); life = endless(q["life"], Z(b, h, t) / (q["strut_y"] - q["web_y"] - p["t"]) / 1e3)
    return r, kg + q["seats_kg"], T / 1e6, life


def rear():
    q = Q["steps"]["rear"]; b, c, m, st = GC.G["bar"], GC.G["crush"], q["member"], q["strap"]; l = GC.G["arms_at"]; 
    def beam(P, l, ys): y1, y2 = ys; R = sum(P * (l + y) for y in ys) / 2 / l; return R, max(R * (l - y2), (2 * P - R) * (l + y1))
    R, M = beam(q["push"], l, q["y"]); S, K = beam(q["strut"], m["half"], q["struts_y"]); T = 2 * q["push"] * q["below_middle"]; Am = (b["along"] - b["wall"]) * (b["high"] - b["wall"]); zz = Z(m["b"], m["d"], m["t"]); up = radians(st["up_from_ground"]); A = m["b"] * m["d"] - (m["b"] - 2 * m["t"]) * (m["d"] - 2 * m["t"])
    r = [("rear: guard bar, bent toward the house and twisted", sqrt((M * 1e3 / GC.bar()[0]) ** 2 + 3 * (T * 1e3 / 2 / Am / b["wall"]) ** 2), b["yield"]), ("rear: last cross-member under the struts", K * 1e3 / zz, m["yield"]), ("rear: the same with a storm strap at its limit", K * 1e3 / zz + st["pull"] * 1e3 * (cos(up) / A + sin(up) * st["aside"] / zz), m["yield"])]
    return r, R, M / 1e3


def crash():
    """Guard bar when the pushing block meets something that stands out behind it. Bending against all of the section yielding."""
    l = GC.G["arms_at"]; L = GC.G["bar"]["length"]; ze, zp = GC.bar(); full = 700 * zp / 1e6; first = 700 * ze / 1e6; y = (-183, 357); peak = 2 * GC.G["crush"]["peak"]
    even = lambda P, at: P * (l * l / L - (L / 2 - l) ** 2 / L - at * at / L) / 2 / 1000 + P * ((L / 2 - l) ** 2 / L / 2 - (L / 2 - l) ** 2 / L / 2) / 1000
    mid = lambda P: GC.bending(P)[0]; at = lambda P, q: mid(P) - P / L * q * q / 2 / 1000
    def two(P):
        left = sum(P / 2 * (l - q) for q in y) / 2 / l; return max(left * (q + l) - sum(P / 2 * (q - p) for p in y if p < q) for q in y) / 1000
    weld = .8 * full; I = ze * 36; soft = 48 * 210 * I / (2 * l) ** 3; out = []
    for n, stand in (("nothing on the rear face, as with form E on the road", 0), ("a cover of 3 on the rear face, counted as hard", 3), ("a clip of 6 round the rear face", 6), ("brackets 23 out behind the bar, first drawing", 23)):
        out.append((n, stand * soft, *[full / (two(min(P, stand * soft)) + mid(P - min(P, stand * soft))) for P in (350, peak)]))
    return out, (at(peak, min(map(abs, y))), weld, at(350, min(map(abs, y))), full)


def turn(p, yaw, pit, rol):
    x, y, z = p; y, z = y * cos(rol) - z * sin(rol), y * sin(rol) + z * cos(rol); x, z = x * cos(pit) + z * sin(pit), -x * sin(pit) + z * cos(pit); return x * cos(yaw) - y * sin(yaw), x * sin(yaw) + y * cos(yaw), z


def chain(e, spare=None, drop=0):
    """Shortest chain that still lets the truck turn and tilt, and how far the house runs forward and back before it is tight, straight behind the truck."""
    c = Q["chains"]; t = c["tilt"]; L = max(dist(turn(e["eye"], *map(radians, (a, b, d))), e["anchor"]) for a in range(-c["turn"], c["turn"] + 1, 5) for b in (-t, 0, t) for d in (-t, 0, t)) + (c["spare"] if spare is None else spare); r = []
    for way in (-1, 1):
        s = 0
        while dist((e["eye"][0] + way * s, e["eye"][1], e["eye"][2] - drop), e["anchor"]) < L: s += 1
        r.append(s)
    return L, *r


def jerk(run, k): f = push(); return f + sqrt(f * f + 2 * k * f * run)


def push(truck=None): m = [Q["chains"]["masses"][0], truck or Q["chains"]["masses"][1]]; return m[0] * m[1] / sum(m) * Q["chains"]["truck_g"] * g / 1e3


def soft(e, n, drop, truck=None):
    """House runs on through the slack, then n chains with soft links pull it up to the truck's speed, their slant changing on the way. Whole run and stretch of a link, mm, and its work, kJ."""
    L, run, _ = chain(e, drop=drop); at = lambda s: dist((-s, e["eye"][1], e["eye"][2] - drop), e["anchor"]); P = push(truck); E = P * run; s = run; W = 0
    while E > 0 and s < 3000: d = at(s + 1) - at(s); E += P - n * Q["chains"]["soft"] * d; W += Q["chains"]["soft"] * d; s += 1
    return s, at(s) - L, W / 1e3


def cable():
    k = Q["chains"]["cable"]; (p, a, z), (o, b, w), L = k["eye"], k["anchor"], k["long"]; dz = z - w; flat = sqrt(L * L - dz * dz - (a - b) ** 2); near = min(abs(p * cos(t) * b - (p * sin(t) + a) * o) / max(dist((p * cos(t), p * sin(t) + a), (o, b)), 1) if t else o for t in (0., pi / 4, pi / 2)); return L - chain(k, 0)[0], sqrt(L * L - (a - b) ** 2 - (p - o) ** 2) - dz, flat + p - o, near


def reach():
    q = Q["reach"]; hand = (q["hand"], q["over_side"]); return hand, dist(hand, q["anchor"]) + q["grip"]


def legs():
    q = Q["legs"]; F = q["hitch_kg"] * g / 1e3; t = q["lift_test"]; top = F + t["mm"] * t["rate"]; J = (F * q["clear_ball"] + (F + t["mm"] * t["rate"] / 2) * t["mm"]) / q["efficiency"]; return F, top, J / 1e3, J / q["driver_W"], top * 1e3 * q["screw"]["lead"] / 1e3 / 2 / pi / q["efficiency"] / q["screw"]["gear"]


def hubs(): q = Q["hubs"]; return [exp(-3600 * w / q["heat_kJ_K"] / 1e3) for w in q["loses_W_K"]]


def prop():
    import neck_frame as N, compare_trailers as K
    K.setup([n for n in K.HOUSE if n[0] == "g"][0]); L = N.Q["legs"]; L["rear"] = 6730; o = []; keep = ("neck", "neck, light", "neck corner", "riser", "riser corner", "lap", "lap corner")
    for who, kg, x in (("four people of 100 at the pin", 400, 0), ("two people of 100 at the pin", 200, 0), ("nobody", 1, 0)):
        L["people"], L["people_x"] = kg, x
        for c, n in (("parked, four people over the pin", "legs level"), ("parked, people, one front leg 20 mm low", "one front leg 20 low")):
            r = [N.run(c, share=.21, shell=s) for s in (True, False)]; o.append((f"{who}, {n}", min(v[1] / v[0] for f, st, *_ in r for k, v in st.items() if k in keep), min(f.u[6 * f.pin + 2] for f, *_ in r), max(r, key=lambda q: max(q[3]))[3]))
    st = N.run("shock 3 g", share=.21, shell=False)[1]; o.append(("for comparison: bump of 3 g on the road", min(st[k][1] / st[k][0] for k in keep), None, None)); return o


def main():
    out = ["HAND SUMS by quick_move.py, CALCULATED from ASSUMED sections. Design stage: tests with real parts come next.", ""]; say = out.append; ask = Q["steps"]["asked"]
    row = lambda n, s, lim: say(f"  {n}: {s:.0f} of {lim:.0f} N/mm2, {lim / s:.2f} times, {ask} asked" + ("" if lim / s >= ask else "   MISSES"))
    f, kf, T, life = front(); r, R, M = rear(); say("NEW STEPS, form E, two people of 2 kN on the lowest edge, worse side"); [row(*q) for q in f]; [row(n + ", with a push on the handrail as well", *q) for n, *q in front(Q["steps"]["front"]["rail_push"])[0][:2]]; [row(*q) for q in r]
    say(f"  front: each arm turns the rail by {T:.2f} kNm, 3.21 with the steps of version 2; three lives of road shake allow {life:.1f} kN on the strut at 1 g, the shell finds {Q['steps']['front']['strut_on_the_road']}"); say(f"  rear: {M:.1f} kNm in the guard bar, at most {R:.1f} kN on a crush tube that is asked to fold at {GC.G['crush']['peak']}")
    say(f"  kg: two arms with interior's pads {kf:.1f}, in place of 17.4 for the sleeves and 5.7 for stronger plates")
    c, w = crash(); say(f"\nGUARD BAR IN THE RULE'S SLOW PUSH, all of the section yielding against the moment, 1.0 asked: at the rule's 350 kN, and at the first peak ASKED of both crush tubes, {2 * GC.G['crush']['peak']} kN. That peak still has to be shown on a press: a plain tube reaches 380 and bends the bar")
    [say(f"  {n}: {a:.2f}; {b:.2f}" + ("" if b >= 1 else "   MISSES AT THE PEAK") + ("" if a >= 1 else "   FAILS THE RULE")) for n, p, a, b in c]; say(f"  a weld across the bar at a bracket: {w[1] / w[2]:.2f}; {w[1] / w[0]:.2f}" + ("" if w[1] >= w[0] else "   MISSES AT THE PEAK"))
    q = Q["chains"]; say(f"\nCHAINS, truck turns {q['turn']} and tilts {q['tilt']} degrees; mm of chain, and how far the house runs before it is tight. House brakes counted as dead")
    for n, e in q["eyes"].items():
        L, a, b = chain(e); say(f"  {n}: {L:.0f}; forward {a}, back {b}; jerk on both chains without a soft link {jerk(a, 1):.0f} to {jerk(a, 10):.0f} kN, both break at {2 * q['breaks']:.0f}")
    e = next(iter(q["eyes"].values())); L = chain(e)[0]; say(f"  room to lift the coupler off the ball with these chains on: {sqrt(L * L - (e['eye'][1] - e['anchor'][1]) ** 2) - e['eye'][2] + e['anchor'][2]:.0f}, 90 wanted")
    for n, d, m in [(n, d, m) for n in (2, 1) for d in q["nose_drops"] for m in (q["masses"][1], q["loaded_truck"])]: a, st, W = soft(e, n, d, m); say(f"  soft links that give at {q['soft']} kN, {'both chains share' if n == 2 else 'one chain does it all'}, nose {d} lower, truck {m}: house runs {a:.0f} of {q['room']['cab']} to the cab" + ("" if a < q["room"]["cab"] else "   REACHES IT") + f"; link stretches {st:.0f} and takes {W:.1f} kJ")
    a = cable(); say(f"  breakaway cable {q['cable']['long']} long: {a[0]:.0f} loose in the tightest turn, {a[1]:.0f} of lift with it on, 90 wanted, pulls after {a[2]:.0f}; its line passes the coupler's middle at {a[3]:.0f} or more, 90 is the tube's corner")
    h, d = reach(); say(f"\nREACH: person outside the house's edge, shoulder at y {Q['reach']['shoulder']}, hand at y {h[0]}, z {h[1]}: rod of {d:.0f} with its grip")
    F, top, J, s, T = legs(); say(f"\nLEGS: both carry {F:.1f} kN on the ball, {top:.1f} in the lift test; {J:.1f} kJ at the driver, {J / 3.6:.1f} Wh, {s:.0f} s under load at {Q['legs']['driver_W']} W; torque if one leg takes all of it {T:.0f} Nm (screw and gear ASSUMED)")
    k = hubs(); say(f"\nHUBS: one hour after the stop {k[1]:.0%} to {k[0]:.0%} of a hub's extra heat is left: a hub 30 hotter at the stop is {30 * k[1]:.0f} to {30 * k[0]:.0f} hotter then")
    if "prop" in sys.argv:
        say("\nNECK WITHOUT A PROP, SIMULATED with neck_frame.py, house on its four legs alone, rear ones at x 6730, tyres counted as carrying nothing, 210 kg of water; lowest safety on yield in neck, corners, riser and lap, worse of shell helping or not")
        [say(f"  {n}: {s:.1f} times" + ("" if z is None else f"; pin at {z:+.1f} mm; legs that touch {', '.join(f'{v:.1f}' for v in l)} kN")) for n, s, z, l in prop()]
    t = "\n".join(out) + "\n"; print(t)
    if "prop" in sys.argv: (HERE / "quick_move.txt").write_text(t, encoding="utf-8", newline="\n")


if __name__ == "__main__": main()
