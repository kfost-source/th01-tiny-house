# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Flat linear truck and trailer model (the usual textbook one). Independent check of the PyChrono model, and fast
enough for sweeps. Steering held still. Left positive. Trailer distances are measured back from the ball."""
import math
import numpy as np
from loads import I, G


def slosh_share(w, d):
    """Share of the water that swings in the first sideways mode of a rectangular tank (standard linear tank formula)."""
    return 8 * w / (math.pi ** 3 * d) * math.tanh(math.pi * d / w)


def rig(tr, trailer_axle, truck=None, tyre=1.0, truck_tyre=1.0, iz=1.0, relax=True, aero=True, slosh=0.0, slosh_x=4.8, **over):
    """Turn a load case into model numbers. Factors tyre, truck_tyre and iz scale the uncertain inputs."""
    T, K = I["trailer"], {**I["truck"], **(truck or {}), **over}
    L, W1, tongue = K["wheelbase"], K["mass"] * G, tr["tongue"] * G
    fz = [W1 * K["front_share"] - tongue * K["overhang"] / L, W1 * (1 - K["front_share"]) + tongue * (1 + K["overhang"] / L)]
    b = L * K["front_share"]                                       # centre of gravity to rear axle
    c2 = T["tyre_per_load"] * tyre * tr["axles"] * G / 2
    s = I["slosh"]; w2 = G * math.pi / s["width"] * math.tanh(math.pi * s["depth"] / s["width"])
    m2, x2, iz2 = tr["m"], tr["x"], tr["iz"] * iz
    if slosh:                                                      # take the moving water out of the solid trailer
        m2 = tr["m"] - slosh; x2 = (tr["m"] * tr["x"] - slosh * slosh_x) / m2
        iz2 -= m2 * (x2 - tr["x"]) ** 2 + slosh * (slosh_x - tr["x"]) ** 2
    return dict(m1=K["mass"], J1=K["iz"], e=b + K["overhang"], m2=m2, J2=iz2, h=x2,
                truck_axles=[(L - b, K["tyre_front"] * truck_tyre * fz[0]), (-b, K["tyre_rear"] * truck_tyre * fz[1])],
                trailer_axles=[(trailer_axle + k * T["axle_spacing"] / 2, c2) for k in (-1, 1)],
                sig1=K["relaxation"] if relax else 0, sig2=T["relaxation"] if relax else 0,
                aero=0.6 * T["aero_area"] * T["aero_slope"] if aero else 0, aero_x=T["aero_x"],
                aero1=0.6 * K["aero_area"] * K["aero_slope"] if aero else 0,
                ms=slosh, xs=slosh_x, ks=slosh * w2, cs=2 * s["damping"] * slosh * math.sqrt(w2))


def published():
    p = I["published"]
    return dict(m1=p["m1"], J1=p["J1"], e=p["d"], m2=p["m2"], J2=p["J2"], h=p["h"],
                truck_axles=[(p["f"] - p["d"], p["CF"]), (p["c"] - p["d"], p["CR"])], trailer_axles=[(p["l"], p["CT"])],
                sig1=0, sig2=0, aero=0, aero_x=0, aero1=0, ms=0, xs=0, ks=0, cs=0)


def matrix(r, V, slow=0.0):
    """State: v1, r1, th, th', slosh y, y', then one lagged slip per axle when tyres have relaxation.
    slow: truck-only braking in m/s2. The house then pushes on the ball, which folds the pair."""
    ax = [("1", x, C, r["sig1"]) for x, C in r["truck_axles"]] + [("2", d, C, r["sig2"]) for d, C in r["trailer_axles"]]
    lag = r["sig1"] > 0; n = 6 + (len(ax) if lag else 0); E = np.eye(n)
    v1, r1, th, thd, y, yd = E[:6]; e, h = r["e"], r["h"]; r2 = r1 + thd
    lat = lambda b, x: v1 + x * r1 if b == "1" else v1 - e * r1 - V * th - x * r2
    F1 = M1 = F2 = M2 = np.zeros(n); rows = []
    for i, (b, x, C, s) in enumerate(ax):
        ss = -lat(b, x) / V; a = E[6 + i] if lag else ss
        if lag: rows.append((ss - a) * V / s)
        if b == "1": F1, M1 = F1 + C * a, M1 + C * a * x
        else: F2, M2 = F2 + C * a, M2 - C * a * (x - h)
    fa = -r["aero"] * V * lat("2", r["aero_x"]); F2, M2 = F2 + fa, M2 - fa * (r["aero_x"] - h)
    M2 = M2 + r["h"] * r["m2"] * slow * th
    F1 = F1 - r["aero1"] * V * lat("1", 0)
    fs = r["ks"] * y + r["cs"] * yd; F2, M2 = F2 + fs, M2 - fs * (r["xs"] - h)
    # unknowns: v1', r1', th'', Fh (on the truck), y''
    ms = r["ms"] or 1.0; xs = r["xs"]
    A = np.array([[r["m1"], 0, 0, -1, 0], [0, r["J1"], 0, e, 0],
                  [r["m2"], -r["m2"] * (e + h), -r["m2"] * h, 1, 0], [0, r["J2"], r["J2"], h, 0],
                  [ms, -ms * (e + xs), -ms * xs, 0, ms]])
    B = np.array([F1 - r["m1"] * V * r1, M1, F2 - r["m2"] * V * r1, M2, -fs - ms * V * r1])
    S = np.linalg.solve(A, B)
    return np.vstack([S[0], S[1], thd, S[2], yd, S[4], *rows])


def sway(r, V, slow=0.0):
    """Least damped swinging mode: (damping ratio, frequency in Hz). Also the largest real part of all modes."""
    w = np.linalg.eigvals(matrix(r, V, slow)); w = w[np.abs(w) > 1e-6]
    if not r["ms"]: w = w[np.argsort(np.abs(w))]
    o = [x for x in w if x.imag > 0.3]
    z = min(o, key=lambda x: -x.real / abs(x)) if o else complex(-1, 0)
    return -z.real / abs(z), abs(z) / 2 / math.pi, max(w.real)


def critical_speed(r, target=0.0, lo=8.0, hi=80.0):
    """Lowest speed at which the damping ratio falls to the target (or any mode grows)."""
    bad = lambda V: (lambda s: s[0] < target or s[2] > 0)(sway(r, V))
    V = lo
    while V < hi and not bad(V): V += 0.5
    if V >= hi: return float("inf")
    a, b = V - 0.5, V
    for _ in range(30):
        c = (a + b) / 2; a, b = (a, c) if bad(c) else (c, b)
    return b


def hand(tr, axle, V, tyre=1.0):
    """Hand estimate: the ball held still by an endlessly heavy truck. J th'' + C l^2/V th' + C l th = 0."""
    C = I["trailer"]["tyre_per_load"] * tyre * tr["axles"] * G; J = tr["iz"] + tr["m"] * tr["x"] ** 2
    w = math.sqrt(C * axle / J)
    return C * axle ** 2 / V / (2 * w * J), w / 2 / math.pi


if __name__ == "__main__":
    from loads import cases, props, axle_for
    p = published(); v = critical_speed(p)
    print("published case: critical speed", round(v, 2), "m/s, paper", I["published"]["critical_speed"])
    cs = cases(); ax = axle_for(cs["A travel water, cargo in place"], I["design_tongue"]); V = I["pass_limits"]["speed"]
    for k, it in cs.items():
        t = props(it, ax); r = rig(t, ax); s = sway(r, V)
        print(f"{k:45} hand {hand(t, ax, V)[0]:.3f} {hand(t, ax, V)[1]:.2f}Hz  linear {s[0]:.3f} {s[1]:.2f}Hz  vcrit {critical_speed(r):.1f}  v(0.157) {critical_speed(r, .157):.1f}")
