# SPDX-License-Identifier: GPL-3.0-or-later
"""How DEC-055 stops the two MG RS230 forward: four legs on the front cross tube push through cradle blocks against the box's front, clear of the plugs. Hand formulas, CALCULATED.
  python sim/floor-pack/forward_stop.py"""
import pack_joints as J
G, L, E = 9.81, 1500, 210000
BATTERY, CRADLE = 95., 14.7                                     # kg each; cradle CALCULATED: 13.6 as drawn by CAD, two cross pieces 1.1
PAD_Z, TUBE_Z, ARMS = 509, 598, (349, 663, 837, 1151)           # middle of the pads and of the tube over the road; legs' middles from one rail web (room y 672, 986, 1160, 1474 less 323)
GUARD, GUARD_Z, BEAMS = 37., 302, (270, 1230)                     # kg and middle of the road guard, all of it on the front legs; side beams' middles
TUBE, LEG = J.second(80, 80, 4), J.second(75, 75, 4)


def moment(loads, x):
    """Bending moment of a beam on two free ends with point loads (place, load), at x."""
    left = sum(p * (L - a) / L for a, p in loads); return left * x - sum(p * max(0, x - a) for a, p in loads)


def sag(loads, x):
    """Bending of the cross tube at x, mm, for loads in N."""
    return sum(p * (L - a if x <= a else a) * (x if x <= a else L - x) / (6 * E * TUBE * L) * (L ** 2 - (L - a if x <= a else a) ** 2 - (x if x <= a else L - x) ** 2) for a, p in loads)


def slope(loads, x): return (sag(loads, x + 1) - sag(loads, x - 1)) / 2


def turn(at): return [(at + 1, .5), (at - 1, -.5)]                # a moment of 1 N mm as a pair of loads


def forward(g, factor=1., missing=1):
    """Shares of strength for a stop of g along the road: batteries, cradles and guard all on the front tube, one leg missing for its neighbour.
    The side beams are welded to the tube, so they take its twist and hold back its bend seen from above; the rails' angles are given none of the twist."""
    a = G * g * factor; box, low = 2 * (BATTERY + CRADLE) * a, GUARD * a; f = box + low; leg = f / 4; am = 76 * 76
    share = [0 if n == missing - 1 else 2 if n == missing else 1 for n in range(4)] if missing else [1] * 4
    loads = [(x, leg * n) for x, n in zip(ARMS, share)]; about_tube = box * (TUBE_Z - PAD_Z) + low * (TUBE_Z - GUARD_Z)      # N mm of twist
    pitch = about_tube * sum(n * (L - BEAMS[0] - x) for x, n in zip(ARMS, share)) / 4 / (L - 2 * BEAMS[0])                    # on the nearer beam
    pitch = max(pitch, about_tube - pitch)                                                                                  # on the harder pressed beam
    k = 3 * E * J.second(80, 40, 4) / 988; k2 = [[slope(turn(c), b) + (b == c) / k for c in BEAMS] for b in BEAMS]; t = [slope(loads, b) for b in BEAMS]
    d = k2[0][0] * k2[1][1] - k2[0][1] * k2[1][0]; plan = max(abs(t[0] * k2[1][1] - k2[0][1] * t[1]), abs(k2[0][0] * t[1] - k2[1][0] * t[0])) / d
    m = max(moment(loads, x) for x in ARMS); tube = ((m * 40 / TUBE) ** 2 + 3 * (pitch / (2 * am * 4)) ** 2) ** .5             # without the beams' help
    pull = f / 2 / 2 / (2 * 120 * 4); up, side = 2 * 4 * 80 ** 3 / 12 + 2 * 40 * 4 * 40 ** 2, 2 * 4 * 40 ** 3 / 12 + 2 * 80 * 4 * 20 ** 2; bare = pitch * 42 / up + plan * 22 / side + pull
    up, side = up + 2 * 80 * 4 * 42 ** 2, side + 2 * 4 * 80 ** 3 / 12; seam, cover = pitch * 42 / up + plan * 22 / side + pull, pitch * 44 / up + plan * 40 / side + pull      # with a plate 80 x 4 over and under the corner
    n = 2 if missing else 1; one, one_low = box / 4 * n, low / 4 * n; strap = (one * (TUBE_Z - PAD_Z) + one_low * (TUBE_Z - GUARD_Z)) / 80
    return {"push of one battery, kN": box / 2000, "pressure on the box, N/mm2": one / 70 / 70, "twist of the tube, kN m": about_tube / 1e6, "twist on one side beam, kN m": pitch / 1e6, "bend from above on one side beam, kN m": plan / 1e6,
            "cross tube": tube / 700, "leg": (one * (558 - PAD_Z) + one_low * (558 - GUARD_Z)) * 37.5 / LEG / 355, "weld of leg to tube": 3 ** .5 * (strap / (75 * 4) + (one + one_low) / (4 * 75 * 4)) / J.WELD,
            "side beam at the front corner": (pitch * 40 / J.second(40, 80, 4) + plan * 20 / J.second(80, 40, 4) + pull) / 700, "weld of side beam to tube, no plates": 2 ** .5 * bare / J.WELD, "the same with two corner plates": 2 ** .5 * seam / J.WELD, "corner plates": cover / 355,
            "tube turns, mm at its edge": pitch * 988 / 3 / E / J.second(40, 80, 4) * 40, "tube bends, mm": max(sag(loads, x) for x in ARMS)}


