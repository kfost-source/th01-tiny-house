# SPDX-License-Identifier: GPL-3.0-or-later
"""Sway of a gooseneck house at up to 12,500 lb, with the two models of run_all.py. SIMULATED from ASSUMED places, tyres and trucks.
Run with the toolset loaded:  python sim/towing/gooseneck.py     writes results/gooseneck.{txt,json,png}"""
import json, math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent.parent / "layout"))
import numpy as np, yaml
from scipy.optimize import brentq
from scipy.stats import qmc
import run_all as R, linear as L, check_layout as K
from loads import G, I, axle_for, props
N = yaml.safe_load((HERE / "gooseneck.yaml").read_text(encoding="utf-8")); S, TC, CAP = N["shape"], N["truck_common"], N["cap"]
W, LB, T = K.v("shell", "body_width") / 1000, 2.20462, R.T; MAIN = next(iter(N["trucks"])); B0, BL = K.v("shell", "body_front_x") / 1000, K.v("shell", "body_length") / 1000
OLD = (T["aero_area"], T["aero_x"] + I["longer_tongue"])


def panels(a, b, z0, z1, ends):
    """Shell panels of one box: area and centre and squared yaw radius about its own middle."""
    l, h = b - a, z1 - z0; p = [(2 * l * h, l * l / 12 + W * W / 4), (ends * W * h, W * W / 12 + l * l / 4), (2 * l * W, (l * l + W * W) / 12)]
    A = sum(q[0] for q in p); return A, (a + b) / 2, (z0 + z1) / 2, sum(x * k for x, k in p) / A


def as_len(k2): return math.sqrt(12 * k2 - (W - .35) ** 2)            # the length props() needs to give this yaw radius


def items(rear=S["rear"], water=None, cargo=True, total=None, rc=0.0, fc=0.0, fill="all", over=None):
    """Floor plan B squeezed into the lower body, on the gooseneck's own frame and shell. rc, fc: share of the cargo at the rear or front wall."""
    n, f = S["nose"], S["front"]; k = (rear - f) / BL; mv = lambda x: f + (x - B0) * k
    c0 = K.v("load_budget", "cargo"); al = K.items(K.CHOSEN, water, cargo); nc = len(K.C["cargo"][K.CHOSEN]) if cargo else 0
    skip = [(q["kg"], q["z"], q["len"]) for nm, q in K.C["spread"].items() if nm in ("chassis frame", "running gear", "shell")]; op = [o[:4] for o in K.openings(K.CHOSEN)]
    keep = [i for i in al if (i[0], i[2], i[3]) not in skip and i not in op]; assert len(al) - len(keep) == 3 + len(op)
    cg = keep[len(keep) - nc:] if nc else []; eq = keep[:len(keep) - nc] if nc else keep
    out = [(m, mv(x), z, l * k) for m, x, z, l in eq] + [(m * (1 - rc - fc), mv(x), z, l * k) for m, x, z, l in cg]
    if rc: out.append((c0 * rc, rear - N["cargo_rear"], 1.3, .6))
    if fc: out.append((c0 * fc, N["cargo_front"], 1.3, .6))
    base = panels(0, BL, .7, 3.4, 2)[0]; per = (K.v("mass_budget", "shell") + K.v("mass_budget", "windows_doors")) / base      # same kg per m2 of panel as today's house
    for a, x, z, k2 in (panels(f, rear, S["underside"], S["top"], 2), panels(n, f, S["deck_floor"], S["top"], 1)): out.append((a * per, x, z, as_len(k2)))
    F = N["frame"]; out += [(F["neck"], (n + f) / 2, F["neck_z"], f - n), (F["lower"] * (rear - f) / (S["rear"] - f), (f + rear) / 2, F["lower_z"], rear - f), (F["running_gear"], "axle", .4, .9)]
    o = N["over_truck"]; kg = o["kg"] if over is None else over; out += [(kg, o["x"], o["z"], o["len"]), (-kg, (f + rear) / 2, 1.4, .9 * (rear - f))]
    if total:                                                      # filled up to the asked weight, spread over deck and floor, or only one of them
        d = total - sum(i[0] for i in out); a, b, z = dict(all=(n, rear, 1.5), lower=(f, rear, 1.2), deck=(n, f, 2.3))[fill]; out.append((d, (a + b) / 2, z, b - a))
    return out


