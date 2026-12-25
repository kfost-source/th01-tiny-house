# SPDX-License-Identifier: GPL-3.0-or-later
"""How hard the road shakes the gooseneck frame: truck and house in side view, the house as a bending beam, on random roads. CALCULATED from ASSUMED springs, tyres and sections.
The chassis study counts fatigue as stress at 1 g times a ride in g rms. The same number here: rms of the changing bending moment over the moment at rest, at each place.
Run with the toolset loaded:  python sim/towing/ride.py     writes results/ride.{txt,json}"""
import json, math, os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1"); os.environ.setdefault("MKL_NUM_THREADS", "1")
from pathlib import Path
import numpy as np
import layout_final as A
HERE = Path(__file__).resolve().parent; G = 9.81; NOSE, REAR, PIN = A.NOSE, A.REAR, A.PIN; HZ_LIFE, SLOPE = 2.5, 3      # cycles per second counted by chassis.yaml, and the slope of the weld life line
SHELL = {("shell", "lower shell"): A.REAR - A.F, ("shell", "deck shell"): A.F - NOSE}      # real lengths; loads() stretches them to get the yaw inertia of panels
ROWS = [(b[2], "axle" if b[3] == "axle" else 1e3 * (A.place(b[0], b[1], float(b[3]) / 1e3 + PIN, 0)[0] - PIN), SHELL.get(b[:2], b[5])) for b in A.B] + [(kg, 1e3 * (x - PIN), ln) for kg, x, _, ln in A.FRONT]      # the shorter gooseneck, places in mm of the interior list
TRUCK = dict(mass=3700, wheelbase=4.38, front=.57, ahead=.05, iy=14500, un=(250, 350), hz=1.5, zeta=.30, kt=(620e3, 720e3))      # un, kt: both wheels of one axle
AXLE = dict(x=A.AX, gap=.90, un=190, kt=1300e3)              # one axle: 190 kg moving with the wheels, 650 N/mm per tyre at full pressure
PLACES = {"neck corner": 2.19, "overlap on the rail, front end": 2.3, "overlap, rear end": 3.0, "rail over the front axle": AXLE["x"] - .45}
f = np.arange(.3, 40, .1); w = 2 * math.pi * f


def road(iri):
    """Straight-line road spectrum Gd = G0 (n/0.1)^-2, scaled so that the standard quarter car at 80 km/h gives this IRI in m/km."""
    V = 80 / 3.6; g = np.arange(.05, 60, .01); W = 2 * math.pi * g; k1, k2, mu, c = 653.0, 63.3, .15, 6.0; s = 1j * W
    a11 = s ** 2 + c * s + k2; a12 = -(c * s + k2); a22 = mu * s ** 2 + c * s + k2 + k1; det = a11 * a22 - a12 ** 2; zs, zu = -a12 * k1 / det, a11 * k1 / det
    v = np.sqrt(np.sum(np.abs(s * (zs - zu)) ** 2 * .01 * V / g ** 2) * .01) * math.sqrt(2 / math.pi) / V * 1000; return (iri / v) ** 2


def spring(hz, load): k = load * (2 * math.pi * hz) ** 2; return 1 / (1 / k - 1 / AXLE["kt"])      # spring in series with the tyre gives the ride frequency


