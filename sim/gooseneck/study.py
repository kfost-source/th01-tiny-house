# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Four trailers for the 12,500 lb limit: weight, load on the truck, frame size, clearance to the truck, tipping and sway. CALCULATED and SIMULATED from ASSUMED places.
Run with the toolset loaded:  python sim/gooseneck/study.py     writes results.txt and results.json here"""
import json, math, sys
from pathlib import Path
import numpy as np, yaml
from scipy.stats import qmc
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent.parent
for d in ("sim/towing", "layout", "chassis"): sys.path.insert(0, str(ROOT / d))
import run_all as R, linear as L  # noqa: E402
from loads import I, axle_for, props  # noqa: E402
import check_layout as K  # noqa: E402
from frame_loads import fatigue_1g, section, C as CH  # noqa: E402
C = yaml.safe_load((HERE / "inputs.yaml").read_text(encoding="utf-8")); LB = 2.20462; G = 9.81; FR = C["frame"]; LO = C["loft"]
GAP = K.C["under_floor"]["gap"] / 1000; X0 = K.X0; FRONT = K.v("shell", "body_front_x") / 1000; BODY = K.v("shell", "body_length") / 1000; W = K.v("shell", "body_width") / 1000; H = K.v("shell", "wall_height") / 1000
NAMES = [n for n, s in K.C["spread"].items()]


def block(b):
    """Length of a plain block that turns as hard as the shell of a lower body of this length."""
    k = [(2 * b * H, b * b / 12 + W * W / 4), (2 * W * H, W * W / 12 + b * b / 4), (2 * b * W, (b * b + W * W) / 12)]; return math.sqrt(12 * sum(a * c for a, c in k) / sum(a for a, _ in k) - (W - .35) ** 2)


def house(o):
    """The present house without its chassis, moved to this trailer: [kg, x, z, length]. The bed moves over the truck where there is a loft."""
    out = []; f = o["body"] / BODY; mv = lambda x: o["neck"] + (x - FRONT) * f; ch = {K.C["spread"][k]["kg"]: k for k in ("chassis frame", "running gear")}; n = beds = 0
    for m, x, z, ln in K.items(o.get("plan", K.CHOSEN)):
        if x == "axle" or (m, x, z) == tuple(K.C["spread"]["chassis frame"][k] for k in ("kg", "ball_x", "z")): n += 1; continue
        if (m, x, z) == tuple(K.C["spread"]["outdoor unit"][k] for k in ("kg", "ball_x", "z")): out.append((m, 1.0, 1.9, ln) if o["kind"] == "pin" and not o.get("loft") else (m, o["neck"] - .175, z, .35)); continue
        if ln == "box": out.append((m * (f + (1 - f) * 2 * W * H / (2 * W * H + 2 * W * BODY + 2 * H * BODY)), mv(x), z, block(o["body"]))); continue
        if o.get("loft") and m == LO["bed_kg"] and abs(z - K.FLOOR - .525) < 1e-6: beds += 1; out.append((m, o["neck"] / 2, LO["floor"] + .1, 1.4)); continue
        out.append((m, mv(x), z, ln * f))
    assert n == 2 and beds == bool(o.get("loft")), (n, beds)
    e = C["extras"]; out.append((e["rear_guard_and_tape"], o["neck"] + o["body"] - .1, .5, .2))
    if o.get("loft"):
        q = e["loft"]; out += [(q["stairs"], o["neck"] + .6, 1.4, .8), (q["guard rail"], o["neck"], 2.4, .1), (q["second way out with ladder"], .6, 2.4, .6), (q["lining wiring and heating"], o["neck"] / 2, 2.4, o["neck"]), (q["stiffer shell at the step"], o["neck"] + .1, 2.0, .6)]
        ln = o["neck"] + o["nose"]; h = LO["inside_top"] + .15 - LO["floor"] + .15; a = 2 * ln * W + 2 * ln * h; out += [(a * LO["wall_kg_m2"], (o["neck"] - o["nose"]) / 2, LO["floor"] + h / 2 - .1, ln), (LO["windows_kg"], o["neck"] / 2, 2.6, ln)]      # floor, roof and two sides; its front wall is the old one moved forward
    return out


def moments(items, ax, share, pull):
    """Bending N mm at 1 g along the whole house, for a hitch load of pull kg, with this share on the front axle. The hitch load follows from balance."""
    X = np.arange(-.5, 10.3, .01); w = np.zeros_like(X)
    for m, x, _, ln in items:
        ln = max(ln, .05); c = np.clip(np.minimum(X + .005, x + ln / 2) - np.maximum(X - .005, x - ln / 2), 0, None); w += m * c / c.sum()
    at = [np.argmin(abs(X - x)) for x in (0, ax - GAP / 2, ax + GAP / 2)]; m, s = w.sum(), (w * X).sum(); p0 = X[at[0]]; eff = share * X[at[1]] + (1 - share) * X[at[2]]; t = m - (s - m * p0) / (eff - p0)      # balanced on the grid itself
    for i, r in zip(at, (t, share * (m - t), (1 - share) * (m - t))): w[i] -= r
    return X, np.cumsum(-np.cumsum(w) * G) * 10, t


def lightest(kind, need):
    """Lightest section whose stress at 1 g stays inside both limits: 1.5 on yield at 3 g, and 80,000 km at 0.20 g rms (aluminium with bolt holes, steel with welds)."""
    best = None
    for n, r in C[kind].items():
        s = section(r); fy = CH["materials"][r["mat"]]["fy"]; life = fatigue_1g("aluminium, bolt holes in the flange" if r["mat"] == "aluminium" else "steel, welded cross-member on the flange", .20); st = need / s["S"]
        if st <= min(fy / 4.5, life) and (best is None or s["kg_m"] < best[1]): best = (n, s["kg_m"], round(st, 1), round(fy / 3 / st, 2), round(st / life, 2))
    return best


def design(n, o):
    """Frame sized at the cap, then the likely weight."""
    h = house(o); run = sum(C["running"].values()); pin = o["kind"] == "pin"; frame = 550; cap = C["cap"]
    for _ in range(6):
        parts = lambda f: [(f * (.3 if pin else .16), (o["neck"] - o["nose"]) / 2 if pin else 1.0, 1.75 if pin else .5, o["neck"]), (f * (.7 if pin else .84), o["neck"] + o["body"] / 2, .55, o["body"])]
        it = h + parts(frame); m = sum(i[0] for i in it) + run; full = it + [(cap - m, o["neck"] + o["body"] / 2, 1.2, .9 * o["body"])]; hi, nk = 0, 0
        for s, sh in ((a, b) for a in CH["loads"]["axle_share"] for b in (o["share"], o["most"])):
            ax = axle_for(full + [(run, "axle", .4, .9)], sh)
            X, M, t = moments(full, ax, s, None); rail = X >= o["neck"]; hi = max(hi, abs(M[rail]).max()); nk = max(nk, abs(M[(X >= 0) & (X <= o["neck"] + (.05 if pin else 1.28))]).max())
        k = FR["uneven_rails"] / 2; rs = lightest("rails", hi * k); nb = lightest("neck_beams" if pin else "rails", nk * k); assert rs and nb, (n, hi, nk)
        new = 2 * o["body"] * rs[1] + FR["rest"] + FR["stronger_mounts"] + FR["coupler"][o["kind"]] + (2 * (o["neck"] + o["nose"] + FR["neck_lap"]) * nb[1] + FR["neck_cross"] + FR["neck_corners"] + FR["landing_jacks"] - 29 if pin else 2 * 2.75 * nb[1])
        if abs(new - frame) < .5: break
        frame = new
    return dict(items=it + [(run, "axle", .4, .9)], full=full + [(run, "axle", .4, .9)], frame=frame, chassis=frame + run, mass=m, rail=rs, neck=nb, rail_kNm=hi / 1e6, neck_kNm=nk / 1e6)


def tip(p, ax, zh):
    """Sideways g that lifts the inner wheels: the house turns about the line from the hitch ball to the outer tyre. The hitch gives no roll hold (safe side); springs and tyre roll-over are left out, so the real figure is lower."""
    a = np.array([ax, -(R.T["track"] - (2.55 - W)) / 2, 0]) - np.array([0, 0, zh]); u = a / np.linalg.norm(a); r = np.array([p["x"], 0, p["z"] - zh]); return float(abs(np.dot(u, np.cross(r, [0, 0, -1])) / np.dot(u, np.cross(r, [0, -1, 0]))))


def turn(o, bed):
    """Gap in mm between truck and house in turns up to 90 degrees, the largest angle that keeps the wanted gap to the cab, and the gap from the truck's rear corner to the front wall of the lower body."""
    b = C["bed"]; d = b["cab_to_axle"][bed] - b["pin_ahead"]; s, w = 1000 * o["nose"], 1000 * W / 2 if o.get("loft") else 1000 * o.get("front", .2) ; f = lambda q: d - max(s * math.cos(q) + w * math.sin(q), 0); q = np.radians(np.arange(0, 90.5, .5)); g = np.array([f(x) for x in q]); ok = g >= b["gap"]
    return dict(cab_gap=round(float(g.min())), angle=90 if ok.all() else float(np.degrees(q[np.argmin(ok)]) - .5), corner_gap=round(1000 * o["neck"] - math.hypot(b["rear_overhang"] + b["pin_ahead"], b["width"] / 2)))