def air(rear):
    a = (rear - S["front"]) * (S["top"] - S["underside"]) + (S["front"] - S["nose"]) * (S["top"] - S["deck_floor"]); T["aero_area"] = a; T["aero_x"] = S["nose"] + .4 * (rear - S["nose"])


def truck(name, tongue, stiff=(1.0, 1.0), **o):
    q = {**N["trucks"][name], **o}; L_, m, a = q["wheelbase"], q["mass"], q["front_share"]
    fr = m * a * G - tongue * G * q["overhang"] / L_; rr = (m + tongue) * G - fr
    per = lambda F, n: TC["tyre"] * (1.3 - .3 * F / n / TC["tyre_ref"])
    f, r = q["tyres"] if q["tyres"] != "curve" else (per(fr, 2) * TC["front_give"], per(rr, q["rear_tyres"]) * TC["rear_give"])
    return dict(mass=m, wheelbase=L_, front_share=a, overhang=q["overhang"], iz=TC["iz_over_ab"] * m * L_ ** 2 * a * (1 - a),
                tyre_front=f * stiff[0], tyre_rear=r * stiff[1])


def rig(t, a, name=MAIN, tk=None, **kw): return L.rig(t, a, truck={**truck(name, t["tongue"], **(tk or {}))}, **kw)
def left(z): return math.exp(-2 * math.pi * R.NC * z / math.sqrt(1 - z * z)) if z < .999 else 0.0
def job(name, g, t, u, **kw): return {**R.job(name, g, t, u, **kw), "z1": TC["z"], "zh": N["hitch_z"], "track2": N["wheels"]["track"], "T": kw.get("T", 20)}


def light_truck(t, a, V, Cr, Lw):
    """Hand model with the ball right over the rear axle of a truck without mass: only its rear tyres hold the ball. Worked out on its own, not from linear.py.
    Ball speed w, truck heading p, trailer heading q: force on the truck F = Cr (w/V - p), p' = -V F/(Cr Lw)."""
    C = T["tyre_per_load"] * t["axles"] * G; m, J, h, l = t["m"], t["iz"], t["x"], a; n = np.eye(4); w, p, q, r = n
    F = Cr * (w / V - p); Ft = -C * ((w - l * r) / V - q)
    qdd = (-F * h + Ft * (h - l)) / J; wd = (Ft - F) / m + h * qdd
    e = np.linalg.eigvals(np.vstack([wd, -V * F / (Cr * Lw), r, qdd])); e = [x for x in e if x.imag > .3]; z = min(e, key=lambda x: -x.real / abs(x)); return -z.real / abs(z)


def wrong(rear, total):
    """The same trailer with things in the wrong places. The fill that reaches the weight stays where it was."""
    base = items(rear, total=total); add = [base[-1]] if total else []
    f = lambda **k: items(rear, **k) + add; tf = N["tanks_full"]
    return {"planned": base, "no cargo, no water": items(rear, {}, False) + add, "all tanks full": f(water=tf), "10% of cargo at the rear wall": f(rc=.1), "all cargo at the rear wall": f(rc=1),
            "all cargo at the front wall": f(fc=1), "all cargo at the rear, tanks full": f(water=tf, rc=1), "waste and used water full, fresh empty": f(water={**tf, "drinking water": 0, "garden tanks": 0})}


MAPPED = ("planned", "10% of cargo at the rear wall", "all cargo at the rear wall", "all cargo at the rear, tanks full")


