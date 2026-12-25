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
    q = r["pipe_guard"]; a = lambda z, x, c: math.degrees(math.atan(z / (x - c))); T, C = q["tube"], q["wheel"]; X, Z = q["rear_edge"], q["low"]
    add(f"  gas pipes' guard behind the wheels, {Z} mm, rear edge at room x {X}: slope change cleared {a(Z, X, C):.1f} deg from the wheel, {a(Z, X, T):.1f} counted from the axle tube; wheels pushed up {r['bump']}: {a(Z - r['bump'], X, C):.1f} and {a(Z - r['bump'], X, T):.1f}; rail's tail {a(394, q['tail'], C):.1f} and {a(394, q['tail'], T):.1f}")
    left = Z - math.tan(math.radians(6)) * (X - C); add(f"  at 6 deg, where the neck meets the truck, {left:.0f} mm stay under it, {left - r['bump']:.0f} with the wheels pushed up; over a curb {Z - r['curb']}, {Z - r['curb'] - r['bump']} with the wheels pushed up; one tire flat and at its stop on level road {Z - r['bump'] - r['flat_drop']}")
    b, h2, l = q["skid"]; f = q["scrape_kN"] * 1000; add(f"  one flat bar {b} x {h2} on edge over {l} mm with {q['scrape_kN']} kN in its middle: {f * l / 4 / (b * h2 ** 2 / 6):.0f} N/mm2 of 355, bends {f * l ** 3 / (48 * 210000 * b * h2 ** 3 / 12):.1f} mm; three bars {3 * b * h2 * l * 7.85e-6:.1f} kg")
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
    q = L["hang"]; add("BEAMS, THIRD STATE"); B = q["beam"]; H, W2, t = B["high"], B["wide"], B["t"]
    area = 2 * t * (H + W2 - 2 * t); Zp = (W2 * H * H - (W2 - 2 * t) * (H - 2 * t) ** 2) / 4; I = (W2 * H ** 3 - (W2 - 2 * t) * (H - 2 * t) ** 3) / 12; Iw = (H * W2 ** 3 - (H - 2 * t) * (W2 - 2 * t) ** 3) / 12
    S, P = q["span"], q["jack_kN"] * 1000; kg_beam = area * S * 7.85e-6
    add(f"  one beam {H} x {W2} x {t}: {kg_beam:.1f} kg; a jack of {q['jack_kN']} kN right under its middle bends it with {P * S / 4e6:.1f} kNm, it holds {Zp * B['yield'] / 1e6:.1f} (whole section), at the edge {P * S / 4 / (I / (H / 2)):.0f} of {B['yield']} N/mm2: springs {P * S ** 3 / 48 / B['E'] / I:.0f} mm and the battery goes with it")
    F20 = q["hung_kg"] * 20 * G / 2; add(f"  20 g along the road, one beam alone sideways, no help from the guard sheet: {F20 * (S / 4 - 810 / 8) / (Iw / (W2 / 2)):.0f} of {B['yield']} N/mm2")
    add(f"  pushed end to end by the rail in a side crash it buckles at about {math.pi ** 2 * B['E'] * Iw / S ** 2 / 1000:.0f} kN, toward or away from the battery")
    t4 = 3; zp4 = (W2 * H * H - (W2 - 2 * t4) * (H - 2 * t4) ** 2) / 4; iw4 = (H * W2 ** 3 - (H - 2 * t4) * (W2 - 2 * t4) ** 3) / 12; k4 = 2 * t4 * (H + W2 - 2 * t4) * S * 7.85e-6
    add(f"  thinner beam, {t4} mm: {k4:.1f} kg, holds {zp4 * B['yield'] / 1e6:.1f} kNm, {F20 * (S / 4 - 810 / 8) / (iw4 / (W2 / 2)):.0f} N/mm2 at 20 g: needs ends that help; saves {4 * (kg_beam - k4):.0f} kg")
    y = q["bay"]
    for n, d in y["battery"].items(): add(f"  bay {y['A']} mm long: {n} {d} + 2 x {y['air']} air + 2 x {W2} beam = {d + 2 * y['air'] + 2 * W2}, {y['A'] - d - 2 * y['air'] - 2 * W2} mm left")
    a4 = q["hung_kg"] * G / 4 * 0.125 * 2; add(f"  tube ends hang on steel angles 100 x 50 x 8, 125 mm below the middle of their bolts, one of four missing: along {a4 * 20 / (100 ** 2 * 8 / 6 / 1000):.0f}, across {a4 * 8 / (50 ** 2 * 8 / 6 / 1000):.0f} N/mm2")
    g = q["guard"]; mp = lambda t, deep: g["yield"] * (g["foot"] * t * deep + 2 * (deep - t) * t * deep / 2) / 1e6; add("GUARD, bends for good at, loose ends")
    for t2, deep in ((2, 25),): add(f"  {t2} mm, runners {deep} deep, {g['share']} share: " + ", ".join(f"{4 * g['share'] * mp(t2, deep) / x * 1000:.0f} kN over {x}" for x in (q["guard_span"], 770, 960)) + " mm")
    r2 = q["rim"]; rim = g["yield"] * r2["t"] * r2["deep"] ** 2 / 4 / 1e6; add(f"  free side edge, {q['edge_kN']} kN asked: one runner and the rim {4 * (mp(g['t'], g['deep']) + rim) / q['guard_span'] * 1000:.0f} kN, without rim {4 * mp(g['t'], g['deep']) / q['guard_span'] * 1000:.0f}")
    add("TUBES HIGH, GUARD ON HANGERS"); u = q["high"]; zp = lambda t: (W2 * H * H - (W2 - 2 * t) * (H - 2 * t) ** 2) / 4 * B["yield"] / 1e6; ze = lambda t: (W2 * H ** 3 - (W2 - 2 * t) * (H - 2 * t) ** 3) / 6 / H; kgt = lambda t: 4 * 2 * t * (H + W2 - 2 * t) * S * 7.85e-6
    add(f"  hangers only at the guard's corners: tube {P / 2 * (S - u['guard_wide']) / 2 / ze(u['wall']):.0f} of {B['yield']} N/mm2, but the guard's own edge must carry {P * u['guard_wide'] / 4e6:.1f} kNm across, and it has no beam there")
    for t5 in (u["wall"], 3, u["thicker"]): add(f"  posts along the tube, jack under the middle one, {P * S / 4e6:.1f} kNm: wall {t5} mm holds {zp(t5):.1f}; four tubes {kgt(t5):.1f} kg")
    hl, hb, _, ht = u["hanger"]; pk = 4 * 2 * u["a_tube"] / 2 * 4 * ht * (hb - ht) * hl * 7.85e-6; ih = (hb ** 4 - (hb - 2 * ht) ** 4) / 12; add(f"  {4 * u['a_tube']} posts {hb} x {hb} x {ht}, {hl} long: {pk:.0f} kg; one buckles at about {min(math.pi ** 2 * B['E'] * ih / hl ** 2, 4 * ht * (hb - ht) * 355) / 1000:.0f} kN (yield 355)")
    iw25 = (H * W2 ** 3 - (H - 2 * u['wall']) * (W2 - 2 * u['wall']) ** 3) / 12; add(f"  side push along one tube, wall {u['wall']}: buckles at about {math.pi ** 2 * B['E'] * iw25 / S ** 2 / 1000:.0f} kN; 100 kN on the rail's web over the tube's end {100000 / H / W2:.0f} N/mm2 if the end touches it")
    for t6, dp, pt, sh in ((2, 25, 100, 3), (2, 18, 100, 3), (2.5, 17.5, 80, 4)): add(f"  guard {t6} mm, {dp + t6:g} high in all, runners every {pt}: {4 * sh * mp(t6, dp) / q['guard_span'] * 1000:.0f} kN of 45, about {t6 * 7.85 * (1 + (g['foot'] + 2 * (dp - t6)) / pt - g['slot'][0] * g['slot'][1] / g['slot'][2] / pt):.0f} kg/m2")
    m2 = g["size"][0] * g["size"][1] / 1e6; sl = g["slot"][0] * g["slot"][1] / g["slot"][2] / g["pitch"]; gkg = m2 * g["t"] * 7.85 * (1 + (g["foot"] + 2 * (g["deep"] - g["t"])) / g["pitch"] - sl)
    bay, beside = S * q["guard_span"] / 1e6, (S - g["size"][1]) * q["guard_span"] / 1e6; low = sl * g["size"][1] * q["guard_span"] / 1e6
    add(f"OPEN AREA of one half: beside the guard {beside:.2f} m2, slots {low:.2f}, together {100 * (beside + low) / bay:.0f}% of the underside; over each beam {S * (700 - 41 - B['z'][1]) / 1e6:.2f} m2 toward front and rear")
    Z = 2 * 11.9 * 102 ** 2 / 4 + 281 * 7.4 ** 2 / 4; F = 8 * Z * 240 / 600; J = F * q["hinge_travel"] / 1000
    v = lambda m: 3.6 * math.sqrt(2 * 2 * J * (m + h["kg"]) / (m * h["kg"])); add(f"SIDE CRASH, the rail alone: {F / 1000:.0f} kN over {q['hinge_travel']} mm = {J / 1000:.1f} kJ: car at {v(2000):.0f} km/h, pickup {v(3500):.0f}")
    d = L["side"]; fw, ft, fy2 = d["flange"]; mf = fw ** 2 * ft / 4 * fy2 / 1e6; lo, hi = (8 * mf / (x / 1000) for x in d["span"].values()); add(f"SIDE PUSH BY HEIGHT OF THE TUBES, plastic, flanges only, ends fixed: one flange holds {lo:.0f} kN between tubes {d['span']['tubes']} apart, {hi:.0f} between cross-members {d['span']['cross-members at the top']} apart")
    add(f"  low tubes hold only the lower flange: 100 kN in the middle puts 50 on the upper one, {hi:.0f} is the most: whole rail {2 * hi:.0f} kN, car {v(2000) * math.sqrt(2 * hi * 1000 / F):.0f} km/h; tubes near half height hold both: {F / 1000:.0f} kN, {v(2000):.0f} km/h")
    c, top, tw = 0.6, d["span"]["cross-members at the top"] / 1000, 7.4; up1 = 2 * mf / ((top - c / 2) / 4); web = tw ** 2 / 4 * fy2 / 1e3 / 281 * top * 1000; add(f"  the same with the push spread over a 600 mm plate as in the battery test: upper flange {up1:.0f} kN and {web:.0f} through the bending web, whole rail {2 * (up1 + web):.0f} kN with low tubes; first yield at {2 * 2 * fw ** 2 * ft / 6 * fy2 / 1e6 / ((top - c / 2) / 4):.0f}")
    pin = lambda x: mf / ((x - c / 2) / 4); add(f"  if the flange's ends can turn: {pin(top):.0f} and {web:.0f}, whole rail {2 * (pin(top) + web):.0f} kN; with one strut a half, longest length 0.81 m: {2 * (pin(0.81) + web * 0.81 / top):.0f}")
    add(f"  high tube with an angle 100 x 50 x 6 on each side of its end, as high as the web and tight between the flanges: {100 * 0.735 * 203 * 78 / 281 * 1000 / (2 * 13800):.0f} of 355 N/mm2 at 100 kN, yields at {100 * 355 / (100 * 0.735 * 203 * 78 / 281 * 1000 / (2 * 13800)):.0f}, so the rail's {F / 1000:.0f} count; push at 480 mm rolls the rail with {100 * 0.118:.1f} kNm, two tubes hold {2 * Zp * B['yield'] / 1e6:.0f}")
    cont = 60 * 4 + 2 * 17 * 4; add(f"  low tube's end, only its top 21 mm on the rail: {cont} mm2, holds {cont * fy2 / 1000:.0f} kN at the aluminium's yield; asks 50 with the push at half height, 72 at 480 mm above the road")
    za = 100 ** 2 * 6 / 6 * 1.38; ab = 203 * 78 / 281; one = 1 - (c * 1000 / 4) / 565; add(f"  high tube on the bare web: 51 kN a tube (separate reader), one tube gets up to {100 * one:.0f}: fails. With its steel angle 100 x 50 x 6 fitted tight between both flanges: {100 * one * ab * 1000 / za:.0f} of 355 N/mm2, {100 * 355 / (100 * one * ab * 1000 / za):.0f} kN in all")
    h8 = lambda x: 8 * mf / x; ks = 4 * 3 * 47 * S * 7.85e-6; Is = (50 ** 4 - 44 ** 4) / 12
    add(f"  low tubes and one strut 50 x 50 x 3 a half at the rails' top, {ks:.1f} kg, buckles at {math.pi ** 2 * B['E'] * Is / S ** 2 / 1000:.0f} kN: longest free length 0.81 m, upper flange {h8(0.81):.0f} kN, whole rail {2 * h8(0.81):.0f}, car {v(2000) * math.sqrt(2 * h8(0.81) * 1000 / F):.0f} km/h")
    new = {"four cross beams": 4 * kg_beam, "guard with slots, two of %d x %d mm" % tuple(g["size"]): 2 * gkg, **{k: a[0] * a[1] for k, a in L["kg"]["new"].items()}}; add("WEIGHT, both halves, kg")
    for k, a in new.items(): add(f"  {k}: {a:.1f}")
    n = sum(new.values()); add(f"  together {n:.1f}")
    for k, o in L["kg"]["pack_list"].items(): old = sum(o.values()) - o["total"]; add(f"  {k}: {old:.1f} out of the pack list, {o['total']} becomes {o['total'] - old + n:.0f}")
    p2 = L["parked"]; add("A WHEEL BURNING BESIDE THE STANDING HOUSE (Heskestad's flame height)")
    for k, Q in p2["kW"].items(): f = 0.235 * Q ** 0.4 - 1.02 * p2["across"]; add(f"  {k}, {Q} kW: flame {f:.1f} m, its tip {p2['start_z'] + f - p2['floor_z']:.1f} m over the floor")
    a = L["apron"]; w0, w1 = a["wheels"][0] - a["beside"], a["wheels"][1] + a["beside"]; tip = p2["start_z"] + 0.235 * 450 ** 0.4 - 1.02 * p2["across"] + a["over_tip"]; add("FIRE FIELD ON THE WALL ABOVE THE WHEELS")
    low = (w1 - w0) * (a["sill"] - a["arch"]); sun = (w1 - a["window"][1]) * (tip - a["sill"]); door = (w1 - w0) * (tip - a["sill"]); fl = 2 * (w1 - w0) * a["floor_strip"]; m = a["kg_m2"]; full = m["steel 0.5 mm with battens"] + m["rock wool 25 mm"] + m["foam that goes"]
    add(f"  room x {w0:.2f} to {w1:.2f}; to the sill, one side {low:.1f} m2; up to {tip:.1f} m over the road: beside the window {sun:.1f}, door side {door:.1f}; floor's underside over the wheels, both sides {fl:.1f}")
    for n, q2 in (("first step, both sides to the sill and the floor's underside", 2 * low + fl), ("with the higher fields", 2 * low + fl + sun + door)): add(f"  {n}: {q2:.1f} m2, steel and wool {q2 * full:.0f} kg, swelling coat of 3 mm {q2 * m['swelling coat 3 mm']:.0f} kg")
    sk = a["skin"]; T1 = a["steel_C"] + 273
    def reach(goal, R, C):
        T, t9 = sk["start"], 0
        while T < goal and t9 < 7200:
            T += ((a["steel_C"] - T) / R if R else 0.56 * 5.67e-8 * (T1 ** 4 - (T + 273) ** 4)) / C; t9 += 1
        return t9
    for n, (d9, k9, r9, c9) in {"steel and an air gap": (0, 1, 0, 0), **a["layers"]}.items(): R, C = d9 / 1000 / k9, sk["J_m2K"] + r9 * c9 * d9 / 2000; add(f"  panel at {a['steel_C']} C, {n}: wall skin at 75 C (foam limit) after {reach(75, R, C) / 60:.1f} min, 300 C (may light) after {reach(300, R, C) / 60:.1f}")
    for n, (e0, e1) in a["glass_MJ"].items(): add(f"  glass, {n}: cracks after {e0 * 1000 / a['flame_kW_m2'][1]:.0f} to {e1 * 1000 / a['flame_kW_m2'][0]:.0f} s in full flames")
    add(f"  steel shutter 0.5 mm over the whole garden window: {(a['window'][1] - a['window'][0]) * (a['window'][2] - a['sill']):.1f} m2, {(a['window'][1] - a['window'][0]) * (a['window'][2] - a['sill']) * 4.4 + 4:.0f} kg with rails")
    return out


if __name__ == "__main__":
    t = "\n".join(rows()) + "\n"; (HERE / "hand.txt").write_text(t, encoding="utf-8"); print(t)
