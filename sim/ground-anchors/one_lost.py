# SPDX-License-Identifier: GPL-3.0-or-later
"""Pull on the six straps at the places that exist, all holding and with any one gone, wind square on and at a slant (three quarters of the side push, 15% of the length off the middle; from memory of the code, as branch gate4/front-hold). House on four legs, 1 degree of slope. CALCULATED.
Run: python sim/ground-anchors/one_lost.py"""
import math
import numpy as np
import six_anchors as six
import stretch as S


def slant(v, side, off):
    """Three quarters of the side push 15% of the length off the middle, with three quarters of the end push, and the whole lift."""
    g, S.K.GUST = S.K.GUST, .15; a = S.wind(v, 90 * side, off); S.K.GUST = g; roof = S.wind(v, 0, 0); end = np.zeros(6); q = roof.copy(); q[2] = 0; end[0] = roof[0]; end[4] = roof[0] * (S.ROOF + S.FLOOR - S.K.LOW) / 2
    lift = np.zeros(6); lift[2:5] = a[2], 0, roof[4] - end[4]; push = a - lift; return .75 * push + lift, .75 * push + lift + .75 * end


def cases(v): return [(w, d, o) for d in range(0, 360, 30) for o in (-1, 1) for w in (S.wind(v, d, o),)], [(w, 90 * s, o) for s in (-1, 1) for o in (-1, 1) for w in slant(v, s, o)]


def pulls(straps, v, mu, light, ks, f=1., which=0):
    """Hardest strap pull and largest slip of a leg over the wind cases."""
    T = sl = 0
    for w, d, o in cases(v)[which]:
        kg = 0 if light else 5200 - S.BODIES[S.B][2]; u, N, t, s = S.settle(straps, S.own(1, d, o, kg, light) + f * w, mu, np.zeros(6), np.full(4, 10.), ks); T = max(T, t.max()); sl = max(sl, s.max())
    return T, sl * 1000


if __name__ == "__main__":
    A = six.six(0); say = lambda q: f"{q[0]:.1f} kN / {q[1]:.0f} mm"
    for who, light in (("two people asleep", False), ("empty", True)):
        for g, mu in (("dry 0.4", .4), ("wet grass 0.2", .2)):
            for ks in (400, 190):
                for v in (15, 19.6, 22): print(f"{who}, {g}, {ks} kN/m, {v} m/s: " + "; ".join(f"{n}: square on {say(pulls(A, v, mu, light, ks, f))}, slant {say(pulls(A, v, mu, light, ks, f, 1))}, worst one gone {say(max(pulls(A[:i] + A[i + 1:], v, mu, light, ks, f, w) for i in range(6) for w in (0, 1)))}" for n, f in (("1 x", 1.), ("1.5 x", 1.5))), flush=True)
