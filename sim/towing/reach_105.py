# SPDX-License-Identifier: GPL-3.0-or-later
"""The gooseneck house with the draft interior (layout_a.csv): does the power locker on the front wall count as weight over the truck, and what would bring it to 105 km/h?
SIMULATED from ASSUMED places, tyres, springs and trucks.  python sim/towing/reach_105.py [layout|levers|pack|checks]     writes results/reach_105_*.{txt,json}"""
import csv, json, sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.stats import qmc
import gooseneck as Q, linear as L, run_all as R
from loads import I, axle_for, props
D, T, HERE = I["disturbances"], R.T, Path(__file__).resolve().parent; PIN = 2.437; PIN_MAX = 1191; F, REAR, NOSE = 2.30, 2.437 + 5.676 + .135, -.15   # m; room x = 0 lies 2.437 behind the pin. The deck is 200 mm shorter than in layout_a.csv: 2,450 inside
KINDS = dict(turn=(dict(steer=D["steer"]), 1 + 1 / D["steer"]["hz"]), gust=(dict(gust=D["gust"]), 1 + D["gust"]["time"]), passing=(dict(**{"pass": D["pass"]}), 1 + 1 / D["pass"]["hz"]))
SHORT = "three-quarter-ton, short bed"; TR = {"long bed": (Q.MAIN, 2.0), "short bed": (SHORT, 2.0), "short bed, soft springs": (SHORT, 1.5)}; SP = {"105": R.V, "88": R.SLOW}
ROWS = [(r["budget_line"], r["item"], float(r["kg"]), r["room_x_mm"], float(r["above_road_mm"]) / 1e3, float(r["length_mm"]) / 1e3) for r in csv.DictReader(open(HERE / "layout_a.csv", encoding="utf-8"))]
WALL = ("power locker", "outdoor units"); MID = (F + REAR) / 2


def load(locker=None, deck=0.0, total=None, cargo_rear=0.0):
    """locker: another place for the 152 kg on the front wall, m behind the pin. deck: kg moved from the lower floor to over the truck. Both keep the weight."""
    out = []
    for g, n, kg, x, z, ln in ROWS:
        x = "axle" if x == "axle" else float(x) / 1e3 + PIN
        if x != "axle" and x < 1.4: x += .15                       # bed and other things over the truck move back with the shorter deck
        if n == "deck shell": kg *= 2.45 / 2.65
        if n in WALL and locker is not None: x = locker
        if g == "shell": b = (F, REAR, .7, 3.547, 2) if n == "lower shell" else (NOSE, F, 1.9, 3.547, 1); ln = Q.as_len(Q.panels(*b)[3])      # shell weight sits in the panels
        if g == "cargo" and cargo_rear: out.append((kg * cargo_rear, REAR - .4, 1.3, .6)); kg *= 1 - cargo_rear
        out.append((kg, x, z, ln))
    out += [(deck, .98, 2.3, 2.0), (-deck, MID, 1.4, .9 * (REAR - F))]
    if total: out.append((total - sum(i[0] for i in out), MID, 1.2, REAR - F))
    return out


def jobs(key, t, a, speeds=("105", "88"), trucks=TR, tyre=1.0, hz=None, zeta=None, gap=None, over=None, axles=None, track=None, control=None):
    js = []; old = T["axle_spacing"]; T["axle_spacing"] = gap or old
    for tn, (tk, h) in trucks.items():
        g = Q.rig(t, a, tk, tk=dict(overhang=over) if over is not None else None, tyre=tyre)
        if axles == 3: c = sum(c for _, c in g["trailer_axles"]) / 3; g["trailer_axles"] = [(a + k * T["axle_spacing"], c) for k in (-1, 0, 1)]
        for s in speeds: js += [{**Q.job(f"{key}|{tn}|{k}|{s}", g, t, SP[s], **kw), "T": 14, "hz2": h if hz is None else h * hz / 2.0, **({"zeta2": zeta} if zeta else {}), **({"track2": track} if track else {}), **({"sway_control": control} if control else {})} for k, (kw, _) in KINDS.items()]
    T["axle_spacing"] = old; return js