def main():
    out, D = [], {}; say = lambda s: (print(s), out.append(s)); V, SL, NEED = R.V, R.SLOW, R.NEED; DS = I["disturbances"]
    kinds = dict(turn=(dict(steer=DS["steer"]), 1 + 1 / DS["steer"]["hz"]), gust=(dict(gust=DS["gust"]), 1 + DS["gust"]["time"]), passing=(dict(**{"pass": DS["pass"]}), 1 + 1 / DS["pass"]["hz"]))
    air(S["rear"]); own = sum(i[0] for i in items()); weights = {"own": None, "cap": CAP}; js, info = [], []
    say(f"planned weight without fill {own:.0f} kg, {own * LB:.0f} lb; the cap is {CAP} kg")

    # checks
    it = items(total=CAP); ax = axle_for(it, N["design_share"]); t = props(it, ax, W); g = rig(t, ax)
    e = L.rig(t, ax, truck=truck(MAIN, t["tongue"]), relax=False, aero=False); two = e["trailer_axles"]; e["trailer_axles"] = [(ax, sum(c for _, c in two))]
    big = {**e, "m1": e["m1"] * 1e6, "J1": e["J1"] * 1e6}; tk0 = truck(MAIN, t["tongue"], overhang=0.0); z0 = L.rig(t, ax, truck=tk0, relax=False, aero=False); z0["trailer_axles"] = e["trailer_axles"]; z0.update(m1=1e-3, J1=1e-3)
    D["checks"] = dict(hand_fixed_ball=L.hand(t, ax, V)[0], linear_endless_truck=L.sway(big, V)[0], hand_light_truck=light_truck(t, ax, V, z0["truck_axles"][1][1], tk0["wheelbase"]), linear_light_truck=L.sway(z0, V)[0],
                       linear=L.sway(g, V)[0], linear_no_lag_no_air=L.sway(e, V)[0])
    say("damping checks at 105: " + ", ".join(f"{k} {v:.3f}" for k, v in D["checks"].items()))

    # load cases, everything the big model runs
    for wn, tot in weights.items():
        cs = wrong(S["rear"], tot); a = axle_for(cs["planned"], N["design_share"])
        for c, q in cs.items():
            t = props(q, a, W); g = rig(t, a); key = f"{wn}|{c}"; info.append((key, a, t, g))
            js.append(job(f"{key}|nudge", g, t, V, steer=dict(amp=.002, hz=.5)))
            js += [job(f"{key}|{k}|{s}", g, t, u, **d) for k, (d, _) in kinds.items() for s, u in (("105", V), ("88", SL))]
    for sh in N["shares"]:
        a = axle_for(it, sh); t = props(it, a, W); js.append(job(f"share|{sh}", rig(t, a), t, V, **kinds["turn"][0]))
    for sh in (.12, N["design_share"]):
        a = axle_for(it, sh); t = props(it, a, W); js += [job(f"hitch|{sh}|{h}", rig(t, a, tk=dict(overhang=h)), t, V, **kinds["turn"][0]) for h in N["hitch_places"]]
    for c, q in list(wrong(S["rear"], CAP).items()):                # the map at the cap and the planned length again in the big model
        if c in MAPPED:
            for sh in N["shares"]: a = axle_for(it, sh); t = props(q, a, W); js += [job(f"map|{sh}|{c}|{s}", rig(t, a), t, u, **kinds["turn"][0]) for s, u in (("105", V), ("88", SL))]
    a = axle_for(it, N["design_share"]); t = props(it, a, W); g = rig(t, a); js.append(job("half", g, t, V, dt=.0005, **kinds["turn"][0]))
    # the old bumper-pull numbers must come back from the changed model file
    T["aero_area"], T["aero_x"] = OLD; oi = K.items(K.CHOSEN); oa = axle_for(oi, K.v("layout", "tongue_load") / sum(i[0] for i in oi)); ot = props(oi, oa)
    js += [{**R.job(f"old|{s}", L.rig(ot, oa), ot, u, **kinds["turn"][0]), "track2": T["track"] - (2.55 - W)} for s, u in (("105", V), ("88", SL))]
    bump = {}                                                       # the bumper-pull house at both weights behind the same one-ton truck, ball 1.30 m behind its axle
    for m, sh in ((None, .108), (CAP, .108), (CAP, .12), (CAP, .15)):
        q = oi + ([(m - sum(i[0] for i in oi), 5.05, 1.2, 6.1)] if m else []); x = axle_for(q, sh); t = props(q, x); g = rig(t, x, tk=dict(overhang=1.30)); bump[f"{t['m']:.0f} kg, {sh:.1%}"] = (t, g)
        js += [{**R.job(f"bump|{t['m']:.0f} kg, {sh:.1%}|{s}", g, t, u, **kinds["turn"][0]), "track2": T["track"] - (2.55 - W)} for s, u in (("105", V), ("88", SL))]
    air(S["rear"]); hf = items(water={k: x / 2 for k, x in N["tanks_full"].items()}, total=CAP); ha = axle_for(hf, N["design_share"]); ht = props(hf, ha, W); hm = sum(N["tanks_full"].values()) / 2      # half-full tanks at the cap; the water swings sideways
    js.append(job("half-full tanks", rig(ht, ha, slosh=L.slosh_share(I["slosh"]["width"], I["slosh"]["depth"]) * hm, slosh_x=5.0), ht, V, **kinds["turn"][0]))
    # brake in a steady turn. The steer angle that gives the asked g is found from the small-angle turn formula, then the g reached is reported
    b = N["brake"]; bc = {"all brakes": (b["truck"], b["trailer"]), "house brakes dead": (b["truck"], 0.0), "house brakes only": (0.0, b["trailer"]), "house wheels locked": (b["truck"], 9.0), "truck wheels locked": (9.0, b["trailer"])}
    for c in ("planned", "all cargo at the rear wall"):
        q = wrong(S["rear"], CAP)[c]; t = props(q, a, W); g = rig(t, a); ta = g["truck_axles"]; Lw = ta[0][0] - ta[1][0]
        Fz = [N["trucks"][MAIN]["mass"] * G * N["trucks"][MAIN]["front_share"], 0]; Fz[1] = (N["trucks"][MAIN]["mass"] + t["tongue"]) * G - Fz[0]; us = Fz[0] / ta[0][1] - Fz[1] / ta[1][1]
        for s, u in (("105", V), ("88", SL)):
            de = b["turn_g"] * G * Lw / u ** 2 + us * b["turn_g"]
            for road in ("dry", "wet"):
                for n, (x, y) in bc.items():
                    f = .9 if road == "wet" else 1.0; o_ = job(f"brake|{c}|{s}|{road}|{n}", g, t, u, hold=dict(amp=de, ramp=2.0), brake=dict(start=b["start"], truck=x * f, trailer=y * f)); o_.update(mu1=b[road], mu2=b[road] - (.1 if road == "dry" else 0)); js.append(o_)
    o = R.chrono(js)

    D["old"] = [R.decay(o[f"old|{s}"], 3.5)["left"] for s in ("105", "88")]; say("bumper-pull floor plan B, rerun with the changed file: swing left %.1f%% / %.1f%% at 105 / 88 (chassis_sway.txt says 4.6 / 1.0)" % tuple(100 * x for x in D["old"]))
    p1, p2 = (abs(np.array(o[n]["hist"])[:, 1]).max() for n in ("half", f"share|{N['design_share']}")); D["half_step"] = float(abs(p1 / p2 - 1)); say(f"time step halved: peak angle changes {D['half_step']:.2%}")
    D["bumper"] = {k: [None if (q := o[f"bump|{k}|{s}"])["folded"] else R.decay(q, 3.5)["left"] for s in ("105", "88")] for k in bump}
    for k, x in D["bumper"].items(): say(f"bumper-pull behind the same truck, {k}: left at 105 / 88 " + " / ".join("FOLDED" if y is None else f"{y:.1%}" for y in x))
    D["half_full"] = R.decay(o["half-full tanks"], 3.5)["left"]; say(f"half-full tanks, free surface {I['slosh']['width']} m wide, 105: left {D['half_full']:.1%}")
    D["cases"] = {}
    for key, a, t, g in info:
        z1, z2 = L.sway(g, V), L.sway(g, SL); r = dict(axle=a, mass=t["m"], cg=t["x"], cg_z=t["z"], iz=t["iz"], pin_lb=t["tongue"] * LB, share=t["frac"], damping=z1[0], damping_88=z2[0], hz=z1[1], ok_to=3.6 * L.critical_speed(g, NEED), grows=3.6 * L.critical_speed(g), chrono_damping=R.decay(o[f"{key}|nudge"], 3.2)["zeta"])
        for k, (_, f) in kinds.items():
            for s in ("105", "88"):
                q = o[f"{key}|{k}|{s}"]; r[f"{k}_{s}"] = dict(left=R.decay(q, f)["left"], peak=float(np.degrees(abs(np.array(q["hist"])[:, 1]).max())), wheel=q["lowest_wheel_load"], folded=q["folded"], g=float(abs(np.array(q["hist"])[:, 4]).max() * (V if s == "105" else SL) / G))
        D["cases"][key] = r
        say(f"{key:44} {t['m']:.0f} kg axles {a:.2f} cg {t['x']:.2f}/{t['z']:.2f} Iz {t['iz']:.0f} pin {r['pin_lb']:.0f} lb {t['frac']:.1%} | damping {r['damping']:.3f} Chrono {r['chrono_damping']:.3f} 88: {r['damping_88']:.3f} | rule met to {r['ok_to']:.0f}, grows above {r['grows']:.0f} km/h | left 105/88 linear {left(z1[0]):.1%}/{left(z2[0]):.1%}; "
            + ", ".join(f"{k} {r[k+'_105']['left']:.1%}/{r[k+'_88']['left']:.1%}" for k in kinds) + f" | turn: peak {r['turn_105']['peak']:.1f} deg, {r['turn_105']['g']:.2f} g, lowest wheel {min(r[k+'_105']['wheel'] for k in kinds):.2f}")
    D["map"] = []
    for rear in N["rear_ends"]:
        air(rear)
        for wn, tot in weights.items():
            cs = wrong(rear, tot)
            for sh in N["shares"]:
                a = axle_for(cs["planned"], sh); row = dict(rear=rear, weight=wn, share=sh, axle=a)
                for c in MAPPED:
                    t = props(cs[c], a, W); g = rig(t, a); row[c] = dict(share=t["frac"], left105=left(L.sway(g, V)[0]), left88=left(L.sway(g, SL)[0]), ok_to=3.6 * L.critical_speed(g, NEED))
                D["map"].append(row); say(f"map rear end {rear:.2f} m, {wn:3}, {sh:.0%}, axles {a:.2f} m: " + "; ".join(f"{c} {q['share']:.1%}, {q['left105']:.1%}/{q['left88']:.1%}, ok to {q['ok_to']:.0f}" for c, q in row.items() if isinstance(q, dict)))
    air(S["rear"]); D["share_chrono"] = {sh: R.decay(o[f"share|{sh}"], 3.5)["left"] for sh in N["shares"]}; say("Chrono at the cap, lane change at 105, swing left by share: " + ", ".join(f"{k:.0%} {v:.1%}" for k, v in D["share_chrono"].items()))
    D["map_chrono"] = {}
    for sh in N["shares"]:
        D["map_chrono"][sh] = {c: [None if (q := o[f"map|{sh}|{c}|{s}"])["folded"] else R.decay(q, 3.5)["left"] for s in ("105", "88")] for c in MAPPED}
        say(f"big model at the cap, {sh:.0%}: " + "; ".join(f"{c} " + "/".join("FOLDED" if x is None else f"{x:.1%}" for x in v) for c, v in D["map_chrono"][sh].items()))
    D["hitch"] = {}
    for sh, h in [(a_, b_) for a_ in (.12, N["design_share"]) for b_ in N["hitch_places"]]:
        a = axle_for(it, sh); t = props(it, a, W); g = rig(t, a, tk=dict(overhang=h)); key = f"{sh}|{h}"; D["hitch"][key] = dict(linear=left(L.sway(g, V)[0]), chrono=R.decay(o[f"hitch|{key}"], 3.5)["left"], ok_to=3.6 * L.critical_speed(g, NEED)); say(f"same house, {sh:.0%}, ball {h:+.2f} m behind the truck's rear axle: left {D['hitch'][key]['linear']:.1%}, Chrono {D['hitch'][key]['chrono']:.1%}, rule met to {D['hitch'][key]['ok_to']:.0f} km/h")
    # why a gooseneck is not steadier by itself: from the bumper-pull to this one in steps, flat model, same truck and weight
    q = oi + [(CAP - sum(i[0] for i in oi), 5.05, 1.2, 6.1)]; xa = axle_for(q, .108); bt = props(q, xa); at = axle_for(it, N["design_share"]); gt = props(it, at, W); D["steps"] = {}
    new = (T["aero_area"], T["aero_x"]); y = dict(bt)
    for n, oh, iz, wind, tt, ax_ in (("bumper-pull, 10.8% on the hitch", 1.3, 0, OLD, bt, xa), ("ball moved over the truck's axle", -.05, 0, OLD, bt, xa), ("mass spread as far as in the gooseneck", -.05, 1, OLD, bt, xa), ("wind area over the truck", -.05, 1, new, bt, xa), ("18% on the hitch: the gooseneck", -.05, 1, new, gt, at)):
        T["aero_area"], T["aero_x"] = wind; y = {**tt, "iz": gt["iz"] if iz else tt["iz"]}; D["steps"][n] = L.sway(rig(y, ax_, tk=dict(overhang=oh)), V)[0]; say(f"step: {n}: damping {D['steps'][n]:.3f}, left {left(D['steps'][n]):.1%}")
    D["fill"] = {}
    for n in ("lower", "all", "deck"):
        for sh in (.15, N["design_share"]): q = items(total=CAP, fill=n); a = axle_for(q, sh); t = props(q, a, W); D["fill"][f"{n}|{sh}"] = dict(axle=a, iz=t["iz"], damping=L.sway(rig(t, a), V)[0], damping_88=L.sway(rig(t, a), SL)[0]); say(f"added load up to the cap on: {n}, {sh:.0%}: axles {a:.2f}, Iz {t['iz']:.0f}, damping {D['fill'][f'{n}|{sh}']['damping']:.3f}, 88: {D['fill'][f'{n}|{sh}']['damping_88']:.3f}")
    D["trucks"] = {}
    for n in N["trucks"]:
        for sh in (.12, .15, .18, .20):
            a = axle_for(it, sh); t = props(it, a, W); g = rig(t, a, n); s = L.sway(g, V); D["trucks"][f"{n}|{sh}"] = dict(left=left(s[0]), ok_to=3.6 * L.critical_speed(g, NEED), grows=3.6 * L.critical_speed(g)); say(f"{n}, {sh:.0%}: left {left(s[0]):.1%}, rule met to {D['trucks'][f'{n}|{sh}']['ok_to']:.0f}, grows above {D['trucks'][f'{n}|{sh}']['grows']:.0f} km/h")
    # uncertain inputs
    lo = [.79, .69, .9, -.15, 3.6, 3000, .25, .59]; hi = [1.40, 1.25, 1.25, 0., 4.5, 4300, .50, 1.25]; X = qmc.scale(qmc.Sobol(8, seed=1).random(256), lo, hi); D["spread"] = {}; ka = T["aero_x"]
    for wn, tot in weights.items():
        cs = wrong(S["rear"], tot)
        for sh in (.12, .15, .18, .20):
            a = axle_for(cs["planned"], sh)
            for c in ("planned", "10% of cargo at the rear wall", "all cargo at the rear, tanks full"):
                t = props(cs[c], a, W); z = []
                for x in X:
                    T["aero_x"] = S["nose"] + x[6] * (S["rear"] - S["nose"]); g = rig(t, a, tk=dict(overhang=x[3], wheelbase=x[4], mass=x[5], stiff=(x[1], x[7])), tyre=x[0], iz=x[2]); z.append([L.sway(g, u)[0] for u in (V, SL)] + [L.sway(g, V)[2] > 0])
                T["aero_x"] = ka; z = np.array(z); q = dict(meets105=float((z[:, 0] >= NEED).mean()), meets88=float((z[:, 1] >= NEED).mean()), grows105=float((z[:, 2] > 0).mean()), low105=float(np.percentile(z[:, 0], 5))); D["spread"][f"{wn}|{sh}|{c}"] = q
                say(f"inputs varied, {wn}, {sh:.0%}, {c}: pass at 105 / 88 {q['meets105']:.0%} / {q['meets88']:.0%}, something grows at 105 in {q['grows105']:.0%}, 5% lowest damping {q['low105']:.3f}")
    # lowest hitch share: axles as built for 18%, cargo and loose load slid to the rear until the rule is just met
    gap = max(r["damping"] - r["chrono_damping"] for r in D["cases"].values()); D["gate"] = {}; say(f"the big model damps up to {gap:.3f} less than the flat one, so the gate asks for that much more")
    for wn, tot in weights.items():
        base = items(total=tot); a = axle_for(base, N["design_share"])
        def slid(m, x=S["rear"] - .4): t = props(base, a, W); it2 = base + [(-m, (S["front"] + S["rear"]) / 2, 1.3, 5.), (m, x, 1.3, .6)]; return props(it2, a, W)
        f = lambda m, tgt, u: L.sway(rig(slid(m), a), u)[0] - tgt - gap
        for s, u in (("105", V), ("88", SL)):
            for nm, tgt in (("rule", NEED), ("grows", 0.0)):
                try: m = float(brentq(f, 0, 1500, args=(tgt, u))); q = slid(m); D["gate"][f"{wn}|{s}|{nm}"] = dict(kg=m, share=q["frac"]); say(f"gate, {wn}, {s} km/h, {nm}: {m:.0f} kg moved from mid-floor to the rear wall, hitch share {q['frac']:.1%}")
                except ValueError: say(f"gate, {wn}, {s} km/h, {nm}: not reached with 1,500 kg moved")
    D["brake"] = {}
    for k in [j["name"] for j in js if j["name"].startswith("brake|")]:
        q = o[k]; h = np.array(q["hist"]); i = h[:, 0] < N["brake"]["start"]; th0 = float(np.degrees(h[i][-1, 1])); u = V if "|105|" in k else SL
        D["brake"][k] = dict(folded=q["folded"], angle_before=th0, angle_most=float(np.degrees(abs(h[~i][:, 1]).max())), g=float(abs(h[i][-1, 4]) * u / G), wheel=q["lowest_wheel_load"], grip=q["tyre_use"], seconds=float(h[-1, 0] - N["brake"]["start"]))
        say(f"{k:62} {D['brake'][k]['g']:.2f} g turn, angle {th0:.1f} deg before, {D['brake'][k]['angle_most']:.1f} most while braking {D['brake'][k]['seconds']:.1f} s, lowest wheel {q['lowest_wheel_load']:.2f}{'  FOLDED' if q['folded'] else ''}")
    (R.OUT / "gooseneck.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n"); (R.OUT / "gooseneck.json").write_text(json.dumps(D, indent=1), encoding="utf-8", newline="\n"); plot(D); return D


