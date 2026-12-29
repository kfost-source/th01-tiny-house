# SPDX-License-Identifier: GPL-3.0-or-later
"""How full must both battery halves be at 20:00, so that they can show 90% at 22:00?  For card 4 of the owner's handbook, which sends people away early instead of late at night.

SIMULATED on wiring's hourly house, by post_night_mark.py's reading of the clock: walk() keeps the level at the END of each hour, so entry 19 is 20:00 and entry 21 is 22:00.
Run: python sim/controls/evening_mark.py      (needs data/weather unzipped to _scratch/weather; ten seconds), writes evening_mark.txt
"""
from pathlib import Path
import numpy as np, post_night_mark as M
P = M.P; COLDEST = (-5, 10)      # nights whose coldest hour lies here


def nights(r, tr):
    """Lowest half at 20:00, 22:00, 23:00 and 24:00, one row a night."""
    h, t = r.hour.values, r.temp_air.values; low = np.minimum(tr["A"], tr["B"]); night = (np.arange(len(h)) + 3) // 24; out = []
    for k in range(1, night.max()):
        i = np.flatnonzero((night == k) & ((h >= 21) | (h < 7)))
        if len(i) == 10 and COLDEST[0] <= t[i].min() < COLDEST[1]: assert h[i[0] - 2] == 19 and h[i[0]] == 21; out.append(low[[i[0] - 2, i[0], i[0] + 1, i[0] + 2]])
    return np.array(out)


def main():
    o = [f"SIMULATED by evening_mark.py: nights a year with a coldest hour from {COLDEST[0]} to +{COLDEST[1]} C; full garden, batteries worn to 80%, garden unit helps.", "", f"{'':22}nights  90% at 22:00  by 23:00  by 24:00  lowest 20:00 level that made it to 90% at 22:00  of nights with 90% at 20:00, still 90% at 22:00"]
    for s in M.SITES:
        r, p = P.house(s)
        for post, lim in P.LIMIT.items():
            x = nights(r, P.walk((r, p), lim, True, levels=True, share=dict(A=12, B=12))[1]); ok, early = x[:, 1] >= .9, x[:, 0] >= .9
            o.append(f"{s + ', ' + post:22}{len(x) / 3:6.0f}{ok.sum() / 3:14.0f}{(x[:, 2] >= .9).sum() / 3:10.0f}{(x[:, 3] >= .9).sum() / 3:10.0f}  {f'{x[ok, 0].min():.0%}' if ok.any() else 'none':>10}  {f'{ok[early].mean():.0%} of {early.sum() / 3:.0f}' if early.any() else 'none':>40}")
    return "\n".join(o) + "\n"


if __name__ == "__main__": t = main(); Path(__file__).with_name("evening_mark.txt").write_text(t, encoding="utf-8"); print(t)
