# SPDX-License-Identifier: GPL-3.0-or-later
"""When should the battery wake people on a frost night on shore power?  Compares four rules by false calls and by hours of heat left after a real failure.

SIMULATED on wiring's hour-by-hour house (electronics/power/post_hour.py: three weather years, batteries worn to 80%). Hourly means: single minutes are for the bench.
Run: python sim/controls/post_night_mark.py      (needs data/weather unzipped to _scratch/weather; half a minute)
"""
import json, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "electronics/power")); import post_hour as P

EVEN = dict(A=12, B=12)          # A of each inverter, as the page counts; wiring's 14 and 10 (DEC-096) only makes half A fuller
STOP = .12                       # the inverters end here
STEP = 1 / 6                     # h
SITES = ["Denver", "Minneapolis", "Seattle", "Phoenix", "Atlanta"]
# name: (mark, points lost within 30 minutes; None = no second condition)
RULES = {f"{m}%{w}": (m / 100, f) for w, f in (("", None), (" or fall", .05)) for m in (80, 70, 65, 60, 50)}
OUT = .20                        # everybody out


def called(level, fall30, rule): return (level <= rule[0] + 1e-9) | (False if rule[1] is None else fall30 >= rule[1] - 1e-9)


def loads(parts, b, more=1.):
    """kW half b asks for, and what each step of saving power takes away. more: the house loses that much more heat; the unit gives at most UNIT_A."""
    k = {n: v for (n, c), v in parts.items() if c == b}
    if "heating" in k: k["heating"] = np.minimum(k["heating"] * more, P.UNIT_A)
    zero = np.zeros(len(next(iter(k.values())))); return sum(k.values()), [zero] + [sum((v * P.LETS_GO[n][s] for n, v in k.items() if n in P.LETS_GO), zero) for s in range(4)]


def meter(x, cold=1., set_to=1., high=0.):
    """What the charge counter shows at the true level x. It counts what left against the size somebody typed in (set_to, 1 = worn half, 1.25 = new one); high: it reads that much too high."""
    return np.minimum(1., 1 - (1 - x) * cold / set_to + high)


def after_failure(need, cut, i, x, cold=1., limit=0., program=True):
    """True level of a half every ten minutes from the moment its charging ends, or drops to `limit` kW, in hour i. program: loads are let go step by step; False: nothing is let go."""
    out, off, j = [x], 0, 0
    while x > STOP and j < 240:
        while program and off < 3 and x < P.SHED[off]: off += 1
        k = min(i + int(j * STEP + 1e-9), len(need) - 1); net = need[k] - cut[off][k] - limit
        x -= max(net, 0) * STEP / P.CHARGE / (P.HALF * cold); out.append(x); j += 1
    return np.array(out)


def first_call(x, rule):
    for j in range(len(x)):
        if called(x[j], x[max(0, j - 3)] - x[j], rule): return j


def nights(r, tr, coldest, under):
    """Nights a year with a call at 80%, by the hour from which it counts and by the program's eighth round (a lowest half that fills at the post wakes nobody). The coldest hour of the night lies in [coldest, under)."""
    h, t = r.hour.values, r.temp_air.values; low = np.minimum(tr["A"], tr["B"]); up = np.diff(low, prepend=low[0]); night = (np.arange(len(h)) + 3) // 24; ok, least = [], 1.
    for k in range(1, night.max() + 1):
        i = np.flatnonzero((night == k) & ((h >= 21) | (h < 7)))      # walk() keeps the level at the END of each hour: entry 0 is the clock at 22:00, the last one 7:00
        if len(i) < 10 or not coldest <= t[i].min() < under: continue
        under80, falls, full = low[i] <= .8, up[i] <= 0, np.flatnonzero(low[i] >= .9); g = full[0] if len(full) else 99; least = min(least, low[i][g:].min()) if g < 10 else least
        ok.append((1, under80.any(), under80[1:].any(), (under80 & falls).any(), (under80 & falls)[1:].any(), (under80 & (up[i] < .04))[1:].any(), g < 10 and under80[g:].any(), g <= 0, g <= 1, g <= 2, g <= 3, g == 99))
    names = "nights,mark_alone_from_22,mark_alone_from_23,round_8_from_22,round_8_from_23,round_8_from_23_meter_in_whole_percent,after_90_percent_was_reached,full_90_by_22,by_23,by_24,by_1,without_90_all_night".split(","); return dict(zip(names, (round(float(v) / 3, 1) for v in np.sum(ok, axis=0)))) | dict(least_level_after_90=round(float(least), 2)) if ok else None


