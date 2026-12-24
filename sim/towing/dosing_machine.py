# SPDX-License-Identifier: GPL-3.0-or-later
"""Does the full-size dosing machine (owner's choice, 162.5 kg empty) change the result, and where should it stand?
Garden 155 kg and battery 316 kg from Gate 0, shell 986 kg from the wall core study. Columns end with the swing left at 105 and 88 km/h."""
import run_all as R, linear as L
from loads import *
EMPTY, FULL_M = 162.5, 221.9                                       # SOURCED: machine version 3.11.0, interfaces/ICD-01
A = "A travel water, cargo in place"; U = "U1 10% of the cargo moved to the rear wall"
st = dict(steer=I["disturbances"]["steer"]); ka = R.T["aero_x"]; js = []; info = []
P["mass_budget"]["garden_doser"]["value"] = 155; P["mass_budget"]["battery"]["value"] = 316; P["mass_budget"]["shell"]["value"] = 986
cs = cases(); fr = I["layout"]["chassis"][0]
for d in (0, .3):
    mv = lambda it: [(m + 10 * d / .3, x + d / 2, z, l + d) if (x, l) == (fr[1], fr[3]) else (m, x if x == "axle" else x + d, z, l) for m, x, z, l in it]
    R.T["aero_x"] = ka + d
    for place, x in (("front", 2.4), ("axles", 5.3), ("rear", 7.4)):
        add = lambda k, m: mv(cs[k] + [(m, x, 1.3, 0.8)]); ax = axle_for(add(A, EMPTY), .118)
        for n, k, m in (("planned", A, EMPTY), ("U1", U, EMPTY), ("machine left full", A, FULL_M)):
            t = props(add(k, m), ax); g = L.rig(t, ax); key = f"{d}|{place}|{n}"; info.append((d, place, n, ax, t, key))
            js += [R.job(f"{key}|{s}", g, t, u, **st) for s, u in (("105", R.V), ("88", R.SLOW))]
o = R.chrono(js)
for d, place, n, ax, t, key in info:
    z = [R.decay(o[f"{key}|{v}"], 3.5)["left"] for v in ("105", "88")]
    print(f"tongue +{d} m, machine at {place:5} {n:17} axle {ax:.2f} m  {t['m']:.0f} kg margin {1 - t['m'] / 4536:.1%}  tongue {t['tongue'] * 2.20462:.0f} lb {t['frac']:.1%}  left {z[0]:.1%} {z[1]:.1%}")
