# SPDX-License-Identifier: GPL-3.0-or-later
"""One night coupled to the truck, no anchors, the four legs cranked down: gust that the shorter gooseneck stands. CALCULATED.
The house is stiff and rests on tyres with springs, on the truck's rear axle through the pin, and on legs; all push only, the pin also pulls up to the weight on the truck's axle; each slips by its own grip. Lean moves the weight. Quasi-static: shaking by gusts is not in it. kN, m.
Run: python sim/ground-anchors/coupled.py"""
import math
import numpy as np
import stretch as S
REAR = 1500 * 9.81e-3                             # weight on the truck's rear axle before the house, ASSUMED
WHEEL, PIN, LEG = (180., 40.), (150., 200.), (20000., 5000.)      # down, sideways kN/m: each house wheel on tyre and spring (trailer study), truck's rear axle ASSUMED, leg ASSUMED
TRUCK = 5.5                                       # half of the truck's side, m2, wind factor 1; its push goes through the rear axle too, ASSUMED, as in sim/night-wind of branch gate4/anchors-or-not
LIVED = 5200                                      # kg with two people asleep, the same study
CRANK = .015                                      # legs pushed this far beyond first touch, ASSUMED
AT = [((x, 1.01 * s, 0.), *WHEEL, "tyre") for x in (5.22, 6.12) for s in (-1, 1)] + [((0., 0., 1.05), *PIN, "pin")]; LEGS = [((x, .75 * s, 0.), *LEG, "leg") for x in (2.345, 6.90) for s in (-1, 1)]


def rest(F, mu, legs, u, gap, lean=0.):
    """Balance of the house under F: movement, push on each support, its slip. mu: grip of (leg, tyre)."""
    C = AT + (LEGS if legs else []); z = np.array([S.w6(c[0], c[4] if len(c) > 4 else (0, 0, 1.)) for c in C]); h = [np.array([S.w6(p, (1., 0, 0)), S.w6(p, (0, 1., 0))]) for p, *_ in C]; kz, kt = np.array([c[1] for c in C]), np.array([c[2] for c in C]); g = np.array([gap if c[3] == "leg" else 0. for c in C]); low = np.array([-REAR if c[3] == "pin" else 0. for c in C]); m = np.array([mu[0] if c[3] == "leg" else mu[1] for c in C]); add = -low
    P0 = np.diag([0, 0, 0, lean, lean, 0.]); N = np.maximum(kz * (-(z @ u) - g), low)
    for _ in range(80):
        for _ in range(60):
            N1 = kz * (-(z @ u) - g); on = N1 > low; push = np.where(on, N1, low); r = F + z.T @ push; J = z.T @ (np.where(on, kz, 0)[:, None] * z) + 1e-3 * np.eye(6) - P0
            r = r - 1e-3 * u + P0 @ u
            for q, k, n, mm, a in zip(h, kt, N, m, add):
                s = q @ u; d = np.linalg.norm(s); lim = mm * max(n + a, 0); t = k if d * k < lim or d == 0 else lim / d; r = r - t * q.T @ s; J = J + t * q.T @ q
            if np.linalg.norm(r) < 1e-5: break
            d = np.linalg.solve(J, r); big = abs(d).max(); u = u + d * min(1, .05 / big if big > 0 else 1)
        if abs(push - N).max() < 1e-3: break
        N = .5 * N + .5 * push
    left = np.linalg.norm(r)            # kN and kNm out of balance: above .1 there is no resting place
    return (u if left < .1 else np.full(6, np.nan)), push, np.array([np.linalg.norm(q @ u) for q in h]), [c[3] for c in C]


def loads(v, f, slope, deg, off, light):
    kg = 0 if light else LIVED - S.BODIES[S.B][2]; q = .5 * S.RHO * v * v / 1e3
    return S.own(slope, deg, off, kg, light), S.own(0, deg, off, kg, light), f * (S.wind(v, deg, off) + S.w6((0, 0, 1.05), (0, q * TRUCK * math.sin(math.radians(deg)), 0)))


def stands(v, f, mu, slope, legs, light, soft=LEG, out=None):
    """What gives way at f times the force of a gust v, or nothing."""
    for deg in range(0, 360, 30):
        for off in (-1, 1):
            W, G, Q = loads(v, f, slope, deg, off, light); lean = -G[2] * S.K.HIGH
            u0 = rest(G, (9., 9.), False, np.zeros(6), 0)[0]; gap = -np.mean([S.w6(p, (0, 0, 1.)) @ u0 for p, *_ in LEGS]) - CRANK
            u, N, s, n = rest(W + Q, mu, legs, u0, gap, lean)
            if out is not None: out.append((max((x for x, k in zip(N, n) if k == "leg"), default=0), max((min(x * b, c * y) for x, y, k, (*_, c, _w) in zip(N, s, n, AT + LEGS) if k == "leg" for b in (mu[0],)), default=0), min(mu[1] * (REAR + N[4]), PIN[1] * s[4])))
            if not np.all(np.isfinite(u)) or abs(u[3]) > .1 or abs(u[4]) > .1: return f"tips, wind from {deg}"
            if max(x for x, k in zip(s, n) if k == ("leg" if legs else "tyre")) > (.05 if legs else .15): return f"slides, wind from {deg}"
    return ""


def gust(mu, slope, legs=True, light=False, part=1.5):          # legs=False: the ball and the wheels carry everything
    v, why = 4., ""
    while v < 40 and not why: v += .5; why = stands(v, part, mu, slope, legs, light)          # upward in steps: the first gust that fails counts
    return v - .5, why


PLACES = {"dry hard ground, grip 0.5": (.5, .5), "0.4: dry ground, or wet asphalt and gravel": (.4, .4), "wet grass, 0.3": (.3, .3), "wet clay, 0.2": (.2, .2), "ice, 0.1": (.1, .1)}
if __name__ == "__main__":
    q = lambda *a, **k: "{0:.1f} ({1})".format(*gust(*a, **k))
    for n, mu in PLACES.items():
        for sl in (0, 1, 4): print(f"{n}, {sl} degrees, two people asleep: 1.5 kept up to {q(mu, sl)} m/s on legs, {q(mu, sl, legs=False)} on wheels and ball only; empty, on legs {q(mu, sl, light=True)}; starts to move {q(mu, sl, part=1.)}", flush=True)
    for v in (11, 15, 22):
        o = []; [stands(v, 1., mu, 1, True, False, out=o) for mu in ((.5, .5), (.3, .3))]; print(f"{v} m/s, 1 degree, hardest: {max(a for a, *_ in o):.1f} kN down on one leg, {max(b for _, b, _ in o):.1f} sideways, {max(c for *_, c in o):.1f} sideways at the hitch")