def model(hz, zeta, stiff, total=None, equal=False, ei=(10.8e6, 9.1e6), n=56):
    """Returns the answer of the bending moment and the acceleration along the house to a unit road, per frequency, and the moment at rest. ei: neck and rails, N m2, both sides."""
    x = np.linspace(NOSE, REAR, n + 1); h = x[1] - x[0]; m = np.full(n + 1, 1e-6); run = 0
    for kg, xx, ln in ROWS:
        if xx == "axle": run += kg; continue
        c = float(xx) / 1e3 + PIN; q = np.clip(np.linspace(c - ln / 2, c + ln / 2, 41), NOSE, REAR); np.add.at(m, np.rint((q - NOSE) / h).astype(int), kg / 41)
    if total: s = (x > 2.3); m[s] += (total - m.sum() - run) / s.sum()
    left = run - 2 * AXLE["un"]; ax = [int(round((AXLE["x"] + k * AXLE["gap"] / 2 - NOSE) / h)) for k in (-1, 1)]; m[ax] += left / 2
    nb = 2 * (n + 1); N = nb + 6; K = np.zeros((N, N), complex); C = np.zeros((N, N)); M = np.zeros((N, N)); B = np.zeros((N, 4), complex); M[range(0, nb, 2), range(0, nb, 2)] = m; M[range(1, nb, 2), range(1, nb, 2)] = m * h * h / 12
    EI = np.where((x[:-1] + x[1:]) / 2 < 2.3, ei[0], ei[1]) * stiff
    for i in range(n): d = slice(2 * i, 2 * i + 4); K[d, d] += (1 + .06j) * EI[i] / h ** 3 * np.array([[12, 6 * h, -12, 6 * h], [6 * h, 4 * h * h, -6 * h, 2 * h * h], [-12, -6 * h, 12, -6 * h], [6 * h, 2 * h * h, -6 * h, 4 * h * h]])
    T = TRUCK; zt, pt = nb, nb + 1; ib = T["wheelbase"] * T["front"]; sm = T["mass"] - sum(T["un"]); M[zt, zt] = sm; M[pt, pt] = T["iy"]                       # truck heave and pitch at its centre of mass
    def link(row, k, c=0.0): r = np.array(row, float); K[:] += k * np.outer(r, r); C[:] += c * np.outer(r, r)
    e = np.eye(N); pin = int(round(-NOSE / h)); link(e[2 * pin] - (e[zt] - (ib - T["ahead"]) * e[pt]), 2e8)                                         # the pin, a very stiff spring
    for j, (s, sh) in enumerate(((T["wheelbase"] - ib, T["front"]), (-ib, 1 - T["front"]))):
        u = nb + 2 + j; M[u, u] = T["un"][j]; ks = sm * sh * (2 * math.pi * T["hz"]) ** 2; link(e[zt] + s * e[pt] - e[u], ks, 2 * T["zeta"] * math.sqrt(ks * sm * sh)); K[u, u] += T["kt"][j]; B[u, j] = T["kt"][j]
    static = np.linalg.solve(np.array([[1, 1], [0, AXLE["x"]]]), [m.sum(), (m * x).sum()]); load = static[1] / 2; ks = spring(hz, load); cs = 2 * zeta * math.sqrt(ks * load); body = [e[2 * i] for i in ax]; us = [e[nb + 4 + j] for j in (0, 1)]
    for j in (0, 1):
        M[nb + 4 + j, nb + 4 + j] = AXLE["un"]; K[nb + 4 + j, nb + 4 + j] += AXLE["kt"]; B[nb + 4 + j, 2 + j] = AXLE["kt"]
        if not equal: link(body[j] - us[j], ks, cs)
    if equal: link((body[0] + body[1] - us[0] - us[1]) / 2, 2 * ks, 2 * cs)
    Mm = np.zeros((n, N)); Mm[range(n), range(1, nb - 2, 2)] = -EI / h; Mm[range(n), range(3, nb, 2)] = EI / h; g = np.zeros(N); g[:nb:2] = -m * G; g[zt] = -sm * G; g[nb + 2:] = [-T["un"][0] * G, -T["un"][1] * G, -AXLE["un"] * G, -AXLE["un"] * G]
    rest = (Mm @ np.linalg.solve(K.real, g)); at = [0.0 - T["ahead"] + T["wheelbase"], 0.0 - T["ahead"], -(AXLE["x"] - .45), -(AXLE["x"] + .45)]                                    # places of the wheels, forward positive
    return dict(x=x, m=m, K=K, C=C, M=M, B=B, Mm=Mm, rest=rest, at=at, nb=nb, ks=ks / 2)


