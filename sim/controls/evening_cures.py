# SPDX-License-Identifier: GPL-3.0-or-later
"""What brings both battery halves to 90% at 20:00 and at 22:00 on cold nights on a post, with the garden kept whole?

SIMULATED on wiring's hourly house (electronics/power/post_hour.py) with evening_mark.py's nights: coldest hour from -5 to +10 C, three weather years, batteries worn to 80%. A night passes if the lower half shows 90% at 20:00 and still at 22:00.
Run: python sim/controls/evening_cures.py      (needs data/weather unzipped to _scratch/weather; one minute), writes evening_cures.json
"""
import inspect, json
from pathlib import Path
import numpy as np, post_night_mark as M
from evening_mark import nights
P = M.P; COP = 2.5               # ASSUMED, careful: heat that resting lamps leave out, made by the rooms' unit in the cold
EVENING_WATER = {7: .55, 16: .6, 18: .35, 21: .35, 3: .25}      # the same 2.1 kWh a day, showers over by 16:00 in place of 19:00; the heater runs as always
RESTING = {7: .55, 16: .6, 22: .7, 3: .25}      # the element rests from 17:00 to 22:00 as well. Refused: the separate reader ran the tank (sim/interfaces/gas_and_heater.py), it cools under 55 C and the germ lock shuts the hot valve every evening
_src = inspect.getsource(P.walk); assert _src.count('x["B"] - .1 and') == 1 and _src.count("START") == 3


_line = "((limit - n) * CHARGE if n < limit else (limit - n) / CHARGE)"; assert _src.count(_line) == 1


def walk(site, limit, gap=.1, full=.95, amps=(12, 12), found=False):
    """post_hour.walk() with three numbers opened up: from which difference the garden unit helps, to which level the post charges, and how the post's 24 A are shared between half A and half B."""
    ns = dict(vars(P), START=full); exec(_src.replace('x["B"] - .1 and', f'x["B"] - {gap} and').replace(_line, _line.replace("limit", "limit[b]")), ns); f, tr = ns["walk"](site, dict(A=limit * amps[0] / 12, B=limit * amps[1] / 12), True, levels=True); return (f, tr) if found else tr


def change(site, water=None, sockets_to_b=False, water_to_b=False, lamps=None, rest=0.):
    """lamps: "early" burns the same 16 h from 2:00 to 18:00; a pair of hours rests them there, their light is lost."""
    r, p = site; p = dict(p); h = r.hour.values
    if water: p["water heater", "A"] = np.array([water.get(i, 0.) for i in range(24)])[h]
    if sockets_to_b: p["sockets", "B"] = p.pop(("sockets", "A"))
    if water_to_b: p["water heater", "B"] = p["water heater", "A"]; p["water heater", "A"] = p["water heater", "A"] * 0
    if lamps:
        lost = 0.
        for b in "AB":
            x = p["garden lamps", b]
            if lamps == "early": y = np.zeros(len(x)); y[:-4] = x[4:]
            else: y = np.where((h >= lamps[0]) & (h < lamps[1]), 0., x)
            lost = lost + np.maximum(x - y, 0); p["garden lamps", b] = y
        p["heating", "A"] = np.minimum(p["heating", "A"] + lost / COP, P.UNIT_A)
    return r, p


SPLIT = dict(amps=(14, 10))      # wiring thread, 2026-12-29: a setting on the inverters' panels; 9.5 A is the least one may be set to while its battery helps (maker's manual, SOURCED there)
WAYS = {      # what is changed in the house, what in walk()
    "as planned": ({}, {}),
    "1 showers over by 16:00": (dict(water=EVENING_WATER), {}),
    "1r the same, and the element rests 17:00 to 22:00": (dict(water=RESTING), {}),
    "2 garden unit helps from 2 points": ({}, dict(gap=.02)),
    "3 lamps burn 2:00 to 18:00": (dict(lamps="early"), {}),
    "4 lamps rest 17:00 to 22:00, light lost": (dict(lamps=(17, 22)), {}),
    "5 sockets on half B": (dict(sockets_to_b=True), {}),
    "6 water heater on half B": (dict(water_to_b=True), {}),
    "7 charged to 100%": ({}, dict(full=1.)),
    "8 post shared 14 and 10 A": ({}, SPLIT),
    "8+1": (dict(water=EVENING_WATER), SPLIT),
    "8+2": ({}, SPLIT | dict(gap=.02)),
    "8+3": (dict(lamps="early"), SPLIT),
    "8+4": (dict(lamps=(17, 22)), SPLIT),
    "8+5": (dict(sockets_to_b=True), SPLIT),
    "8+7": ({}, SPLIT | dict(full=1.)),
    "8+1+2": (dict(water=EVENING_WATER), SPLIT | dict(gap=.02)),
    "8+1+3": (dict(water=EVENING_WATER, lamps="early"), SPLIT),
    "8+1+5": (dict(water=EVENING_WATER, sockets_to_b=True), SPLIT),
    "8+1+7": (dict(water=EVENING_WATER), SPLIT | dict(full=1.)),
    "8+1+2+7": (dict(water=EVENING_WATER), SPLIT | dict(gap=.02, full=1.)),
    "8+5+2": (dict(sockets_to_b=True), SPLIT | dict(gap=.02)),
    "8r": (dict(water=RESTING), SPLIT),
    "1+7": (dict(water=EVENING_WATER), dict(full=1.)),
    "1+5": (dict(water=EVENING_WATER, sockets_to_b=True), {}),
}
POSTS = P.LIMIT | {"50 A post, 20 A to each half": 2.4}


