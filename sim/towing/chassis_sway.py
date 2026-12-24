# SPDX-License-Identifier: GPL-3.0-or-later
"""Tongue load and sway of floor plan B at the shared weight and at the cap, for two tongue loads, with the sized chassis. SIMULATED from ASSUMED places.
Run with the toolset loaded:  python sim/towing/chassis_sway.py     writes results/chassis_sway.txt"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "layout"))
import run_all as R, linear as L
from loads import I, axle_for, props
import check_layout as K
R.T["aero_x"] += I["longer_tongue"]; trk = R.T["track"] - (2.55 - K.v("shell", "body_width") / 1000); D = I["disturbances"]["steer"]
base = K.items(K.CHOSEN); cg = K.C["cargo"][K.CHOSEN]; m0 = sum(i[0] for i in base); n = len(base) - len(cg); js, info = [], []


def shift(it, share, x): return [*it[:n], *[(m * (1 - share), a, z, l) for m, a, z, l in it[n:len(base)]], *it[len(base):], (270 * share, x, 1.3, .6)]


for m in (m0, K.v("chassis", "design_mass")):
    it = base + ([(m - m0, 5.05, 1.2, 6.1)] if m > m0 else [])                        # filled up to the cap over the floor, as in chassis/frame_loads.py
    for lb in (1090, round(K.v("layout", "tongue_load") * 2.20462)):
        a = axle_for(it, lb / 2.20462 / m)
        for c, q in (("planned", it), ("10% cargo rear", shift(it, .1, 8.1)), ("10% cargo front", shift(it, .1, 2.2)), ("waste tank full", it + [(80, K.X0 + 4.94, .55, .6)])):
            t = props(q, a); k = f"{m:.0f}|{lb}|{c}"; info.append((m, lb, c, a, t, k)); js += [{**R.job(f"{k}|{s}", L.rig(t, a), t, u, steer=D), "track2": trk} for s, u in (("105", R.V), ("88", R.SLOW))]
fix = K.v("layout", "axle_x") / 1000; out = ["axles left at %.2f m: " % fix + ", ".join(f"{m:.0f} kg {props(base + ([(m - m0, 5.05, 1.2, 6.1)] if m > m0 else []), fix)['tongue'] * 2.20462:.0f} lb" for m in (m0, 4536))]; o = R.chrono(js)
for m, lb, c, a, t, k in info: z = [R.decay(o[f"{k}|{s}"], 3.5)["left"] for s in ("105", "88")]; out.append(f"{t['m']:.0f} kg, axles {a:.2f} m, {c:16} tongue {t['tongue'] * 2.20462:.0f} lb {t['frac']:.1%}, swing left {z[0]:.1%} / {z[1]:.1%} at 105 / 88 km/h")
(R.OUT / "chassis_sway.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n"); print("\n".join(out))
