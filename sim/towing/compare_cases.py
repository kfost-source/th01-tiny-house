# SPDX-License-Identifier: GPL-3.0-or-later
"""The trailers of compare_cases.yaml through the same tests at 88 km/h: sway loaded as planned, with all belongings at the rear or front wall, and with the hitch share two points lower; varied inputs; tipping. SIMULATED.
Run with the toolset loaded:  python sim/towing/compare_cases.py [direct]     writes results/compare_cases.{txt,json}"""
import json, sys
import numpy as np, yaml
from scipy.stats import qmc
import gooseneck as Q, linear as L, layout_final as A, run_all as R
C = yaml.safe_load((A.HERE / "compare_cases.yaml").read_text(encoding="utf-8")); V = C["speed"]


def state(d, a, load="planned"):
    """House numbers with the axles at a. rear, front: all belongings 0.4 m from that wall. low: load slid from the middle of the lower floor to the rear wall until the hitch share is two points lower."""
    if d.get("house"):
        A.use(d["house"]); A.BATTERY = a + d["battery"] if "battery" in d else None
        if load != "low": return A.props(A.load(5670, cargo_rear=float(load == "rear"), cargo_front=float(load == "front")), a)
        p = A.props(A.load(5670), a); d = {**d, "kg": p["m"], "cg_x": p["x"], "cg_z": p["z"], "iz": p["iz"]}
    m, x, f, r = d["kg"], d["cg_x"], d["front"], d["rear"]; iz = d["iz"]; k, b, c = 0, x, x
    if load in ("rear", "front"): k, c, b = C["cargo"], f + d["place"] * (r - f), r - .4 if load == "rear" else f + .4
    if load == "low": c, b = (f + r) / 2, r - .4; k = m * .02 * a / (b - c)
    x2 = x + k * (b - c) / m; iz += k * ((b - x) ** 2 - (c - x) ** 2) - m * (x2 - x) ** 2; s = 1 - x2 / a
    return dict(m=m, x=x2, z=d["cg_z"], iz=iz, tongue=m * s, frac=s, axles=m * (1 - s))


def setup(d):
    if d["kind"] == "ball": Q.T["aero_area"], Q.T["aero_x"] = (d["rear"] - d["front"]) * 2.7, d["front"] + .4 * (d["rear"] - d["front"])
    else: Q.T["aero_area"] = (d["rear"] - d["front"]) * 2.847 + (d["front"] - d["nose"]) * 1.647; Q.T["aero_x"] = d["nose"] + .4 * (d["rear"] - d["nose"])
    return (1.35, .5) if d["kind"] == "ball" else (-.05, Q.N["hitch_z"])


def rule(d, a):
    """Belongings that may move from their planned places to the front wall, and what may be added at the front wall, before the hitch passes its limit. kg."""
    t = state(d, a); f, r = d["front"], d["rear"]; room = d["hitch_max"] - t["tongue"]; place = f + d["place"] * (r - f)
    return dict(room=room, move=room * a / (place - f - .4), add=room / (1 - (f + .4) / a), per_cm=t["m"] * .01 / a)


def bars(g, t, a, share):
    """Couple of the spring bars that gives back this share of the load the tongue takes off the front axle, and the rig with its tyres stiffened or softened for the new loads (same load rule as the 3D model)."""
    xf, xr = g["truck_axles"][0][0], g["truck_axles"][1][0]; L_ = xf - xr; o = g["e"] + xr; T = t["tongue"] * 9.81; M = share * T * o; Mb = M / (1 + o / a)      # the bars also take M/a off the ball
    Ff0 = (g["m1"] * 9.81 * -xr - T * o) / L_; Fr0 = g["m1"] * 9.81 + T - Ff0; dF = Mb / L_ + Mb / a * o / L_; new = (Ff0 + dF, Fr0 - Mb / a - dF); s = lambda u: u * (1.3 - .3 * u)
    ax = t["axles"] * 9.81; return Mb, {**g, "truck_axles": [(x, c * s(n / f)) for (x, c), n, f in zip(g["truck_axles"], new, (Ff0, Fr0))], "trailer_axles": [(x, c * s((ax + Mb / a) / ax)) for x, c in g["trailer_axles"]]}