def worst(o, key, s, tn):
    """The most swing left of the three disturbances. Too few swings to count: 0 if under 0.5% of the peak angle is left after 8 s, otherwise unread."""
    v = []
    for k, (_, f) in KINDS.items():
        q = o[f"{key}|{tn}|{k}|{s}"]; x = R.decay(q, f)["left"]; h = np.abs(np.array(q["hist"])); late = h[h[:, 0] > 8, 1]
        v.append(0.0 if x != x and not q["folded"] and len(late) and late.max() < .005 * h[:, 1].max() else x)
    return float("nan") if any(x != x for x in v) else max(v)


def show(o, key, speeds=("105", "88"), trucks=TR): return {s: [round(worst(o, key, s, tn), 4) for tn in trucks] for s in speeds}
def text(w): return "; ".join(f"{s}: " + " / ".join("UNREAD" if v != v else f"{v:.1%}" for v in x) for s, x in w.items())


def layout():
    js, info, out = [], [], []; say = lambda s: (print(s), out.append(s)); Q.air(REAR)
    cs = {"as drawn": {}, "locker and units spread along the lower floor": dict(locker=MID), "locker and units at the axles": dict(locker=5.74), "locker and units over the truck": dict(locker=.98),
          "as drawn, 50 kg more over the truck": dict(deck=50), "locker to the lower floor, 50 kg more over the truck": dict(locker=MID, deck=50)}
    for wn, tot in (("draft weight", None), ("12,500 lb", Q.CAP)):
        for c, kw in cs.items():
            for sh in (.19, .17):
                it = load(total=tot, **kw); a = axle_for(it, sh); t = props(it, a); info.append((f"{wn}|{c}|{sh:.0%} on the hitch", t, a))
        it = load(total=tot); a = axle_for(it, .19); t = props(load(total=tot, cargo_rear=1), a); info.append((f"{wn}|as drawn, axles for 19%, all cargo at the rear wall", t, a))
    for k, t, a in info: js += jobs(k, t, a)
    o = R.chrono(js); res = {}; say("swing left after three cycles, limit 5%: long bed / short bed / short bed with soft springs; worst of lane change, gust, passing truck")
    for k, t, a in info: w = show(o, k); res[k] = dict(kg=t["m"], axle=a, share=t["frac"], hitch_kg=t["tongue"], iz=t["iz"], damping=L.sway(Q.rig(t, a), R.V)[0], left=w); say(f"{k:88} {t['m']:.0f} kg, axles {a:.2f} m, {t['frac']:.1%} = {t['tongue']:.0f} kg, Iz {t['iz']:.0f}, flat damping 105 {res[k]['damping']:.3f}; {text(w)}")
    save("layout", out, res)


LEVERS = {                                                          # keyword arguments, kg added (ASSUMED), what it is. "place" changes the load, "plan" the hitch shares (planned, lowest)
    "nothing changed": ({}, 0), "locker and units down to the lower floor": (dict(place=dict(locker=MID)), 0), "hitch share 20%, never under 18%": (dict(plan=(.20, .18)), 0), "hitch share 20%, never under 19%": (dict(plan=(.20, .19)), 0),
    "house springs 1.25 times the ride frequency": (dict(hz=2.5), 5), "twice the shock absorbers": (dict(zeta=.5), 15), "both springs and shock absorbers": (dict(hz=2.5, zeta=.5), 20), "wheels 100 mm further apart": (dict(track=2.12), 10),
    "tyres 15% stiffer sideways": (dict(tyre=1.15), 25), "axles 1.25 m apart instead of 0.90": (dict(gap=1.25), 10), "three axles": (dict(axles=3, tyre=1.10), 170), "ball 150 mm ahead of the truck's axle": (dict(over=-.15), 0),
    "sway control, brake lag 0.15 s": (dict(control=dict(gain=4.0, threshold=.03, max=.35, lag=.15)), 8), "sway control, brake lag 0.30 s": (dict(control=dict(gain=4.0, threshold=.03, max=.35, lag=.30)), 8), "sway control, brake lag 0.60 s": (dict(control=dict(gain=4.0, threshold=.03, max=.35, lag=.60)), 8)}
