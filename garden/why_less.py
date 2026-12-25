# SPDX-License-Identifier: GPL-3.0-or-later
"""Why the eleven crops give about 126 g a day where the full garden gives over 400: area, light, losses, choice of crops, one after the other (garden/garden-care.md).   python garden/why_less.py [spare_weight_mix.csv]
The full garden here is "plan, no mushrooms" of garden/spare_weight_mix.csv (on main), months with the full garden only, mean of the five cities. CALCULATED from ASSUMED yields (crops.csv)."""
import csv, sys
from collections import defaultdict
from pathlib import Path
import smallest_garden as g
SMALL, LOSS = g.MIXES["2.8 kWh"][0], g.LOSS


def full(path):
    """m2, mol and g a day of each crop, averaged over the city-months in which the full garden runs."""
    rows = [r for r in csv.DictReader(open(path, encoding="utf-8")) if r["case"] == "plan, no mushrooms" and r["runs"] == "True"]; n = len({(r["site"], r["month"]) for r in rows}); a = defaultdict(lambda: [0.0, 0.0, 0.0])
    for r in rows:
        if r["crop"] in g.C:
            for i, k in enumerate(("m2", "mol", "g_exp")): a[r["crop"]][i] += float(r[k]) / n
    return dict(a), n


def zones(mix):
    out = defaultdict(lambda: [0.0, 0.0, 0.0])
    for c, v in mix.items():
        for i in range(3): out[g.C[c]["zone"]][i] += v[i]
    return dict(out)


def small():
    """The eleven crops the same way; light from grams and yield."""
    out = {}
    for c, m2 in SMALL.items(): y, grams, *_ = g.crop(c); out[c] = (m2, m2 * grams / y, m2 * grams)
    return out


def steps(path):
    """g a day after each step from the full garden to the eleven crops."""
    f, n = full(path); z, s = zones(f), zones(small()); total = lambda d: sum(v[2] for v in d.values())
    area = {k: s[k][0] * v[2] / v[0] for k, v in z.items() if k in s}                             # same crops and light, but the small garden's areas
    light = {k: area[k] * (s[k][1] / s[k][0]) / (z[k][1] / z[k][0]) for k in area}                # its light for each m2
    out = lambda k: sum(v[2] for c, v in f.items() if g.lossy(c) and g.C[c]["zone"] == k) / z[k][2]
    loss = {k: light[k] * (1 - out(k) * (1 - LOSS)) for k in light}                                # 15% loss for leaves, herbs and shoots
    return dict(months=n, full=total(z), full_m2=sum(v[0] for v in z.values()), area=sum(area.values()), light=sum(light.values()), loss=sum(loss.values()), small=total(s), small_m2=sum(v[0] for v in s.values()), zones=z, own=s)


if __name__ == "__main__":
    p = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent / "spare_weight_mix.csv"; r = steps(p); print({k: round(v, 2) for k, v in r.items() if not isinstance(v, dict)})
    for k in ("zones", "own"): print(k, {z: [round(x, 2) for x in v] + [round(v[2] / v[0])] for z, v in r[k].items()})
    for c, v in sorted(full(p)[0].items(), key=lambda x: -x[1][2]): print(f"{c:18s} {v[0]:.2f} m2 {v[1]:5.1f} mol {v[2]:6.1f} g")