def old_bolts(pitch, rows=45):
    """Pull in one M10 as share of its strength if the side beam were bolted: two rows, one bolt of a row missing."""
    return pitch / rows / 1000 / J.M10[1]


def strip(load, thick, out=12, aside=48):
    """Rear strip with its foot beside its edge: load in N, foot's middle `out` mm ahead of the strip's middle and `aside` along it. Share of 355."""
    return (load / 75 / thick + load * out * 6 / 75 / thick ** 2 + load * aside * 6 / thick / 75 ** 2) / 355


def plate(thick=6, g=6., lever=57): return BATTERY * G * g / 4 * lever / (75 * thick ** 2 / 6) / 355          # cradle plate, bump of SAF-08 times 1.5; lever 57 in front, 75 behind by the last reader


def feet(g=.8, factor=1.5): return (BATTERY * G * g * factor / 1000) / (3 * 20 / (.2 * 8) * .1)      # share of friction under three of four M8 at 20 Nm, nut factor 0.2, friction 0.1: all ASSUMED


def hertz():
    """Along the road: front tube with its legs beside the rear tube with its crossbar, both batteries, cradles and the guard riding on them."""
    kg = 2 * (BATTERY + CRADLE) + 37; front = 1 / max(sag([(a, .25) for a in ARMS], x) for x in ARMS); twist = 1 / ((TUBE_Z - PAD_Z) ** 2 / 2 * L / 2 / (81000 * 4 * 76 ** 4 * 4 / 304)); front = 1 / (1 / front + 1 / twist)
    rear_tube = 1 / sag([(270, .5), (1230, .5)], 270); c = 480 - 244.5; bar = 1 / (.5 * c ** 2 * (3 * 960 - 4 * c) / 6 / E / J.second(50, 68, 5)); rear = 1 / (1 / rear_tube + 1 / bar)
    f = lambda k: (k * 1000 / kg) ** .5 / 2 / 3.14159; return {"both ends": f(front + rear), "front alone": f(front)}


if __name__ == "__main__":
    for n, v in (("0.8 g times 1.5", forward(.8, 1.5)), ("20 g", forward(20)), ("20 g, no leg missing", forward(20, 1, 0)), ("Hz", hertz())): print(n, {k: round(x, 2) for k, x in v.items()})
    print("bolted corner at 20 g, share of one M10", round(old_bolts(forward(20, 1, 0)["twist on one side beam, kN m"] * 1e6), 2)); print("friction under the feet at 0.8 g times 1.5, one bolt missing", round(feet(), 2)); print("jack 45 kN under the guard, half on the front tube, mm up", round(max(sag([(a, 5625.) for a in ARMS], x) for x in ARMS), 1))
    print("rear strip 8 and 12 mm; half a jack on three", [round(strip(7500, t), 2) for t in (8, 12)], "whole jack on three", [round(strip(15000, t), 2) for t in (8, 12)], "on two", [round(strip(22500, t), 2) for t in (8, 12)], "on one", round(strip(45000, 12), 2)); print("cradle plate, front 6 and rear 8 mm", round(plate(), 2), round(plate(8, 6., 75), 2))
