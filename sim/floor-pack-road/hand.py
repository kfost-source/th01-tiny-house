# SPDX-License-Identifier: GPL-3.0-or-later
"""Hand sums for a battery pack hung between the trailer's rails: what the road, weather and a crash do to it.
  python sim/floor-pack-road/hand.py      writes hand.txt.  CALCULATED from the ASSUMED and SOURCED inputs in loads.yaml"""
import math
from pathlib import Path
import yaml

HERE = Path(__file__).resolve().parent
L = yaml.safe_load((HERE / "loads.yaml").read_text(encoding="utf-8"))
G = 9.81


def hitch(x_pack, x_axle):
    """Share of the house on the hitch after the pack moves from the known place, axles at x_axle (mm behind the pin)."""
    h = L["house"]; cg = h["axle_ref"] * (1 - h["hitch_ref"]) + h["pack_kg"] * (x_pack - h["pack_x_ref"]) / h["kg"]
    return 1 - cg / x_axle


def crest(x, z, a, b):
    """Sharpest change of slope, degrees, that a point x at height z clears between wheels at a and b (sharp crest, sum of both slopes)."""
    return math.degrees(z * (b - a) / ((x - a) * (b - x)))


def brl_steel(energy, d):
    """Steel thickness in mm that a hard punch of d mm just goes through (BRL formula: T^1.5 = 0.5 m v2 / 17400 K2 D^1.5, inches and ft lb)."""
    return 25.4 * (energy * 0.7376 / (17400 * (d / 25.4) ** 1.5)) ** (2 / 3)


def dent(energy, t, flow, R, r):
    """Dent in mm of a clamped round plate pushed in the middle, plastic membrane only: E = pi s t w2 / ln(R/r)."""
    return 1000 * math.sqrt(energy * math.log(R / r) / (math.pi * flow * 1e6 * t / 1000))


def both(m, v_kmh):
    """Energy lost when a car of m kg meets the standing, free house, J."""
    M = L["house"]["kg"]; return 0.5 * m * M / (m + M) * (v_kmh / 3.6) ** 2


def soak(k, d, eps=0.9, hot=343, cold=313, air=323, h=10):
    """Heat into the underside, W/m2: bare, and behind d m of foam plus a radiation shield."""
    bare = eps * 5.67e-8 * (hot ** 4 - cold ** 4) + h * (air - cold); return bare, ((hot + air) / 2 - cold) / (d / k + 0.2)


