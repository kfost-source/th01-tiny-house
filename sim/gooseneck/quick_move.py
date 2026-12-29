# SPDX-License-Identifier: GPL-3.0-or-later
"""Trailer's part of the design that leaves in about 1 1/2 hours: arms and hooks for the two new steps, guard bar in a crash with them on it, chains, legs, hubs. HAND SUMS from ASSUMED sections.
Run with the toolset loaded: python sim/gooseneck/quick_move.py [prop]     writes quick_move.txt; prop also solves the frame parked on its legs"""
import sys
from math import cos, dist, exp, pi, radians, sin, sqrt
from pathlib import Path
import yaml
import guard_and_clamps as GC
HERE = Path(__file__).resolve().parent; Q = yaml.safe_load((HERE / "quick_move.yaml").read_text(encoding="utf-8")); g = 9.81
box = lambda s, t: (s ** 4 - (s - 2 * t) ** 4) / 6 / s


def front(share=None, more=0.):
    """Side plates for treads under the floor: everything hangs out from the rail's web."""
    q = Q["steps"]["front"]; p, f, w, fl = q["plate"], q["foot"], q["web"], q["flange"]; M = q["people"] * (share or q["worse_side"]) * (q["edge_y"] - q["web_y"]) / 1e3 + more; bolt = M * 1e6 / f["rows"] / 2; a, b = fl["from"]
    web = lambda d: .8 * 2 * bolt * w["lever"] / (w["wide"] * (w["t"] ** 2 + d * d) / 6); r = [("front: side plate at its weld", M * 1e6 / (p["t"] * p["high"][0] ** 2 / 6), p["beside_weld"]), ("front: foot plate between plate and bolt", bolt * f["bolt_from_rib"] / (f["works"] * f["t"] ** 2 / 6), p["beside_weld"]), ("front: rail's web with a doubler", web(w["doubler"]), w["yield"]), ("front: rail's flanges, bent sideways by the twist", M * 1e6 / fl["apart"] * a * b / (a + b) / (fl["t"] * fl["b"] ** 2 / 6), w["yield"])]
    each = p["t"] * sum(p["high"]) / 2 * (p["out"] - q["web_y"] - f["t"]) * 2.7e-6 + f["wide"] * f["high"] * f["t"] * 2.7e-6 + q["small_kg"]; return r, 2 * each + q["cross_tube_kg"] + 300 * 280 * w["doubler"] * 2.7e-6, M, bolt / 1e3, web(0)


def rear():
    q = Q["steps"]["rear"]; b, c, h = GC.G["bar"], GC.G["crush"], q["hook"]; T = q["twist_kNm"] * 1e6; Am = (b["along"] - b["wall"]) * (b["high"] - b["wall"]); F = q["couple_kNm"] * 1e3 / (h["pivot"][1] - h["pad_z"]); arm = T + 2 * q["down"] * 1e3 * 178
    roll = F * (h["pivot"][1] - h["contact_z"]) - q["down"] * (7444 - h["pivot"][0]); at = (h["toe"] + h["bar_radius"]) / 2; toe = roll / (72 - at); W = lambda d: h["plates"] * h["t"] * d * d / 6
    r = [("rear: guard bar, twist", 3 ** .5 * T / 2 / Am / b["wall"], b["yield"]), ("rear: one crush tube takes all of the twist and the load down", arm / box(c["side"], c["wall"]), c["yield"]), ("rear: arm plate 12 x 100 at the rail's end, all on one arm", arm / (12 * 100 ** 2 / 6), 355.),
         ("rear: hook's front leg, held by its toe", (toe * (h["front"] / 2 + at) + F * (635 - h["contact_z"])) * 1e3 / W(h["front"]) + toe * 1e3 / (h["plates"] * h["t"] * h["front"]), 355.), ("rear: hook's toe at its root", toe * 1e3 * at / W(h["toe_high"]), 355.), ("rear: hook over the bar's top", roll * 1e3 / W(h["top"]) + F * 1e3 / (h["plates"] * h["t"] * h["top"]), 355.)]
    bolts = (arm + 2 * q["down"] * 1e3 * (q["lever_to_arm"] - 178)) / (4 * 132) / 1e3 + 2 * q["down"] / 4; steel = h["plates"] * h["t"] * (h["front"] * (h["top"] + 100 + h["toe_high"]) + 72 * h["top"] + 70 * 30 + h["toe"] * h["toe_high"]); return r, F, bolts, 2 * (steel * 7.85e-6 + .5), toe


