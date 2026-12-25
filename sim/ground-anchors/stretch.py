# SPDX-License-Identifier: GPL-3.0-or-later
"""How many times the wind force the empty shorter gooseneck takes before the first strap reaches its limit, a foot slides more than 50 mm or the house tips. CALCULATED.
The house is stiff. Straps stretch and only pull, feet are springs that only push and slip by friction. So the load goes where stiffness sends it; hold.py finds the best sharing instead. Weight and slope count once, only the wind grows. kN, m.
Run: python sim/ground-anchors/stretch.py"""
import math
import sys
import numpy as np
import hold as K
from anchors import BODIES, DECK, FLOOR, G, RAIL_Z, RHO, ROOF, ULT, WIDTH, WINDS, WORK
B = "shorter gooseneck"; KS, KZ, KT, SLIDE = 400., 20000., 5000., .05      # kN/m: strap with its anchor in the soil (24 CFR 3285.402 lets a listed anchor's head move 50 to 75 mm at 21 kN, so 280 to 420), foot down, foot sideways before it slips; m. ASSUMED
r2 = math.sqrt(.5); ENDS, MID = (2.35, 6.95), 4.65
side = lambda xs: [((x, .75 * s, RAIL_Z), (0, s * r2, -r2)) for x in xs for s in (-1, 1)]
along = [((x, .75 * s, RAIL_Z), (d * r2, 0, -r2)) for x, d in zip(ENDS, (-1, 1)) for s in (-1, 1)]
def corner(turn): t = math.radians(turn); return [((x, .75 * s, RAIL_Z), (d * r2 * math.sin(t), s * r2 * math.cos(t), -r2)) for x, d in zip(ENDS, (-1, 1)) for s in (-1, 1)]      # turn: degrees from straight out toward the end


EIGHT = side(K.PLACE[B][5]) + along
SETS = {"none": [], "4, one at each corner": corner(30), "6, corners and middles": corner(30) + side((MID,)), "6, three a side": side((ENDS[0], MID, ENDS[1])), "10, three a side, two at each end": side((ENDS[0], MID, ENDS[1])) + along}
GROUND = {"dry, level": (.4, 0), "dry, 4 degree slope": (.4, 4), "wet, level": (.2, 0), "wet, 4 degree slope": (.2, 4), "ice (0.1), level": (.1, 0), "ice (0.1), 2 degree slope": (.1, 2)}


def w6(p, f): return np.concatenate([f, np.cross(p, f)])


def wind(v, deg, off, sev="severe"):
    lo, up, *_ = K.PLACE[B]; cs, cl = WINDS[sev]; q = .5 * RHO * v * v / 1e3; L = lo[1] - up[0]; u = (math.cos(math.radians(deg)), math.sin(math.radians(deg)), 0); low = FLOOR - K.LOW
    A = [((lo[1] - lo[0]) * (ROOF - low), sum(lo) / 2, (ROOF + low) / 2), ((up[1] - up[0]) * (ROOF - DECK), sum(up) / 2, (ROOF + DECK) / 2)]
    return sum(w6((x + off * K.GUST * L, 0, z), (0, q * cs * a * u[1], 0)) for a, x, z in A) + w6((0, 0, (ROOF + low) / 2), (q * cs * WIDTH * (ROOF - low) * u[0], 0, 0)) + w6(((lo[1] + up[0]) / 2, 0, ROOF), (0, 0, q * cl * WIDTH * L))


def own(slope, deg, off, kg=0, light=True):
    W = (BODIES[B][3 if light else 2] + kg) * G / 1e3; t = math.radians(slope); u = np.array([math.cos(math.radians(deg)), math.sin(math.radians(deg)), 0]); return w6((K.PLACE[B][2], off * K.OFF, K.HIGH), W * (math.sin(t) * u - np.array([0, 0, math.cos(t)])))


FEET = [(x, y, 0.) for x in K.PLACE[B][3] for y in (-.75, .75)]


def settle(S, F, mu, u, N, ks=KS):
    """Place where stretch, squeeze and slip hold the load F, starting from u."""
    a = np.array([-w6(p, d) for p, d in S]).reshape(-1, 6); fz = np.array([w6(p, (0, 0, 1.)) for p in FEET]); fx = np.array([[w6(p, (1., 0, 0)), w6(p, (0, 1., 0))] for p in FEET])
    def en(u, N):
        e = np.maximum(a @ u, 0); c = np.maximum(-fz @ u, 0); s = np.linalg.norm(fx @ u, axis=1); lim = mu * N; st = s < lim / KT; return .5 * ks * (e ** 2).sum() + .5 * KZ * (c ** 2).sum() + np.where(st, .5 * KT * s ** 2, lim * s - lim ** 2 / 2 / KT).sum() + .5 * (u @ u) - F @ u
    for _ in range(60):
        for _ in range(40):
            e = np.maximum(a @ u, 0); on = e > 0; cz = np.maximum(-fz @ u, 0); down = cz > 0; g = ks * a.T @ e - KZ * fz.T @ cz + u - F; H = ks * a[on].T @ a[on] + KZ * fz[down].T @ fz[down] + np.eye(6)
            for f, n in zip(fx, N):
                s = f @ u; m = np.linalg.norm(s); lim = mu * n
                if m < lim / KT or m == 0: g = g + KT * f.T @ s; H = H + KT * f.T @ f
                else: g = g + lim * f.T @ s / m; H = H + lim / m * f.T @ (np.eye(2) - np.outer(s, s) / m ** 2) @ f
            if np.linalg.norm(g) < 1e-6: break
            d = -np.linalg.solve(H, g); t = 1.; e0 = en(u, N)
            while en(u + t * d, N) > e0 + 1e-4 * t * (g @ d) and t > 1e-7: t /= 2
            u = u + t * d
        new = KZ * np.maximum(-fz @ u, 0)
        if abs(new - N).max() < 1e-3: break
        N = .5 * N + .5 * new
    return u, N, ks * np.maximum(a @ u, 0), np.linalg.norm(fx @ u, axis=1)