LOADS = ("planned", "rear", "front", "low")


def main():
    out, js, info, res = [], [], [], {}; say = lambda s: (print(s), out.append(s)); amps = (.03, .05, .06, .08)
    for n, d in C["trailers"].items():
        ov, zh = setup(d)
        for a in d["axles"]:
            for w in LOADS:
                t = state(d, a, w); k = f"{n}|{a}|{w}"; info.append((k, d, t, a, w, ov)); js += [{**j, "zh": zh} for j in A.jobs(k, t, a, over=ov)]
                if w in ("rear", "low"): js += [{**j, "zh": zh} for j in A.nudges(k, t, a, over=ov)]
                if a == d.get("bars_at"):
                    for q in C["bars"]: Mb, _ = bars(A.jobs(k, state(d, a), a, over=ov)[0]["rig"], state(d, a), a, q); js += [{**j, "name": j["name"].replace(k, f"{k}|bars{q}"), "zh": zh, "bars": Mb, "rig": bars(j["rig"], t, a, Mb / (t["tongue"] * 9.81 * (j["rig"]["e"] + j["rig"]["truck_axles"][1][0]) / (1 + (j["rig"]["e"] + j["rig"]["truck_axles"][1][0]) / a)))[1]} for j in A.jobs(k, t, a, over=ov)]
                if w == "planned": g = Q.rig(t, a, A.SHORT, tk=dict(overhang=ov)); js += [{**Q.job(f"{k}|swerve|{x}", g, t, V, steer=dict(amp=x, hz=.5)), "T": 8, "zh": zh} for x in amps] + [{**Q.job(f"{k}|turn", g, t, V, hold=dict(amp=.16, ramp=16.0)), "T": 17, "zh": zh}]
    o = R.chrono(js); X = qmc.scale(qmc.Sobol(8, seed=1).random(512), A.LO, A.HI); say("88 km/h, 5,670 kg. Swing left (limit 5%): long bed / short bed / short bed with soft springs; varied: 512 input sets that pass, with the body-roll loss of normal / soft springs")
    for k, d, t, a, w, ov in info:
        setup(d); v = A.show(o, k)["88"]; r = res[k] = dict(kg=t["m"], axle=a, share=t["frac"], hitch_kg=t["tongue"], left=v); line = f"{k:42} {t['frac']:.1%} = {t['tongue']:.0f} kg{' OVER ' + str(d['hitch_max']) if t['tongue'] > d.get('hitch_max', 1e9) + 1 else ''}: " + " / ".join("UNREAD" if x != x else f"{x:.1%}" for x in v)
        r["widest_deg"] = {q: max(float(np.degrees(np.abs(np.array(o[f"{k}|{tn}|{q}|88"]["hist"])[:, 1]).max())) for tn in A.TR) for q in A.KINDS}; line += "; widest angle to the truck, deg: " + ", ".join(f"{q} {x:.1f}" for q, x in r["widest_deg"].items())
        if w in ("rear", "low"):
            z = []; gap = [L.sway(Q.rig(t, a, A.TR[tn][0], tk=dict(overhang=ov)), V)[0] - R.decay(o[f"{k}|{tn}|nudge88"], 3.2)["zeta"] for tn in A.HARD]
            for x in X: Q.T["aero_x"] = d["nose"] + x[6] * (d["rear"] - d["nose"]); z.append(L.sway(Q.rig(t, a, tk=dict(overhang=ov + x[3], wheelbase=x[4], mass=x[5], stiff=(x[1], x[7])), tyre=x[0], iz=x[2]), V)[0])
            r["gap"] = gap; r["passes"] = [float((np.array(z) >= R.NEED + g).mean()) for g in gap]; line += "; varied %.0f%% / %.0f%%" % tuple(100 * q for q in r["passes"])
        if w == "planned":
            sw = {x: np.array(o[f"{k}|swerve|{x}"]["hist"]) for x in amps}; r["swerve"] = {str(x): [float(abs(h[:, 5]).max()), float(h[:, 7].min()), float(abs(h[:, 6]).max())] for x, h in sw.items()}; h = np.array(o[f"{k}|turn"]["hist"]); i = np.nonzero(h[:, 7] <= .01)[0]; r["turn_lift_g"] = float(abs(h[i[0], 5])) if len(i) else None
            line += "; swerves " + ", ".join(f"{g:.2f} g keeps {q:.0%}" for g, q, _ in r["swerve"].values()) + f"; tightening turn: a wheel lifts at {r['turn_lift_g'] or float('nan'):.2f} g"
        if a == d.get("bars_at"):
            for q in C["bars"]: v = A.show(o, f"{k}|bars{q}")["88"]; r[f"bars{q}"] = v; line += f"; spring bars giving back {q:.0%}: " + " / ".join("UNREAD" if x != x else f"{x:.1%}" for x in v)
        say(line)
        if w == "planned": r["rule"] = u = rule(d, a); say(f"    room to {d['hitch_max']} kg: {u['room']:.0f} kg; of {C['cargo']} kg belongings {u['move']:.0f} may move to the front wall, or {u['add']:.0f} kg may be added there; centre of mass 1 cm further forward puts {u['per_cm']:.0f} kg on the hitch")
    (R.OUT / "compare_cases.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n"); (R.OUT / "compare_cases.json").write_text(json.dumps(res, indent=1), encoding="utf-8", newline="\n")


