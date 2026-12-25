# SPDX-License-Identifier: GPL-3.0-or-later
"""Real gust that the house holds with any one strap gone and 1.3 on the wind force: empty or lived in, wet or dry ground, mild or cold air, six or eight straps straight out, and what each bad condition costs alone. Slide 50 mm at most, 14 kN a strap. CALCULATED, quasi-static.
Lived in, lowest: the empty 4,420 kg with the battery in it, tanks a quarter full 90, water round the roots 25, plants 20, one person 60; ASSUMED from the weight study's list.
Run: python sim/ground-anchors/lived_in.py"""
import math
import sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import one_lost as L
import six_anchors as six
import stretch as S
NEW = [six.strap(4.56, s) for s in (-1, 1)]; AIR = {15: 1.225, -5: 1.317, -20: 1.395}; LIVED = 195.


def holds(n, v, f, mu, slope, ks, kg, t, gone, side=1.):
    A = six.six(0) + (NEW if n == 8 else [])
    for B in ([A[:i] + A[i + 1:] for i in range(len(A))] if gone else [A]):
        for d in range(0, 360, 30):
            for o in (-1, 1):
                for w in [S.wind(v, d, o)] + (list(L.slant(v, 1 if d < 180 else -1, o)) if d in (90, 270) else []):
                    w = w * AIR[t] / 1.225; w = w * np.array([1, side, 1, side, 1, side]); u, N, T, s = S.settle(B, S.own(slope, d, o, kg, True) + f * w, mu, np.zeros(6), np.full(4, 10.), ks)
                    if s.max() > S.SLIDE or T.max() > S.WORK: return False
    return True


def gust(q):
    name, k = q; k = dict(dict(n=6, f=1.3, mu=.2, slope=1, ks=190, kg=0, t=-20, gone=True), **k); v = 12.
    while v < 30 and holds(v=v + .5, **k): v += .5
    return name, v


if __name__ == "__main__":
    J = [(f"{who}, {g}, {t} C, {n} straps", dict(n=n, mu=mu, kg=kg, t=t)) for who, kg in (("empty", 0), ("lived in", LIVED)) for g, mu in (("wet 0.2", .2), ("wet grass 0.3", .3), ("dry 0.4", .4)) for t in (-20, -5) for n in (6, 8)]
    J += [("one thing better, others as the 'empty, wet, -20 C, 6': " + a, b) for a, b in {"nothing": {}, "level": dict(slope=0), "full house, 5,334 kg": dict(kg=914), "no strap gone, 1.5 kept": dict(gone=False, f=1.5), "stiffer anchors, 400 kN/m": dict(ks=400), "side factor 1.5 for 2.0": dict(side=.75), "air at 15 C": dict(t=15)}.items()]
    J += [(f"lived in, anchors shown to be stiffer (400 kN/m) by the test pull, {g}, -5 C, {n} straps", dict(n=n, mu=mu, kg=LIVED, t=-5, ks=400)) for g, mu in (("wet 0.2", .2), ("wet grass 0.3", .3), ("dry 0.4", .4)) for n in (6, 8)]
    if "more" in sys.argv: J = J[-6:]
    with ProcessPoolExecutor(5) as p:
        for name, v in p.map(gust, J): print(f"{name}: {v}", flush=True)
