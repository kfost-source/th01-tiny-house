# SPDX-License-Identifier: GPL-3.0-or-later
"""How quick can the house move? Minutes now and proposed, weight, hitch, wind on a lighter house, room for steps that ride along.
Run:  python sim/quick-move/quick.py       (a minute; needs numpy, scipy, PyYAML) prints; the first round's results.txt was made at 1e06925e, before the ground panels left items.yaml (revision 33), and stays as it is. CALCULATED from ASSUMED minutes and weights."""
import copy, os, sys
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]; os.environ.setdefault("PANELS", "6")
for p in ("sim/moving", "sim/weight/chosen", "sim/night-wind", "interior/short"): sys.path.insert(0, str(ROOT / p))
import day, weights as W, balance as B, night as N     # noqa: E402
Q = yaml.safe_load((HERE / "quick.yaml").read_text(encoding="utf-8")); hm = day.hours; o = []


def plan(new, ticket=True):       # None: now; A or B: proposed
    s = {i: dict(copy.deepcopy(v), run=[0, 0, 0]) for i, v in day.STEPS.items()}; add = Q["steps_new"][new]["leave"] if new else Q["steps_now"]["leave"]
    s["power"]["min"] = [a - b + c for a, b, c in zip(s["power"]["min"], Q["steps_in_day_yaml"]["leave"], add)]
    for i, v in (Q["leave"] if new else {}).items(): s[i]["min"] = v["hands"]; s[i]["run"] = v.get("run", [0, 0, 0])
    for i, v in (Q["leave_B"] if new == "B" else {}).items(): s[i]["min"] = v
    if not ticket: s["scale"]["min"] = [0, 0, 0]
    return s


def leave(s, people, pace):
    """As in sim/moving/day.py, and what runs by itself keeps nobody busy, only the steps that wait for it."""
    free, done, todo = [0.0] * people, {}, list(s)
    while todo:
        pair = lambda i: people == 2 and (s[i].get("both") or s[i].get("together") or s[i].get("people") == 2)
        begin = lambda i: max([max(free) if pair(i) else min(free)] + [done[n] for n in s[i]["needs"]])
        i = min([i for i in todo if all(n in done for n in s[i]["needs"])], key=begin); t = begin(i); m = s[i]["min"][pace] * (.5 if people == 2 and s[i].get("both") else 1)
        for w in (range(people) if pair(i) else [free.index(min(free))]): free[w] = t + m
        done[i] = t + m + s[i]["run"][pace]; todo.remove(i)
    return max(done.values())


o += ["LEAVING, from the first look at the forecast, h:mm, quick / likely / slow"]
for n, new in (("now, with the stand for the steps", None), ("proposed A, night kit stays at the place", "A"), ("proposed B, night kit rides along", "B")):
    s = plan(new)
    for p in (2, 1): o.append(f"  {n}, {p} {'people' if p == 2 else 'person, helper for the steps of two'}: " + " / ".join(hm(leave(s, p, k)) for k in range(3)))
    if new: o.append(f"    the same without the public scale, 2 people: " + " / ".join(hm(leave(plan(new, False), 2, k)) for k in range(3)))
    o.append(f"    hands, likely, one adult's minutes: {sum(v['min'][1] for v in s.values())}")
e = {v["id"]: v["min"] for v in day.D["evening"]}; o.append(f"  the evening before, one person's work: now {hm(sum(v[1] for v in e.values()))}, proposed {hm(sum(Q['evening'].get(k, v)[1] for k, v in e.items()))}")
a, x = Q["arrive"], Q["alarms"]; base = a["other_extras"] + Q["steps_now"]["arrive"][1]; new = a["other_extras"] + Q["steps_new"]["A"]["arrive"][1] - a["saved"]
o += ["ARRIVING, two people, likely, until ready for the night, alarm tests on top", f"  now, six new anchors: {hm(day.D['arrive']['six, new ground']['two'][1] + base)}; now, anchors waiting: {hm(a['waiting'] + base)}",
      f"  proposed, anchors waiting, pulled at every arrival (today's rule): {hm(a['waiting'] + new)}", f"  proposed, fixed eyes without a pull each time (needs a rule change): {hm(a['without_anchors'] + a['eyes'] + new)}", f"  proposed, nothing to strap (needs an engineer and a rule change): {hm(a['without_anchors'] + new)}",
      f"  proposed B, six new anchors, front steps from the truck: {hm(day.D['arrive']['six, new ground']['two'][1] + new - Q['steps_new']['A']['arrive'][1] + Q['steps_new']['B']['arrive'][1])}",
      f"  alarm tests: today {x['devices']} x {x['each']} = {hm(x['devices'] * x['each'])}; with {x['group']} shared listening times {hm(x['devices'] * x['hands'] + x['group'] * x['listen'])}"]
o += [f"STOP BY DAY, hitched: arriving {sum(Q['stop']['arrive'].values())}, leaving {sum(Q['stop']['leave'].values())} minutes"]

# weight
w = Q["weight"]; OLD = any(n.startswith("eight ") for n in W.D["steps"]); panels = [["eight"] if OLD else [], False]