def factor(S, v, mu, slope, cap=ULT, kg=0, step=30, ks=KS, light=True, top=8.):
    """Lowest over wind directions and offsets: (factor, direction, what gave way)."""
    worst = (top, 0, "nothing")
    for deg in range(0, 360, step):
        for off in (-1, 1):
            P, O = wind(v, deg, off), own(slope, deg, off, kg, light); u0, N0 = np.zeros(6), np.full(4, 10.)
            def ok(f):
                u, N, T, s = settle(S, O + f * P, mu, u0.copy(), N0, ks); why = "strap" if len(T) and T.max() > cap else "slides" if s.max() > SLIDE else "tips" if abs(u[2:5] @ np.array([1, .75, 0])) > .1 or abs(u[3]) > .1 else ""; return why
            if not ok(worst[0]): continue
            lo, hi, why = 0., worst[0], ok(worst[0])
            while hi - lo > .02:
                f = (lo + hi) / 2; w = ok(f); lo, hi, why = (lo, f, w) if w else (f, hi, why)
            worst = (lo, deg, why)
    return worst


def lost(S, *a, **k): return min(factor(S[:i] + S[i + 1:], *a, **k) for i in range(len(S)))


def pull(S, v, mu, slope, f=1.):
    """Hardest pull on one strap at f times the wind force."""
    return max(settle(S, own(slope, d, o) + f * wind(v, d, o), mu, np.zeros(6), np.full(4, 10.))[2].max() for d in range(0, 360, 30) for o in (-1, 1))


if __name__ == "__main__":
    q = lambda a: f"{a[0]:.2f} {a[2]}"
    print("no anchors: gust up to which 1.5 is kept (m/s):", "; ".join(f"{g} {15 * math.sqrt(factor([], 15, mu, sl)[0] / 1.5):.1f}" for g, (mu, sl) in GROUND.items()))
    print("the same, full house:", "; ".join(f"{g} {15 * math.sqrt(factor([], 15, mu, sl, light=False)[0] / 1.5):.1f}" for g, (mu, sl) in GROUND.items()))
    print("no anchors, grip 0.6 (rubber mats on hard dry ground), 0.5:", "; ".join(f"{15 * math.sqrt(factor([], 15, m, 0)[0] / 1.5):.1f}" for m in (.6, .5)), "m/s; 500 or 1000 kg more weight, dry:", "; ".join(f"{15 * math.sqrt(factor([], 15, .4, 0, kg=k)[0] / 1.5):.1f}" for k in (500, 1000)), "m/s", flush=True)
    print("\nwhole / worst with any one strap lost / all anchors good for only 14 kN, the test force / both / stiff soil, 1 kN/mm; severe wind factors, empty house, straps break at 21 kN")
    for v in (22, 26):
        for g, (mu, sl) in GROUND.items(): print(f"{v} m/s, {g}: " + " | ".join(f"{n}: {q(factor(S, v, mu, sl))} / {lost(S, v, mu, sl)[0]:.2f} / {factor(S, v, mu, sl, cap=WORK)[0]:.2f} / {lost(S, v, mu, sl, cap=WORK)[0]:.2f} / {factor(S, v, mu, sl, ks=1000)[0]:.2f}" for n, S in SETS.items() if S), flush=True)
    for n, S in SETS.items():
        if S: print(f"hardest pull on one strap at 22 m/s, kN, {n}:", "; ".join(f"{g} {pull(S, 22, mu, sl):.1f}" for g, (mu, sl) in GROUND.items()), flush=True)
    W0 = dict(WINDS)
    for sev in ("design", "severe"):
        WINDS["severe"] = W0[sev]; print(f"storm set, 8 a side and 2 at each end, 45 m/s, {sev}, breaking load / 14 kN / one lost:", "; ".join(f"{g} {factor(EIGHT, 45, mu, sl)[0]:.2f} / {factor(EIGHT, 45, mu, sl, cap=WORK)[0]:.2f} / {lost(EIGHT, 45, mu, sl)[0]:.2f}" for g, (mu, sl) in list(GROUND.items())[:3]), flush=True)
    WINDS["severe"] = W0["severe"]
