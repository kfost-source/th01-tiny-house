# SPDX-License-Identifier: GPL-3.0-or-later
"""Sway test of the floor plans in layout/layouts.yaml, with the same two models and limits as run_all.py. SIMULATED from ASSUMED places.
Run with the toolset loaded:  python sim/towing/layout_sway.py     writes results/layout_sway.txt"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "layout"))
import numpy as np
from scipy.optimize import brentq
from scipy.stats import qmc
import run_all as R, linear as L
from loads import I, axle_for, props
import check_layout as K

R.T["aero_x"] += I["longer_tongue"]; aero = R.T["aero_x"]                # the body sits 0.3 m further back than in inputs.yaml
trk = R.T["track"] - (2.55 - K.v("shell", "body_width") / 1000); D_ = I["disturbances"]; KINDS = dict(turn=(dict(steer=D_["steer"]), 3.5), gust=(dict(gust=D_["gust"]), 1 + D_["gust"]["time"]), truck=(dict(**{"pass": D_["pass"]}), 1 + 1 / D_["pass"]["hz"]))
REAR, FRONT = 8.1, 2.2                                               # 0.4 m inside the end walls, metres behind the ball


def shift(it, cg, share, x):
    """Take this share of every cargo item and put it at one end."""
    n = len(it) - len(cg); return it[:n] + [(m * (1 - share), a, z, l) for m, a, z, l in it[n:]] + [(270 * share, x, 1.3, 0.6)]


js, info = [], []
for n in K.C["plans"]:
    cg = K.C["cargo"][n]; it = K.items(n); ax = axle_for(it, K.v("layout", "tongue_load") / sum(i[0] for i in it)); m = K.boxes(n)["dosing machine"]["box"]
    full = it + [(59.4, K.X0 + (m[0] + m[1]) / 2000, 1.4, 1.0)]; empty = K.items(n, {}, False); wt = K.items(n, {**K.C["travel_water"], "waste tank": 80})
    edge = brentq(lambda f: props(shift(it, cg, f, REAR), ax)["frac"] - .10, 0.01, .99)       # cargo at the rear wall until the tongue reads 10%
    for c, q, a in (("planned", it, ax), ("10% of cargo at the rear wall", shift(it, cg, .1, REAR), ax), ("10% of cargo at the front wall", shift(it, cg, .1, FRONT), ax),
                 (f"{edge:.0%} of cargo at the rear, tongue 10%", shift(it, cg, edge, REAR), ax), ("waste tank full too", wt, ax),
                 ("all cargo at the rear wall", shift(it, cg, 1, REAR), ax), ("no cargo, no water", empty, ax), ("dosing machine left full", full, ax),
                 ("axle 100 mm too far forward", it, ax - .1)):
        t = props(q, a); g = L.rig(t, a); key = f"{n}|{c}"; info.append((n, c, a, t, g, key))
        js += [{**R.job(f"{key}|{d}|{s}", g, t, u, **kw), "track2": trk} for d, (kw, _) in KINDS.items() for s, u in (("105", R.V), ("88", R.SLOW))]
o = R.chrono(js); out = []; say = lambda s: (print(s), out.append(s))
lo = [0.79, 0.75, 0.9, 1.10, 3.45, 3150, 0.25]; hi = [1.40, 1.25, 1.25, 1.45, 3.70, 4100, 0.50]; X = qmc.scale(qmc.Sobol(7, seed=1).random(256), lo, hi)      # same ranges as run_all.py
for n, c, a, t, g, key in info:
    z = {d: [R.decay(o[f"{key}|{d}|{s}"], f)["left"] for s in ("105", "88")] for d, (_, f) in KINDS.items()}; s_ = ""
    if c in ("planned", "10% of cargo at the rear wall"):
        zz = []
        for x in X:
            R.T["aero_x"] = 1.8 + 6.7 * x[6]; r = L.rig(t, a, dict(mass=x[5], iz=R.K["iz"] * x[5] / R.K["mass"] * (x[4] / R.K["wheelbase"]) ** 2, wheelbase=x[4], overhang=x[3]), tyre=x[0], truck_tyre=x[1], iz=x[2])
            zz.append([L.sway(r, u)[0] >= R.NEED for u in (R.V, R.SLOW)])
        R.T["aero_x"] = aero; s_ = "  inputs varied, share that pass at 105 / 88: %.0f%% / %.0f%%" % tuple(100 * np.mean(zz, 0))
    say(f"{n:20} {c:32} axle {a:.2f} m  {t['m']:.0f} kg  yaw inertia {t['iz']:.0f}  tongue {t['tongue'] * 2.20462:.0f} lb {t['frac']:.1%}  swing left 105 / 88 km/h:" + ",".join(f" {d} {q[0]:.2%} / {q[1]:.2%}" for d, q in z.items()) + s_)
(R.OUT / "layout_sway.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
