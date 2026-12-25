# SPDX-License-Identifier: GPL-3.0-or-later
"""Three small plans, one under the other, of the ways in pack_ways.py. Writes reports/gate-3/floor-battery-ways.svg."""
from pathlib import Path
import pack as K
import pack_ways as W
S, k, mid, ax = [], .13, K.F["rail_mid_y"], K.F["axle"] - K.F["pin_to_room"]
def r(o, x0, x1, y0, y1, fill, line="#555", more=""): S.append(f'<rect x="{40 + (x0 + 137) * k:.1f}" y="{o + (y0 + 137) * k:.1f}" width="{(x1 - x0) * k:.1f}" height="{(y1 - y0) * k:.1f}" fill="{fill}" stroke="{line}" {more}/>')
def t(x, y, s, size=14, more=""): S.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}" fill="#222" {more}>{s}</text>')
def plan(o, tubes, cells):
    r(o, -137, 4813, -137, 2283, "#fafafa"); [r(o, 0, 4800, mid + s * 750 - 15, mid + s * 750 + 15, "#9aa5b1") for s in (-1, 1)]; r(o, 1040, 1946, 2146, 2283, "#8fbf8f"); r(o, 4676, 4813, 700, 1460, "#8fbf8f"); r(o, 4818, 4890, -60, 2206, "#777")
    for a in (ax - 450, ax + 450): r(o, a - 201, a - 99, mid - 900, mid + 900, "#c9d1d9"); [r(o, a - 390, a + 390, y - 118, y + 118, "#666") for y in (mid - 1010, mid + 1010)]
    [r(o, x, x + 60, mid - 750, mid + 750, "#6f7f8f") for x in tubes]; [r(o, *c, "#f7c97a", "#a15c00") for c in cells]
f = lambda n, w: (sum(W.lines(n, w).values()), W.hitch(n, w)[1]); a, a2, b, c, c2 = f("MG RS230", "apart"), f("RoyPow MBmax14.3H", "apart"), f("MG RS230", "together"), f("MG RS230", "single"), f("RoyPow MBmax14.3H", "single")
s = K.starts(); d = 625; h = lambda x: (x + d / 2 - 194.5, x + d / 2 + 194.5, mid - 326.5, mid + 326.5); x0, x1 = W.ONE["battery"]; g = W.ONE["gap"] / 2; T0, T1 = W.ONE["room"]
plan(70, [s[0], s[0] + d - 60, s[1], s[1] + d - 60], [h(s[0]), h(s[1])]); plan(450, [T0, T1 - 60], [(x0, x1, mid - g - 389, mid - g), (x0, x1, mid + g, mid + g + 389)]); plan(830, [s[0], s[0] + d - 60], [h(s[0])])
for o, head, L in ((70, "A. Two places", [f"MG RS230: 23.6 kWh, about {a[0]:.0f} kg", f"or RoyPow: 28.7 kWh, about {a2[0]:.0f} kg", "Two frames, two guards"]), (450, "B. Both in one place", [f"Only MG RS230: 23.6 kWh, about {b[0]:.0f} kg", "One frame, one guard", "Gas pipe hardly fits: maker's drawing first"]), (830, "C. One battery only", [f"MG: 11.8 kWh, about {c[0]:.0f} kg", f"or RoyPow: 14.3 kWh, about {c2[0]:.0f} kg", "Half of what was asked for"])):
    t(720, o + 60, head, 20); [t(720, o + 92 + 24 * i, q) for i, q in enumerate(L)]
t(40, 30, "Floor battery, three ways, seen from above", 20); t(40, 52, "Front of the house left. Orange: battery. Dark: cross tubes and wheels. Green: doors. Draft weights, hand sums, not shown fit to sleep over.", 13)
Path(__file__).parents[2].joinpath("reports/gate-3/floor-battery-ways.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1170" font-family="sans-serif"><rect width="1080" height="1170" fill="#fff"/>' + "".join(S) + "</svg>\n", encoding="utf-8", newline="\n")
