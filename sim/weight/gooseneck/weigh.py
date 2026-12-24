# SPDX-License-Identifier: GPL-3.0-or-later
"""Adds up the weight changes of the gooseneck house, their odds, and the load on the hitch. CALCULATED from ASSUMED weights and places.
Load the toolset, then:  python sim/weight/gooseneck/weigh.py       writes results.txt and results.json here"""
import copy, csv, json, sys
from pathlib import Path
import numpy as np, yaml
from scipy.stats import norm, triang
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[2]; sys.path.insert(0, str(ROOT / "sim/gooseneck"))
import study as S  # noqa: E402
from study import C, CH, FR, G, K, L, LB, R, axle_for, fatigue_1g, props, section  # noqa: E402

D = yaml.safe_load((HERE / "savings.yaml").read_text(encoding="utf-8")); CAP = C["cap"]; GOAL = CAP * (1 - C["margin"]); NAME = D["option"]; O = C["options"][NAME]
AXLE, SHORT = 5.83, 0.20          # m behind the pin as DEC-020; m off the deck
place = lambda p, bath: p["x"][bath] if isinstance(p["x"], list) else p["x"]


def neck(o, d):
    """How far back from the pin the 13 lb/ft beam is strong enough for every axle load and hitch share of the trailer study, and the kilos saved. The splice is a butt weld, class 71 against 80."""
    b = C["neck_beams"]; lo, hi = section(b["steel 8 in beam, 13 lb/ft"]), section(b["steel 8 in beam, 18 lb/ft"]); fy = CH["materials"]["steel"]["fy"]; life = fatigue_1g("steel, welded cross-member on the flange", .20); allow = min(fy / 4.5, life) * 71 / 80; assert "18 lb/ft" in d["neck"][0]
    top = 0
    for s in CH["loads"]["axle_share"]:
        for sh in (o["share"], o["most"]): X, M, _ = S.moments([i for i in d["full"] if i[1] != "axle"], axle_for(d["full"], sh), s, None); top = np.maximum(top, abs(M))
    ok = top * FR["uneven_rails"] / 2 / lo["S"] <= allow; end = float(X[(X > 0) & ~ok][0]); cut = np.floor(end * 10) / 10 - .1        # 100 mm in hand
    cut = float(cut); return dict(strong_to_m=round(end, 2), splice_m=round(cut, 2), share_of_limit=round(float((top[abs(X - cut) < .006] * FR["uneven_rails"] / 2 / lo["S"]).max() / allow), 2), kg=round(-(2 * (cut + o["nose"]) * (hi["kg_m"] - lo["kg_m"]) - 6), 1), x=(cut - o["nose"]) / 2, len=cut + o["nose"])


def build():
    """The trailer study's house, then every change as [kg low, likely, high], place."""
    d = S.design(NAME, O); o2 = O | {"nose": O["nose"] - SHORT}; d2 = S.design(NAME, o2); n = neck(O, d); m0, m2 = (sum(i[0] for i in q["items"]) for q in (d, d2)); x0, x2 = (sum(i[0] * (AXLE if i[1] == "axle" else i[1]) for i in q["items"]) for q in (d, d2)); add, save = copy.deepcopy(D["add"]), copy.deepcopy(D["save"])
    q = save["neck beams lighter ahead of the corner"]; q.update(kg=[1.25 * n["kg"], n["kg"], .4 * n["kg"]], x=n["x"], len=n["len"])
    q = save["deck over the truck 200 mm shorter"]; v = m2 - m0; q.update(kg=[1.2 * v, v, .7 * v], x=(x2 - x0) / v, z=2.6, len=.4)
    return d, add, save, n


def pick(add, save, takes): return [("add", k, p) for k, p in add.items()] + [("save", k, p) for k, p in save.items() if p["take"] in takes]
def items(d, rows, bath): return d["items"] + [(p["kg"][1], place(p, bath), p["z"], p["len"]) for _, _, p in rows]


def odds(d, rows, together, n=60_000):
    """Share of draws inside the 10% rule and under the limit. Triangles; `together` is how strongly all errors lean the same way."""
    r = np.random.default_rng(1); common = r.standard_normal(n); W = yaml.safe_load((ROOT / "sim/weight/savings.yaml").read_text(encoding="utf-8")); undone = {p.get("undo") for _, _, p in rows}; tot = np.full(n, sum(i[0] for i in d["items"]) + sum(p["kg"][1] for _, _, p in rows))
    def draw(a, m, b): return np.zeros(n) if a == b else triang.ppf(norm.cdf(together ** .5 * common + (1 - together) ** .5 * r.standard_normal(n)), (m - a) / (b - a), a, b - a) - m
    lo, hi = FR["spread_low_high"]; shell = 930 * .93 + 207; q = [[lo * d["chassis"], d["chassis"], hi * d["chassis"]], [shell * x / 956 for x in W["shell_range"]], [80, 128, 190], *W["unstudied"].values()]        # third: rear guard and the parts of the raised area
    q += [c["new"] for c in W["changes"] if c["kind"] == "count"] + [[float(u[k]) for k in ("low_kg", "likely_kg", "high_kg")] for u in csv.DictReader((ROOT / "layout/uncounted.csv").open(encoding="utf-8"))]
    q += [p["kg"] for _, k, p in rows if k not in undone and not p.get("undo")]
    for x in q: tot += draw(*x)
    return dict(p50=float(np.quantile(tot, .5)), p10=float(np.quantile(tot, .1)), p90=float(np.quantile(tot, .9)), rule=float((tot <= GOAL).mean()), limit=float((tot <= CAP).mean()))


def hitch(it, ax=AXLE): p = props(it, ax); return p["tongue"] / p["m"]


