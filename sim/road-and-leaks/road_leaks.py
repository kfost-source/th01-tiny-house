#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Virtual tests IT-51 to IT-54: things coming loose, a burst tyre, a cracked drinking tank, a water heater that sticks on.

    python sim/road-and-leaks/road_leaks.py --write     # writes results.txt

Hand sums. Inputs and limits: checks.yaml.
"""
import csv
import math
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
D = yaml.safe_load((HERE / "checks.yaml").read_text(encoding="utf-8"))
LIM = D["limits"]
G = 9.81
BLOCKS = list(csv.DictReader((ROOT / D["loose"]["sizes"]).open(encoding="utf-8")))


def word(ok):
    return "PASSES" if ok else "FAILS"


# ---------------------------------------------------------------- IT-51
def tips(height, depth, g):
    """Balance point at half height: does it fall over when only its weight holds it?"""
    return g * height > depth


def bolts(kg, strong):
    """Bolts one fixing needs when it holds the thing alone: the worst of the four pushes, each 1.5 times."""
    b = D["loose"]["bolt"]; g = D["loose"]["g"]; k = LIM["IT-51"]["factor"] * kg * G
    return math.ceil(max(k * max(g["up"], g["down"]) / b["pull"][strong], k * max(g["forward"], g["side"]) / b["shear"][strong]) - 1e-9)


def bolts_together(kg, strong):
    """The same if up, forward and sideways come at once and pull and shear add up in the bolt."""
    b = D["loose"]["bolt"]; g = D["loose"]["g"]; k = LIM["IT-51"]["factor"] * kg * G
    return math.ceil(k * g["up"] / b["pull"][strong] + k * math.hypot(g["forward"], g["side"]) / b["shear"][strong] - 1e-9)


def rows_apart(name, kg):
    """Hung on a wall, one fixing left: how far apart, m, its upper and lower bolts must sit so that two upper bolts are enough."""
    b = by_name(name); deep = (float(b["y1"]) - float(b["y0"])) / 1000
    return LIM["IT-51"]["factor"] * D["loose"]["g"]["down"] * kg * G * deep / 2 / (2 * D["loose"]["bolt"]["pull"][1])


def loose():
    c = D["loose"]; rows = []
    for r in BLOCKS:
        kg = (float(r["kg"] or 0) or c["uncounted"].get(r["block"], 0)) + c["aboard"].get(r["block"], 0)
        if kg <= c["least"] or r["block"].startswith(tuple(c["skip"])):
            continue
        s = {a: (float(r[a + "1"]) - float(r[a + "0"])) / 1000 for a in "xyz"}
        rows.append({"name": r["block"], "kg": kg, "falls": tips(s["z"], s["x"], c["g"]["forward"]) or tips(s["z"], s["y"], c["g"]["side"]), "weak": bolts(kg, 0), "good": bolts(kg, 1), "both": bolts_together(kg, 1), "outside": float(r["z0"]) < 0})
    return sorted(rows, key=lambda r: -r["kg"])


def by_name(name):
    return next(r for r in BLOCKS if r["block"] == name)


# ---------------------------------------------------------------- IT-52
def burst(share, stiff, drag, carries):
    """The dragging wheel turns the house about the pin; the three good tyres push back at a small angle. How far the rear wall moves out, m, at the peak of the swing."""
    b = D["burst"]; each = b["mass"] * (1 - share) * G / 4
    pull = drag * carries * each; angle = pull * b["wheel_y"] / b["axles"] / (stiff * b["left"] * each)
    return angle * b["swing"] * b["rear"]


def pushed(wind, curve_g):
    """Three good tyres against a steady side wind and a curve: how far the rear wall stands out, m, softest tyres and least weight on the wheels."""
    b = D["burst"]; s = b["side"]; on = b["mass"] * (1 - min(b["hitch_share"])) * G; stiff = min(b["grip_per_load"]) * on * b["left"] / 4
    share = min(1, math.degrees(math.atan2(wind, b["speed"])) / s["full_at"]); force = s["air"] / 2 * (b["speed"] ** 2 + wind ** 2) * s["area"] * s["full"] * share
    return (force * s["centre"] / b["axles"] + curve_g * on) / stiff * b["rear"]


def lane():
    b = D["burst"]; room = LIM["IT-52"]["lane"] / 2 - b["half_width"] - b["off_centre"]
    out = {n: max(burst(s, k, d, c) for s in b["hitch_share"] for k in b["grip_per_load"] for c in b["carries"]) for n, d in b["drag"].items()}
    twice = 2 * b["mass"] * (1 - min(b["hitch_share"])) / 4
    return room, out, {n: twice / r for n, r in b["rating_kg"].items()}


# ---------------------------------------------------------------- IT-53
def tank():
    """Length, width, height of the underside, m, and the area inside, m2."""
    r = by_name(D["flood"]["tank"]["block"]); s = [float(r[k]) / 1000 for k in ("x0", "x1", "y0", "y1", "z0")]
    return s[1] - s[0], s[3] - s[2], s[4], D["flood"]["tank"]["area"]


def flood(drain, dt=0.02):
    """Tank empties into the pan, the pan through its drain. Highest water in the pan, m, and the time until the sensor is wet, s."""
    f = D["flood"]; a = tank()[3]; pan = f["pan"]["area"]
    hole, out = (math.pi * d * d / 4 for d in (f["hole"], drain)); h, p, t, top, wet = f["tank"]["litres"] / 1000 / a, 0.0, 0.0, 0.0, None
    while (h > 1e-4 or p > 1e-3) and t < 3600:
        if h - p < 1e-3 and drain == 0:                                       # nothing runs out: tank and tray stand level
            break
        q = min(f["cd"] * hole * math.sqrt(2 * G * max(h - p, 0)), h * a / dt); e = min(f["drain_cd"] * out * math.sqrt(2 * G * max(p, 0)), p * pan / dt + q)
        h -= q * dt / a; p = max(0.0, p + (q - e) * dt / pan); t += dt; top = max(top, p)
        if wet is None and p >= f["sensor"]:
            wet = t
    return top, wet, t


def jet():
    """A hole in the side: how far the water flies before it is down at the pan, m, worst height of the hole."""
    _, _, under, area = tank(); full = D["flood"]["tank"]["litres"] / 1000 / area
    return max(2 * math.sqrt((full - z) * (z + under)) for z in (full * i / 100 for i in range(100)))


def on_the_floor():
    """All 200 L on the floor and no way out: how deep, m, level and with the house off level towards one end or one side. Then what stands lower than that."""
    f = D["flood"]; L, W, v = f["house"]["length"], f["house"]["width"], f["tank"]["litres"] / 1000
    low = [r for r in BLOCKS if 0 <= float(r["z0"]) < 50 and not r["block"].startswith(("bath wall", "stair wall"))]
    free = L * W - sum((float(r["x1"]) - float(r["x0"])) * (float(r["y1"]) - float(r["y0"])) / 1e6 for r in low if float(r["x0"]) >= 0)
    depth = {"level, only the free floor": v / free, "off level towards an end": math.sqrt(2 * v * f["tilt"] / W), "off level towards a side": math.sqrt(2 * v * f["tilt"] / L), "off level towards a corner": (6 * v * f["tilt"] ** 2) ** (1 / 3)}
    top = max(depth.values()) * 1000; wet, dry, under = [], [], []
    for n in f["electric"]:
        z = float(by_name(n)["z0"]); (under if z < 0 else wet if z < top else dry).append(f"{n} ({z:.0f})")
    return depth, wet, dry, under


# ---------------------------------------------------------------- IT-54
def density(c):
    """Water, kg/m3, Kell 1975."""
    return (999.83952 + 16.945176 * c - 7.9870401e-3 * c ** 2 - 46.170461e-6 * c ** 3 + 105.56302e-9 * c ** 4 - 280.54253e-12 * c ** 5) / (1 + 16.87985e-3 * c)


def pressure(vessel, hot, air_c=None, charge=None):
    """Bar above air after heating with every tap shut."""
    h = D["heater"]; grow = h["litres"] * (density(h["cold"]) / density(hot) - 1); air = vessel * ((h["precharge"] if charge is None else charge) + 1.013) / (h["start"] + 1.013); warm = 1 if air_c is None else (273 + air_c) / (273 + h["cold"])
    return (h["start"] + 1.013) * air * warm / (air - grow) - 1.013 if grow < air else math.inf


def dead_parts(trouble, dead):
    """The first thing that still takes the heat away when these parts are dead; None if nothing does."""
    return next((k for k in D["heater"]["stops"][trouble] if k not in dead), None)


def stuck():
    h = D["heater"]; heat = h["litres"] * 4186 / h["watts"]
    return {"to_cutout": heat * (h["cutout"] - h["hold"]) / 60, "to_boil": heat * (100 - h["hold"]) / 60, "steam": h["watts"] / 2.257e6 * 3600, "dry_h": h["litres"] * 0.958 * 2.257e6 / h["watts"] / 3600, "valve": h["valve_watts"] / h["watts"]}


def report():
    say = ["Virtual tests IT-51 to IT-54. HAND SUMS, CALCULATED from ASSUMED and SOURCED inputs in checks.yaml. Nothing measured, no product chosen."]
    every = loose(); rows = [x for x in every if not x["outside"]]; out = [x["name"] for x in every if x["outside"]]; n = LIM["IT-51"]["points"]; bad = [r for r in rows if r["good"] > n]; weak = [r for r in rows if r["good"] <= n < r["weak"]]
    say.append(f"IT-51 things coming loose: {len(rows)} things over 2 kg, one of two fixings open, 1.5 times the load, {n} bolts at most to a fixing, one push at a time. No fixing is drawn: these are the least numbers, without leverage")
    say += [f"  {r['name']}, {r['kg']:g} kg: {r['good']} bolts to each fixing in good inserts, {r['weak']} in weak ones, {r['both']} good ones if all pushes come at once{'; falls over if held only at the floor' if r['falls'] else ''}" for r in rows]
    say.append(f"  too heavy even for good inserts: {', '.join(r['name'] for r in bad) or 'none'}  {word(not bad)}")
    say.append(f"  only with good inserts: {', '.join(r['name'] for r in weak) or 'none'}  {word(not weak)} with weak ones")
    say.append(f"  too many if all pushes come at once: {', '.join(r['name'] for r in rows if r['both'] > n) or 'none'}")
    for k in D["loose"]["hung"]:
        kg = next(r["kg"] for r in rows if r["name"] == k); say.append(f"  hangs on a wall, {k}: upper and lower bolts of each fixing at least {rows_apart(k, kg)*1000:.0f} mm apart")
    say.append(f"  hang under or outside the house, from metal and not from the foam panel, NOT TESTED here: {', '.join(out)}")
    say.append(f"  need both fixings high up: {', '.join(r['name'] for r in rows if r['falls'])}")
    for k, kg in D["loose"]["full"].items():
        kg += float(by_name(k)["kg"]); say.append(f"  towed full by mistake, {k}, {kg:g} kg: {bolts(kg, 1)} bolts in good inserts, {bolts(kg, 0)} in weak ones  {word(bolts(kg, 1) <= n)}")
    room, out, load = lane()
    say.append(f"IT-52 one burst tyre at {D['burst']['speed']*3.6:.0f} km/h; {room*1000:.0f} mm to the lane's edge")
    say += [f"  {k}: rear wall swings out {v*1000:.0f} mm  {word(v <= room)}" for k, v in out.items()]
    for w, v in D["burst"]["wind"].items():
        for c in (0, D["burst"]["curve_g"]):
            if v or c:
                say.append(f"  {w}, {'curve' if c else 'straight'}: " + ", ".join(f"{k} {(x + pushed(v, c))*1000:.0f} mm {word(x + pushed(v, c) <= room)}" for k, x in out.items()))
    say.append("  the driver holds the truck in its lane in all of these. NOT TESTED: the truck itself, cab warning, wheel nuts, stability control")
    say.append("  not in the limit: the good tyre on that side then carries " + ", ".join(f"{v:.2f} times its rating ({k})" for k, v in load.items()))
    f = D["flood"]; L = tank()[0]; low = f["tilt"] * (L + 2 * f["pan"]["beyond"]); rim = f["pan"]["rim"]
    say.append(f"IT-53 cracked tank, 200 L through 25 mm, second run with the stepped tray. Sides {rim*1000:.0f} mm; {low*1000:.0f} mm of it lost when the house stands 3% off level")
    for d in f["drain"]:
        top, wet, t = flood(d); name = f"drain {d*1000:.0f} mm inside" if d else "drain blocked"
        say.append(f"  {name}: water stands {top*1000:.0f} mm high  level {word(top <= rim)}, off level {word(top + low <= rim)}; a sensor at each end, the first wet after {wet:.0f} s {word(wet <= LIM['IT-53']['alarm_s'])}; " + (f"empty after {t/60:.0f} min" if d else "200 L stay in tank and tray"))
    say.append(f"  hole in the side: the jet would fly {jet()*1000:.0f} mm; the tray's side stands {f['pan']['beyond']*1000:.0f} mm away and {rim*1000:.0f} mm high, the water in the tank {200 / 1000 / f['tank']['area']*1000:.0f}  {word(rim >= 0.2 / f['tank']['area'])}")
    say.append("  the 55 mm are a least figure: friction in the narrow gap is left out. NOT SHOWN: splash, pipe openings in the tray's side, relay and sounder of the alarm, where the drain comes out under the house. The battery box where interior/cad_blocks.csv still has it lies partly under the tank and is not kept dry  FAILS; that place is withdrawn, no other is settled")
    depth, wet, dry, under = on_the_floor(); say.append("  a burst pipe outside the tray, if 200 L end on the floor: " + ", ".join(f"{k} {v*1000:.0f} mm" for k, v in depth.items()))
    say.append(f"  the two places the rule names: power bay, {float(by_name('power bay')['z0']):.0f} mm up  {word(any(x.startswith('power bay') for x in dry))}")
    say.append(f"  other blocks with electrical parts whose underside (mm) is lower than the water; the height of their sockets and pumps is not drawn: {', '.join(wet)}. Higher: {', '.join(dry)}. Under the floor: {', '.join(under)}")
    h = D["heater"]; s = stuck(); lim = LIM["IT-54"]
    say.append("IT-54 water heater, as the plumbing design has it")
    for v in h["vessel"]:
        a, b = pressure(v, h["hot"]), pressure(v, h["cutout"]); say.append(f"  heater's own vessel {v} L{' (drawn)' if v == 5 else ''}: {a:.1f} bar from 8 to 65 C  {word(a <= lim['bar'])}; {b:.1f} bar at the cut-out's {h['cutout']} C, the 4 bar valve {'opens' if b > 4 else 'stays shut'}")
    say.append("  5 L vessel, its air warmed by the heater: " + ", ".join(f"to {c} C {pressure(5, h['hot'], c):.1f} bar {word(pressure(5, h['hot'], c) <= lim['bar'])}" for c in h["vessel_air"]) + f"; charge lost {pressure(5, h['hot'], None, h['lost_charge']):.1f} bar {word(pressure(5, h['hot'], None, h['lost_charge']) <= lim['bar'])}. 8 L, air at 65 C: {pressure(8, h['hot'], 65):.1f} bar {word(pressure(8, h['hot'], 65) <= lim['bar'])}")
    say.append(f"  probe stuck: 65 to {h['cutout']} C in {s['to_cutout']:.0f} min, then the own cut-out  {word(h['cutout'] <= h['limit_cutout'])}. If nothing stops it: 100 C after {s['to_boil']:.0f} min, {s['steam']:.1f} kg of steam an hour, dry {s['dry_h']:.1f} h later")
    for k, stops in h["stops"].items():
        one = [d for d in stops if dead_parts(k, {d}) is None]
        say.append(f"  {k}: {len(stops)} {'part sees' if len(stops) == 1 else 'parts see'} it, by the design's intent; with any one dead " + (f"nothing stops the heat  {word(False)}" if one else f"another still acts  {word(True)}, if they share no contact and no supply"))
    say.append("  half full, house valve shut: only LS-103 surely sees it, because LS-104 sits at the element, which may still be under water  NOT SHOWN")
    say.append(f"  temperature valve, 99 C and water at {lim['boil_c']} C or less with everything else stuck: NOT SHOWN, no valve chosen; it must carry {h['watts']} W or more. The heater's own valve opens at 6 bar, not 4")
    return "\n".join(say) + "\n"


if __name__ == "__main__":
    text = report()
    if "--write" in sys.argv:
        (HERE / "results.txt").write_text(text, encoding="utf-8", newline="\n")
    print(text, end="")
