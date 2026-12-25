# SPDX-License-Identifier: GPL-3.0-or-later
"""How DEC-055 stops the two MG RS230 forward: four legs on the front cross tube push through cradle blocks against the box's front, clear of the plugs. Hand formulas, CALCULATED.
  python sim/floor-pack/forward_stop.py"""
import joints as J
G, L, E = 9.81, 1500, 210000
BATTERY, CRADLE = 95., 8.                                       # kg each; cradle ESTIMATE, from the frame's bearers, straps and stops
PAD_Z, TUBE_Z, ARMS = 509, 598, (349, 663, 837, 1151)           # middle of the pads and of the tube over the road; legs' middles from one rail web (room y 672, 986, 1160, 1474 less 323)
TUBE, LEG = J.second(80, 80, 4), J.second(75, 75, 4)


def moment(loads, x):
    """Bending moment of a beam on two free ends with point loads (place, load), at x."""
    left = sum(p * (L - a) / L for a, p in loads); return left * x - sum(p * max(0, x - a) for a, p in loads)


def sag(loads, x):
    """Bending of the cross tube at x, mm, for loads in N."""
    return sum(p * (L - a if x <= a else a) * (x if x <= a else L - x) / (6 * E * TUBE * L) * (L ** 2 - (L - a if x <= a else a) ** 2 - (x if x <= a else L - x) ** 2) for a, p in loads)


def forward(g, factor=1.):
    """Shares of strength for a stop of g along the road, both batteries on the front tube alone, one of the four legs missing for its neighbour."""
    f = 2 * (BATTERY + CRADLE) * G * g * factor; leg = f / 4; worst = leg * 2; loads = [(a, leg) for a in ARMS]; m = max(moment(loads, x) for x in ARMS); arm = TUBE_Z - PAD_Z; am = 76 * 76
    twist = f * arm / 2 / (2 * am * 4); tube = ((m * 40 / TUBE) ** 2 + 3 * twist ** 2) ** .5
    weld = worst * arm / 80 / (2 * 75 * 4) + worst / (4 * 75 * 4)
    return {"push of one battery, kN": f / 2000, "pressure on the box, N/mm2": worst / 70 / 70, "cross tube": tube / 700, "leg": worst * (558 - PAD_Z) * 37.5 / LEG / 355, "weld of leg to tube": 3 ** .5 * weld / J.WELD, "tube bends, mm": max(sag(loads, x) for x in ARMS)}


def feet(g=.8, factor=1.5): return (BATTERY * G * g * factor / 1000) / (3 * 20 / (.2 * 8) * .1)      # share of friction under three of four M8 at 20 Nm, nut factor 0.2, friction 0.1: all ASSUMED


def hertz():
    """Along the road: front tube with its legs beside the rear tube with its crossbar, both batteries, cradles and the guard riding on them."""
    kg = 2 * (BATTERY + CRADLE) + 37; front = 1 / max(sag([(a, .25) for a in ARMS], x) for x in ARMS); twist = 1 / ((TUBE_Z - PAD_Z) ** 2 / 2 * L / 2 / (81000 * 4 * 76 ** 4 * 4 / 304)); front = 1 / (1 / front + 1 / twist)
    rear_tube = 1 / sag([(270, .5), (1230, .5)], 270); c = 480 - 244.5; bar = 1 / (.5 * c ** 2 * (3 * 960 - 4 * c) / 6 / E / J.second(50, 68, 4)); rear = 1 / (1 / rear_tube + 1 / bar)
    f = lambda k: (k * 1000 / kg) ** .5 / 2 / 3.14159; return {"both ends": f(front + rear), "front alone": f(front)}


if __name__ == "__main__":
    for n, v in (("0.8 g times 1.5", forward(.8, 1.5)), ("20 g", forward(20)), ("Hz", hertz())): print(n, {k: round(x, 2) for k, x in v.items()})
    print("friction under the feet at 0.8 g times 1.5, one bolt missing", round(feet(), 2)); print("jack 45 kN under the guard, half on the front tube, mm up", round(max(sag([(a, 5625.) for a in ARMS], x) for x in ARMS), 1))