def tanks(bath):
    b = K.boxes(O["plan"]); at = lambda k: O["neck"] + (K.X0 + sum(b[k]["box"][:2]) / 2000 - S.FRONT) * O["body"] / S.BODY; return {k: (at(k), v["liters"]) for k, v in b.items() if v.get("liters")}


def main():
    out = []; say = lambda s: (print(s), out.append(s)); d, add, save, n = build(); base = sum(i[0] for i in d["items"]); js = dict(base=base, goal=GOAL, neck=n)
    say(f"trailer study {base:.0f} kg, 10% rule {GOAL:.0f} kg, axles {AXLE} m behind the pin, hitch {hitch(d['items']):.1%}"); say(f"neck: {n}")
    tot = base + sum(p["kg"][1] for p in add.values()); say(f"with the drafts of other studies {tot:.0f} kg: {tot - GOAL:.0f} kg to find\n")
    sh0 = hitch(items(d, pick(add, save, ()), 0)); js["changes"] = {}
    for kind, q in (("add", add), ("save", save)):
        for k, p in q.items():
            ref = d["items"] if kind == "add" else items(d, pick(add, save, ()), 0); v = hitch(ref + [(p["kg"][1], place(p, 0), p["z"], p["len"])]) - hitch(ref); js["changes"][k] = dict(kg=round(p["kg"][1], 1), x=round(place(p, 0), 2), hitch_points=round(100 * v, 2), take=p.get("take", "add"))
            say(f"{p.get('take', 'add'):7}{k:42}{p['kg'][1]:+6.1f} kg ({p['kg'][0]:+.0f} to {p['kg'][2]:+.0f}) at {'/'.join(f'{x:.2f}' for x in np.atleast_1d(p['x']))} m, hitch {100 * v:+.2f} points")
    say(""); js["cases"] = {}
    for lab, tk in (("nothing taken out", ()), ("cheap ones", ("now",)), ("cheap ones and the next three", ("now", "next"))):
        rows = pick(add, save, tk); r = {}
        for bath, bl in enumerate(("bath by the stairs", "bath at the rear")):
            it = items(d, rows, bath); m = sum(i[0] for i in it); r[bl] = dict(share=hitch(it), lb=hitch(it) * m * LB, axle19=axle_for(it, .19), axle17=axle_for(it, .17), axle21=axle_for(it, .21))
        o = [odds(d, rows, t) for t in (0, .5)]; js["cases"][lab] = dict(kg=m, saved=tot - m, to_rule=GOAL - m, hitch=r, odds=o)
        say(f"{lab}: {m:.0f} kg = {m * LB:.0f} lb, {tot - m:.0f} kg out, {GOAL - m:+.0f} kg to the 10% rule, margin {1 - m / CAP:.1%}; 10 to 90%: {o[1]['p10']:.0f} to {o[1]['p90']:.0f}, middle {o[1]['p50']:.0f}; odds of the rule {o[0]['rule']:.0%} / {o[1]['rule']:.0%}, of the limit {o[0]['limit']:.0%} / {o[1]['limit']:.0%}")
        for bl, q in r.items(): say(f"   {bl}: hitch {q['share']:.1%} = {q['lb']:.0f} lb at {AXLE} m; axles for 19% {q['axle19']:.2f} m, for 21 to 17% {q['axle21']:.2f} to {q['axle17']:.2f} m")
    say("\nall of them taken out, axles set for 19%; hitch share and sway in each state (flat model). The two baths differ only in where the changes sit; the rest is the trailer study house with the bath at the rear"); rows = pick(add, save, ("now", "next")); tk = {k: v for k, v in C["trucks"]["heavy-duty, long bed"].items() if k not in ("hitch_z", "people")}; js["states"] = {}
    for bath, bl in enumerate(("bath by the stairs", "bath at the rear")):
        it = items(d, rows, bath); a = axle_for(it, .19); t = tanks(bath); w = lambda k, kg: (kg, t[k][0], 1.0, .9)
        st = {"ready to tow": [], "drinking water used up": [w("drinking water", -20)], "garden water used up too": [w("drinking water", -20), w("garden tanks", -25)], "a tenth of the cargo at the rear wall": [(-27, O["neck"] + .55 * O["body"], 1.3, .6), (27, 7.85, 1.3, .6)],
              "shelves put back": [(43, 6.6, 2., .5)], "NOT ALLOWED drinking tank full": [w("drinking water", 180)], "NOT ALLOWED all tanks full": [w(k, l - {"drinking water": 20, "garden tanks": 25}.get(k, 0)) for k, (_, l) in t.items()]}
        for k, e in st.items():
            z = it + e; p = props(z, a); rig = L.rig(p, a, tk); ln, lf = O["body"], O["neck"] + O["nose"] - SHORT; A1, A2 = ln * S.H, lf * 1.55; rig["aero"] = .6 * (A1 + A2) * R.T["aero_slope"]; rig["aero_x"] = (A1 * (O["neck"] + ln / 2) + A2 * (O["neck"] - lf / 2)) / (A1 + A2) - C["aero_back"] * (ln + lf)
            q = [L.sway(rig, u)[0] / R.NEED for u in (R.V, R.SLOW)]; js["states"][f"{bl}, {k}"] = dict(kg=p["m"], share=p["tongue"] / p["m"], sway=[float(x) for x in q]); say(f"   {bl}, axles {a:.2f} m, {k}: {p['m']:.0f} kg, {p['tongue'] / p['m']:.1%} = {p['tongue'] * LB:.0f} lb, sway damping {q[0]:.1f} and {q[1]:.1f} times the need at 105 and 88 km/h")
    (HERE / "results.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n"); (HERE / "results.json").write_text(json.dumps(js, indent=1) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__": main()
