# SPDX-License-Identifier: GPL-3.0-or-later
"""Six and eight straps at the places that exist, end straps straight out or turned toward the ends: gust up to which 1.5 is kept with all straps and 1.3 with any one gone, legs sliding 50 mm at most, no strap over 14 kN. House empty on four legs, air at -20 C (14% denser than at 15). CALCULATED.
Run: python sim/ground-anchors/turned.py"""
import numpy as np
import one_lost as L
import six_anchors as six
import stretch as S
COLD = 1.395 / 1.225
NEW = [six.strap(4.56, s) for s in (-1, 1)]


def fails(A, v, f, mu, slope, ks):
    """First case that slides more than 50 mm, passes 14 kN, or finds no balance. The slope falls with the wind."""
    for d in range(0, 360, 30):
        for o in (-1, 1):
            for w in [S.wind(v, d, o)] + (list(L.slant(v, 1 if d < 180 else -1, o)) if d in (90, 270) else []):
                F = S.own(slope, d, o, 0, True) + f * COLD * w; u, N, t, s = S.settle(A, F, mu, np.zeros(6), np.full(4, 10.), ks)
                if s.max() > S.SLIDE: return f"slides, wind {d}"
                if t.max() > S.WORK: return f"strap, wind {d}"
    return ""


def limit(A, f, mu, slope, ks):
    v, why = 8., ""
    while v < 30 and not why: v += .5; why = fails(A, v, f, mu, slope, ks)
    return v - .5, why


if __name__ == "__main__":
    for ks in (400, 190):
        for g, mu, sl in (("wet 0.2, 1 degree", .2, 1), ("wet 0.2, 2 degrees", .2, 2), ("wet grass 0.3, 1 degree", .3, 1), ("dry 0.4, 1 degree", .4, 1)):
            for t in (0, 30):
                for n, A in (("six", six.six(t)), ("eight", six.six(t) + NEW)):
                    a = limit(A, 1.5, mu, sl, ks); b = min(limit(A[:i] + A[i + 1:], 1.3, mu, sl, ks) + (i,) for i in range(len(A))); print(f"{ks} kN/m, {g}, ends turned {t}, {n}: all hold {a[0]} ({a[1]}); one gone {b[0]} ({b[1]}, strap {b[2] + 1})", flush=True)
