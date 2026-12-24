# SPDX-License-Identifier: GPL-3.0-or-later
"""The merged interior with the heavier chassis (layout_c.csv: "A Rear window" of interior/masses.csv, 2026-12-24; chassis 1,330 kg, its extra 80 kg split 42 neck, 38 lower frame by us).
Sway at 88 km/h, varied inputs, hitch load and loading rule, tipping. SIMULATED from ASSUMED places, tyres, springs and trucks.
Run with the toolset loaded:  python sim/towing/layout_final.py [sway|inputs|direct|tip|hitch]     writes results/layout_final_*.{txt,json}"""
import csv, json, sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.stats import qmc
import gooseneck as Q, linear as L, run_all as R
from loads import I, axle_for, props
HERE = Path(__file__).resolve().parent; D = I["disturbances"]; PIN = 2.437; F, REAR, NOSE = 2.30, PIN + 5.676 + .135, -.15; MID = (F + REAR) / 2; AX = 5.85      # m behind the pin; room x = 0 lies 2.437 behind it
B = [(r["budget_line"], r["item"], float(r["kg"]), r["room_x_mm"], float(r["above_road_mm"]) / 1e3, float(r["length_mm"]) / 1e3) for r in csv.DictReader(open(HERE / "layout_c.csv", encoding="utf-8"))]
KINDS = dict(turn=(dict(steer=D["steer"]), 1 + 1 / D["steer"]["hz"]), gust=(dict(gust=D["gust"]), 1 + D["gust"]["time"]), passing=(dict(**{"pass": D["pass"]}), 1 + 1 / D["pass"]["hz"]))
SHORT = "three-quarter-ton, short bed"; TR = {"long bed": (Q.MAIN, 2.0), "short bed": (SHORT, 2.0), "short bed, soft springs": (SHORT, 1.5)}; HARD = {k: TR[k] for k in ("long bed", "short bed, soft springs")}; SP = {"105": R.V, "88": R.SLOW}
FRONT = [(50, NOSE, 2.7, .1), (-50, F, 2.7, .1)]                     # upper front wall, 1.68 x 2.42 m at 12.4 kg/m2: the list counts it with the lower shell, but it stands at the nose


def place(g, n, x, ln):
    """The list gives the shell and neck rough centres. Here the shell's weight sits in its panels and the neck between pin and front wall."""
    if n == "lower shell": return MID, Q.as_len(Q.panels(F, REAR, .7, 3.547, 2)[3])
    if n == "deck shell": return (NOSE + F) / 2, Q.as_len(Q.panels(NOSE, F, 1.9, 3.547, 0)[3])
    return (F / 2, F) if n == "neck" else (x, ln)


def jobs(key, t, a, speeds=("88",), trucks=TR, hz=2.0, over=None):
    js = []
    for tn, (tk, h) in trucks.items():
        g = Q.rig(t, a, tk, tk=dict(overhang=over) if over is not None else None)
        js += [{**Q.job(f"{key}|{tn}|{k}|{s}", g, t, SP[s], **kw), "T": 14, "hz2": h * hz / 2.0} for s in speeds for k, (kw, _) in KINDS.items()]
    return js


def nudges(key, t, a, s="88", **kw): return [{**j, "name": f"{key}|{tn}|nudge{s}", "steer": dict(amp=.002, hz=.5)} for tn in HARD for j in jobs(key, t, a, (s,), {tn: TR[tn]}, **kw)[:1]]


def left(q, after):
    """Swing left after three cycles. Too few swings to count: 0 if under 0.5% of the peak angle is left after 8 s, otherwise worked out from the damping of the swings there are. Folded: endless."""
    if q["folded"]: return float("inf")
    d = R.decay(q, after); x, z = d["left"], d["zeta"]
    if x == x: return x
    h = np.abs(np.array(q["hist"])); return 0.0 if h[h[:, 0] > 8, 1].max() < .005 * h[:, 1].max() else float(np.exp(-2 * np.pi * R.NC * z / np.sqrt(1 - z * z)))


def worst(o, key, s, tn): v = [left(o[f"{key}|{tn}|{k}|{s}"], f) for k, (_, f) in KINDS.items()]; return float("nan") if any(x != x for x in v) else max(v)
def show(o, key, speeds=("88",)): return {s: [round(worst(o, key, s, tn), 4) for tn in TR] for s in speeds}
def text(w): return "; ".join(f"{s}: " + " / ".join("UNREAD" if v != v else f"{v:.1%}" for v in x) for s, x in w.items())


