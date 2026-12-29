# SPDX-License-Identifier: GPL-3.0-or-later
"""Backwards from 30 minutes: how near does a house come that is designed for quick moves? Times, what holds them, weight, nights without straps.
Run:  python sim/quick-move/target.py       (two minutes; needs quick.py's packages) writes target.txt here. CALCULATED from ASSUMED minutes and mostly ASSUMED weights."""
import copy, csv
import numpy as np, yaml
import quick as K
T = yaml.safe_load((K.HERE / "target.yaml").read_text(encoding="utf-8")); o = []; rng = np.random.default_rng(7)


def steps(part, change=None, drop=()):
    s = {v["id"]: dict(copy.deepcopy(v), run=list(v.get("run", [0, 0, 0]))) for v in T[part]}
    for i, v in (change or {}).items(): s[i].update(copy.deepcopy(v))
    if "jacks" in s: s["drive"] = dict(copy.deepcopy(s["away"]), run=[0, 0, 0]); s["away"]["min"] = [0, 0, 0]; s["away"].pop("together"); s["away"]["needs"] = ["drive"]; s["jacks"]["needs"] = ["drive"]      # the air runs by itself, work outside goes on
    for i in drop: s[i]["min"] = s[i]["run"] = [0, 0, 0]
    return s


def three(s): return [K.leave(s, 2, k) for k in range(3)]


def odds(s, n=4000):       # every step drawn by itself between its quick and slow minutes, triangle
    t = np.zeros(n)
    for j in range(n):
        d = copy.deepcopy(s)
        for v in d.values():
            for k in ("min", "run"): a, m, b = v[k]; v[k] = [m if a == b else rng.triangular(a, m, b)] * 3
        t[j] = K.leave(d, 2, 1)
    return np.percentile(t, (10, 50, 90)), (t <= 30).mean(), (t <= 60).mean()


def line(name, s, more=0): q, a, b = odds(s); o.append(f"  {name:66}{' / '.join(f'{x + more:.0f}' for x in three(s)):>16}   drawn: middle {q[1] + more:.0f}, 8 of 10 {q[0] + more:.0f} to {q[2] + more:.0f}" + ("" if more else f"; within 30: {a:.0%}, within 60: {b:.0%}"))


fast = {i: v for i, v in T["faster"]["both halves filled together"].items() if i in steps("leave")}; quick = {i: v for i, v in T["faster"]["both halves filled together"].items() if i in steps("arrive")}; own = T["faster"]["own power, no post"]
o.append("LEAVING, two people, minutes: quick / likely / slow, from deciding to rolling, no evening before")
night = ("ladders", "straps"); level = ("tanks",); legs = T["faster"]["powered legs"]; pick = lambda part: {i: v for i, v in legs.items() if i in steps(part)}
G = T["garden"]; full = lambda v: dict(copy.deepcopy(v), run=list(v.get("run", [0, 0, 0])))


def going(change=None, drop=(), bottles=True, table=True, batch=False, whole=False):
    """Leaving with the garden's steps and the table in. Packing is two one-person halves that fill gaps. whole: packing in one piece by both at once, as before."""
    s = steps("leave", fast | (change or {}))
    for i, v in G["change"].items(): s[i].update(copy.deepcopy(v))
    for v in G["add"] + ([G["bottles"]] if bottles else []) + ([T["table"]] if table else []): s[v["id"]] = full(v)
    r = s["rooms"]; half = dict(r, min=[x / 2 for x in r["min"]]); half.pop("both"); s["rooms two"] = copy.deepcopy(half); s["rooms"] = half
    if whole: s["rooms"] = dict(r, min=[x / 2 for x in r["min"]], people=2); s["rooms two"].update(min=[0, 0, 0])
    s["out"]["needs"] = [n for n in s["out"]["needs"] if n != "rooms"] + ["rooms", "rooms two", "tanks"] + (["table"] if table else [])
    if bottles: s["acid"]["needs"] = ["stock"]
    if batch: s["batch"] = dict(min=[0, 0, 0], run=[20, 30, 35], needs=["look"]); s["stock" if bottles else "acid"]["needs"] = ["batch"]; s["measure"]["needs"] = ["batch"]
    for i in drop: s[i]["min"] = s[i]["run"] = [0, 0, 0]
    return s