def crash():
    """Guard bar when the pushing block meets something that stands out behind it. Bending against all of the section yielding."""
    l = GC.G["arms_at"]; L = GC.G["bar"]["length"]; ze, zp = GC.bar(); full = 700 * zp / 1e6; first = 700 * ze / 1e6; y = Q["steps"]["rear"]["y"]; peak = 2 * GC.G["crush"]["peak"]
    even = lambda P, at: P * (l * l / L - (L / 2 - l) ** 2 / L - at * at / L) / 2 / 1000 + P * ((L / 2 - l) ** 2 / L / 2 - (L / 2 - l) ** 2 / L / 2) / 1000
    mid = lambda P: GC.bending(P)[0]; at = lambda P, q: mid(P) - P / L * q * q / 2 / 1000
    def two(P):
        left = sum(P / 2 * (l - q) for q in y) / 2 / l; return max(left * (q + l) - sum(P / 2 * (q - p) for p in y if p < q) for q in y) / 1000
    weld = .8 * full; I = ze * 36; soft = 48 * 210 * I / (2 * l) ** 3; out = []
    for n, stand in (("nothing on the rear face: hooks from the front (proposed)", 0), ("a clip of 6 round the rear face", 6), ("brackets 23 out behind the bar, as first drawn", 23)):
        out.append((n, stand * soft, *[full / (two(min(P, stand * soft)) + mid(P - min(P, stand * soft))) for P in (350, peak)]))
    t = Q["tread_push"]; one = lambda P: P * (l + t["y"]) * (l - t["y"]) / 2 / l / 1000 - P * t["wide"] / 8 / 1000
    lo = 0
    while one(lo) + mid(peak - lo) < full: lo += .5
    return out, lo, (at(peak, min(map(abs, y))), weld, at(350, min(map(abs, y))), full)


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
    k = Q["chains"]["cable"]; (_, a, z), (_, b, w), L = k["eye"], k["anchor"], k["long"]; dz = z - w; return L - chain(k, 0)[0], sqrt(L * L - (a - b) ** 2) - dz, sqrt(L * L - dz * dz - (a - b) ** 2)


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
    f, kf, M, bolt, bare = front(); r, F, slip, kr, toe = rear(); say("NEW STEPS, two people of 2 kN on the lowest edge, worse side"); [row(*q) for q in f + r]
    say(f"  front: {M:.2f} kNm into the rail on the worse side, {bolt:.1f} kN on a bolt; web without a doubler {240 / bare:.2f} times; with all 4 kN on one side the weakest is {min(l_ / s_ for _, s_, l_ in front(1)[0]):.2f}, with a push on the handrail as well as the split {min(l_ / s_ for _, s_, l_ in front(None, Q['steps']['front']['rail_kNm'])[0]):.2f}"); say(f"  rear: hook and pad {F:.1f} kN, toe under the bar {toe:.1f}; worst of four M16 at one arm {slip:.1f} of 22 kN before it slips, {22 / slip:.2f} times")
    say(f"  kg: two side plates with foot, cross tube and one doubler {kf:.1f}, in place of 17.4 for the sleeves, 5.7 for stronger plates and 6.3 for interior's arms; two hooks on the bar {kr:.1f}, in place of interior's 3.1")
    c, tread, w = crash(); say(f"\nGUARD BAR IN THE RULE'S SLOW PUSH, all of the section yielding against the moment, 1.0 asked: at the rule's 350 kN, and at the first peak ASKED of both crush tubes, {2 * GC.G['crush']['peak']} kN. That peak still has to be shown on a press: a plain tube reaches 380 and bends the bar")
    [say(f"  {n}: {a:.2f}; {b:.2f}" + ("" if b >= 1 else "   MISSES AT THE PEAK") + ("" if a >= 1 else "   FAILS THE RULE")) for n, p, a, b in c]; say(f"  a weld across the bar at a bracket: {w[1] / w[2]:.2f}; {w[1] / w[0]:.2f}" + ("" if w[1] >= w[0] else "   MISSES AT THE PEAK"))
    say(f"  fixed tread behind the bar: whatever pushes on it may bring {int(tread)} kN at most to the bar while the tubes are at their peak")
    q = Q["chains"]; say(f"\nCHAINS, truck turns {q['turn']} and tilts {q['tilt']} degrees; mm of chain, and how far the house runs before it is tight. House brakes counted as dead")
    for n, e in q["eyes"].items():
        L, a, b = chain(e); say(f"  {n}: {L:.0f}; forward {a}, back {b}; jerk on both chains without a soft link {jerk(a, 1):.0f} to {jerk(a, 10):.0f} kN, both break at {2 * q['breaks']:.0f}")
    e = next(iter(q["eyes"].values())); L = chain(e)[0]; say(f"  room to lift the coupler off the ball with these chains on: {sqrt(L * L - (e['eye'][1] - e['anchor'][1]) ** 2) - e['eye'][2] + e['anchor'][2]:.0f}, 90 wanted")
    for n, d, m in [(n, d, m) for n in (2, 1) for d in q["nose_drops"] for m in (q["masses"][1], q["loaded_truck"])]: a, st, W = soft(e, n, d, m); say(f"  soft links that give at {q['soft']} kN, {'both chains share' if n == 2 else 'one chain does it all'}, nose {d} lower, truck {m}: house runs {a:.0f} of {q['room']['cab']} to the cab" + ("" if a < q["room"]["cab"] else "   REACHES IT") + f"; link stretches {st:.0f} and takes {W:.1f} kJ")
    a = cable(); say(f"  breakaway cable {q['cable']['long']} long: {a[0]:.0f} loose in the tightest turn, {a[1]:.0f} of lift with it on, 90 wanted, pulls after {a[2]:.0f}")
    h, d = reach(); say(f"\nREACH: person outside the house's edge, shoulder at y {Q['reach']['shoulder']}, hand at y {h[0]}, z {h[1]}: rod of {d:.0f} with its grip")
    F, top, J, s, T = legs(); say(f"\nLEGS: both carry {F:.1f} kN on the ball, {top:.1f} in the lift test; {J:.1f} kJ at the driver, {J / 3.6:.1f} Wh, {s:.0f} s under load at {Q['legs']['driver_W']} W; torque if one leg takes all of it {T:.0f} Nm (screw and gear ASSUMED)")
    k = hubs(); say(f"\nHUBS: one hour after the stop {k[1]:.0%} to {k[0]:.0%} of a hub's extra heat is left: a hub 30 hotter at the stop is {30 * k[1]:.0f} to {30 * k[0]:.0f} hotter then")
    if "prop" in sys.argv:
        say("\nNECK WITHOUT A PROP, SIMULATED with neck_frame.py, house on its four legs alone, rear ones at x 6730, tyres counted as carrying nothing, 210 kg of water; lowest safety on yield in neck, corners, riser and lap, worse of shell helping or not")
        [say(f"  {n}: {s:.1f} times" + ("" if z is None else f"; pin at {z:+.1f} mm; legs that touch {', '.join(f'{v:.1f}' for v in l)} kN")) for n, s, z, l in prop()]
    t = "\n".join(out) + "\n"; print(t)
    if "prop" in sys.argv: (HERE / "quick_move.txt").write_text(t, encoding="utf-8", newline="\n")


if __name__ == "__main__": main()