def load(total=None, cargo_rear=0.0, cargo_front=0.0, deck=0.0, power_z=None, units=None):
    """deck: kg moved from the lower floor to over the truck. power_z: another height for the power bay. units: another place for the climate units, m behind the pin."""
    out = []; cargo = sum(r[2] for r in B if r[0] == "cargo")
    for g, n, kg, x, z, ln in B:
        x = "axle" if x == "axle" else float(x) / 1e3 + PIN
        x, ln = place(g, n, x, ln)
        if n == "power bay" and power_z: z = power_z
        if n == "outdoor units" and units: x = units
        if g == "cargo": kg *= 1 - cargo_rear - cargo_front
        out.append((kg, x, z, ln))
    out += FRONT + [(cargo * cargo_rear, REAR - .4, 1.3, .6), (cargo * cargo_front, F + .4, 1.3, .6), (deck, .98, 2.3, 2.0), (-deck, MID, 1.4, .9 * (REAR - F))]
    if total: out.append((total - sum(i[0] for i in out), MID, 1.2, REAR - F))
    return out


def slid(plan, low, total=None, a=None, **k):
    it = load(total, **k); a = a or axle_for(it, plan); f = lambda m: it + [(-m, MID, 1.3, .8 * (REAR - F)), (m, REAR - .4, 1.3, .6)]
    return props(f(brentq(lambda m: props(f(m), a)["frac"] - low, -500, 3000)), a), a


def base(): Q.air(REAR); return [], [], {}


def save(n, out, res):
    (R.OUT / f"layout_final_{n}.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n"); (R.OUT / f"layout_final_{n}.json").write_text(json.dumps(res, indent=1), encoding="utf-8", newline="\n")


def sway():
    out, info, res = base(); say = lambda s: (print(s), out.append(s)); js = []
    for wn, tot in (("own weight", None), ("12,500 lb", Q.CAP)):
        for n, (kw, a) in {"axles as drawn": ({}, AX), "axles as drawn, all cargo at the rear wall": (dict(cargo_rear=1), AX), "axles as drawn, all cargo at the front of the lower floor": (dict(cargo_front=1), AX), "axles for 20%, all cargo at the rear wall": (dict(cargo_rear=1), axle_for(load(tot), .20))}.items():
            info.append((f"{wn}|{n}", props(load(tot, **kw), a), a, {}))
        for p, lo in ((.19, .17), (.20, .18), (.20, .19)):
            t, a = slid(p, lo, tot); info.append((f"{wn}|planned {p:.0%}, slid to {lo:.0%}", t, a, {}))
            if lo == .18: info.append((f"{wn}|planned {p:.0%}, slid to {lo:.0%}, stiffer springs", t, a, dict(hz=2.5)))
    for k, t, a, kw in info: js += jobs(k, t, a, ("105", "88"), **kw)
    o = R.chrono(js); say("swing left after three cycles, limit 5%: long bed / short bed / short bed with soft springs")
    for k, t, a, kw in info: w = show(o, k, ("105", "88")); res[k] = dict(kg=t["m"], axle=a, share=t["frac"], hitch_kg=t["tongue"], cg_z=t["z"], iz=t["iz"], left=w); say(f"{k:66} {t['m']:.0f} kg, axles {a:.2f} m, {t['frac']:.1%} = {t['tongue']:.0f} kg, height {t['z']:.2f} m; {text(w)}")
    save("sway", out, res)


NAMES = ("house tyres", "truck front tyres", "house yaw inertia", "ball behind the axle, m", "truck wheelbase, m", "truck weight, kg", "side wind place", "truck rear tyres"); LO, HI = [.79, .69, .9, -.10, 3.6, 3000, .25, .59], [1.40, 1.25, 1.25, .10, 4.5, 4300, .50, 1.25]


def varied(t, a, X, u=R.V):
    z = []
    for x in X: Q.T["aero_x"] = NOSE + x[6] * (REAR - NOSE); z.append(L.sway(Q.rig(t, a, tk=dict(overhang=-.05 + x[3], wheelbase=x[4], mass=x[5], stiff=(x[1], x[7])), tyre=x[0], iz=x[2]), u)[0])
    Q.air(REAR); return np.array(z)