def draw(s, n, g): return {i: [np.full(n, float(v[k][1])) if v[k][0] == v[k][2] else g.triangular(*v[k], n) for k in ("min", "run")] for i, v in s.items()}


def clock(s, order, d):
    """End of the last step for many draws at once, two people, steps begun in a fixed order. A step for one goes to whoever is free last before it can begin."""
    n = len(next(iter(d.values()))[0]); a, b = np.zeros(n), np.zeros(n); done = {}      # a <= b: when each is free
    for i in order:
        ready = np.max([np.zeros(n)] + [done[k] for k in s[i]["needs"]], axis=0); m, run = d[i]
        if s[i].get("together") or s[i].get("people") == 2: a = b = np.maximum(b, ready) + m; end = a
        else: late = b <= ready; end = np.where(late, ready, np.maximum(a, ready)) + m; other = np.where(late, a, b); a, b = np.minimum(other, end), np.maximum(other, end)
        done[i] = end + run
    return np.max(list(done.values()), axis=0)


def plan(s, tries=6, moves=350):
    """A good fixed order of the steps: random orders that keep every condition, bettered by moving one step at a time. Searched on 200 draws, judged later on others."""
    g = np.random.default_rng(3); d = draw(s, 200, g); names = list(s); best = (1e9, None)
    def order(p):
        out, left = [], set(names)
        while left: i = min((i for i in left if all(n in out for n in s[i]["needs"])), key=p.get); out.append(i); left.remove(i)
        return out
    for _ in range(tries):
        p = {i: g.random() for i in names}; v = clock(s, order(p), d).mean()
        for _ in range(moves):
            q = dict(p); q[names[g.integers(len(names))]] = g.random(); w = clock(s, order(q), d).mean()
            if w <= v: p, v = q, w
        if v < best[0]: best = (v, order(p))
    return best[1]


def go(name, s):
    od = plan(s); x = clock(s, od, draw(s, 4000, np.random.default_rng(11))); q = np.percentile(x, (10, 50, 90)); e = [clock(s, od, {i: [np.array([float(v[k][j])]) for k in ("min", "run")] for i, v in s.items()})[0] for j in range(3)]
    o.append(f"  {name:88}{' / '.join(f'{v:.0f}' for v in e):>16}   drawn: middle {q[1]:.0f}, 8 of 10 {q[0]:.0f} to {q[2]:.0f}; within 90: {(x <= 90).mean():.0%}"); return od, q[1]


