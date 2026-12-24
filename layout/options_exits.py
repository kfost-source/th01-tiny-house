# SPDX-License-Identifier: GPL-3.0-or-later
"""Where can the battery and the inverter bay go so that one fire does not block both ways out, and what does that do to towing? DEC-014.
Run with the toolset loaded:  python layout/options_exits.py     writes layout/options_exits.txt. SIMULATED from ASSUMED places."""
import copy, csv, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE.parent / "sim/towing")]
import check_layout as K
import run_all as R, linear as L
from loads import I, axle_for, props
if K.P['meta']['revision'] > 4: sys.exit('This study belongs to params revision 4 (commit ae22247), before the small items joined the budget. Check that out to repeat it.')
N, BASE = K.CHOSEN, copy.deepcopy(K.C); R.T["aero_x"] += I["longer_tongue"]; D = I["disturbances"]
KIND = dict(turn=(dict(steer=D["steer"]), 3.5), gust=(dict(gust=D["gust"]), 1 + D["gust"]["time"]), truck=(dict(**{"pass": D["pass"]}), 1 + 1 / D["pass"]["hz"]))
OLD = {"power bay": [4535, 4985], "fridge, pantry": [3000, 3460]}; FLAT = [1950, 3050, 373, 1773, -400, -140]
OPT = {"0 as merged: battery under the walkway, bay by the bed": dict(OLD, **{"battery box": FLAT}),
       "1 bay moved to mid-house, battery as merged": {"battery box": FLAT},
       "2 bay mid-house, battery two high under the garden": {},
       "3 bay mid-house, battery one high under the garden, over the axles": {"battery box": [1750, 4830, 326, 796, -337, -140]},
       "4 bay mid-house, battery one high under the garden, ahead of the axles": {"battery box": [40, 3120, 326, 796, -360, -140]},
       "5 bay mid-house, battery under the bathroom": {"battery box": [20, 960, 373, 1773, -400, -140]},
       "6 bay mid-house, battery on the tongue": {"battery box": [-800, -240, 373, 1773, -300, 200]},
       "7 bay mid-house, battery indoors under the trays, drinking water under the floor": {"battery box": [1995, 3695, 250, 780, 0, 380], "drinking water": [1700, 2890, 373, 1773, -330, -140], "garden tanks": [3700, 3965, 20, 790, 100, 490], "water treatment": [2630, 2631, 0, 1, 495, 496]},
       "8 bay mid-house, battery one high over the axles, both waste water tanks beside it": {"battery box": [1600, 4900, 350, 880, -337, -140], "treated greywater": [3270, 4470, 890, 1790, -290, -140], "waste tank": [4640, 5440, 890, 1790, -330, -140]}}
extra = [(float(x["likely_kg"]), float(x["ball_x_m"]), float(x["height_m"]), 0.8) for x in csv.DictReader(open(HERE / "uncounted.csv", encoding="utf-8"))]
js, info = [], []
for n, ch in OPT.items():
    K.C = copy.deepcopy(BASE)
    for k, q in ch.items(): b = K.C["plans"][N]["boxes"][k]["box"]; b[:len(q)] = q
    r = K.check(N); it = K.items(N); m = len(BASE["cargo"][N]); ax = r["axle_m"]; cg = lambda s: it[:-m] + [(a * (1 - s), *z) for a, *z in it[-m:]] + [(270 * s, 8.1, 1.3, .6)]
    cs = [("planned", it, ax), ("10% of cargo at the rear", cg(.1), ax), ("waste tank full", K.items(N, {"drinking water": 100, "waste tank": 80}), ax)]
    if not ch:
        cs += [("with likely uncounted weight, axles unmoved", it + extra, ax)]; now = sum(i[0] for i in it)
        for w, f in (("likely weight", 1), ("full 4,536 kg", (K.v("chassis", "design_mass") - now) / sum(e[0] for e in extra))):
            e = [(a * f, *z) for a, *z in extra]; a_ = axle_for(it + e, 1090 / 2.20462 / sum(i[0] for i in it + e)); front = it[:-m] + [(q * .9, *z) for q, *z in it[-m:]] + [(27, 2.2, 1.3, .6)]
            cs += [(f"{w}, axles for 1,090 lb{t}", q + e, a_) for t, q in (("", it), (", 10% cargo rear", cg(.1)), (", 10% cargo front", front), (", waste tank full", cs[2][1]))]
    for c, q, a in cs:
        t = props(q, a); key = f"{n}|{c}"; info.append((n, c, a, t, key, r)); g = L.rig(t, a)
        js += [{**R.job(f"{key}|{d}|{s}", g, t, u, **kw), "track2": R.T["track"] - (2.55 - K.v("shell", "body_width") / 1000)} for d, (kw, _) in KIND.items() for s, u in (("105", R.V), ("88", R.SLOW))]
o = R.chrono(js); out = []; last = None
for n, c, a, t, key, r in info:
    if n != last: out.append(f"{n}\n    battery under the walkway {r['battery_under_walkway_m2']} m2, widest way out beside it {r['way_out_beside_battery_mm']} mm, bay to bed window {r['power_bay_to_bed_window_m']} m, balance {r['balance_to_curb_mm']} mm to the curb, space checks: {'; '.join(r['misses']) or 'pass'}"); last = n
    z = [max(R.decay(o[f"{key}|{d}|{s}"], f)["left"] for d, (_, f) in KIND.items()) for s in ("105", "88")]
    out.append(f"    {c:56} axle {a:.2f} m  {t['m']:.0f} kg  yaw inertia {t['iz']:.0f}  tongue {t['tongue'] * 2.20462:.0f} lb {t['frac']:.1%}  worst swing left 105 / 88 km/h {z[0]:.2%} / {z[1]:.2%}")
rows = list(csv.DictReader(open(HERE / "uncounted.csv", encoding="utf-8"))); s = [sum(float(x[k]) for x in rows) for k in ("low_kg", "likely_kg", "high_kg")]; now = sum(i[0] for i in it); cap = K.v("chassis", "design_mass")
sd = sum(((float(x["high_kg"]) - float(x["low_kg"])) / 4) ** 2 for x in rows) ** .5; mean = sum(s) / 3      # each item as a triangle between low, likely and high
out.append(f"Uncounted weight, kg: all low {s[0]:.0f}, likely {s[1]:.0f}, all high {s[2]:.0f}; if the items vary on their own, about plus or minus {2 * sd:.0f}; average expected {mean:.0f}")
out += [f"    {k}: ready to tow {now + a:.0f} kg, margin {1 - (now + a) / cap:.1%}, gap to 10% {now + a - .9 * cap:.0f} kg" for k, a in zip(("all low", "likely", "average expected", "all high"), (s[0], s[1], mean, s[2]))]
print("\n".join(out)); (HERE / "options_exits.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
