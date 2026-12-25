# SPDX-License-Identifier: GPL-3.0-or-later
"""Foam of 30, 60 and 100 mm judged for summer (box under 36 C) and winter (heat to hold it). Uses cool.py.
  python sim/battery-cooling/foam.py [folder with the NASA POWER files]     writes foam-summer.csv and foam-winter.csv. SIMULATED and CALCULATED from ASSUMED inputs."""
import sys
import pandas as pd
import cool as C
FOLDER = sys.argv[1] if len(sys.argv) > 1 else C.ROOT / "_scratch/weather"; T, S, ix = C.weather("Phoenix", FOLDER); a = ix.get_loc(pd.Timestamp("2023-07-05 07:00", tz="UTC")); sl = slice(a, a + 408)
INNER = {6: (.544, 1.330, .316), 4: (.544, .888, .316)}      # m, inside of the case; packs three or two wide, two high
LEAK = 1.4                                                   # W/K of ribs, cables, rim, bolts and vent: the twin's 3.4 less 2.0 of plain foam; three quarters of it with four packs. ASSUMED
summer, winter = [], []
C.I["loop"].update(on_c=31, off_c=29.5)                      # starts earlier than in cool.py, for the lower ceiling
for packs, (x, y, z) in INNER.items():
    for mm in (30, 60, 100):
        w = mm / 1000 + .008; X, Y, Z = x + 2 * w, y + 2 * w, z + w; area = (X * Y + 2 * (X + Y) * Z + x * y + 2 * (x + y) * z) / 2      # sides and bottom; the floor is the lid
        ua = area / (.17 + mm / 1000 / .034) + LEAK * (1 if packs == 6 else .75); base = dict(packs=packs, foam_mm=mm, w_k=ua, foam_kg=area * mm / 1000 * 40)
        for ul in (round(C.loop_w_k(packs), 1), 6.0):
            for room in (27, 28, 30):
                k = dict(way="loop", ua=ua, packs=packs, loop_ua=ul, room=room); summer.append(base | dict(loop_w_k=ul, room_c=room, week_c=C.run(T[sl], S[sl], **k).t.iloc[240:].max(), hard_c=C.run(T[sl] + C.I["hot_day_k"], S[sl], add_k=5, mohm=40, **k).t.iloc[240:].max()))
        for city in ("Minneapolis", "Denver", "Seattle", "Atlanta"):
            t = pd.Series(C.weather(city, FOLDER)[0]).rolling(72).mean().min(); own = C.I["extra_w"] + (8 if packs == 6 else 5.3); floor = .27 if packs == 6 else .18
            winter.append(base | dict(city=city, coldest_72h_c=t) | {f"kwh_72h_hold_{h}": max(0, ua * (h - t) - own - floor * (20 - h)) * .072 for h in (10, 5)})
for n, r in (("summer", summer), ("winter", winter)): d = pd.DataFrame(r).round(2); d.to_csv(C.HERE / f"foam-{n}.csv", index=False, lineterminator="\n"); print(d.to_string())