before = ("stock", "acid", "can", "bag")
side, side4 = going(), going(drop=before)
side4["can"]["needs"] = ["acid"]      # done the evening before, waits for no pump
for s in (side, side4): s["waste"]["needs"] = ["acid", "bag"]; s["out"]["needs"] += ["tanks", "can"]
line("as counted before, garden always at 25 L: OUT", steps("leave", fast | T["level"], level))
o.append("  With the garden's steps and the table, in the best fixed order found:")
od, mid = go("1 BY THE GARDEN'S RULES, nothing the evening before", going())
go("2 as 1, shake trial passed: plant food rides in the machine", going(bottles=False)); go("3 as 2, own power, no post to unplug", going(T["faster"]["own power, leaving"], bottles=False))
go("4 as 1, plant food, acid, can and rinse bag the evening before", going(drop=before)); go("5 as 4, garden pumped down that evening too, lamps off", going(drop=before + ("measure", "tanks")))
go("6 as 1, a delivery of plant food just begun", going(batch=True)); go("7 as 1, from a stop by day, no straps or ladders", going(drop=night)); go("8 as 2, own power, powered legs too", going(T["faster"]["own power, leaving"] | pick("leave"), bottles=False))
go("9 as 1, dirty tanks beside the garden's water: needs two sewer openings", side); go("10 as 4, the same", side4); go("11 as 1, packing in one piece by both", going(whole=True))
o.append("  order of 1: " + ", ".join(od))
s = going(); d = draw(s, 4000, np.random.default_rng(11)); o.append("  in 1: minutes of the middle if a step fell away, same order: " + ", ".join(f"{i} {mid - np.median(clock(s, od, d | {i: [np.zeros(4000)] * 2})):.0f}" for i in od))
o.append(f"  hands the evening before in 4, one person, likely: {sum(going()[i]['min'][1] for i in before)}")
o.append("  today without the public scale, every step likely: " + K.hm(K.leave(K.plan(None, False), 2, 1)) + "; first round " + K.hm(K.leave(K.plan("A", False), 2, 1)))
o.append(f"  hands, likely: {sum(v['min'][1] * (2 if v.get('together') or v.get('people') == 2 else 1) for v in going().values())}")
o.append("ARRIVING, two people, minutes, until ready for the night")
line("target design, rules reworded", steps("arrive")); line("and quick filling of the battery: THE LOWEST", steps("arrive", quick)); line("the same with powered legs", steps("arrive", quick | pick("arrive"))); line("window ladders on fixed foot plates", steps("arrive", quick | T["faster"]["ladders on fixed foot plates"])); line("on its own power, no post", steps("arrive", quick | own)); line("a calm night without straps, SAF-17 reworded", steps("arrive", quick, ("straps",)))
r = T["rules"]; line("target design, every eye pulled, as today's rule asks", steps("arrive"), r["pull"]["extra_run"]); al = r["alarms"]["devices"] * r["alarms"]["each"] - 8; line("and today's rule: every alarm tested with its own listening time", steps("arrive"), r["pull"]["extra_run"] + al)
base = three(steps("arrive", quick))[1]; o.append("  in THE LOWEST: what each step is worth, likely minutes if it fell away: " + ", ".join(f"{i} {base - three(steps('arrive', quick, (i,)))[1]:.0f}" for i in steps("arrive")))

w = T["weight"]; K.Q_x.update({n: v["x"] for n, v in w.items()})
o += ["WEIGHT, kg; base: the shared list, revision 34, which holds every part of this design but the garden's line", f"  {'':46}{'likely':>8}{'middle':>8}{'to 5,670':>9}{'under it':>9}{'may leave':>10}{'hitch':>7}{'share':>7}"]
part = lambda *k: [(n, w[n]["kg"]) for n in k]; garden = part("garden line")
for n, extra in {"THIS DESIGN, as booked": [], "with the garden's line outdoors": garden, "and the crates' things and chairs aboard again": garden + part("crates and chairs"), "or with powered legs": garden + part("powered legs")}.items():
    j = K.middle(K.panels, extra); l = K.like(K.panels, extra); s, h, _ = K.hitch(K.panels, extra, l); o.append(f"  {n:46}{l:8.0f}{j['middle']:8.0f}{5670 - j['middle']:9.0f}{j['under']:9.0%}{j['passes']:10.0%}{h:7.0f}{s:7.1%}")
o.append("COST, $, likely (low to high): " + "; ".join(f"{n} {v['usd'][1]:,} ({v['usd'][0]:,} to {v['usd'][2]:,})" for n, v in w.items() if v["usd"][1] and n != "powered legs") + "; together {:,} ({:,} to {:,})".format(*[sum(v["usd"][k] for n, v in w.items() if n != "powered legs") for k in (1, 0, 2)]))
o.append("NIGHTS A YEAR WITHOUT STRAPS: forecast gust up to 3 m/s, or 6 on ground dry until morning; airport wind, gust 1.86 times the mean, forecast error 3.5 (twin study's file, unreviewed); in brackets those on which the wind alarm at a real 8 then sends people out")
for r in csv.DictReader(open(K.ROOT / T["no_straps_nights"]["file"], encoding="utf-8")):
    if r["gust_factor"] == T["no_straps_nights"]["factor"]: o.append(f"  {r['city']}: {r['no_straps_nights_error_3.5']} ({r['no_straps_alarm_nights_error_3.5']}); nights with a real gust under 8: {int(r['real_under_8_pct']) * 3.65:.0f}")
if __name__ == "__main__": (K.HERE / "target.txt").write_text("\n".join(o) + "\n", encoding="utf-8", newline="\n"); print("\n".join(o))
