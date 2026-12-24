# SPDX-License-Identifier: GPL-3.0-or-later
"""Adds up the proposed weight changes, their odds, and what they do to tongue load and sway. CALCULATED and SIMULATED from ASSUMED weights.
Load the toolset, then:  python sim/weight/weigh.py       writes results.json and results.txt here.   --no-sway only adds up and writes nothing"""
import csv, json, sys
from pathlib import Path
import numpy as np, yaml
from scipy.stats import norm, triang
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent.parent
for d in ("layout", "sim/towing"): sys.path.insert(0, str(ROOT / d))
import check_layout as K  # noqa: E402
from loads import P, axle_for, props  # noqa: E402

S = yaml.safe_load((HERE / "savings.yaml").read_text(encoding="utf-8")); CAP = K.v("limits", "loaded_mass"); GOAL = 0.9 * CAP; LB = 2.20462
U = [dict(r, **{k: float(r[k]) for k in ("low_kg", "likely_kg", "high_kg", "ball_x_m", "height_m")}) for r in csv.DictReader((ROOT / "layout/uncounted.csv").open(encoding="utf-8"))]
BOX = K.boxes(K.CHOSEN); lines = {**P["mass_budget"], **P["load_budget"]}


def place(at):
    if isinstance(at, list): return at
    q = BOX[at]["box"]; return [K.X0 + (q[0] + q[1]) / 2000, K.FLOOR + (q[4] + q[5]) / 2000, (q[1] - q[0]) / 1000]


for k, p in S["parts"].items():
    want = next(c["new"][1] for c in S["changes"] if c.get("line") == k); assert abs(sum(p.values()) - want) < .6, f"{k}: parts give {sum(p.values())}, change says {want}"
for c in S["changes"]:                                                 # today's figure must be the one in the files
    have = next(u["likely_kg"] for u in U if u["item"] == c["item"]) if "item" in c else None if c["line"] in ("shell", "solar") or not c["now"] else lines[c["line"]]["value"]
    assert have is None or have == c["now"], f"{c['name']}: files say {have}"

DELTA = {c["name"]: c["new"][1] - c["now"] for c in S["changes"]}; BUDGET = sum(x["value"] for x in lines.values()); EXTRA = sum(u["likely_kg"] for u in U)
CH = sum(S["chassis"]["provisional"]) - sum(S["chassis"]["budget"])


def load_case(chassis, kinds):
    """Item list for the towing models. A change is a mass difference at the place of the part."""
    it = K.items(K.CHOSEN) + [(u["likely_kg"], u["ball_x_m"], u["height_m"], .5) for u in U]
    if chassis: a, b = (S["chassis"][k] for k in ("budget", "provisional")); it += [(b[0] - a[0], 4.55, .55, 7.8), (b[1] - a[1], "axle", .40, .9)]
    return it + [(DELTA[c["name"]], *place(c["at"])) for c in S["changes"] if c["kind"] in kinds]


TRUCK = {"Ground panel anchors and road straps", "Outside storage for the ground panels", "Lighter backing on the ground panels"}


def odds(chassis, kinds, together, shift=0, truck=False, n=50_000):
    """Share of draws that keep the 10% margin. Triangles; `together` is how strongly all errors lean the same way."""
    r = np.random.default_rng(1); common = r.standard_normal(n); tot = np.full(n, float(BUDGET + shift - 130 * truck))
    def draw(a, m, b): return np.full(n, float(m)) if a == b else triang.ppf(norm.cdf(together ** .5 * common + (1 - together) ** .5 * r.standard_normal(n)), (m - a) / (b - a), a, b - a)
    done = {c.get("item") for c in S["changes"] if c["kind"] in kinds}
    for u in U:
        if u["item"] not in done and not (truck and u["item"] in TRUCK): tot += draw(u["low_kg"], u["likely_kg"], u["high_kg"])
    for c in S["changes"]:
        if c["kind"] in kinds and not (truck and c["name"] in TRUCK): tot += draw(*c["new"]) - (0 if "item" in c else c["now"])
    for q in [S["shell_range"], *S["unstudied"].values()]: tot += draw(*q) - q[1]
    if chassis: tot += draw(*S["chassis"]["range"]) - sum(S["chassis"]["budget"])
    return dict(mean=tot.mean(), p10=np.quantile(tot, .1), p90=np.quantile(tot, .9), meets_10pct=(tot <= GOAL).mean(), under_cap=(tot <= CAP).mean())


STEPS = {"nothing changed": (), "design": ("design",), "design + parts counts": ("design", "count"), "all, with less water": ("design", "count", "operate")}
out = {"budget": BUDGET, "uncounted": EXTRA, "goal": GOAL, "changes": DELTA, "cases": {}}; log = []
def say(*a): print(*a); log.append(" ".join(map(str, a)))