def main():
    house = {s: P.house(s) for s in SITES}; out = dict(false_calls={}, round_8={}, failures={})
    for s in SITES:
        r, p = house[s]; leaky = (r, p | {("heating", "A"): np.minimum(p["heating", "A"] * 1.5, P.UNIT_A)}); h = r.hour.values; t = r.temp_air.values; night = (np.arange(len(h)) + 3) // 24; at = (h >= 21) | (h < 7)
        cold = np.full(night.max() + 1, 99.); np.minimum.at(cold, night[at], t[at]); cold = cold[night]
        for post, lim in P.LIMIT.items():
            for help, tight in ((False, True), (True, True), (False, False), (True, False)):
                tr = P.walk(house[s] if tight else leaky, lim, help, levels=True, share=EVEN)[1]; low = np.minimum(tr["A"], tr["B"])
                out["round_8"][f"{s}, {post}, {'garden unit helps' if help else 'rooms unit alone'}{'' if tight else ', half as much heat lost again'}"] = dict(all_frost=nights(r, tr, -99, 0), minus_5_to_10=nights(r, tr, -5, 10))
                fall = np.maximum(*(-np.diff(tr[b], prepend=tr[b][0]) for b in "AB")) / 2
                hit = lambda rule, floor: round(len(set(night[at & (t < 0) & (cold >= floor) & called(low, fall, rule)])) / 3)
                out["false_calls"][f"{s}, {post}, {'garden unit helps' if help else 'rooms unit alone'}{'' if tight else ', half as much heat lost again'}"] = dict(biggest_fall_in_30_min_points=round(fall[at & (t < 0)].max() * 100, 1), **{n: dict(all_frost=hit(v, -99), down_to_minus_10=hit(v, -10), down_to_minus_5=hit(v, -5)) for n, v in RULES.items()})
    # real failures on nights people may be aboard after every trial (-10 C is the widest line ever named), every third hour, from the level of that hour and from 95%
    C = "tenth lost to cold"; L = C + ", leaky house"
    for name, more, worn, keep, program, set_to, high in (
            ("charging ends", 1., 1., 0., True, 1., 0.), (C, 1., .9, 0., True, .9, 0.), (L, 1.5, .9, 0., True, .9, 0.), (C + ", post sinks to 0.5 kW a half", 1., .9, .5, True, .9, 0.),
            (L + ", program dead", 1.5, .9, 0., False, .9, 0.), (L + ", meter 10 points high", 1.5, .9, 0., True, .9, .1), (L + ", program dead, meter 10 points high", 1.5, .9, 0., False, .9, .1),
            (L + ", meter set to a new battery", 1.5, .9, 0., True, 1.25, 0.), (C + ", program dead", 1., .9, 0., False, .9, 0.), (C + ", program dead, meter 10 points high", 1., .9, 0., False, .9, .1)):
        for b in "AB":
            left, out20 = {n: [] for n in RULES}, {n: [] for n in RULES}; quiet = 0
            for s in SITES:
                r = house[s][0]; h = r.hour.values; t = r.temp_air.values; tr = P.walk(house[s], P.LIMIT["120 V"], True, levels=True, share=EVEN)[1]; need, cut = loads(house[s][1], b, more)
                for i in np.flatnonzero(((h >= 21) | (h < 7)) & (t < 0) & (t >= -10))[::3]:
                    if i + 41 > len(h): continue
                    for x0 in (tr[b][i], .95):
                        x = after_failure(need, cut, i, x0, worn, keep, program); m = meter(x, worn, set_to, high)
                        if x[-1] > STOP: continue      # the heat holds for 40 h
                        for n, v in RULES.items():
                            j = first_call(m, v); j = len(x) - 1 if j is None else j; left[n].append((len(x) - 1 - j) * STEP); out20[n].append((int(np.argmax(x <= OUT)) - j) * STEP)
            out["failures"][f"{name}, half {b}"] = dict(cases=len(left["80%"]), hours_of_heat_left_at_the_call={n: dict(least=round(min(v), 1), middle=round(float(np.median(v)), 1), percent_under_2_h=round(100 * float(np.mean(np.array(v) < 2 - 1e-9))), least_until_20_percent=round(min(out20[n]), 1)) for n, v in left.items() if v}, latest_after_todays_call_h={n: round(max(np.array(left["80%"]) - v), 1) for n, v in left.items()})
    (Path(__file__).with_name("post_night_mark.json")).write_text(json.dumps(out, indent=1) + "\n"); return out


if __name__ == "__main__":
    o = main()
    for k, v in o["false_calls"].items(): print(k, v.pop("biggest_fall_in_30_min_points"), {n: tuple(q.values()) for n, q in v.items()})
    for k, v in o["failures"].items(): print(k, v["cases"], {n: tuple(q.values()) for n, q in v["hours_of_heat_left_at_the_call"].items()})
