# SPDX-License-Identifier: GPL-3.0-or-later
"""Moving day on a clock, for two people and for one person with a helper for the steps that need two. python sim/moving/day.py
Reads day.yaml; writes results.md and the table on the owner's page. No step was ever timed."""
import re
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parent; D = yaml.safe_load((HERE / "day.yaml").read_text(encoding="utf-8")); PAGE = HERE.parents[1] / "handbook/routines/10-moving-day-sheet.md"
WHO = ("quick", "likely", "slow"); STEPS = {s["id"]: s for s in D["leave"]}; CASES = [k for k in D["arrive"] if k != "extra"]; START = int(D["start"][:2]) * 60 + int(D["start"][3:])
clock = lambda m: f"{int(START + m + .5) // 60:02d}:{int(START + m + .5) % 60:02d}"
hours = lambda m: f"{int(m + .5) // 60}:{int(m + .5) % 60:02d}"


def leave(people, pace=1, prepared=False):
    """{step: (from, to, who)}. Whoever is free first takes the first step that can start. Alone, a step for two waits for the helper, who is taken to be there."""
    free, out, todo = [0.0] * people, {}, list(STEPS)
    while todo:
        ready = [i for i in todo if all(n in out for n in STEPS[i]["needs"])]; pair = lambda i: people == 2 and (STEPS[i].get("both") or STEPS[i].get("together") or STEPS[i].get("people") == 2)
        begin = lambda i: max([max(free) if pair(i) else min(free)] + [out[n][1] for n in STEPS[i]["needs"]])
        i = min(ready, key=begin); t = begin(i); m = STEPS[i]["prepared" if prepared and "prepared" in STEPS[i] else "min"][pace]
        who = list(range(people)) if pair(i) else [free.index(min(free))]; end = t + m * (.5 if people == 2 and STEPS[i].get("both") else 1)
        for w in who: free[w] = end
        out[i] = (t, end, who); todo.remove(i)
    return out


def road(miles):
    r = D["road"]; drive = miles / r["mph"] * 60; return drive + r["stop"] * max(0, -(-drive // r["stop_every"]) - 1) + (r["nuts"] if miles > 50 else 0)


def day(people, miles, case, pace=1, prepared=False): return max(e for _, e, _ in leave(people, pace, prepared).values()) + road(miles) + D["arrive"][case]["two" if people == 2 else "alone"][pace] + D["arrive"]["extra"][pace]


def rows():
    two, one = leave(2), leave(1); mark = lambda w: "both" if len(w) == 2 else "AB"[w[0]]
    return ["| Two people | Who | Alone | Step |", "| --- | --- | --- | --- |"] + [f"| {clock(two[i][0])}-{clock(two[i][1])} | {mark(two[i][2])} | {clock(one[i][0])}-{clock(one[i][1])}{' **helper**' if STEPS[i].get('people') == 2 else ''} | {STEPS[i]['text']} |" for i in sorted(STEPS, key=lambda i: two[i][0])]


def report():
    end = lambda p, k, q=False: max(e for _, e, _ in leave(p, k, q).values()); o = ["# Moving day on a clock", "", "Made by `python sim/moving/day.py` from `day.yaml`. **On paper only.** Every minute ASSUMED, sums CALCULATED. Quick and slow: every step quick, every step slow.", "", "## Until the scale is done, from the first look at the forecast", "", "| | Quick | Likely | Slow |", "| --- | --- | --- | --- |"]
    for p, n in ((2, "Two people"), (1, "One, with a helper for the ladders")):
        for q, w in ((False, "ten anchors come along"), (True, "anchors stay in the ground")): o.append(f"| {n}, {w} | " + " | ".join(hours(end(p, k, q)) for k in range(3)) + " |")
    for miles in (50, 100, 200):
        o += ["", f"## {miles} miles, {hours(road(miles))} on the road with stops. Start at {D['start']}: ready for the night at", "", "| Anchors at the new place | Two people: likely (all slow) | One, with a helper for ladders and pull tests |", "| --- | --- | --- |"]
        for c in CASES: o.append(f"| {c} | " + " | ".join(f"{stamp(day(p, miles, c))} ({stamp(day(p, miles, c, 2))})" for p in (2, 1)) + " |")
    o += ["", f"## Latest moment to stop at the new place, to be ready by {D['bed_time']} even if every step is slow. Dry, calm and by daylight only", "", "| Anchors | Two people | One, with a helper |", "| --- | --- | --- |"] + [f"| {c} | {latest(c, 2)} | {latest(c, 1)} |" for c in CASES]
    e = [sum(s["min"][k] for s in D["evening"]) for k in range(3)]; o += ["", f"## The evening before: {hours(e[1])} ({hours(e[0])} to {hours(e[2])}) of work for one, about half for two", "", "| Step | Quick | Likely | Slow | From |", "| --- | --- | --- | --- | --- |"] + [f"| {s['text']} | {s['min'][0]} | {s['min'][1]} | {s['min'][2]} | {s.get('src', 'our guess')} |" for s in D["evening"]]
    o += ["", "## Every step before leaving, minutes for one adult", "", "| Step | Quick | Likely | Slow | From |", "| --- | --- | --- | --- | --- |"] + [f"| {s['text']} | {s['min'][0]} | {s['min'][1]} | {s['min'][2]} | {s.get('src', 'our guess')} |" for s in D["leave"]]
    return "\n".join(o) + "\n"


def stamp(m): return clock(m) if START + m < 1440 else f"{clock(m - 1440)} next day"


def latest(case, people):
    """Bedtime less the slow arrival, rounded down to a quarter of an hour."""
    m = int(D["bed_time"][:2]) * 60 + int(D["bed_time"][3:]) - D["arrive"][case]["two" if people == 2 else "alone"][2] - D["arrive"]["extra"][2]; m -= m % 15; return f"{m // 60:02d}:{m % 60:02d}"


def page(): return re.sub(r"\| Two people \| Who.*?\n\n", lambda _: "\n".join(rows()) + "\n\n", PAGE.read_text(encoding="utf-8"), flags=re.S)


if __name__ == "__main__":
    (HERE / "results.md").write_text(report(), encoding="utf-8", newline="\n"); print(report())
    if PAGE.exists(): PAGE.write_text(page(), encoding="utf-8", newline="\n")
    print("\n".join(rows()))
