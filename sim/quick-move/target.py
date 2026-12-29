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
line("target design, tanks emptied first", steps("leave")); line("and both battery halves fill together in 3 minutes", steps("leave", fast)); line("and tanks stay at travel level all the time: THE LOWEST", steps("leave", fast | T["level"], level))
line("the same with powered legs", steps("leave", fast | T["level"] | pick("leave"), level)); line("on its own power, no post to unplug", steps("leave", fast | T["level"] | T["faster"]["own power, leaving"], level)); line("THE LOWEST from a stop by day, no straps or ladders to undo", steps("leave", fast | T["level"], level + night))
base = three(steps("leave", fast | T["level"], level))[1]; o.append("  in THE LOWEST: what each step is worth, likely minutes if it fell away: " + ", ".join(f"{i} {base - three(steps('leave', fast | T['level'], level + (i,)))[1]:.0f}" for i in steps("leave")))
o.append("  today without the public scale, every step likely: " + K.hm(K.leave(K.plan(None, False), 2, 1)) + "; first round " + K.hm(K.leave(K.plan("A", False), 2, 1)))
o.append(f"  hands, likely: {sum(v['min'][1] for v in T['leave'])}")
o.append("ARRIVING, two people, minutes, until ready for the night")
line("target design, rules reworded", steps("arrive")); line("and quick filling of the battery: THE LOWEST", steps("arrive", quick)); line("the same with powered legs", steps("arrive", quick | pick("arrive"))); line("window ladders on fixed foot plates", steps("arrive", quick | T["faster"]["ladders on fixed foot plates"])); line("on its own power, no post", steps("arrive", quick | own)); line("a calm night without straps, SAF-17 reworded", steps("arrive", quick, ("straps",)))
r = T["rules"]; line("target design, every eye pulled, as today's rule asks", steps("arrive"), r["pull"]["extra_run"]); al = r["alarms"]["devices"] * r["alarms"]["each"] - 8; line("and today's rule: every alarm tested with its own listening time", steps("arrive"), r["pull"]["extra_run"] + al)
base = three(steps("arrive", quick))[1]; o.append("  in THE LOWEST: what each step is worth, likely minutes if it fell away: " + ", ".join(f"{i} {base - three(steps('arrive', quick, (i,)))[1]:.0f}" for i in steps("arrive")))

w = T["weight"]; Z = T["out"]; K.Q_x.update({n: v["x"] for n, v in {**w, **Z}.items()}); put = [(n, v["kg"]) for n, v in w.items()]; gone = [(n, [-v["kg"]] * 3) for n, v in Z.items()]; start = K.crates + [("small", T["small_at_the_place"])]
o += ["WEIGHT, kg", f"  {'':46}{'likely':>8}{'middle':>8}{'to 5,670':>9}{'under it':>9}{'may leave':>10}{'hitch':>7}{'share':>7}"]
plegs = [q for q in put if q[0] == "powered legs"]; rest = [q for q in put if q[0] != "powered legs"]
for n, extra in {"today, as booked": [], "today with the battery's fire floor": [("fire floor", w["fire floor"]["kg"])], "today's rear flight out, nothing in its place": start + gone, "TARGET DESIGN, legs by cordless driver": start + gone + rest, "the same with powered legs": start + gone + rest + plegs}.items():
    j = K.middle(K.panels, extra); l = K.like(K.panels, extra); s, h, _ = K.hitch(K.panels, extra, l); o.append(f"  {n:46}{l:8.0f}{j['middle']:8.0f}{5670 - j['middle']:9.0f}{j['under']:9.0%}{j['passes']:10.0%}{h:7.0f}{s:7.1%}")
o.append("COST, $, likely (low to high): " + "; ".join(f"{n} {v['usd'][1]:,} ({v['usd'][0]:,} to {v['usd'][2]:,})" for n, v in w.items() if v["usd"][1] and n != "powered legs") + "; together {:,} ({:,} to {:,})".format(*[sum(v["usd"][k] for n, v in w.items() if n != "powered legs") for k in (1, 0, 2)]))
o.append("NIGHTS A YEAR WITHOUT STRAPS: forecast gust up to 3 m/s, or 6 on ground dry until morning; airport wind, gust 1.86 times the mean, forecast error 3.5 (twin study's file, unreviewed); in brackets those on which the wind alarm at a real 8 then sends people out")
for r in csv.DictReader(open(K.ROOT / T["no_straps_nights"]["file"], encoding="utf-8")):
    if r["gust_factor"] == T["no_straps_nights"]["factor"]: o.append(f"  {r['city']}: {r['no_straps_nights_error_3.5']} ({r['no_straps_alarm_nights_error_3.5']}); nights with a real gust under 8: {int(r['real_under_8_pct']) * 3.65:.0f}")
if __name__ == "__main__": (K.HERE / "target.txt").write_text("\n".join(o) + "\n", encoding="utf-8", newline="\n"); print("\n".join(o))
