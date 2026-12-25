# SPDX-License-Identifier: GPL-3.0-or-later
"""Ground anchors, straps, legs and foot pads for the parked house, by hand sums, for the shorter gooseneck and the bumper-pull that was not chosen. CALCULATED from the inputs below; weights and wind factors ASSUMED unless a line says otherwise. kN, m, kg.
Run: python sim/ground-anchors/anchors.py"""
import math
G, RHO, V = 9.81, 1.225, 45.0                     # storm gust of SAF-17, m/s
ROOF, WIDTH, FLOOR, DECK, LEG, RAIL_Z = 3.40, 2.42, .70, 1.62, .75, .55     # heights above the ground, body width, half distance between the legs, height of the strap points
BODIES = {                                        # length of the lower body, length of the raised part, kg likely and at its lightest (likely less 660: no cargo, water, plants, light parts)
    "shorter gooseneck": (4.95, 2.45, 5334, 4420), "bumper-pull, longer tongue": (8.0, 0, 5285, 4225)}      # likely weights of the weight study, branch gate1/weight-gooseneck fddb22e; lightest kept from its lighter count before, to stay on the safe side
WINDS = {"design": (1.5, 1.3), "severe": (2.0, 1.3)}                       # side and roof lift factors. A box standing on the ground is usually given about 1.3 on its sides (codes UNREAD); 1.5 leaves room for the gap under the floor
WORK, ULT = 3150 * 4.448e-3, 4725 * 4.448e-3      # one listed anchor, 24 CFR 3285.402, SOURCED
UNEVEN, FRICTION, ANGLE, TURN = 1.96, .4, 45, 90            # worst strap against the mean with eight a side, from an earlier shell run; feet on dry ground; strap to the ground
SOIL = {"rock or hard pan (class 1)": 4000, "dense sand and gravel (class 2)": 2000, "ordinary (class 3)": 1500, "loose or soft (classes 4A, 4B)": 1000}    # psf allowed, table of 24 CFR 3285.202, SOURCED


def loads(body, wind, v=V, light=True):
    lo, dk, full, empty = BODIES[body]; cs, cl = WINDS[wind]; q = .5 * RHO * v * v / 1e3; a = [(lo * (ROOF - FLOOR), (ROOF + FLOOR) / 2), (dk * (ROOF - DECK), (ROOF + DECK) / 2)]
    side = q * cs * sum(x for x, _ in a); over = q * cs * sum(x * z for x, z in a); lift = q * cl * (lo + dk) * WIDTH; kg = empty if light else full
    return dict(side=side, tip=over + lift * LEG, lift=lift, weight=kg * G / 1e3)


def endwise(body, wind, v=V, f=1.0, w=.9, friction=FRICTION):
    """Wind on the front or rear: push, and the pull it asks of each of the two lengthwise straps at that end."""
    lo, dk, _, empty = BODIES[body]; cs, cl = WINDS[wind]; q = .5 * RHO * v * v / 1e3; push = f * q * cs * WIDTH * (ROOF - FLOOR); lift = f * q * cl * (lo + dk) * WIDTH; t = math.radians(ANGLE); s, c = math.sin(t), math.cos(t) * math.sin(math.radians(TURN))
    return push, max(0, push - friction * max(0, w * empty * G / 1e3 - lift)) / (c + friction * s)      # both straps together, along the strap


def start(body, wind, friction=FRICTION):
    """Gust that starts to tip or slide the unanchored house at its lightest."""
    p = loads(body, wind, 1.); return math.sqrt(p["weight"] * LEG / p["tip"]), math.sqrt(friction * p["weight"] / (p["side"] + friction * p["lift"]))


def anchors(body, wind):
    """Straps on the windward side, one anchor each. Two demands: working load in the storm with nine tenths of the weight, and breaking load at 1.5 times the storm."""
    p = loads(body, wind); t = math.radians(ANGLE); s, c = math.sin(t), math.cos(t); arm = 2 * LEG + RAIL_Z / math.tan(t)      # from the anchor head to the far feet
    pull = lambda f, w: max(0, (f * p["tip"] - w * p["weight"] * LEG) / arm / s, (f * p["side"] - FRICTION * max(0, w * p["weight"] - f * p["lift"])) / (c + FRICTION * s))
    a, b = pull(1, .9), pull(1.5, 1); return dict(p, pull=a, work=a * UNEVEN / WORK, brk=b * UNEVEN / ULT, feet=BODIES[body][2] * G / 1e3 + (p["tip"] - BODIES[body][2] * G / 1e3 * LEG) / arm - p["lift"])


def main():
    print(f"one anchor: {WORK:.1f} kN working, {ULT:.1f} breaking; strap at {ANGLE} degrees")
    for b in BODIES:
        for w in WINDS:
            r = anchors(b, w); t, sl = start(b, w); print(f"{b}, {w}: side {r['side']:.0f} kN, tipping {r['tip']:.0f} kNm, lift {r['lift']:.0f}, lightest weight {r['weight']:.0f}; unanchored it tips from {t:.1f} m/s, slides from {sl:.1f}; straps together {r['pull']:.0f} kN; anchors a side: {r['work']:.1f} on working load, {r['brk']:.1f} on breaking load at 1.5; far feet when full {r['feet']:.0f} kN together")
    print("safety against tipping or sliding, lightest, unanchored, at", *(f"{v:g} m/s: " + " / ".join(f"{min((min(start(b, w)) / v) ** 2 for b in BODIES):.2f}" for w in WINDS) + ";" for v in (13, 15, 17, 18, 20)), "design / severe")
    print("the same on wet ground, friction 0.2, severe:", *(f"{v:g} m/s: {min((min(start(b, 'severe', .2)) / v) ** 2 for b in BODIES):.2f};" for v in (11, 13, 15)))
    for b in BODIES: print(f"wind on the front or rear, 45 m/s, severe, {b}: push {endwise(b, 'severe')[0]:.0f} kN, each of the two lengthwise straps {endwise(b, 'severe')[1] / 2:.1f} kN ({endwise(b, 'severe', friction=.2)[1] / 2:.1f} on wet ground)")
    print("the storm of 45 m/s against leaving at 22 m/s: force", round((45 / 22) ** 2, 1), "times")
    feet = max(anchors(b, w)["feet"] for b in BODIES for w in WINDS)
    for n in (2, 4):
        for soil, psf in SOIL.items(): a = feet / n * 1.16 / (psf * .04788); print(f"far side on {n} feet: worst foot {feet / n * 1.16:.0f} kN; {soil}: pad {1000 * math.sqrt(a):.0f} mm square")


if __name__ == "__main__": main()