HARD = {k: TR[k] for k in ("long bed", "short bed, soft springs")}


def slid(place, plan, total=None):
    """Axles set for the planned share, then load slid from the whole lower floor to the rear wall until only the lowest share is left."""
    it = load(total=total, **place); a = axle_for(it, plan[0]); f = lambda m: it + [(-m, MID, 1.3, .8 * (REAR - F)), (m, REAR - .4, 1.3, .6)]
    return props(f(brentq(lambda m: props(f(m), a)["frac"] - plan[1], 0, 3000)), a), a


def levers():
    js, info, out, res = [], [], [], {}; say = lambda s: (print(s), out.append(s)); Q.air(REAR)
    for n, (kw, kg) in LEVERS.items():
        kw = dict(kw); place, plan = kw.pop("place", {}), kw.pop("plan", (.19, .17)); t, a = slid(place, plan); info.append((n, kg, plan, t, a)); js += jobs(n, t, a, ("105",), HARD, **kw)
    o = R.chrono(js); say("draft weight, load slid back until the lowest hitch share is left, 105 km/h. Swing left (limit 5%): long bed / short bed with soft springs; the levers' own weight is not in the runs")
    for n, kg, plan, t, a in info:
        w = show(o, n, ("105",), HARD)["105"]; b = max(o[f"{n}|{tn}|{k}|105"]["sway_brake"] for tn in HARD for k in KINDS); res[n] = dict(added_kg=kg, plan=plan, axle=a, left=w, sway_brake=b)
        say(f"{n:46} about +{kg:3} kg, planned {plan[0]:.0%}, lowest {plan[1]:.0%}, axles {a:.2f} m: " + " / ".join(f"{x:.1%}" for x in w) + (f", brakes used up to {b:.2f} of the wheel load" if b else ""))
    save("levers", out, res)


PACK = {"as drawn, 19 / 17%": ({}, (.19, .17), {}), "as drawn, 20 / 18%": ({}, (.20, .18), {}), "as drawn, 20 / 19%": ({}, (.20, .19), {}), "as drawn, 21 / 20%": ({}, (.21, .20), {}), "locker down, 19 / 17%": (dict(locker=MID), (.19, .17), {}), "locker down, 20 / 18%": (dict(locker=MID), (.20, .18), {}),
        "locker down, 20 / 19%": (dict(locker=MID), (.20, .19), {}), "as drawn, 20 / 19%, stiffer springs": ({}, (.20, .19), dict(hz=2.5)), "locker down, 20 / 18%, stiffer springs": (dict(locker=MID), (.20, .18), dict(hz=2.5)), "locker down, 20 / 19%, stiffer springs": (dict(locker=MID), (.20, .19), dict(hz=2.5)),
        "locker down, 20 / 19%, stiffer springs, sway control": (dict(locker=MID), (.20, .19), dict(hz=2.5, control=dict(gain=4.0, threshold=.03, max=.35, lag=.30)))}


