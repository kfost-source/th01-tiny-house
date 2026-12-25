# SPDX-License-Identifier: GPL-3.0-or-later
"""Shorter gooseneck, axles 5.67 m behind the pin, battery behind the wheels, 88 km/h, at the weight plan of 5,385 kg and at 5,670 kg.
share: swing left when load slides to the rear or front wall until the hitch carries a given share (SIMULATED), and what the hitch then puts on the truck's axles (CALCULATED).
plan: hitch loads of the chosen weight plan, room for the centre of mass, battery places, what the scale must show, tipping with the battery to one side. CALCULATED.
Run with the toolset loaded:  python sim/towing/hitch_window.py [share|plan]     writes results/hitch_<name>.{txt,json}"""
import json, sys
import numpy as np
from scipy.optimize import brentq
import gooseneck as Q, layout_final as A, linear as L, run_all as R
from loads import props
TOTALS = (5385, 5670); V = R.SLOW; GEAR = 60                               # hitch gear in the truck, kg, ASSUMED; two people are already in its 3,700 kg


def at_share(tot, s):
    a = A.AX; it = A.load(tot); t = props(it, a); w = A.REAR - .4 if s < t["frac"] else A.F + .4; f = lambda k: props(it + [(-k, A.MID, 1.3, .8 * (A.REAR - A.F)), (k, w, 1.3, .6)], a)
    return f(brentq(lambda k: f(k)["frac"] - s, 0, 3000))


def save(n, out, res): (R.OUT / f"hitch_{n}.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n"); (R.OUT / f"hitch_{n}.json").write_text(json.dumps(res, indent=1), encoding="utf-8", newline="\n")


def share():
    A.use("short"); Q.air(A.REAR); out, res, js, info = [], {}, [], []; say = lambda s: (print(s), out.append(s)); tk = Q.TK[Q.MAIN] if hasattr(Q, "TK") else dict(mass=3700, wheelbase=4.38, front_share=.57)
    for tot in TOTALS:
        p = props(A.load(tot), A.AX); say(f"{tot} kg as planned: {p['frac']:.1%} = {p['tongue']:.0f} kg")
        for k, kw in (("half the belongings at the rear wall", dict(cargo_rear=.5)), ("half the belongings at the front wall", dict(cargo_front=.5)), ("all at the rear wall", dict(cargo_rear=1)), ("all at the front wall", dict(cargo_front=1))): q = props(A.load(tot, **kw), A.AX); res[f"{tot}|{k}"] = dict(share=q["frac"], hitch_kg=q["tongue"]); say(f"    {k}: {q['frac']:.1%} = {q['tongue']:.0f} kg")
        for s in (.14, .15, .16, .17, .18, .20, .22, .24, .26, .28): t = at_share(tot, s); info.append((f"{tot}|{s}", t)); js += A.jobs(f"{tot}|{s}", t, A.AX)
    o = R.chrono(js); say("Swing left after three cycles, limit 5%: long bed / short bed / short bed with soft springs. Truck of 3,700 kg, 57% on its front axle, pin 0.05 m ahead of the rear axle, two people in it and 60 kg of hitch gear")
    for k, t in info: v = A.show(o, k)["88"]; f = t["tongue"] * .05 / 4.38; res[k] = dict(hitch_kg=t["tongue"], left=v, front_kg=2109 + f, rear_kg=1591 + GEAR + t["tongue"] - f); say(f"{k:12} hitch {t['tongue']:.0f} kg: " + " / ".join("UNREAD" if x != x else f"{x:.1%}" for x in v) + f"; truck front axle {2109 + f:.0f} kg, rear axle {1591 + GEAR + t['tongue'] - f:.0f} kg")
    save("share", out, res)


def wave(litres, width, length, cells):
    """Share of the water that swings sideways, and its rate in Hz."""
    w = width / cells; h = litres / 1e3 / (width * length); c = np.tanh(np.pi * h / w); return 8 * c / (np.pi ** 3 * h / w), np.sqrt(9.81 * np.pi / w * c) / 2 / np.pi


def plan(top=1250, err=.02):
    """The weight plan chosen by the owner. top: the most the frame allows on the hitch, provisional."""
    out, res = [], {}; say = lambda s: (print(s), out.append(s)); A.use("short"); a = A.AX; q0 = props(A.load(5670), a)["tongue"]; back = q0 - props(A.load(5670, cargo_rear=.5), a)["tongue"]; front = props(A.load(5670, cargo_front=.5), a)["tongue"] - q0
    say(f"Usual hitch load 1,066 kg at 5,345 kg (weight study), + 28 kg of garden water that stays, + 8 kg for the battery at the rear on the sun side. 135 kg of belongings from their places to an end wall: -{back:.0f} / +{front:.0f} kg on the hitch. Limits: 18% and {top} kg, provisional")
    for lab, m, h in (("likely weight", 5373, 1066 + 28 * (1 - 4.227 / a) + 8), ("the most allowed", 5670, q0)):
        for ax in (5.60, 5.67, 5.73):
            x = a * (1 - h / m) + 526 / m * (ax - a); H = m * (1 - x / ax); lo, hi = H - back * a / ax, H + front * a / ax; res[f"{m}|{ax}"] = dict(hitch=H, share=H / m, low=lo / m, high_kg=hi, back_cm=100 * (lo - .18 * m) * ax / m, forward_cm=100 * (top - hi) * ax / m)
            say(f"{lab}, {m} kg, axles {ax:.2f} m: hitch {H:.0f} kg = {H / m:.1%}; belongings at the rear wall {lo:.0f} kg = {lo / m:.1%}, at the front wall {hi:.0f} kg = {hi / m:.1%}; room left: back {res[f'{m}|{ax}']['back_cm']:.0f} cm, forward {res[f'{m}|{ax}']['forward_cm']:.0f} cm")
    res["scale"] = dict(low=.18 * (1 + err) / (1 - err), high=top * (1 - err)); say(f"Scale with 2% error on hitch and on total: shown at least {res['scale']['low']:.2%} and at most {res['scale']['high']:.0f} kg")
    for d in (8, 110, 140, 270, -57):
        q = {m: (res[f"{m}|5.67"]["low"] * m + d - 8 * (m == 5373), res[f"{m}|5.67"]["high_kg"] + d - 8 * (m == 5373)) for m in (5373, 5670)}; say(f"battery place that adds {d:+} kg to the hitch: " + "; ".join(f"{m} kg: {lo / m:.1%} to {hi:.0f} kg {'ok' if lo / m >= .18 and hi <= top else 'OUT'}" for m, (lo, hi) in q.items()))
    for y, up in ((0, 0), (24, 0), (46, 50), (70, 50)): say(f"centre of mass {y} mm to the side and {up} mm higher: a wheel lifts at {.57 * (1 - y / 1010) * 1.57 / (1.57 + up / 1e3):.2f} g toward that side")
    save("plan", out, res)


if __name__ == "__main__": dict(share=share, plan=plan).get("".join(sys.argv[1:]), share)()
