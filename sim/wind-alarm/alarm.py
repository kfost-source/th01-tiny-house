# SPDX-License-Identifier: GPL-3.0-or-later
"""May the forecast limit for sleeping be looser when a wind alarm wakes people? (SAF-17)
python sim/wind-alarm/alarm.py [--write]     (some seconds, numpy; --write renews results.csv)
1. How often does the gust pass the house's limit while people are still leaving?  2. What margin on the forecast keeps today's risk when the alarm catches most of the bad nights?
SIMULATED with a plain model of gusts; its inputs are ASSUMED. Wind in m/s."""
import csv, math, sys
from pathlib import Path
from statistics import NormalDist
import numpy as np
HERE = Path(__file__).resolve().parent; N01 = NormalDist()
ERROR = 3.5                                # one standard error of a gust forecast, half of the 7 used so far (anchors-or-not.md); a whole night ahead may be nearer 5
TURB, MEMORY, NIGHTS = 0.28, 12.0, 400     # gustiness near the ground, seconds a gust lasts, nights per case
RISE = {"slow rise": 2.0, "front": 6.0, "sharp front": 15.0}       # mean wind, m/s more each hour
LEAVE = {"3 minutes": 180, "7 minutes": 420}                       # alarm to everybody out and clear; nobody has tried it
CASES = {"no straps, wet": (8.0, 10.0), "no straps, dry": (11.0, 13.0), "six straps": (12.0, 15.0)}      # alarm, shell's limit; six straps lowered from 18 on 2026-12-25, no figure for dry ground; dry without straps lowered from 13.5 on 2026-12-29, deep cold


def late(alarm, limit, rise, leave, seed=50):
    """Share of nights on which the 3 s gust passes the limit within `leave` seconds of the alarm."""
    rng = np.random.default_rng(seed); n = int(6 * 3600); a = math.exp(-1 / MEMORY); x = np.zeros((NIGHTS, n), dtype=np.float32); e = rng.standard_normal((n, NIGHTS), dtype=np.float32) * math.sqrt(1 - a * a); s = e[0]
    for i in range(n): s = a * s + e[i]; x[:, i] = s
    u = (0.35 * alarm + rise * np.arange(n) / 3600) * (1 + TURB * x); g = (u[:, 2:] + u[:, 1:-1] + u[:, :-2]) / 3; hit = tot = 0
    for r in g:
        i = int(np.argmax(r > alarm))
        if r[i] > alarm: tot += 1; hit += r[i:i + leave].max() > limit
    return hit / tot


def margin(fails, error=ERROR):
    """Margin on the forecast that keeps the risk of today's two standard errors when the alarm fails to save people in this share of bad nights."""
    return N01.inv_cdf(1 - min(0.5, (1 - N01.cdf(2)) / fails)) * error


def wakes(forecast, alarm, error=ERROR): return 1 - N01.cdf((alarm - forecast) / error)      # share of nights with this forecast on which the alarm sounds


def rows():
    r = [(f"{c}, alarm {al:g}, limit {li:g}", f"{n}, out in {t}: over the limit too early", f"{late(al, li, up, s):.0%}") for c, (al, li) in CASES.items() for n, up in RISE.items() for t, s in LEAVE.items()]
    r += [(f"alarm fails people on {f:.0%} of bad nights", "margin / forecast limits wet, dry, six straps", f"{margin(f):.1f} / " + ", ".join(f"{li - margin(f):.1f}" for _, li in CASES.values())) for f in (1.0, 0.5, 0.3, 0.2, 0.1)]
    r += [("the same, forecast error 5 instead of 3.5", f"alarm fails on {f:.0%}: margin", f"{margin(f, 5.0):.1f}") for f in (1.0, 0.3)]
    return r + [(f"forecast {f}, alarm {a}", "alarm sounds on this share of nights", f"{wakes(f, a):.0%}") for f, a in ((3, 8), (5, 8), (6, 8), (6, 11), (8, 11), (8, 12), (10, 12))]


if __name__ == "__main__":
    q = rows()
    for x in q: print(*x, sep=" | ")
    if "--write" in sys.argv:
        with open(HERE / "results.csv", "w", newline="", encoding="utf-8") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(("part", "number", "value")); w.writerows(q)
