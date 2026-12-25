# SPDX-License-Identifier: GPL-3.0-or-later
"""A night without the truck, two people asleep: gust that the shorter gooseneck stands on its legs, without anchors, with two or four straps, and the pull its six straps see. CALCULATED. Supports as in coupled.py; quasi-static.
Run: python sim/ground-anchors/legs.py"""
import math
import numpy as np
import coupled as C
import six_anchors as six
import stretch as S
FRONT, REARJ = [((2.345, .75 * s, 0.), *C.LEG, "leg") for s in (-1, 1)], [((6.90, .75 * s, 0.), *C.LEG, "leg") for s in (-1, 1)]; WHEELS = [a for a in C.AT if a[3] == "tyre"]
strap = lambda x, s, turn=0., ks=190.: (six.strap(x, s, turn)[0], ks, 0., "strap", six.strap(x, s, turn)[1])
WAYS = {"front legs and wheels": (FRONT + WHEELS, 0.), "front legs and wheels, 2 front straps": (FRONT + WHEELS + [strap(2.345, s) for s in (-1, 1)], 0.)}


def stands(sup, v, f, mu, slope, light=False, cap=14.):
    C.AT = sup
    for deg in range(0, 360, 30):
        for off in (-1, 1):
            W, G, _ = C.loads(v, f, slope, deg, off, light); u, N, s, n = C.rest(W + f * S.wind(v, deg, off), mu, False, C.rest(G, (9., 9.), False, np.zeros(6), 0)[0], 0., -G[2] * S.K.HIGH)
            if not np.all(np.isfinite(u)) or max(abs(u[3]), abs(u[4])) > .1: return f"tips, wind {deg}"
            q = [(x, p[0][0]) for x, p in zip(s, sup) if p[3] != "strap"]; m = max(q)
            if m[0] > .05: return f"{'front' if m[1] < 3 else 'rear'} slides, wind {deg}"
            if max([x for x, k in zip(N, n) if k == "strap"], default=0) > cap: return f"strap over {cap:g} kN"
    return ""


def gust(sup, mu, slope, light=False, part=1.5):
    v, why = 4., ""
    while v < 30 and not why: v += .5; why = stands(sup, v, part, mu, slope, light)
    return f"{v - .5:.1f} ({why})"


if __name__ == "__main__":
    for n, (sup, _) in WAYS.items():
        for g, mu in {"rough pads on dry asphalt, legs 0.7, tyres 0.6": (.7, .6), "dry asphalt or gravel 0.5": (.5, .5), "firm dry lawn 0.4": (.4, .4), "ribbed pads on dry lawn, legs 0.58, tyres 0.4": (.58, .4), "ribbed pads on wet lawn, tyres 0.17": (.58, .17), "wet grass 0.3": (.3, .3), "wet clay 0.2": (.2, .2)}.items(): print(f"{n}; {g}: 1.5 kept up to, level {gust(sup, mu, 0)}, 1 degree {gust(sup, mu, 1)}, empty and 1 degree {gust(sup, mu, 1, True)}", flush=True)