def pack():
    js, info, out, res = [], [], [], {}; say = lambda s: (print(s), out.append(s)); Q.air(REAR)
    for wn, tot in (("draft weight", None), ("12,500 lb", Q.CAP)):
        for n, (place, plan, kw) in PACK.items():
            t, a = slid(place, plan, tot); k = f"{wn}|{n}"; info.append((k, plan, kw, t, a)); js += jobs(k, t, a, ("105",), **kw)
            if "control" not in kw: js += [{**j, "name": f"{k}|{tn}|nudge", "steer": dict(amp=.002, hz=.5)} for tn in HARD for j in jobs(k, t, a, ("105",), {tn: TR[tn]}, **kw)[:1]]
    o = R.chrono(js); X = qmc.scale(qmc.Sobol(8, seed=1).random(512), [.79, .69, .9, -.10, 3.6, 3000, .25, .59], [1.40, 1.25, 1.25, .10, 4.5, 4300, .50, 1.25])
    say("hitch shares are planned / lowest; load slid back to the lowest. 105 km/h, swing left (limit 5%): long bed / short bed / short bed with soft springs. Then the share of 512 sets of varied inputs that passes, with the body-roll loss of normal / of soft springs")
    for k, plan, kw, t, a in info:
        w = show(o, k, ("105",))["105"]; res[k] = dict(kg=t["m"], axle=a, hitch_kg=t["tongue"], planned_hitch_kg=plan[0] * t["m"], left=w); line = f"{k:66} {t['m']:.0f} kg, axles {a:.2f} m, on the hitch {t['tongue']:.0f} kg, planned {plan[0] * t['m']:.0f}: " + " / ".join(f"{x:.1%}" for x in w)
        if "control" not in kw:
            gap = [L.sway(Q.rig(t, a, TR[tn][0]), R.V)[0] - R.decay(o[f"{k}|{tn}|nudge"], 3.2)["zeta"] for tn in HARD]; z = []
            for x in X: T["aero_x"] = NOSE + x[6] * (REAR - NOSE); z.append(L.sway(Q.rig(t, a, tk=dict(overhang=-.05 + x[3], wheelbase=x[4], mass=x[5], stiff=(x[1], x[7])), tyre=x[0], iz=x[2]), R.V)[0])
            Q.air(REAR); ps = [float((np.array(z) >= R.NEED + g).mean()) for g in gap]; res[k].update(gap=gap, passes=ps); line += f"; varied {ps[0]:.0%} / {ps[1]:.0%}"
        say(line)
    save("pack", out, res)


def checks():
    """The proposed package with things in the wrong places, a heavier deck and softer trailer tyres."""
    js, info, out, res = [], [], [], {}; say = lambda s: (print(s), out.append(s)); Q.air(REAR); base = dict(locker=MID); kw = dict(hz=2.5)
    for wn, tot in (("draft weight", None), ("12,500 lb", Q.CAP)):
        it = load(total=tot, **base); a = axle_for(it, .20); cargo = sum(r[2] for r in ROWS if r[0] == "cargo")
        front = [(-cargo, MID, 1.3, 3.0), (cargo, F + .4, 1.3, .6)]
        for n, q, ty in (("as planned", it, 1), ("all cargo at the rear wall", load(total=tot, cargo_rear=1, **base), 1), ("all cargo at the front of the lower floor", it + front, 1), ("100 kg more over the truck", load(total=tot, deck=100, **base), 1), ("trailer tyres 20% softer", it, .8),
                         ("all cargo at the rear wall, trailer tyres 20% softer", load(total=tot, cargo_rear=1, **base), .8)):
            t = props(q, a); k = f"{wn}|{n}"; info.append((k, t)); js += jobs(k, t, a, tyre=ty, **kw)
    o = R.chrono(js); say(f"locker and units on the lower floor, axles for 20%, springs 1.25 times the ride frequency; hitch limit {PIN_MAX} kg. Swing left: long bed / short bed / short bed with soft springs")
    for k, t in info: w = show(o, k); res[k] = dict(share=t["frac"], hitch_kg=t["tongue"], left=w); say(f"{k:66} {t['frac']:.1%} = {t['tongue']:.0f} kg on the hitch{' OVER THE LIMIT' if t['tongue'] > PIN_MAX else ''}; {text(w)}")
    save("checks", out, res)


def save(n, out, res):
    (R.OUT / f"reach_105_{n}.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n"); (R.OUT / f"reach_105_{n}.json").write_text(json.dumps(res, indent=1), encoding="utf-8", newline="\n")


if __name__ == "__main__": {"layout": layout, "levers": levers, "pack": pack, "checks": checks}[sys.argv[1]]()