def leaky(site): r, p = site; return r, p | {("heating", "A"): np.minimum(p["heating", "A"] * 1.5, P.UNIT_A)}


def one_shower_late(site):      # the first at 16:00, the second at 19:00 as before
    r, p = site; h = r.hour.values; q = {7: .55, 16: .3, 18: .35, 19: .3, 21: .35, 3: .25}; return r, p | {("water heater", "A"): np.array([q.get(i, 0.) for i in range(24)])[h]}


def dinner_at_19(site):         # hob and hood one hour later; the units rest then and heat the hour before
    r, p = site; p = dict(p)
    for k in (("cooking", "B"), ("hood", "B")): p[k] = np.roll(p[k], 1)
    x = p["heating", "A"].copy(); h = r.hour.values; i = np.flatnonzero(h == 18)[:-1]; x[i], x[i + 1] = p["heating", "A"][i + 1], p["heating", "A"][i]; p["heating", "A"] = x; return r, p


def bigger_tool(site): r, p = site; return r, p | {("sockets", "A"): p["sockets", "A"] * 2}


def hob_late(site, lim, start, full, minutes=23):
    """Nights a year with half B at 90% at 20:00 when dinner's hob (1.8 kW for 23 minutes) starts `start` minutes after 19:00, counted minute by minute on 10 A (separate reader's check)."""
    r, p = dinner_at_19(change(site, water=EVENING_WATER)); h, t = r.hour.values, r.temp_air.values; tr = walk((r, p), lim, full=full, **SPLIT)["B"]; lim = lim * 10 / 12; night = (np.arange(len(h)) + 3) // 24; n = 0
    for k in range(1, night.max()):
        i = np.flatnonzero((night == k) & ((h >= 21) | (h < 7)))
        if len(i) != 10 or not -5 <= t[i].min() < 10: continue
        j = i[0] - 2; rest = sum(v[j] for (m, b), v in p.items() if b == "B" and m != "cooking"); x = tr[j - 1]
        for m in range(60): w = rest + (P.HOB if start <= m < start + minutes else 0); x = min(full, x + ((lim - w) * P.CHARGE if w < lim else (lim - w) / P.CHARGE) / 60 / P.HALF)
        n += x >= .9 - 1e-9
    return round(n / 3)


TRIALS = {"as counted": lambda q: q, "half as much heat lost again": leaky, "one shower at 19:00 after all": one_shower_late, "dinner at 19:00": dinner_at_19, "a tool of 0.6 kW every evening": bigger_tool}


def night_low(r, tr):
    """Lowest half from 22:00 to 7:00 on nights of evening_mark.py's kind that passed at 20:00 and 22:00; how many of them touch the 80% mark, a year."""
    h, t = r.hour.values, r.temp_air.values; low = np.minimum(tr["A"], tr["B"]); night = (np.arange(len(h)) + 3) // 24; out = []
    for k in range(1, night.max()):
        i = np.flatnonzero((night == k) & ((h >= 21) | (h < 7)))
        if len(i) == 10 and -5 <= t[i].min() < 10 and low[i[0] - 2] >= .9 - 1e-9 and low[i[0]] >= .9 - 1e-9: out.append(low[i].min())
    out = np.array(out); return dict(lowest=round(float(out.min()), 3), at_80=round(float((out <= .8).sum()) / 3, 1)) if len(out) else None


def main():
    out = {}
    for s in M.SITES:
        site = P.house(s)
        for post, lim in POSTS.items():
            for w, (a, b) in WAYS.items():
                x = nights(site[0], walk(change(site, **a), lim, **b)); ok = x >= .9 - 1e-9
                out.setdefault(w, {}).setdefault(post, {})[s] = dict(nights=round(len(x) / 3), at_20=round(ok[:, 0].sum() / 3), at_22=round(ok[:, 1].sum() / 3), both=round((ok[:, 0] & ok[:, 1]).sum() / 3), sent_away_at_22=round((ok[:, 0] & ~ok[:, 1]).sum() / 3))
    best = {"8+1": SPLIT, "8+1+7": SPLIT | dict(full=1.)}; trial = {}
    for s in M.SITES:
        site = P.house(s)
        for post, lim in P.LIMIT.items():
            for n, f in TRIALS.items():
                for w, b in best.items():
                    q = f(change(site, water=EVENING_WATER)); tr = walk(q, lim, **b); x = nights(q[0], tr) >= .9 - 1e-9
                    trial.setdefault(f"{w}, {post}, {n}", {})[s] = dict(at_20=round(x[:, 0].sum() / 3), both=round((x[:, 0] & x[:, 1]).sum() / 3), night=night_low(q[0], tr))
    out["trials"] = trial; out["hob_late"] = {f"{post}, hob from 19:{m:02}, charged to {f:.0%}": {s: hob_late(P.house(s), lim, m, f) for s in M.SITES} for post, lim in P.LIMIT.items() for f in (.95, 1.) for m in (0, 15, 30, 36)}
    Path(__file__).with_name("evening_cures.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8"); return out


if __name__ == "__main__":
    o = main()
    for post in POSTS:
        print(post, {s: v["nights"] for s, v in o["as planned"][post].items()})
        for w in WAYS: print(f"  {w:58}" + "  ".join(f"{v['at_20']:3}/{v['both']:3}" for v in o[w][post].values()))
    for n, v in o["trials"].items(): print(f"  {n:58}" + "  ".join(f"{q['at_20']:3}/{q['both']:3} low {(q['night'] or {}).get('lowest', 0):.2f}, {(q['night'] or {}).get('at_80', 0):g}" for q in v.values()))
    for n, v in o["hob_late"].items(): print(f"  {n:58}", v)
