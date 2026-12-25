# SPDX-License-Identifier: GPL-3.0-or-later
"""Front view of the rack as seen from the walkway, to scale, from floor plan gooseneck-7400: reports/gate-3/garden-rack.svg.   python garden/rack_drawing.py"""
from pathlib import Path
X0, S, PAD = 1500, .28, 40; W, H = int((4760 - X0) * S + 2 * PAD), int(2440 * S + 2 * PAD + 60); o = []
x, y = lambda v: PAD + (v - X0) * S, lambda z: PAD + (2440 - z) * S
def box(a, b, lo, hi, fill, line="#333", w=1, dash=""): o.append(f'<rect x="{x(a):.1f}" y="{y(hi):.1f}" width="{(b - a) * S:.1f}" height="{(hi - lo) * S:.1f}" fill="{fill}" stroke="{line}" stroke-width="{w}"{f" stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>')
def text(a, z, t, size=12, anchor="middle", color="#222"): o.append(f'<text x="{x(a):.1f}" y="{y(z):.1f}" font-size="{size}" text-anchor="{anchor}" fill="{color}">{t}</text>')
box(X0, 4700, 0, 2440, "#fbfaf7", "#999"); box(1665, 3515, 800, 2300, "#e6f1f8", "#8fb3c9", 1, "4 3"); text(2590, 2235, "window behind", 11, color="#4d7288")
for a, b, lo, hi, n in ((1610, 1970, 0, 490, "tanks"), (1970, 2162, 0, 490, ""), (2170, 3280, 175, 500, "drinking water"), (3290, 3570, 0, 490, "treatment"), (3639, 4636, 175, 1255, "dosing machine")): box(a, b, lo, hi, "#eceae4", "#aaa"); text((a + b) / 2, (lo + hi) / 2, n, 11, color="#777")
A, P, V, L = "#9aa3a8", "#5f7f95", "#6f9b5a", "#e0b23c"
for a in (2165, 3245): box(a, a + 38, 0, 505, A)
box(1600, 3580, 505, 543, A); box(1600, 1625, 543, 2425, A); box(3555, 3580, 543, 2425, A); box(1600, 3580, 2400, 2425, A)
for i in range(3): box(1628 + 643 * i, 1628 + 643 * i + 640, 543, 603, P)
for i, n in enumerate(("leaves", "roots", "roots")): text(1948 + 643 * i, 612, n, 11)
box(1628, 3552, 700, 790, "#c9d9bf", V); text(2590, 730, "gutter for the vines, on the wall", 11)
for i in range(9): o.append(f'<path d="M{x(1700 + 222 * i):.0f} {y(790):.0f} L{x(1700 + 222 * i):.0f} {y(2400):.0f}" stroke="{V}" stroke-width="2" stroke-dasharray="2 4"/>')
for z in (1350, 1850): box(1625, 3555, z, z + 25, A); [box(1660 + 630 * k, 2220 + 630 * k, z - 30, z, L) for k in range(3)]
for a in (3636, 4611): box(a, a + 25, 1300, 2440, A)
for z in (1505, 1815): box(3663, 4608, z, z + 35, P); [box(a, a + 400, z + 35, z + 65, "#e9d9b8") for a in (3731, 4140)]; box(3663, 3713, z - 30, z + 35, "#7ec0c9"); box(4558, 4608, z - 30, z + 35, "#7ec0c9"); box(3823, 4453, z + 255, z + 275, L); text(4136, z + 85, "leaves", 11)
lx = X0 + 40
for i, (c, n) in enumerate(((A, "aluminium tube"), (P, "folded pan with liner"), ("#7ec0c9", "gutter at both ends"), (L, "lamps"), ("#e9d9b8", "loose trays"), ("#c9d9bf", "vines"))): box(lx + 535 * i, lx + 535 * i + 60, -150, -90, c); text(lx + 535 * i + 80, -145, n, 12, "start")
text(X0, 2475, "Garden rack seen from the walkway. The three low shelves stand opposite and are not shown. Over the two high shelves the room stays empty.", 13, "start")
(Path(__file__).resolve().parent.parent / "reports/gate-3/garden-rack.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Arial, sans-serif"><rect width="100%" height="100%" fill="white"/>\n' + "\n".join(o) + "\n</svg>\n", encoding="utf-8")