def direct(n=64):
    """64 varied input sets in the 3D model itself, all belongings at the rear wall, lane change only."""
    out, js, info, res = [], [], [], {}; say = lambda s: (print(s), out.append(s)); X = qmc.scale(qmc.Sobol(8, seed=1).random(n), A.LO, A.HI)
    for k, a in (("gooseneck, battery behind the wheels", 5.67), ("bumper-pull, battery behind the wheels", 7.74)):
        d = C["trailers"][k]; ov, zh = setup(d); t = state(d, a, "rear"); info.append(f"{k}|{a}")
        for i, x in enumerate(X):
            Q.T["aero_x"] = d["nose"] + x[6] * (d["rear"] - d["nose"]); g = Q.rig(t, a, tk=dict(overhang=ov + x[3], wheelbase=x[4], mass=x[5], stiff=(x[1], x[7])), tyre=x[0], iz=x[2])
            js += [{**Q.job(f"{k}|{a}|{i}|{h}", g, t, V, steer=dict(A.D["steer"])), "T": 14, "hz2": h, "zh": zh} for h in (2.0, 1.5)]
    o = R.chrono(js); say(f"{n} varied input sets in the 3D model, 88 km/h, 5,670 kg, all belongings at the rear wall, lane change: sets that pass with normal / soft springs")
    for k in info: v = [np.array([A.left(o[f"{k}|{i}|{h}"], A.KINDS["turn"][1]) for i in range(n)]) for h in (2.0, 1.5)]; res[k] = [float((q <= .05).mean()) for q in v]; say(f"{k:46} {res[k][0]:.0%} / {res[k][1]:.0%}; middle {np.nanmedian(v[0]):.1%} / {np.nanmedian(v[1]):.1%}; unread {sum(int(np.isnan(q).sum()) for q in v)}")
    (R.OUT / "compare_direct.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n"); (R.OUT / "compare_direct.json").write_text(json.dumps(res, indent=1), encoding="utf-8", newline="\n")


if __name__ == "__main__": direct() if sys.argv[1:] == ["direct"] else main()
