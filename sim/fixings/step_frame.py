# SPDX-License-Identifier: GPL-3.0-or-later
"""The hidden beams of the two folding steps in the whole house on its legs: how much of the pedestal's load goes down the strut into the frame, and how much the floor keeps because the frame gives too. SIMULATED with sim/deck-shell/shell_house.py (short, plan5, frame1), glue strip with the foam's own give, two people and 890 N at the handrail, 1.5 on top.
Run: python sim/fixings/step_frame.py          about half a minute"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "deck-shell"))
import floor_burned as B  # noqa: E402
import step_pedestals as S  # noqa: E402
H, Z, Y0 = B.H, B.ZERO, 1073; ARM = 25e3          # N/mm of strut, frame arm and their joints together: glass-fibre tube 47, steel arm 76 x 102 x 4.8 about 78 (CALCULATED), welds ASSUMED
FOOT = 90          # the pedestal's foot tips the beam as a pair of forces, from the strut to this far inside the pivot
FOAM = lambda b, l: B.XPS * (b + 95) * l / 135          # N/mm of the foam under a bar of b on the length l


def house(way, wall=4, play=0., strut=True, stiff=ARM, brace=False):
    q = S.LAST[way]; a, b = S.STRUT[way]; legs = [f"{p} {s}" for p in ("front", "rear") for s in ("sun", "far")]; m = B.build(dict(give=B.GIVE), legs=legs); fl = H.P["floor"]; X = np.array(m.xyz[:m.nshell]); on = np.where(abs(X[:, 2] - fl) < 1)[0]
    sec = dict(EA=69000 * (2500 - (50 - 2 * wall) ** 2), GJ=26000 * 4 * 46 ** 4 * wall / 4 / 46, A=1000., Ws=S.TUBE(wall), Ww=S.TUBE(wall), tau=1e-4, fy=240, rho=2700); sec["EIs"] = sec["EIw"] = 69000 * S.TUBE(wall) * 25; top = fl + 68 - 25; out = []
    st = {k: i for k, i in m.index.items() if k[0] == "steel" and abs(k[3] - H.F["rail"]["z"]) < 1}; rows = []
    for c in q["at"]:
        P = (lambda t: (c + Z, t - Y0)) if way == "front" else (lambda t: (t + Z, c - Y0)); ts = sorted({float(t) for t in (a, b, q["out"], q["out"] - FOOT, *np.arange(a, b, 50))}); ts = [t for i, t in enumerate(ts) if not i or t - ts[i - 1] > 5 or t in (a, b, q["out"], q["out"] - FOOT)]; ns = [m.node((*P(t), top), f"beam{c}") for t in ts]
        for n1, n2 in zip(ns, ns[1:]): m.beam(n1, n2, sec, (0, 0, 1), "step beam")
        for t, n, L in zip(ts, ns, np.gradient(ts)):
            p = np.array(P(t)); d = np.hypot(*(X[on][:, :2] - p).T); near = on[np.argsort(d)[:4]]; w = 1 / (np.hypot(*(X[near][:, :2] - p).T) + 5); w /= w.sum(); k = FOAM(50, L) + (FOAM(140, 160) if way == "rear" and t == a else 0)
            for i, v in zip(near, w): m.spring(int(i), (*(p - X[i][:2]), top - fl), n, (0, 0, 0), (300 * L * v, 300 * L * v, k * v), f"floor {c}")
        for name, t, k in (("tie", a, 5e4 if way == "front" else 0), ("strut", b, stiff if strut else 0)):
            if not k: continue
            n = ns[ts.index(t)]; p = P(t)
            if way == "front": j = min((i for kk, i in st.items() if abs(kk[2] - 750) < 1), key=lambda i: abs(m.xyz[i][0] - p[0])); at = [(j, 1.)]
            else: r = sorted((i for kk, i in st.items() if abs(kk[1] - 7100) < 1), key=lambda i: abs(m.xyz[i][1] - p[1]))[:2]; g = abs(m.xyz[r[0]][1] - m.xyz[r[1]][1]); at = [(i, 1 - abs(m.xyz[i][1] - p[1]) / g) for i in r]
            for j, v in at: m.spring(n, (0, 0, 0), j, (p[0] - m.xyz[j][0], 0 if way == "rear" else p[1] - m.xyz[j][1], top - m.xyz[j][2]), (1, 1, k * v), f"{name} {c}")
        rows.append((c, ts, ns))
    m.hot = m.mid = lambda *_: False; m.assemble(); f = H.parked(m)[0]["parked"][0]; g = f.copy(); al, ac = ((1, 0) if way == "front" else (0, 1))
    high = 25 + S.HIGH * 1e3
    for (c, ts, ns), k in zip(rows, (1, 1 / 3)):
        n = ns[ts.index(q["out"])]; push, side = np.zeros(3), np.zeros(3); push[al] = k * 1.5 * q["push"] * 1e3; push[2] = -k * 1.5 * q["down"] * 1e3; side[ac] = 1.5 * S.SIDE * 1e3; m.push(g, n, push); m.push(g, n, side, (0, 0, high))
        lift = push[al] * high / (b - q["out"] + FOOT); m.push(g, ns[-1], (0, 0, -lift)); m.push(g, ns[ts.index(q["out"] - FOOT)], (0, 0, lift))
    u, u0 = m.solve(g), m.solve(f); d = u - u0; sp = {}
    for n, i, v in m.slips(d):
        if n.split()[0] in ("floor", "tie", "strut"): sp.setdefault(n, []).append(v[2] / 1e3)
    R = H.judge(m, u); beams = [(abs(v[4]) + abs(v[10])) and max(abs(v[4]), abs(v[10])) / S.TUBE(wall) for n, *_, v in m.beams(d) if n == "step beam"]
    # floor springs hang from shell to beam: positive pulls the beam up, so it presses on the floor
    hard = rows[0][0]; per = {}
    for n, i, v in m.slips(d):
        if n == f"floor {hard}": per[i] = per.get(i, 0) + v[2] / 1e3
    pr = {t: 0. for t in rows[0][1]}
    for (n1, r1, n2, r2, k, nm), (_, _, v) in zip(m.sp, m.slips(d)):
        if nm == f"floor {hard}": pr[rows[0][1][rows[0][2].index(n2)]] += v[2] / 1e3
    print(f"{way}, wall {wall}{'' if strut else ', no strut'}, strut and arm {stiff / 1e3:.0f} kN/mm: " + "; ".join(f"{n} {-sum(v) if not n.startswith('floor') else sum(v):+.1f} kN" for n, v in sp.items()) + f"; beam bends {max(beams):.0f} MPa; floor under the beam at x {hard}, kN: " + ", ".join(f"{t:.0f} {v:+.2f}" for t, v in pr.items()) + "; floor's lowest safeties: " + "; ".join(f"{k[1]} {v[0]:.2f} at {v[1][0] - Z}/{v[1][1] + Y0}" for k, v in R.items() if k[0] == "floor"), flush=True)
    return pr


if __name__ == "__main__":
    for b in ("short", "plan5", "frame1"): H.use(b)
    for w in ("front", "rear"): house(w); house(w, 5); house(w, stiff=5e4 if w == 'front' else 1e4); house(w, strut=False)