def rows():
    h, p, r, w = L["house"], L["pack"], L["road"], L["water"]; out = []; add = lambda *a: out.append(" ".join(str(q) for q in a))
    v = r["speed_kmh"] / 3.6; W = h["kg"] * G / 1000
    add("PLACE AND HITCH SHARE (asked 18.8 to 20.5%)")
    for n, q in L["places"].items():
        s = [f"axles {a}: {100 * hitch(sum(q['x']) / 2, a):.1f}%" for a in (5400, 5450, 5500, 5670)]; add(f"  {n}, x {q['x'][0]} to {q['x'][1]}:", ", ".join(s))
    add("GROUND"); u = p["guard_bottom"]
    for n, q in L["places"].items():
        A = q["axles"]; pts = [x for lo, hi in q.get("spans", [q["x"]]) for x in range(lo, hi + 1, 50)] + [q["x"][1]]; best = []
        for x in pts:
            if x < A - 450: best.append((crest(x, u, 0, A - 450), x))
            elif x > A + 450: best.append((math.degrees(math.atan(u / (x - A - 450))), x))
        m = min(best); add(f"  {n}: slope change cleared up to {m[0]:.0f} deg, worst at x {m[1]}; the part between the wheels only meets what fits between them")
    add(f"  behind the last wheel the body's own rear edge clears {math.degrees(math.atan(395 / (h['rear'] - 6120))):.0f} deg")
    low = u - r["flat_drop"] - r["bump"]; add(f"  guard {u} mm; one tyre flat and wheel up on its stop: {low} mm, against a curb of {r['curb']} mm")
    add(f"  whole house {W:.1f} kN; one wheel {W * 0.81 / 4:.1f}, one side's two wheels {W * 0.81 / 2:.1f} kN: the misplaced jack")
    add("THINGS HIT AT", r["speed_kmh"], "km/h")
    for n, (m, d, share) in r["things"].items():
        E = 0.5 * m * v * v * share; add(f"  {n}: {E:.0f} J, goes through {brl_steel(E, d):.1f} mm of mild steel")
    add(f"  Chinese underside test {r['test_J']} J, 30 mm ball: through {brl_steel(r['test_J'], 30):.1f} mm; dent in 3 mm steel {dent(r['test_J'], 3, 600, 100, 15):.0f} mm, in 5 mm aluminium {dent(r['test_J'], 5, 270, 100, 15):.0f} mm")
    k = 60e9 * 45e-6 / 6; add(f"  anchor test rope 10 mm, 6 m, at 11 kN: {11000 ** 2 / 2 / k:.0f} J stored")
    add("CRASH, car or truck into the standing house; half the work in the striker (ASSUMED)")
    for m, s in ((2000, "car"), (3500, "pickup")):
        for c in (15, 30, 50): add(f"  {s} at {c} km/h: {both(m, c) / 2000:.0f} kJ into the house; over {p['side_gap']} mm that needs {both(m, c) / 2 / p['side_gap']:.0f} kN on average")
    Z = 2 * 11.9 * 102 ** 2 / 4 + 281 * 7.4 ** 2 / 4; add(f"  rail sideways between cross tubes {p['tube_gap']} mm apart: gives way plastically at about {8 * Z * 240 / p['tube_gap'] / 1000:.0f} kN; EU push test asks 100")
    m = p["kg_one"]; add(f"MOUNTS, one half of {m} kg:")
    for n, g in L["mount_g"].items(): add(f"  {n} {g} g: {m * g * G / 1000:.1f} kN, on {p['bolts'] - 1} of {p['bolts']} bolts {m * g * G / 1000 / (p['bolts'] - 1):.1f} kN each")
    kz = m * (2 * math.pi * p["f_min"]) ** 2 / p["bolts"] / 1e6; add(f"  first own frequency at least {p['f_min']} Hz: each of {p['bolts']} mounts at least {kz:.2f} kN/mm; a softer rubber mount sits in the wheel hop band")
    add("WATER"); dT = w["hot"] - w["cold"]; add(f"  sealed case cooled from {w['hot']} to {w['cold']} C in water: {101.3 * dT / (273 + w['hot']):.1f} kPa of suction, plus {9.81 * w['flood']:.1f} kPa at {w['flood']} m over the seal = {w['lid_m2'] * (101.3 * dT / (273 + w['hot']) + 9.81 * w['flood']):.1f} kN on a lid of {w['lid_m2']} m2")
    lit = w["free_l"] * w["day_K"] / 293; add(f"  breathing {w['free_l']} l of free air at {w['day_K']} K a day: {lit:.1f} l in and out, at most {lit * 15 * 365 / 1000:.0f} g of water a year")
    add("HEAT AND FROST"); b, i = soak(0.03, 0.025); add(f"  hot road 70 C, air 50 C: {b:.0f} W/m2 bare, {i:.0f} with shield and 25 mm foam; {b * 1.0 * 3600 / (2 * m * 1000):.1f} and {i * 3600 / (2 * m * 1000):.2f} K an hour in the whole pack")
    add(f"  -20 C outside, 8 C inside, {p['skin_m2']} m2: {p['skin_m2'] * 28 / (0.025 / 0.03 + 0.2):.0f} W with 25 mm, {p['skin_m2'] * 28 / (0.045 / 0.03 + 0.2):.0f} W with 45 mm")
    q = L["hang"]; d, bb, t = q["tube"]; Iy = (bb * d ** 3 - (bb - 2 * t) * (d - 2 * t) ** 3) / 12; Iz = (d * bb ** 3 - (d - 2 * t) * (bb - 2 * t) ** 3) / 12; F = q["jack_kN"] * 1000; Mv, Mh = F / q["tubes"] * q["span"] / 4, F * q["slide"] / q["tubes"] * q["span"] / 4
    sv, sh = Mv * d / 2 / Iy, Mh * bb / 2 / Iz; add("GUARD'S OWN HOLD"); add(f"  house on the guard, {q['jack_kN']} kN in the middle, two tubes: {sv:.0f} N/mm2 upright, {sh:.0f} more when it slides at friction {q['slide']}: safety on yield {q['fy'] / sv:.2f} standing, {q['fy'] / (sv + sh):.2f} sliding")
    add(f"  sliding pull {F * q['slide'] / 1000:.0f} kN on {q['bolts'] - 1} of {q['bolts']} bolts: {F * q['slide'] / 1000 / (q['bolts'] - 1):.1f} kN each")
    D, w1, sy = q["pipe"]; add(f"  a straight gas pipe {D} x {w1} mm pushes with about {6 * sy * w1 * math.sqrt(D * w1) / 1000:.0f} kN before it folds")
    return out


if __name__ == "__main__":
    t = "\n".join(rows()) + "\n"; (HERE / "hand.txt").write_text(t, encoding="utf-8"); print(t)