def middle(row, extra): y = W.draws(row); y = y + sum(W.tri("q" + n, *kg) for n, kg in extra); j = W.judge(y); return j


def like(row, extra): return sum(v[2] for v in W.I.values()) - sum(v["kg"][1] for v in W.D["plan"].values()) - (117 if OLD and row == panels else 0) + sum(kg[1] for _, kg in extra)


def hitch(row, extra, kg):
    r = B.house(extra=[(k[1], (Q_x[n] + B.PIN) / 1000) for n, k in extra] + ([(-117, (2365 + B.PIN) / 1000)] if OLD and row == panels else [])); s = B.share(r); return s, s * sum(q[0] for q in r), s * kg


Q_x = {n: v["x"] for n, v in w.items()} | {"stops": 3609, "front steps": Q["front_steps"]["x"], "swap": Q["swap"]["x"], "rear moves": 3406, "rear there": 4930}
E = lambda *k: [(n, w[n]["kg"]) for n in k]; stops = [("stops", [-7.6] * 3)]; crates = E("crates"); front = E("front carriage") + [("front steps", Q["front_steps"]["kg"])]
rear = E("rear on the house", "rear landing rail") + stops + [("rear moves", [-54.0] * 3), ("rear there", [54.0] * 3)]        # of the 70 kg the handrail with posts and the beam, 16, stay on the aisle's floor
due = E("pending", "hangers"); none = [[], False]
rows = {"today, ground panels aboard": (none, []), "ground panels out": (panels, []), "the same, with what is on its way": (panels, due), "and crates and chairs in the truck": (panels, due + crates), "and the rear steps on the rear wall": (panels, due + crates + rear), "and the small built-in parts: PROPOSED": (panels, due + crates + rear + E("small")), "and the front steps in the doorway": (panels, due + crates + rear + E("small") + front)}
for kg in (50, 75, 100): rows[f"and {kg} kg of belongings live in the truck"] = (panels, due + crates + rear + E("small") + front + [("swap", [-kg] * 3)])
o += ["WEIGHT, kg", f"  {'':46}{'likely':>8}{'middle':>8}{'to 5,670':>9}{'under it':>9}{'may leave':>10}{'hitch':>7}{'share':>7}"]
if not OLD: o.append("  first round's rows: see results.txt")
for n, (row, extra) in (rows if OLD else {}).items():
    j = middle(row, extra); l = like(row, extra); s, h, _ = hitch(row, extra, l); o.append(f"  {n:46}{l:8.0f}{j['middle']:8.0f}{5670 - j['middle']:9.0f}{j['under']:9.0%}{j['passes']:10.0%}{h:7.0f}{s:7.1%}")
t = Q["truck"]; o.append(f"TRUCK's load, kg: now {t['now']}, out {sum(t['out'].values()):.0f}, in {sum(t['in'].values()):.1f}, then {t['now'] - sum(t['out'].values()) + sum(t['in'].values()):.0f} before any belongings move over")

o.append("WIND, factor 1.5, m/s: dry hard / wet grass, slides on its legs at 1 degree; tips, rolling at 1 degree")
for n, kg in (("two asleep, as counted", 5200), ("117 kg lighter", 5083), ("empty, as counted", 4500), ("empty, 117 kg lighter", 4383)): o.append(f"  {n}, {kg} kg: {N.slides(kg, .5, False, 1):.1f} / {N.slides(kg, .17, False, 1):.1f}; {N.worst(kg):.1f}")
o.append("  ballast in place of anchors on wet grass, kg: " + ", ".join(f"at {g} m/s {N.water(g):.0f}" for g in (15, 22))); o.append(f"  push on the two front legs together, kN, 1.5 in it: at 15 m/s {N.leg_side(15) * 1.5 / 1000:.1f}, at 22 {N.leg_side(22) * 1.5 / 1000:.1f}, at 45 {N.leg_side(45) * 1.5 / 1000:.0f}")

sys.argv = ["plan.py"]; import plan as P     # noqa: E402
o.append("ROOM for the folded steps, against floor plan 5's blocks, road (steps, crates and stops of the old way left out)")
old = ("rear steps", "stop bar", "two crates", "mat under", "handrail posts", "stool, flat", "beam of the rear", "top plate")
for n, b in Q["parked"].items():
    hit, near = [], []
    for k, v in P.b.items():
        c = v.get("box")
        if not c or k.startswith(old) or v.get("mode") == "meal": continue
        gap = max(max(c[i] - b[i + 1], b[i] - c[i + 1]) for i in (0, 2, 4)); (hit if gap < 0 else near).append((gap, k))
    o.append(f"  {n}: " + ("overlaps " + ", ".join(f"{k} by {-g:.0f}" for g, k in sorted(hit)) if hit else "free") + "; nearest " + ", ".join(f"{k} {g:.0f}" for g, k in sorted(near)[:3]))
m, r = 45.0, .675; o.append(f"TIPPING the rear flight up: {m} kg, middle {r} m from the hinge, {m * 9.81 * r:.0f} Nm at the start; the strap's pull depends on where its two ends sit, still to be drawn")
if __name__ == "__main__":
    if OLD: (HERE / "results.txt").write_text("\n".join(o) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(o))