def inputs():
    """Sets of varied inputs in the flat model, less the body-roll loss that the 3D model shows at the same speed."""
    out, info, res = base(); say = lambda s: (print(s), out.append(s)); X = qmc.scale(qmc.Sobol(8, seed=1).random(1024), LO, HI); js = []
    cs = {f"{p:.0%} / {lo:.0%}, {s} km/h": (p, lo, s) for p, lo, s in ((.19, .17, "88"), (.20, .18, "88"), (.20, .19, "88"), (.20, .19, "105"))}
    for n, (p, lo, s) in cs.items(): t, a = slid(p, lo); info.append((n, s, t, a)); js += nudges(n, t, a, s)
    o = R.chrono(js)
    for n, s, t, a in info:
        gap = [L.sway(Q.rig(t, a, TR[tn][0]), SP[s])[0] - R.decay(o[f"{n}|{tn}|nudge{s}"], 3.2)["zeta"] for tn in HARD]; z = varied(t, a, X, SP[s]); bad = z < R.NEED + gap[1]; U = (X - LO) / (np.array(HI) - LO)
        r = res[n] = dict(gap=gap, passes=[float((z >= R.NEED + g).mean()) for g in gap], fail_place={k: float(np.median(U[bad, i])) for i, k in enumerate(NAMES)}, by_tyre={f"{a_:.2f} to {b_:.2f}": float((~bad[(X[:, 0] >= a_) & (X[:, 0] < b_)]).mean()) for a_, b_ in ((.79, .9), (.9, 1.0), (1.0, 1.13), (1.13, 1.41))})
        say(f"{n}: pass {r['passes'][0]:.1%} with normal, {r['passes'][1]:.1%} with soft springs (body roll takes {gap[0]:.3f} / {gap[1]:.3f} of damping). Failing sets, middle place in each range (0 low, 1 high): " + ", ".join(f"{k} {v:.2f}" for k, v in r["fail_place"].items()) + ". Pass with soft springs by house tyre side stiffness (1 = 0.0995 per degree): " + ", ".join(f"{k} {v:.0%}" for k, v in r["by_tyre"].items()))
    g = res["20% / 18%, 88 km/h"]["gap"]
    for d in (0, 50, 100, 150, 200):
        a = axle_for(load(deck=d), .20); t, _ = slid(.20, .18, a=a, deck=d); z = varied(t, a, X, R.SLOW); ps = [float((z >= R.NEED + q).mean()) for q in g]; res[f"deck {d}"] = ps; say(f"{d:3} kg more over the truck, axles set again for 20%, slid to 18%, 88 km/h: pass {ps[0]:.0%} / {ps[1]:.0%}")
    save("inputs", out, res)


def tip():
    """A swerve (one sine of steering) that gets sharper until a house wheel leaves the road, and a slow steady turn that tightens."""
    out, info, res = base(); say = lambda s: (print(s), out.append(s)); js = []; amps = (.02, .03, .04, .05, .06, .08, .10, .12)
    cs = {"merged layout": ({}, 1), "power bay on the floor": (dict(power_z=1.15), 1), "merged layout, 12,500 lb": (dict(total=Q.CAP), 1), "merged layout, softer springs": ({}, .75), "merged layout, stiffer springs": ({}, 1.25)}
    for n, (kw, h) in cs.items():
        t = props(load(**kw), AX); info.append((n, t)); g = Q.rig(t, AX, SHORT)
        for s, u in SP.items():
            js += [{**Q.job(f"{n}|{s}|{x}", g, t, u, steer=dict(amp=x, hz=.5)), "T": 8, "hz2": 2.0 * h} for x in amps]
            js.append({**Q.job(f"{n}|{s}|turn", g, t, u, hold=dict(amp=.16, ramp=16.0)), "T": 17, "hz2": 2.0 * h})
    o = R.chrono(js); say("house wheels: the lightest wheel over its load at rest; 0 = off the road. Side pull on the house in g, lean in degrees. Short-bed truck, dry road")
    for n, t in info:
        for s in SP:
            r = []; lift = None
            for x in amps:
                h = np.array(o[f"{n}|{s}|{x}"]["hist"]); r.append((x, abs(h[:, 5]).max(), h[:, 7].min(), np.degrees(abs(h[:, 6]).max()), o[f"{n}|{s}|{x}"]["folded"]))
                if lift is None and h[:, 7].min() <= .01: lift = r[-1]
            h = np.array(o[f"{n}|{s}|turn"]["hist"]); k = np.nonzero(h[:, 7] <= .01)[0]; ok = h[h[:, 0] > 2]; steady = float(abs(h[k[0], 5])) if len(k) else None; res[f"{n}|{s}"] = dict(z=t["z"], swerve=[[float(q) for q in v] for v in r], turn_lift_g=steady, turn_max_g=float(abs(ok[:, 5]).max()))
            say(f"{n:40} {s:>3} km/h, height {t['z']:.2f} m: swerve " + "; ".join(f"{x:.2f} rad {g:.2f} g, {m:.2f}, {d:.1f} deg{' FOLDED' if fo else ''}" for x, g, m, d, fo in r) + f". Tightening turn: " + (f"a wheel lifts at {steady:.2f} g" if steady else f"no wheel lifts up to {abs(ok[:, 5]).max():.2f} g, where the tyres slide"))
    save("tip", out, res)


