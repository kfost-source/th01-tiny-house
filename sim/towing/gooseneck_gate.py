# SPDX-License-Identifier: GPL-3.0-or-later
"""Lowest hitch share a gooseneck house may be towed with. SIMULATED from ASSUMED places. Planned share and weight from the reviewed DEC-020 numbers.
The axles are set for the planned share; then load is slid to the rear wall until the share falls (what a scale would catch). 21%: axles set for it.
Run with the toolset loaded:  python sim/towing/gooseneck_gate.py     writes results/gooseneck_gate.{txt,json}"""
import json
import numpy as np
from scipy.optimize import brentq
from scipy.stats import qmc
import gooseneck as Q, linear as L, run_all as R
from loads import I, axle_for, props
PLAN, OWN, SHARES = .19, 5160, (.16, .17, .18, .19, .21); GAP = max(c["damping"] - c["chrono_damping"] for c in json.loads((R.OUT / "gooseneck.json").read_text(encoding="utf-8"))["cases"].values()); S = Q.S; Q.air(S["rear"]); D = I["disturbances"]
KINDS = dict(turn=(dict(steer=D["steer"]), 1 + 1 / D["steer"]["hz"]), gust=(dict(gust=D["gust"]), 1 + D["gust"]["time"]), passing=(dict(**{"pass": D["pass"]}), 1 + 1 / D["pass"]["hz"]))
HOUSES = {"5,160 kg, 100 kg over the truck": (OWN, "lower", 100), "5,160 kg, 150 kg over the truck": (OWN, "lower", 150), "cap, 100 kg over, rest on the floor": (Q.CAP, "lower", 100), "cap, added load over deck and floor": (Q.CAP, "all", 100)}
TRUCKS = {"long bed": (Q.MAIN, 2.0), "short bed": ("three-quarter-ton, short bed", 2.0), "short bed, soft trailer springs": ("three-quarter-ton, short bed", 1.5)}      # with the trailer ride frequency, Hz


def slid(base, m): return base + [(-m, (S["front"] + S["rear"]) / 2, 1.3, 5.), (m, S["rear"] - .4, 1.3, .6)]


js, info = [], []
for h, (tot, fill, over) in HOUSES.items():
    base = Q.items(total=tot, fill=fill, over=over); a0 = axle_for(base, PLAN)
    for sh in SHARES:
        ways = {"axles set": (base, axle_for(base, sh), 0)} if sh >= PLAN else {}
        if sh < PLAN: m = brentq(lambda m: props(slid(base, m), a0, Q.W)["frac"] - sh, 0, 2500); ways["load slid back"] = (slid(base, m), a0, m)
        for w, (it, a, m) in ways.items():
            t = props(it, a, Q.W)
            for tn, (tk, hz) in TRUCKS.items():
                key = f"{h}|{sh}|{w}|{tn}"; g = Q.rig(t, a, tk); info.append((key, h, sh, w, tn, t, a, m))
                js += [{**Q.job(f"{key}|{k}|{s}", g, t, u, **d), "T": 13, "hz2": hz} for k, (d, _) in KINDS.items() for s, u in (("105", R.V), ("88", R.SLOW))]
o = R.chrono(js); out, res = [], {}; say = lambda s: (print(s), out.append(s))
lo = [.79, .69, .9, -.15, 3.6, 3000, .25, .59]; hi = [1.40, 1.25, 1.25, 0., 4.5, 4300, .50, 1.25]; X = qmc.scale(qmc.Sobol(8, seed=1).random(256), lo, hi); ka = Q.T["aero_x"]      # as in gooseneck.py
for key, h, sh, w, tn, t, a, m in info:
    worst = {}
    for s in ("105", "88"):
        z = [None if (q := o[f"{key}|{k}|{s}"])["folded"] else R.decay(q, f)["left"] for k, (_, f) in KINDS.items()]; worst[s] = None if any(v is None or not v == v for v in z) else max(z)
    r = res[key] = dict(axle=a, slid_kg=m, pin=t["tongue"], left=worst); extra = ""
    if tn == "long bed":
        z = []
        for x in X:
            Q.T["aero_x"] = S["nose"] + x[6] * (S["rear"] - S["nose"]); g = Q.rig(t, a, tk=dict(overhang=x[3], wheelbase=x[4], mass=x[5], stiff=(x[1], x[7])), tyre=x[0], iz=x[2]); z.append([L.sway(g, u)[0] >= R.NEED + GAP for u in (R.V, R.SLOW)])
        Q.T["aero_x"] = ka; r["pass"] = [float(v) for v in np.mean(z, 0)]; extra = ", inputs varied pass %.0f%% / %.0f%%" % tuple(100 * v for v in r["pass"])
    say(f"{h:36} {sh:.0%} {w:14} {tn:31} axles {a:.2f} m, {m:4.0f} kg slid, pin {t['tongue']:.0f} kg: worst of three, left at 105 / 88 " + " / ".join("GROWS" if v is None else f"{v:.1%}" for v in worst.values()) + extra)
(R.OUT / "gooseneck_gate.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n"); (R.OUT / "gooseneck_gate.json").write_text(json.dumps(res, indent=1), encoding="utf-8", newline="\n")