def plot(D):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    ink, soft, col = "#191919", "#666666", ["#257de0", "#f47230"]
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "text.color": ink, "axes.labelcolor": soft, "xtick.color": soft, "ytick.color": soft, "axes.edgecolor": "#cccccc"})
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.4), sharey=True); sh = N["shares"]
    for i, (a, name) in enumerate(zip(axs, ("105 km/h (65 mph)", "88 km/h (55 mph)"))):
        a.axhspan(.02, 5, color="#f0f0f0", lw=0); a.axvspan(17, 21, color="#d9d9d9", lw=0, alpha=.6)
        for c, k, n in zip(col, ("planned", "all cargo at the rear, tanks full"), ("Loaded as planned", "All cargo at the rear wall, tanks full")):
            y = [D["map_chrono"][s][k][i] for s in sh]; x = [100 * s for s, v in zip(sh, y) if v and v > 2e-4]; y = [100 * v for v in y if v and v > 2e-4]
            a.plot(x, y, "o-", color=c, lw=2, ms=8, mec="white", mew=1.5, label=n)
        a.axhline(5, color=soft, lw=1); a.text(25.2, 5.4, "limit 5%", ha="right", fontsize=8, color=soft); a.set_yscale("log"); a.set_ylim(.02, 200); a.set_xlim(9.5, 25.5); a.set_yticks([.1, 1, 5, 10, 100], ["0.1", "1", "5", "10", "100"]); a.minorticks_off()
        a.set_title(name, loc="left", fontsize=10.5, fontweight="bold"); a.set_xlabel("planned load on the truck, % of house weight\n(axles set for it; dark band: 17 to 21%)"); a.grid(axis="y", color="#e6e6e6"); a.spines[["top", "right"]].set_visible(False)
    axs[0].set_ylabel("swing left after three cycles, %"); axs[0].legend(frameon=False, fontsize=8, loc="lower left")
    fig.text(.01, -.06, "SIMULATED in Project Chrono at 12,500 lb after a sudden lane change; missing points folded up or died out at once. Assumed places, tyres and truck. Not a safety approval.", fontsize=7.5, color=soft)
    fig.savefig(R.OUT / "gooseneck.png", dpi=150, bbox_inches="tight", facecolor="white")


if __name__ == "__main__":
    main()