def direct(n=64):
    """The varied inputs at 88 km/h run in the 3D model itself, so without any allowance for body roll. Only the lane change, to keep the runs short."""
    out, js, res = [], [], {}; Q.air(REAR); say = lambda s: (print(s), out.append(s)); X = qmc.scale(qmc.Sobol(8, seed=1).random(n), LO, HI); info = []
    for p, lo in ((.19, .17), (.20, .18), (.20, .19)):
        t, a = slid(p, lo)
        for i, x in enumerate(X):
            Q.T["aero_x"] = NOSE + x[6] * (REAR - NOSE); g = Q.rig(t, a, tk=dict(overhang=-.05 + x[3], wheelbase=x[4], mass=x[5], stiff=(x[1], x[7])), tyre=x[0], iz=x[2]); info.append((lo, i, L.sway(g, R.SLOW)[0]))
            js += [{**Q.job(f"{lo}|{i}|{h}", g, t, R.SLOW, steer=dict(D["steer"])), "T": 14, "hz2": h} for h in (2.0, 1.5)]
        Q.air(REAR)
    o = R.chrono(js); say(f"{n} varied input sets at 88 km/h in the 3D model, lane change, draft weight; passes = at most 5% left after three cycles")
    for lo in (.17, .18, .19):
        for h in (2.0, 1.5):
            v = []; g = []
            for l_, i, z in info:
                if l_ != lo: continue
                q = o[f"{lo}|{i}|{h}"]; v.append(left(q, KINDS["turn"][1])); g.append(z - R.decay(q, KINDS["turn"][1])["zeta"])
            v = np.array(v); g = np.array(g); near = np.abs(np.array([z for l_, i, z in info if l_ == lo]) - R.NEED) < .06; r = res[f"{lo}|{h}"] = dict(passes=float((v <= .05).mean()), unread=int(np.isnan(v).sum()), worst=float(np.nanmax(v)), median=float(np.nanmedian(v)), gap=[float(np.nanmin(g)), float(np.nanmean(g[near])) if near.any() else None, float(np.nanmax(g))])
            say(f"{lo:.0%} on the hitch, springs {h} Hz: {r['passes']:.0%} pass, unread {r['unread']}, middle {r['median']:.1%}, worst {r['worst']:.1%}; flat minus 3D damping {r['gap']}")
    save("direct", out, res)


def hitch(limit=1191):
    """How much may be carried at the front of the lower floor (0.4 m behind its front wall) before the hitch passes the limit: belongings moved there from their planned places, or extra things put there."""
    out, _, res = base(); say = lambda s: (print(s), out.append(s)); cargo = sum(r[2] for r in B if r[0] == "cargo"); say(f"belongings in the list {cargo:.0f} kg; hitch limit {limit} kg")
    for wn, tot in (("own weight", None), ("12,500 lb", Q.CAP)):
        for a in (5.75, 5.80, 5.85, 5.90, 5.96):
            t = props(load(tot), a); room = limit - t["tongue"]; full = props(load(tot, cargo_front=1), a)["tongue"] - t["tongue"]; back = t["tongue"] - props(load(tot, cargo_rear=1), a)["tongue"]; rear = cargo * (t["tongue"] - .18 * t["m"]) / back; add = room / (1 - (F + .4) / a); deck = room / (1 - .98 / a)
            r = res[f"{wn}|{a:.2f}"] = dict(share=t["frac"], hitch_kg=t["tongue"], moved_kg=cargo * room / full, extra_front_kg=add, extra_deck_kg=deck, rear_kg=rear); say(f"{wn:10} axles {a:.2f} m: planned {t['frac']:.1%} = {t['tongue']:.0f} kg, room {room:.0f} kg; belongings that may move to the front {r['moved_kg']:.0f} kg of {cargo:.0f}; or extra weight at the front {add:.0f} kg, or over the truck {deck:.0f} kg; belongings that may move to the rear wall before the share falls to 18% {rear:.0f} kg" + ("" if t["m"] < Q.CAP - 1 else " (already at the weight limit, so only instead of something else)"))
    save("hitch", out, res)


if __name__ == "__main__": {"sway": sway, "inputs": inputs, "tip": tip, "hitch": hitch, "direct": direct}[sys.argv[1]]()