def shake(q, speeds, iri=1.0):
    """At this IRI, per speed: rms along the house of the bending moment over the moment at rest, acceleration in g, and the mean number of waves per second of the moment. All rms grow in step with IRI."""
    mo = np.zeros((len(speeds), len(f), len(q["x"]) - 1)); ac = np.zeros((len(speeds), len(f), len(q["x"]))); V = np.array(speeds); at = np.array(q["at"])
    for i, W in enumerate(w):
        z = np.linalg.solve(q["K"] + 1j * W * q["C"] - W * W * q["M"], q["B"] @ np.exp(1j * W * at[:, None] / V)); S = road(iri) * .01 * V / f[i] ** 2
        mo[:, i] = (abs(q["Mm"] @ z) ** 2 * S).T; ac[:, i] = ((W * W * abs(z[:q["nb"]:2]) / G) ** 2 * S).T
    df = f[1] - f[0]; s = mo.sum(1) * df; return np.sqrt(s) / np.maximum(abs(q["rest"]), 1), np.sqrt(ac.sum(1) * df), np.sqrt((mo * f[None, :, None] ** 2).sum(1) * df / s)


ROADS = {"good, IRI 1.1": (1.1, .57), "fair, IRI 2.1": (2.1, .35), "poor, IRI 3.5": (3.5, .08)}                 # m/km. Limits 1.5 and 2.7 (95 and 170 in/mi) and the shares of travel (2008): SOURCED, FHWA and BTS; the value inside each band ASSUMED
CASES = {"2.0 Hz springs": (2.0, .25, 2.0), "2.5 Hz springs": (2.5, .25, 2.0), "2.0 Hz, no shock absorbers": (2.0, .10, 2.0), "2.5 Hz, no shock absorbers": (2.5, .10, 2.0), "2.0 Hz, frame without help of the shell": (2.0, .25, 1.0), "2.5 Hz, frame without help of the shell": (2.5, .25, 1.0),
         "2.0 Hz, shell and frame three times as stiff": (2.0, .25, 3.0), "2.5 Hz, shell and frame three times as stiff": (2.5, .25, 3.0)}


def main():
    out, res = [], {}; say = lambda s: (print(s), out.append(s)); say("ride = rms of the changing bending moment / moment at rest. life = the mix of roads by damage (cube), and corrected from 2.5 waves per second, as the chassis study counts, to the waves found")
    for wn, tot in (("own weight", None), ("5,670 kg", 5670)):
        for c, (hz, ze, st) in CASES.items():
            if tot and "Hz springs" not in c: continue
            q = model(hz, ze, st, tot); ev = np.linalg.eigvals(np.linalg.solve(q["M"], q["K"].real)).real; mid = (q["x"][:-1] + q["x"][1:]) / 2
            one = shake(q, (24.44, 29.17))
            for v, vn in enumerate(("88", "105")):
                r = {k: (one[0][v] * i, one[1][v] * i, one[2][v]) for k, (i, _) in ROADS.items()}; row = {}
                for p, x in PLACES.items():
                    i = int(np.argmin(abs(mid - x))); each = [float(r[k][0][i]) for k in ROADS]; fr = float(r["fair, IRI 2.1"][2][i]); mix = sum(s * a ** SLOPE for a, (_, s) in zip(each, ROADS.values())) ** (1 / SLOPE); row[p] = dict(each=each, waves=fr, mix=mix, life=mix * (fr / HZ_LIFE) ** (1 / SLOPE), rest_kNm=float(q["rest"][i]) / 1e3)
                acc = {n: [float(r[k][1][int(np.argmin(abs(q["x"] - x)))]) for k in ROADS] for n, x in (("pin", 0), ("over the axles", AXLE["x"]), ("rear wall", REAR))}; res[f"{wn}|{c}|{vn}"] = dict(moment=row, acceleration=acc, wheel_rate=q["ks"] / 1e3, modes=sorted(np.sqrt(ev[ev > 1]) / 2 / math.pi)[:9])
                say(f"{wn} {c:46} {vn:>3} km/h, spring {q['ks'] / 1e3:.0f} N/mm per wheel; " + "; ".join(f"{p} at rest {a['rest_kNm']:.1f} kNm, ride good/fair/poor {'/'.join(f'{e:.2f}' for e in a['each'])}, {a['waves']:.1f} per s, life {a['life']:.2f}" for p, a in row.items()) + "; up and down g, good/fair/poor: " + ", ".join(f"{n} {'/'.join(f'{e:.2f}' for e in a)}" for n, a in acc.items()))
    (HERE / "results" / "ride.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n"); (HERE / "results" / "ride.json").write_text(json.dumps(res, indent=1), encoding="utf-8", newline="\n")


if __name__ == "__main__": main()