say(f"budget {BUDGET:.0f} kg, uncounted {EXTRA:.0f} kg, goal {GOAL:.0f} kg (10% under {CAP})")
for c in S["changes"]: say(f"  {c['kind']:8}{c['name']:58}{c['now']:5.0f} -> {c['new'][1]:4.0f}   {DELTA[c['name']]:+5.0f} kg   ({c['new'][0] - c['now']:+.0f} to {c['new'][2] - c['now']:+.0f})")
for k in ("design", "count", "operate"): say(f"  sum {k}: {sum(DELTA[c['name']] for c in S['changes'] if c['kind'] == k):+.0f} kg")
for ch in (0, 1):
    for n, kinds in STEPS.items():
        it = load_case(ch, kinds); m = sum(i[0] for i in it); o = [odds(ch, kinds, t) for t in (0, .5)]
        assert abs(m - (BUDGET + EXTRA + ch * CH + sum(DELTA[c["name"]] for c in S["changes"] if c["kind"] in kinds))) < .6
        key = f"{'new' if ch else 'old'} chassis | {n}"; out["cases"][key] = dict(kg=m, margin=1 - m / CAP, short=m - GOAL, independent=o[0], together=o[1])
        say(f"{key:42}{m:6.0f} kg  margin {1 - m / CAP:5.1%}  short of the rule {m - GOAL:+5.0f}  average {o[0]['mean']:.0f}  10 to 90%: {o[1]['p10']:.0f} to {o[1]['p90']:.0f}  odds of 10% margin {o[0]['meets_10pct']:.0%} / {o[1]['meets_10pct']:.0%}  odds under the cap {o[0]['under_cap']:.0%} / {o[1]['under_cap']:.0%}")

wet = BUDGET + EXTRA + CH + sum(DELTA.values()) - 55; out["overfilled"] = {}
for n, l in (("drinking tank full", 200 + 25), ("all tanks full", sum(x["liters"] for x in BOX.values() if x.get("liters")))):
    out["overfilled"][n] = wet + l; say(f"  overfilled, {n}: {wet + l:.0f} kg, {CAP - wet - l:+.0f} kg to the cap")
out["more"] = {}; every = STEPS["all, with less water"]
for n, kg in S["more"].items():
    m = BUDGET + EXTRA + CH + sum(DELTA.values()) + kg; tr = "truck" in n; o = [odds(1, every, t, kg + 133 * tr, tr) for t in (0, .5)]; out["more"][n] = dict(kg=m, change=kg, independent=o[0], together=o[1])
    say(f"  and {n:62}{kg:+5.0f} -> {m:.0f} kg  margin {1 - m / CAP:.1%}  average {o[0]['mean']:.0f}  odds of 10% margin {o[0]['meets_10pct']:.0%} / {o[1]['meets_10pct']:.0%}")
if "--no-sway" in sys.argv: sys.exit()

import run_all as R, linear as L
I = R.I; R.T["aero_x"] += I["longer_tongue"]; D = I["disturbances"]; trk = R.T["track"] - (2.55 - K.v("shell", "body_width") / 1000)
KINDS = dict(turn=(dict(steer=D["steer"]), 3.5), gust=(dict(gust=D["gust"]), 1 + D["gust"]["time"]), truck=(dict(**{"pass": D["pass"]}), 1 + 1 / D["pass"]["hz"]))
ALL = STEPS["all, with less water"]; cg = K.C["cargo"][K.CHOSEN]; js, info = [], []; wq = BOX["waste tank"]["box"]
waste = [(80, K.X0 + (wq[0] + wq[1]) / 2000, K.FLOOR + (wq[4] + wq[5]) / 2000, .6)]
def shift(it, share, x): return it + [(-kg * share, *place(b)) for b, kg in cg.items()] + [(270 * share, x, 1.3, .6)]
for title, it, w in (("layout budget, check against layout_sway.txt", K.items(K.CHOSEN), None), ("likely weight today, old chassis", load_case(0, ()), 1090), ("likely weight today, new chassis", load_case(1, ()), 1090),
                     ("after all changes, old chassis", load_case(0, ALL), None), ("after all changes, new chassis", load_case(1, ALL), None),
                     ("the same, ground panels in the truck", load_case(1, ALL) + [(-110, *place([4.95, 1.45, 2.05])), (-15, 5.0, 1.2, .5), (-8, 5.0, .8, .5)], None)):
    m = sum(i[0] for i in it); frac = .118 if "check" in title else min(.118, (w or 1060) / LB / m); ax = axle_for(it, frac)      # 1,060 lb leaves room for cargo at the front
    for c, q in (("planned", it), ("10% of cargo at the rear wall", shift(it, .1, 8.1)), ("10% of cargo at the front wall", shift(it, .1, 2.2)), ("waste tank full", it + waste)):
        t = props(q, ax); g = L.rig(t, ax); key = f"{title}|{c}"; info.append((title, c, ax, t, key))
        js += [{**R.job(f"{key}|{d}|{s}", g, t, u, **kw), "track2": trk} for d, (kw, _) in KINDS.items() for s, u in (("105", R.V), ("88", R.SLOW))]
o = R.chrono(js); out["sway"] = {}
for title, c, ax, t, key in info:
    z = {s: max(R.decay(o[f"{key}|{d}|{s}"], f)["left"] for d, (_, f) in KINDS.items()) for s in ("105", "88")}
    out["sway"][key] = dict(axle=ax, kg=t["m"], tongue_lb=t["tongue"] * LB, frac=t["frac"], height=t["z"], left105=z["105"], left88=z["88"])
    say(f"{title:46}{c:32}axle {ax:.2f} m  {t['m']:.0f} kg  tongue {t['tongue'] * LB:.0f} lb {t['frac']:.1%}  height {t['z']:.2f} m  swing left {z['105']:.1%} at 105, {z['88']:.1%} at 88 km/h")
(HERE / "results.json").write_text(json.dumps(out, indent=1, default=float), encoding="utf-8", newline="\n"); (HERE / "results.txt").write_text("\n".join(log) + "\n", encoding="utf-8", newline="\n")
