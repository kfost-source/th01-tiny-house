# SPDX-License-Identifier: GPL-3.0-or-later
"""Adds up the weight changes of the gooseneck house, their odds, and the load on the hitch. CALCULATED from ASSUMED weights and places.
Load the toolset, then:  python sim/weight/gooseneck/weigh.py [interior folder]       writes results.txt and results.json here.  The folder holds masses.csv and concepts.yaml of DEC-022"""
import csv, hashlib, json, sys
from pathlib import Path
import numpy as np, yaml
from scipy.stats import triang
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[2]; sys.path.insert(0, str(ROOT / "sim/gooseneck")); INT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "interior"
import study as S  # noqa: E402
from study import C, L, LB, R, axle_for, props  # noqa: E402

D = yaml.safe_load((HERE / "savings.yaml").read_text(encoding="utf-8")); CAP = C["cap"]; GOAL = CAP * (1 - C["margin"]); O = C["options"][D["option"]]
E = yaml.safe_load((INT / "concepts.yaml").read_text(encoding="utf-8")); PIN = E["envelope"]["pin"] / 1000; ROOM = E["concepts"][D["interior"]]; PLANNED = E["envelope"]["axle"]["planned"] / 1000 - PIN; RAW = (INT / "masses.csv").read_bytes()
MASS = [r for r in csv.DictReader(RAW.decode("utf-8-sig").splitlines()) if r["concept"] == D["interior"]]; line = lambda k: sum(float(r["kg"]) for r in MASS if r["budget_line"] == k); xz = lambda r: ("axle" if r["room_x_mm"] == "axle" else float(r["room_x_mm"]) / 1000 - PIN, float(r["above_road_mm"]) / 1000, float(r["length_mm"]) / 1000)
LIST = [(float(r["kg"]), *xz(r)) for r in MASS]; deck = next(r for r in MASS if r["item"] == "deck shell"); assert abs(float(deck["length_mm"]) - D["deck"]) < 1, "the interior's deck length has changed"
ADD = {}                                                                 # what the newest figures of other threads add to the interior's list
for k, t in D["targets"].items():
    q = t - line(k); w = [(float(r["kg"]), *xz(r)) for r in MASS if r["budget_line"] == k and r["room_x_mm"] != "axle"]; assert q > -1, (k, q)
    if q > .5: ADD[f"{k}, up to {t} kg"] = dict(kg=[q] * 3, **{n: float(np.average([i[j] for i in w], weights=[i[0] for i in w])) for j, n in ((1, "x"), (2, "z"), (3, "len"))})
G = lambda *ls: [float(np.average([v[j] for v in ls[0]], weights=[v[0] for v in ls[0]])) for j in (1, 2, 3)]; AT = lambda k: G([(float(r["kg"]), *xz(r)) for r in MASS if r["budget_line"] == k])
for k, l in (("shell", "shell"), ("windows and door", "windows_doors"), ("interior parts", "interior")): x, z, ln = AT(l); ADD[f"firmer weight, {k}"] = dict(kg=[D["firm"][k]["shift"]] * 3, x=x, z=z, len=ln)
ADD |= {k: p for k, p in D["missing"].items() if not any(p["skip"] in r["item"].lower() for r in MASS)}


def take(*t): return {k: p for k, p in D["save"].items() if p["take"] in t}
BASE_ROWS = [*ADD.values(), *D["food"].values(), *take("now").values()]      # the chosen house beyond the interior's list
def items(rows): return LIST + [(p["kg"][1], p["x"], p["z"], p["len"]) for p in rows]
def kg(it): return sum(i[0] for i in it)
def hitch(it, ax): p = props(it, ax); return p["tongue"] / p["m"]


def ranges(rows, chassis, reserve=True):
    """Every part that varies on its own: name -> (low, likely, high). A triangle each."""
    W = yaml.safe_load((ROOT / "sim/weight/savings.yaml").read_text(encoding="utf-8")); drop = [s for f in D["firm"].values() for s in f["instead_of"]]; names = {id(p): k for q in (ADD, D["food"], D["save"]) for k, p in q.items()}
    q = {f"{k}: {n}": x for k, f in D["firm"].items() for n, x in f["ranges"].items()} | {"trailer extras": [line("trailer_extras") * x for x in (.6, 1, 1.5)]} | W["unstudied"]
    if chassis: q |= {"chassis": chassis} | ({"frame reserve": D["frame_reserve"]} if reserve else {})
    q |= {c["name"]: c["new"] for c in W["changes"] if c["kind"] == "count" and not c["name"].startswith(tuple(drop))}
    q |= {u["item"]: [float(u[k]) for k in ("low_kg", "likely_kg", "high_kg")] for u in csv.DictReader((ROOT / "layout/uncounted.csv").open(encoding="utf-8")) if not u["item"].startswith(("Vacuum", *drop))}
    return q | {names[id(p)]: p["kg"] for p in rows}


def odds(rows, chassis, shift=0, n=200_000, reserve=True):
    """Share of draws inside the 10% rule, the 7% of the next gate and the limit: every part varies on its own (triangles), and one shared error moves the whole empty house. chassis None: the house without it."""
    r = np.random.default_rng(1); mid = kg(items(rows)) + shift - (0 if chassis else D["targets"]["chassis"]); tot = np.full(n, mid)
    draw = lambda a, m, b: np.zeros(n) if a == b else triang.ppf(r.random(n), (m - a) / (b - a), a, b - a) - m
    if chassis: tot += chassis[1] - max(D["targets"]["chassis"], line("chassis"))
    for x in ranges(rows, chassis, reserve).values(): tot += draw(*x)
    tot += r.standard_normal(n) * D["shared"] * mid; return dict(likely=mid, p10=float(np.quantile(tot, .1)), p50=float(np.quantile(tot, .5)), p90=float(np.quantile(tot, .9)), rule=float((tot <= GOAL).mean()), next=float((tot <= CAP * .93).mean()), limit=float((tot <= CAP).mean()))


