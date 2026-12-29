# SPDX-License-Identifier: GPL-3.0-or-later
"""The house without ground panels and with folding steps, 117 kg lighter: the same limits as legs.py (own front legs and chocked wheels, factor 1.5) and lived_in.py (six straps, one gone, 1.3), before and after, in steps of 0.1 m/s. CALCULATED, quasi-static.
Run: OMP_NUM_THREADS=1 python sim/ground-anchors/lighter.py          about 2 minutes on 4 cores"""
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import legs as L
import lived_in as I
import stretch as S
EMPTY = S.BODIES[S.B][3]                                                   # 4,420 kg in the older runs
HIGH, MIDDLE = S.K.HIGH, S.K.PLACE[S.B][2]                                 # weight's middle: 1.6 over the ground, 4.69 behind the pin (17% on the front)
NEW_MIDDLE = 5.67 * (1 - .21)                                              # hitch share 21%, branch gate4/quick-to-move


def place(high, x): S.K.HIGH = high; p = list(S.K.PLACE[S.B]); p[2] = x; S.K.PLACE[S.B] = tuple(p)


def one(q):
    name, way, kg, mu, slope, air, high, x = q; place(high, x); S.RHO = 1.225; v = 7. if way == "legs" else 12.
    if way == "legs":
        S.RHO = air; L.C.loads = lambda v, f, sl, d, o, light: (S.own(sl, d, o, kg - EMPTY, True), S.own(0, d, o, kg - EMPTY, True), 0); L.C.rest.__globals__["AT"] = L.FRONT + L.WHEELS
        bad = lambda v: L.stands(L.FRONT + L.WHEELS, v, 1.5, mu, slope, True)
    else: t = {1.317: -5, 1.395: -20}[air]; bad = lambda v: "" if I.holds(6, v, 1.3, mu[0], slope, 190., kg - EMPTY, t, True) else "a strap over 14 kN or a slide over 50 mm"
    why = ""
    while v < 30 and not why: v += .5; why = bad(v)
    v -= .5; why = ""
    while not why: v += .1; why = bad(v)
    return f"{name}: {v - .1:.1f} ({why})"


J = []
for who, kgs in {"two asleep": (5200, 5083), "lived in, lightest": (4615, 4578), "empty": (4420, 4383)}.items():
    for g, mu in {"wet 0.2": (.2, .2), "dry 0.4": (.4, .4)}.items():
        for n, kg in zip(("before", "now"), kgs):
            for w, high, x in (("", HIGH, MIDDLE),) + ((("; weight 20 mm higher, 21% on the front", HIGH + .02, NEW_MIDDLE),) if n == "now" else ()):
                J.append((f"legs and wheels, {who}, {g}, 1 degree, -5 C, {n} {kg} kg{w}", "legs", kg, mu, 1, 1.317, high, x))
                if who != "two asleep": J.append((f"six straps, one gone, {who}, {g}, 1 degree, {'-20' if who == 'empty' else '-5'} C, {n} {kg} kg{w}", "six", kg, mu, 1, 1.395 if who == "empty" else 1.317, high, x))
for who, kg in {"two asleep": 5083, "lived in, lightest": 4578, "empty": 4383, "empty, before": 4420}.items():
    for g, mu in {"wet 0.2": (.2, .2), "dry 0.4": (.4, .4)}.items(): J.append((f"cold: legs and wheels, {who}, {g}, 1 degree, -20 C, {kg} kg", "legs", kg, mu, 1, 1.395, HIGH, MIDDLE))
J.append(("cold: six straps, one gone, lived in, lightest, wet 0.2, 1 degree, -20 C, 4578 kg", "six", 4578, (.2, .2), 1, 1.395, HIGH, MIDDLE))
if __name__ == "__main__":
    import sys
    with ProcessPoolExecutor(4) as p:
        for r in p.map(one, [q for q in sorted(J) if not sys.argv[1:] or q[0].startswith(sys.argv[1])]): print(r, flush=True)
