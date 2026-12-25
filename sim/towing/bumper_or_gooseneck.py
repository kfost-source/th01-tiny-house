# SPDX-License-Identifier: GPL-3.0-or-later
"""Trailer E (bumper-pull, 8.0 m body) and trailer C (gooseneck) of DEC-020 through the same harder sway tests. SIMULATED from ASSUMED places.
Masses of both come from sim/gooseneck/study.py; tests, trucks and tyres from gooseneck.yaml. The only differences are the trailer and where it is hitched.
Run with the toolset loaded:  python sim/towing/bumper_or_gooseneck.py     writes results/bumper_or_gooseneck.{txt,json}"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "gooseneck"))
import numpy as np
from scipy.optimize import brentq
from scipy.stats import qmc
import gooseneck as Q, linear as L, run_all as R, study as ST
from loads import I, axle_for, props
D = I["disturbances"]; T = R.T; BALL = 1.35                         # m, truck's rear axle to a bumper ball, as in sim/gooseneck/inputs.yaml
KINDS = dict(turn=(dict(steer=D["steer"]), 1 + 1 / D["steer"]["hz"]), gust=(dict(gust=D["gust"]), 1 + D["gust"]["time"]), passing=(dict(**{"pass": D["pass"]}), 1 + 1 / D["pass"]["hz"]))
TRUCKS = {"long bed": (Q.MAIN, 2.0), "short bed": ("three-quarter-ton, short bed", 2.0), "short bed, soft springs": ("three-quarter-ton, short bed", 1.5)}
SPEED = {"105": R.V, "88": R.SLOW}; LOFT_EXTRA = 35                # kg of bedding and clothes over the truck; the study already puts bed, rail, ladder and lining there
OPT = {}
for key, name, plan, low in (("E bumper-pull", "E bumper-pull, longer body", .13, .115), ("C gooseneck", "C gooseneck, bed over truck, 8.6 m", .19, .17)):
    o = ST.C["options"][name]; d = ST.design(name, o); f, r = o["neck"], o["neck"] + o["body"]; ball = o["kind"] == "ball"
    ex = [] if ball else [(LOFT_EXTRA, .98, 2.3, 2.0), (-LOFT_EXTRA, (f + r) / 2, 1.4, .9 * (r - f))]
    area = o["body"] * 2.7 if ball else None; air = (area, f + .4 * o["body"]) if ball else None
    if not ball: Q.air(r); air = (T["aero_area"], T["aero_x"])
    OPT[key] = dict(items=d["items"] + ex, full=d["full"] + ex, f=f, r=r, over=BALL if ball else -.05, zh=.5 if ball else Q.N["hitch_z"], air=air, plan=plan, low=low)

OPT["C heavier over truck"] = {**OPT["C gooseneck"], "items": Q.items(total=5160, fill="lower", over=100), "full": Q.items(total=Q.CAP, fill="lower", over=100)}      # the mass model of gooseneck.py: more shell weight over the truck


def slide(it, p, m): return it + [(-m, (p["f"] + p["r"]) / 2, 1.3, .8 * (p["r"] - p["f"])), (m, p["r"] - .4, 1.3, .6)]


def main():
    js, info, out, res = [], [], [], {}; say = lambda s: (print(s), out.append(s))
    for n, p in OPT.items():
        T["aero_area"], T["aero_x"] = p["air"]
        for wn in ("items", "full"):
            it = p[wn]; a = axle_for(it, p["plan"]); m = brentq(lambda q: props(slide(it, p, q), a)["frac"] - p["low"], 0, 2500)
            for c, q in (("as planned", it), ("10% of the cargo at the rear wall", slide(it, p, 27)), ("all cargo at the rear wall", slide(it, p, 270)), (f"load slid back to {p['low']:.1%}", slide(it, p, m))):
                t = props(q, a); key = f"{n}|{'likely' if wn == 'items' else 'cap'}|{c}"; info.append((key, n, a, t, m))
                for tn, (tk, hz) in TRUCKS.items():
                    g = Q.rig(t, a, tk, tk=dict(overhang=p["over"])); js.append({**Q.job(f"{key}|{tn}|nudge", g, t, R.V, steer=dict(amp=.002, hz=.5)), "T": 20, "hz2": hz, "zh": p["zh"]})
                    js += [{**Q.job(f"{key}|{tn}|{k}|{s}", g, t, u, **kw), "T": 20, "hz2": hz, "zh": p["zh"]} for k, (kw, _) in KINDS.items() for s, u in SPEED.items()]
    o = R.chrono(js); gap = {}
    for key, n, a, t, _ in info:
        T["aero_area"], T["aero_x"] = OPT[n]["air"]; z = R.decay(o[f"{key}|long bed|nudge"], 3.2)["zeta"]; gap[n] = max(gap.get(n, 0), L.sway(Q.rig(t, a, tk=dict(overhang=OPT[n]["over"])), R.V)[0] - z)
    say("the big model damps less than the flat one by up to: " + ", ".join(f"{k} {v:.3f}" for k, v in gap.items()))
    lo = [.79, .69, .9, -.10, 3.6, 3000, .25, .59]; hi = [1.40, 1.25, 1.25, .10, 4.5, 4300, .50, 1.25]; X = qmc.scale(qmc.Sobol(8, seed=1).random(256), lo, hi)
    for key, n, a, t, m in info:
        p = OPT[n]; T["aero_area"], T["aero_x"] = p["air"]; r = res[key] = dict(axle=a, kg=t["m"], share=t["frac"], hitch_kg=t["tongue"], iz=t["iz"], slid_for_lowest=m); txt = []
        for tn in TRUCKS:
            w = {}
            for s in SPEED:
                z = {k: None if (q := o[f"{key}|{tn}|{k}|{s}"])["folded"] else R.decay(q, f)["left"] for k, (_, f) in KINDS.items()}; v = list(z.values())
                w[s] = None if any(x is None or x != x for x in v) else max(v); r[f"{tn}|{s}"] = dict(worst=w[s], each=z)
            txt.append(f"{tn} " + " / ".join(("GROWS" if any(q is None or q > 1 for q in r[f"{tn}|{s}"]["each"].values()) else "UNREAD") if v is None else f"{v:.1%}" for s, v in w.items()))
        ok = []; nose = p["f"] if p["zh"] == .5 else Q.S["nose"]
        for x in X:
            T["aero_x"] = nose + x[6] * (p["r"] - nose); g = Q.rig(t, a, tk=dict(overhang=p["over"] + x[3], wheelbase=x[4], mass=x[5], stiff=(x[1], x[7])), tyre=x[0], iz=x[2]); ok.append([L.sway(g, u)[0] for u in SPEED.values()])
        z = np.array(ok); r["pass"] = [float(v) for v in (z >= R.NEED + gap[n]).mean(0)]; r["pass_simple"] = [float(v) for v in (z >= R.NEED).mean(0)]
        say(f"{key:52} {t['m']:.0f} kg, axles {a:.2f} m, {t['frac']:.1%} = {t['tongue']:.0f} kg, Iz {t['iz']:.0f}: worst of three, left at 105 / 88: " + "; ".join(txt) + "; inputs varied pass %.0f%% / %.0f%%" % tuple(100 * v for v in r["pass"]) + " (flat limit alone %.0f%% / %.0f%%)" % tuple(100 * v for v in r["pass_simple"]))
    (R.OUT / "bumper_or_gooseneck.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n"); (R.OUT / "bumper_or_gooseneck.json").write_text(json.dumps(res, indent=1), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