def main():
    out = []; say = lambda s: (print(s), out.append(s)); js = dict(goal=GOAL, list_kg=kg(LIST), list_sha256=hashlib.sha256(RAW.replace(b"\r\n", b"\n")).hexdigest(), changes={}, steps={}, odds={}, states={}); base = [*ADD.values(), *D["food"].values()]; ref = items(base)
    say(f"interior list {D['interior']}: {kg(LIST):.0f} kg, 10% rule {GOAL:.0f} kg, axles planned {PLANNED:.2f} m behind the pin, hitch {hitch(LIST, PLANNED):.1%}\n")
    for t, q in (("add", ADD), ("food", D["food"]), (None, D["save"])):
        for k, p in q.items(): v = 100 * (hitch(ref + [(p["kg"][1], p["x"], p["z"], p["len"])], PLANNED) - hitch(ref, PLANNED)); js["changes"][k] = dict(kg=round(p["kg"][1], 1), x=round(p["x"], 2), hitch_points=round(v, 2), take=t or p["take"]); say(f"{t or p['take']:6}{k:44}{p['kg'][1]:+6.1f} kg ({p['kg'][0]:+.0f} to {p['kg'][2]:+.0f}) at {p['x']:.2f} m, hitch {v:+.2f} points")
    say("")
    now = BASE_ROWS; steps = [("the interior's list", []), ("with newer figures of other threads", [*ADD.values()]), ("and the food plan", base), ("CHOSEN: with the savings taken now", now)]; rows = now
    for k, p in take("next").items(): rows = rows + [p]; steps.append((f"then also: {k}", rows))
    for lab, rows in steps: m = kg(items(rows)); js["steps"][lab] = m; say(f"{lab:62}{m:6.0f} kg = {m * LB:6.0f} lb, {GOAL - m:+5.0f} kg to the 10% rule, margin {1 - m / CAP:.1%}")
    say("\nodds: every part on its own plus one shared error")
    for lab, rows in (("nothing taken out", base), ("chosen", now), ("chosen and all candidates", steps[-1][1])):
        for c, q in D["chassis"].items(): o = odds(rows, q); js["odds"][f"{lab} | {c}"] = o; say(f"   {lab}, {c}: 10 to 90% {o['p10']:.0f} to {o['p90']:.0f}, middle {o['p50']:.0f} kg; 10% rule {o['rule']:.0%}, 7% {o['next']:.0%}, limit {o['limit']:.0%}")
    it = items(now); a = axle_for(it, .19); js |= dict(axle_19=a, share_planned=hitch(it, PLANNED)); say(f"\nchosen: hitch {hitch(it, PLANNED):.1%} at {PLANNED:.2f} m, axles for 19% {a:.2f} m, for 21 to 17% {axle_for(it, .21):.2f} to {axle_for(it, .17):.2f} m")
    tk = {k: v for k, v in C["trucks"]["heavy-duty, long bed"].items() if k not in ("hitch_z", "people")}; tank = {k: (sum(b["box"][:2]) / 2000 - PIN, b["liters"]) for k, b in ROOM["boxes"].items() if b.get("liters")}; w = lambda k, l: (l, tank[k][0], 1.0, .9); road = {"drinking water": 20, "garden tanks": 25}
    st = {"ready to tow": [], "drinking and garden water used up": [w(k, -l) for k, l in road.items()], "a tenth of the cargo at the rear wall": [(-27, 5.0, 1.3, .6), (27, O["neck"] + O["body"] - .4, 1.3, .6)], "NOT ALLOWED drinking tank full": [w("drinking water", tank["drinking water"][1] - 20)], "NOT ALLOWED waste tank full": [w("waste tank", tank["waste tank"][1])], "NOT ALLOWED all tanks and two diesel cans full": [w(k, l - road.get(k, 0)) for k, (_, l) in tank.items()] + [w("waste tank", 120 - tank["waste tank"][1]), (16.8, 7.8, .59, .3)]}
    say(f"axles at {a:.2f} m, sway from the flat model")
    for k, e in st.items():
        z = it + e; p = props(z, a); rig = L.rig(p, a, tk); ln, lf = O["body"], O["neck"] + .15; A1, A2 = ln * S.H, lf * 1.55; rig["aero"] = .6 * (A1 + A2) * R.T["aero_slope"]; rig["aero_x"] = (A1 * (O["neck"] + ln / 2) + A2 * (O["neck"] - lf / 2)) / (A1 + A2) - C["aero_back"] * (ln + lf); q = float(L.sway(rig, R.SLOW)[0] / R.NEED)
        js["states"][k] = dict(kg=p["m"], share=p["tongue"] / p["m"], sway=q); say(f"   {k}: {p['m']:.0f} kg, {p['tongue'] / p['m']:.1%} = {p['tongue'] * LB:.0f} lb, sway damping {q:.1f} times the need at 88 km/h")
    (HERE / "results.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n"); (HERE / "results.json").write_text(json.dumps(js, indent=1) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__": main()