def height():
    b = C["bed"]; low = b["tailgate"] - b["sag"] + b["hop"]; return dict(neck_underside=low, loft_floor=1000 * LO["floor"], for_neck_and_floor=round(1000 * LO["floor"] - low), headroom=round(1000 * (LO["inside_top"] - LO["floor"])))


def shifted(it, o):
    """A tenth of the cargo at the rear wall."""
    return it + [(-27, o["neck"] + .55 * o["body"], 1.3, .6), (27, o["neck"] + o["body"] - .4, 1.3, .6)]


def main():
    out, js, info, D = [], [], [], {}; say = lambda s: (print(s), out.append(s)); cap = C["cap"]
    for n, o in C["options"].items():
        d = design(n, o); D[n] = d; tk = C["trucks"]["heavy-duty, long bed" if o["kind"] == "pin" else "electric"]; lo, hi = FR["spread_low_high"]; top = cap * (1 - C["margin"])
        say(f"\n{n}: overall {o['nose'] + o['neck'] + o['body'] + (.1 if o['kind'] == 'ball' else 0):.2f} m, inside floor {(o['body'] - .27) * (W - .27) + ((o['neck'] + o['nose'] - .135) * (W - .27) if o.get('loft') else 0):.1f} m2")
        say(f"  chassis {d['chassis']:.0f} kg ({lo * d['chassis']:.0f} to {hi * d['chassis']:.0f}), frame {d['frame']:.0f}; house likely {d['mass']:.0f} kg = {d['mass'] * LB:.0f} lb, margin {1 - d['mass'] / cap:.1%}, room under the 10% rule {top - d['mass']:+.0f} kg, with the heavy chassis {top - d['mass'] - (hi - 1) * d['chassis']:+.0f} kg")
        say(f"  rails: {d['rail'][0]}, {d['rail_kNm']:.1f} kNm at 1 g, {d['rail'][2]} N/mm2, 3 g safety {d['rail'][3]}, life used {d['rail'][4]}; {'neck' if o['kind'] == 'pin' else 'tongue'}: {d['neck'][0]}, {d['neck_kNm']:.1f} kNm, {d['neck'][2]} N/mm2, safety {d['neck'][3]}, life {d['neck'][4]}")
        if o["kind"] == "pin": say(f"  in turns: long bed {turn(o, 'long')}, short bed {turn(o, 'short')}")
        trk = R.T["track"] - (2.55 - W)
        for lab, it, tk in (("likely", d["items"], tk), ("cap", d["full"], tk), *([("likely, heavy-duty truck", d["items"], C["trucks"]["heavy-duty, normal hitch"])] if o["kind"] == "ball" else [])):
            for s in C["shares"][o["kind"]]:
                a = axle_for(it, s); p = props(it, a); axl = p["m"] - p["tongue"]; ty = axl * .6 * .55 * LB; q = {k: v for k, v in tk.items() if k not in ("hitch_z", "people")}; pay = p["tongue"] + C["hitch_kg"] + tk["people"]
                k = f"{n}|{lab}|{s}"; info.append((n, lab, s, a, p, axl, ty, pay, tip(p, a, tk["hitch_z"]), k))
                for c, z in (("", it), ("|rear", shifted(it, o))):
                    t = props(z, a); r = L.rig(t, a, q); ln = o["body"]; lf = o["neck"] + o["nose"] if o.get("loft") else 0; A1, A2 = ln * H, lf * 1.55; mid = (A1 * (o["neck"] + ln / 2) + A2 * (o["neck"] - lf / 2)) / (A1 + A2); r["aero"] = .6 * (A1 + A2) * R.T["aero_slope"]; r["aero_x"] = mid - C["aero_back"] * (ln + lf)
                    js += [{**R.job(f"{k}{c}|{v}", r, t, u, steer=I["disturbances"]["steer"]), "track2": trk, "zh": tk["hitch_z"]} for v, u in (("105", R.V), ("88", R.SLOW))]
        for sh in ([o['share'], .115] if o['kind'] == 'ball' else [o['share'], .17]):
            a = axle_for(d["items"], sh); it = shifted(d["items"], o); xs = qmc.scale(qmc.Sobol(6, seed=1).random(256), [.79, .75, .9, .85, .9, .25], [1.40, 1.25, 1.25, 1.15, 1.1, .5]); ok = []; tk = C["trucks"]["heavy-duty, long bed" if o["kind"] == "pin" else "electric"]; t = props(it, a); ln = o["body"] + (o["neck"] + o["nose"] if o.get("loft") else 0)
            for x in xs:
                q = {k: v for k, v in tk.items() if k not in ("hitch_z", "people")}; q["mass"] *= x[3]; q["iz"] *= x[3]; q["wheelbase"] *= x[4]; r = L.rig(t, a, q, tyre=x[0], truck_tyre=x[1], iz=x[2]); r["aero"] = js[-1]["rig"]["aero"]; r["aero_x"] = (-o["nose"] if o.get("loft") else o["neck"]) + x[5] * ln; ok.append([L.sway(r, u)[0] >= R.NEED for u in (R.V, R.SLOW)])
            say("  with a tenth of the cargo at the rear and %.1f%% on the hitch, share of 256 guessed input sets that meet the sway limit at 105 / 88 km/h: %.0f%% / %.0f%% (flat model)" % (100 * sh, *(100 * np.mean(ok, 0))))
    o_ = R.chrono(js); res = []
    say("\nhitch load from 10 to 25%; tyre load is the worst wheel with 60% on one axle and sides 10% apart; swing left after three cycles, limit 5%, after a sudden lane change: planned / a tenth of the cargo at the rear wall")
    for n, lab, s, a, p, axl, ty, pay, tp, k in info:
        sw = lambda v: "dies at once" if v != v else f"{v:.1%}"; z = {c + v: R.decay(o_[f"{k}{c}|{v}"], 3.5)["left"] for c in ("", "|rear") for v in ("105", "88")}; fold = any(o_[f"{k}{c}|{v}"]["folded"] for c in ("", "|rear") for v in ("105", "88")); assert not fold, k
        say(f"{n[:1]} {lab}: {p['m']:.0f} kg, on the hitch {s:.1%} = {p['tongue'] * LB:.0f} lb, truck payload needed {pay * LB:.0f} lb, axles {a:.2f} m, one axle at 60% {axl * .6 * LB:.0f} lb, worst tyre {ty:.0f} lb, tips at {tp:.2f} g; swing 105 km/h {sw(z['105'])} / {sw(z['|rear105'])}, 88 km/h {sw(z['88'])} / {sw(z['|rear88'])}")
        res.append(dict(option=n, mass=lab, kg=round(p["m"]), share=s, hitch_lb=round(p["tongue"] * LB), payload_lb=round(pay * LB), axle_m=round(a, 2), axle60_lb=round(axl * .6 * LB), tyre_lb=round(ty), tip_g=round(tp, 2), swing={q: (None if v != v else round(v, 4)) for q, v in z.items()}))
    say("\nheights over the truck bed, mm: " + json.dumps(height()))
    (HERE / "results.txt").write_text("\n".join(out).strip() + "\n", encoding="utf-8", newline="\n"); (HERE / "results.json").write_text(json.dumps(dict(cases=res, options={n: {k: v for k, v in d.items() if k not in ("items", "full")} for n, d in D.items()}, height=height()), indent=1) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__": main()
