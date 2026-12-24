# SPDX-License-Identifier: GPL-3.0-or-later
"""What would make the 8.0 m bumper-pull more forgiving: more weight on the hitch, spring bars, axles further apart, a longer tongue. Worst sway loading case only (all belongings at the rear wall), 88 km/h, 5,670 kg, 'like for like' weights of compare_cases.yaml. SIMULATED, rough: a longer tongue adds no weight here.
Run with the toolset loaded:  python sim/towing/bumper_ways.py     writes results/bumper_ways.{txt,json}"""
import json
import numpy as np
from scipy.stats import qmc
import compare_cases as K, gooseneck as Q, layout_final as A, linear as L, run_all as R
BASE = K.C["trailers"]["bumper-pull 8.0 m, high"]; GAP0 = Q.T["axle_spacing"]
CASES = [(f"{s:.1%} on the hitch", s, 0, 0, 0) for s in (.13, .14, .145, .15)] + [(f"{s:.1%}, bars giving back half", s, .5, 0, 0) for s in (.13, .14, .145, .15)] + [("14.0%, axles 0.3 m further apart", .14, 0, .3, 0), ("14.0%, tongue 0.5 m longer", .14, 0, 0, .5), ("14.0%, tongue 1.0 m longer", .14, 0, 0, 1.0), ("14.0%, bars and tongue 0.5 m longer", .14, .5, 0, .5), ("14.5%, bars and tongue 0.5 m longer", .145, .5, 0, .5), ("14.0%, bars, tongue 0.5 m longer, axles 0.3 m further apart", .14, .5, .3, .5)]


def body(longer): return {**BASE, **{k: BASE[k] + longer for k in ("nose", "front", "rear", "cg_x")}}


def main():
    out, js, info, res = [], [], [], {}; say = lambda s: (print(s), out.append(s)); X = qmc.scale(qmc.Sobol(8, seed=1).random(512), A.LO, A.HI)
    for n, s, b, gap, tong in CASES:
        d = body(tong); Q.T["axle_spacing"] = GAP0 + gap; ov, zh = K.setup(d); a = d["cg_x"] / (1 - s); p, t = K.state(d, a), K.state(d, a, "rear")
        def fit(g, name=None, b=b, p=p, a=a, t=t, ov=ov):                                       # bars are set once, with the house loaded as planned
            if not b: return 0.0, g
            f = Q.rig(p, a, name or A.SHORT, tk=dict(overhang=ov)); M = K.bars(f, p, a, b)[0]; o = g["e"] + g["truck_axles"][1][0]; return K.bars(g, t, a, M * (1 + o / a) / (t["tongue"] * 9.81 * o))
        for j in A.jobs(n, t, a, over=ov) + A.nudges(n, t, a, over=ov): M, g = fit(j["rig"], A.TR[j["name"].split("|")[1]][0]); js.append({**j, "zh": zh, "rig": g, "bars": M})
        info.append((n, d, a, t, ov, fit, GAP0 + gap))
    o = R.chrono(js); say("88 km/h, 5,670 kg, all belongings at the rear wall. Swing left: long bed / short bed / short bed with soft springs (limit 5%); varied sets that pass with normal / soft springs")
    for n, d, a, t, ov, fit, sp in info:
        Q.T["axle_spacing"] = sp; K.setup(d); v = A.show(o, n)["88"]; z = []; gap = [L.sway(fit(Q.rig(t, a, A.TR[tn][0], tk=dict(overhang=ov)), A.TR[tn][0])[1], K.V)[0] - R.decay(o[f"{n}|{tn}|nudge88"], 3.2)["zeta"] for tn in A.HARD]
        for x in X: Q.T["aero_x"] = d["nose"] + x[6] * (d["rear"] - d["nose"]); z.append(L.sway(fit(Q.rig(t, a, tk=dict(overhang=ov + x[3], wheelbase=x[4], mass=x[5], stiff=(x[1], x[7])), tyre=x[0], iz=x[2]))[1], K.V)[0])
        u = K.rule(d, a); r = res[n] = dict(axle=a, planned=K.state(d, a)["tongue"], rear=t["tongue"], left=v, gap=gap, passes=[float((np.array(z) >= R.NEED + g).mean()) for g in gap], rule=u)
        say(f"{n:62} axles {a:.2f} m, hitch {r['planned']:.0f} kg: " + " / ".join("UNREAD" if q != q else f"{q:.1%}" for q in v) + "; varied %.0f%% / %.0f%%" % tuple(100 * q for q in r["passes"]) + f"; belongings that may move to the front {min(u['move'], 270):.0f} of 270 kg, or {u['add']:.0f} kg added there")
    Q.T["axle_spacing"] = GAP0
    (R.OUT / "bumper_ways.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n"); (R.OUT / "bumper_ways.json").write_text(json.dumps(res, indent=1), encoding="utf-8", newline="\n")


if __name__ == "__main__": main()
