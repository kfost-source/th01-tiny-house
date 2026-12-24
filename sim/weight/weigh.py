# SPDX-License-Identifier: GPL-3.0-or-later
"""Adds up the proposed weight changes, their odds, and what they do to tongue load and sway. CALCULATED and SIMULATED from ASSUMED weights.
Load the toolset, then:  python sim/weight/weigh.py       writes results.json and results.txt here.   --no-sway only adds up and writes nothing"""
import csv, json, sys
from pathlib import Path
import numpy as np, yaml
from scipy.optimize import brentq
from scipy.stats import norm, triang
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent.parent
for d in ("layout", "sim/towing"): sys.path.insert(0, str(ROOT / d))
import check_layout as K  # noqa: E402
from loads import P, axle_for, props  # noqa: E402

S = yaml.safe_load((HERE / "savings.yaml").read_text(encoding="utf-8")); CAP = K.v("chassis", "design_mass"); GOAL = 0.9 * CAP; LB = 2.20462
U = [dict(r, **{k: float(r[k]) for k in ("low_kg", "likely_kg", "high_kg")}) for r in csv.DictReader((ROOT / "layout/uncounted.csv").open(encoding="utf-8"))]
BOX = K.boxes(K.CHOSEN); lines = {**P["mass_budget"], **P["load_budget"]}; val = lambda k: lines[k]["value"]
NOW = sum(x["value"] for x in lines.values()); DELTA = {c["name"]: c["new"][1] - c["now"] for c in S["changes"]}; BEFORE = NOW - sum(DELTA.values())

for k, p in S["parts"].items():                                        # the shared files must carry what this study says
    assert abs(sum(p.values()) - val(k)) < .6, f"{k}: parts give {sum(p.values())}, th01.yaml says {val(k)}"
for c in S["changes"]:
    if "item" in c: have = next(u["likely_kg"] for u in U if u["item"] == c["item"])
    elif c["line"] == "travel_water": have = K.C["travel_water"]["drinking water" if c["now"] else "garden tanks"]
    elif c["line"] == "solar": have = K.C["spread"]["ground panels"]["kg"]
    elif c["line"] == "shell": have = val("shell") - S["shell_range"][1]
    else: have = val(c["line"])
    assert have == c["new"][1], f"{c['name']}: files say {have}"
assert sum(u["likely_kg"] for u in U) == val("small_items") and S["chassis_range"][1] == val("chassis")
TRUCK = {"Ground panel anchors and road straps", "Outside storage for the ground panels", "Lighter backing on the ground panels"}


def odds(kinds, together, shift=0, truck=False, n=50_000):
    """Share of draws that keep the 10% margin. Triangles; `together` is how strongly all errors lean the same way."""
    r = np.random.default_rng(1); common = r.standard_normal(n); tot = np.full(n, float(BEFORE + shift))
    def draw(a, m, b): return np.zeros(n) if a == b else triang.ppf(norm.cdf(together ** .5 * common + (1 - together) ** .5 * r.standard_normal(n)), (m - a) / (b - a), a, b - a) - m
    done = {c["item"] for c in S["changes"] if c["kind"] == "add" and "item" in c} | {c["item"] for c in S["changes"] if c["kind"] in kinds and "item" in c}
    for u in U:
        if u["item"] in done or truck and u["item"] in TRUCK: continue
        old = [15, 85, 150] if u["item"].startswith("Wet root") else [u["low_kg"], u["likely_kg"], u["high_kg"]]; tot += draw(*old)
    for c in S["changes"]:
        if c["kind"] in kinds: tot += DELTA[c["name"]] + (0 if truck and c["name"] in TRUCK else draw(*c["new"]))
    for q in [S["shell_range"], S["chassis_range"], *S["unstudied"].values()]: tot += draw(*q)
    return dict(mean=tot.mean(), p10=np.quantile(tot, .1), p90=np.quantile(tot, .9), meets_10pct=(tot <= GOAL).mean(), under_cap=(tot <= CAP).mean())


STEPS = {"before this study": (), "design": ("design",), "design + parts counts": ("design", "count"), "all, with less water": ("design", "count", "operate"), "and the backup heater": ("design", "count", "operate", "add")}
out = {"now": NOW, "goal": GOAL, "changes": DELTA, "cases": {}}; log = []
def say(*a): print(*a); log.append(" ".join(map(str, a)))


say(f"shared numbers {NOW:.0f} kg, before this study {BEFORE:.0f} kg, goal {GOAL:.0f} kg (10% under {CAP})")
for c in S["changes"]: say(f"  {c['kind']:8}{c['name']:58}{c['now']:5.0f} -> {c['new'][1]:4.0f}   {DELTA[c['name']]:+5.0f} kg   ({c['new'][0] - c['now']:+.0f} to {c['new'][2] - c['now']:+.0f})")
for k in ("design", "count", "operate", "add"): say(f"  sum {k}: {sum(DELTA[c['name']] for c in S['changes'] if c['kind'] == k):+.0f} kg")
for n, kinds in STEPS.items():
    m = BEFORE + sum(DELTA[c["name"]] for c in S["changes"] if c["kind"] in kinds); o = [odds(kinds, t) for t in (0, .5)]; out["cases"][n] = dict(kg=m, margin=1 - m / CAP, short=m - GOAL, independent=o[0], together=o[1])
    say(f"{n:24}{m:6.0f} kg  margin {1 - m / CAP:5.1%}  short of the rule {m - GOAL:+5.0f}  average {o[0]['mean']:.0f}  10 to 90%: {o[1]['p10']:.0f} to {o[1]['p90']:.0f}  odds of 10% margin {o[0]['meets_10pct']:.0%} / {o[1]['meets_10pct']:.0%}  odds under the cap {o[0]['under_cap']:.0%} / {o[1]['under_cap']:.0%}")

out["overfilled"] = {}; tw = K.C["travel_water"]
FIX = K.v("layout", "axle_x") / 1000; load = lambda w: props(K.items(K.CHOSEN, w), FIX); full = {k: x["liters"] for k, x in BOX.items() if x.get("liters")}
for n, w in (("garden tanks full", {**tw, "garden tanks": 155}), ("drinking tank full", {**tw, "drinking water": 200}), ("drinking and garden tanks full", {"drinking water": 200, "garden tanks": 155}), ("all tanks full", full)):
    t = load(w); m = t["m"]; out["overfilled"][n] = dict(kg=m, tongue_lb=t["tongue"] * LB); say(f"  overfilled, {n}: {m:.0f} kg, {CAP - m:+.0f} kg to the cap, tongue {t['tongue'] * LB:.0f} lb with the axles at {FIX:.2f} m")
most = max(l for l in range(156) if load({**tw, "garden tanks": l})["tongue"] * LB <= 1100); out["garden_water_limit"] = most; say(f"  garden water at which the tongue reaches 1,100 lb: {most} L")
out["more"] = {}; every = STEPS["and the backup heater"]
for n, kg in S["more"].items():
    m = NOW + kg; tr = "truck" in n; o = [odds(every, t, kg, tr) for t in (0, .5)]; out["more"][n] = dict(kg=m, change=kg, independent=o[0], together=o[1])
    say(f"  and {n:62}{kg:+5.0f} -> {m:.0f} kg  margin {1 - m / CAP:.1%}  average {o[0]['mean']:.0f}  odds of 10% margin {o[0]['meets_10pct']:.0%} / {o[1]['meets_10pct']:.0%}")
if "--no-sway" in sys.argv: sys.exit()

import run_all as R, linear as L
I = R.I; R.T["aero_x"] += I["longer_tongue"]; D = I["disturbances"]; trk = R.T["track"] - (2.55 - K.v("shell", "body_width") / 1000)
KINDS = dict(turn=(dict(steer=D["steer"]), 3.5), gust=(dict(gust=D["gust"]), 1 + D["gust"]["time"]), truck=(dict(**{"pass": D["pass"]}), 1 + 1 / D["pass"]["hz"]))
cg = K.C["cargo"][K.CHOSEN]; js, info = [], []; at = lambda n: [K.X0 + (BOX[n]["box"][0] + BOX[n]["box"][1]) / 2000, K.FLOOR + (BOX[n]["box"][4] + BOX[n]["box"][5]) / 2000, (BOX[n]["box"][1] - BOX[n]["box"][0]) / 1000]
waste = [(80, *at("waste tank"))]; gp = K.C["spread"]["ground panels"]; now = K.items(K.CHOSEN); T = K.v("layout", "tongue_load")
def shift(it, share, x): return it + [(-kg * share, *at(b)) for b, kg in cg.items()] + [(270 * share, x, 1.3, .6)]
truck = now + [(-gp["kg"], gp["ball_x"], gp["z"], gp["len"]), (-15, 5.0, 1.2, .5), (-8, 5.0, .8, .5)]
for title, it, w in (("as in the shared numbers", now, T), ("the same, planned at 1,090 lb", now, 1090 / LB), ("at the cap, spread over the floor", now + [(CAP - NOW, 5.05, 1.2, 6.1)], T), ("ground panels in the truck", truck, T)):
    m = sum(i[0] for i in it); ax = axle_for(it, w / m)
    for c, q in (("planned", it), ("10% of cargo at the rear wall", shift(it, .1, 8.1)), ("10% of cargo at the front wall", shift(it, .1, 2.2)), ("cargo at the rear, tongue 10%", shift(it, brentq(lambda f: props(shift(it, f, 8.1), ax)["frac"] - .10, .001, .99), 8.1)), ("waste tank full", it + waste)):
        t = props(q, ax); g = L.rig(t, ax); key = f"{title}|{c}"; info.append((title, c, ax, t, key))
        js += [{**R.job(f"{key}|{d}|{s}", g, t, u, **kw), "track2": trk} for d, (kw, _) in KINDS.items() for s, u in (("105", R.V), ("88", R.SLOW))]
o = R.chrono(js); out["sway"] = {}
for title, c, ax, t, key in info:
    z = {s: max(R.decay(o[f"{key}|{d}|{s}"], f)["left"] for d, (_, f) in KINDS.items()) for s in ("105", "88")}
    out["sway"][key] = dict(axle=ax, kg=t["m"], tongue_lb=t["tongue"] * LB, frac=t["frac"], height=t["z"], left105=z["105"], left88=z["88"])
    say(f"{title:46}{c:32}axle {ax:.2f} m  {t['m']:.0f} kg  tongue {t['tongue'] * LB:.0f} lb {t['frac']:.1%}  height {t['z']:.2f} m  swing left {z['105']:.1%} at 105, {z['88']:.1%} at 88 km/h")
(HERE / "results.json").write_text(json.dumps(out, indent=1, default=float), encoding="utf-8", newline="\n"); (HERE / "results.txt").write_text("\n".join(log) + "\n", encoding="utf-8", newline="\n")
