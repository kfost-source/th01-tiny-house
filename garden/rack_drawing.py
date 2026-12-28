# SPDX-License-Identifier: GPL-3.0-or-later
"""Front view of the rack on floor plan 5 as seen from the walkway, to scale: reports/gate-3/garden-rack.svg.   python garden/rack_drawing.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import open_points as O, rack as R                                             # noqa: E401, E402
X0, X1, S, PAD = 1500, 4300, .36, 40; W, H = int((X1 - X0) * S + 2 * PAD), int(2440 * S + 2 * PAD + 90); o = []
x, y = lambda v: PAD + (v - X0) * S, lambda z: PAD + (2440 - z) * S
def box(a, b, lo, hi, fill, line="#333", w=1, dash=""): o.append(f'<rect x="{x(a):.1f}" y="{y(hi):.1f}" width="{(b - a) * S:.1f}" height="{(hi - lo) * S:.1f}" fill="{fill}" stroke="{line}" stroke-width="{w}"{f" stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>')
def text(a, z, t, size=12, anchor="middle", color="#222"): o.append(f'<text x="{x(a):.1f}" y="{y(z):.1f}" font-size="{size}" text-anchor="{anchor}" fill="{color}">{t}</text>')
def shape(p, fill, line="#333"): o.append(f'<path d="M{" L".join(f"{x(a):.1f} {y(z):.1f}" for a, z in p)} Z" fill="{fill}" stroke="{line}"/>')
A, P, V, L, B = "#9aa3a8", "#5f7f95", "#6f9b5a", "#e0b23c", "#7ec0c9"
box(X0, X1, 0, 2440, "#fbfaf7", "#999"); box(1665, 3100, 800, 2300, "#e6f1f8", "#8fb3c9", 1, "4 3"); text(1900, 2235, "window behind", 11, color="#4d7288")
for a, b, lo, hi, n in ((1612, 1782, 8, 440, "sun wall"), (1796, 1966, 8, 440, "leaves"), (1978, 2150, 16, 476, "roots"), (2170, 3115, 150, 515, "drinking water"), (3206, 4203, 175, 1255, "dosing machine"), (3173, 3203, 0, 1250, "")): box(a, b, lo, hi, "#eceae4", "#aaa"); text((a + b) / 2, (lo + hi) / 2, n, 11, color="#777")
a, e = 1600, 1600 + R.RAIL; q = 25.4
for f in R.FEET: box(a + f, a + f + 38, 0, 505, A)
box(a, e, 505, 543, A); [box(v, v + q, 543, R.TOP, A) for v in (a, e - q)]; box(a, e, R.TOP - q, R.TOP, A)
box(1668, 2118, 543, 603, P); text(1893, 618, "leaves", 11)
(l, r), lo, k = O.PAN["x"], O.PAN["low"], O.PAN["tilt"]; shape([(l, lo), (r, lo + k * (r - l)), (r, lo + k * (r - l) + 60), (l, lo + 60)], P); text(2650, 660, "root tray, one piece, 4% down to this corner", 11);
box(1628, 3102, 700, 790, "#c9d9bf", V); text(2365, 732, "gutter for the vines, on the wall", 11)
for i in range(8): v = 1628 + 184 * (i + .5); o.append(f'<path d="M{x(v):.0f} {y(790):.0f} L{x(v):.0f} {y(2400):.0f}" stroke="{V}" stroke-width="2" stroke-dasharray="2 4"/>')
for z in (1350, 1850): box(a + q, e - q, z, z + q, A)
u, w = O.UPPER, O.LOWER; box(*u["x"], u["z"], u["z"] + 20, L); box(*w["x"], w["z"], w["z"] + 20, L); text(2140, 1788, "five rails of light strips, 28 V", 11); text(2465, 1288, "five rails of light strips, 28 V", 11)
b, c = O.BAG, O.CATCH; box(b[0], b[1], b[4], b[5], "#cfe3ee", "#4d7288"); text((b[0] + b[1]) / 2, 1890, "eye rinse", 11); box(c[0], c[1], c[4], c[5], B); text(2935, 1610, "catch tray", 11)
for v in (3206, 4203 - q): box(v, v + q, 1600, 1950, A)
box(3233, 4175, 1655, 1690, P); [box(v, v + 400, 1690, 1720, "#e9d9b8") for v in (3303, 3706)]; box(3231, 4178, 1922, 1942, L); text(3704, 1760, "high shelf, leaves", 11)
for z in R.BOLTS: o.append(f'<circle cx="{x(R.REAR_X):.1f}" cy="{y(z):.1f}" r="4" fill="#b03a2e"/>')
for z in R.BOLTS_FRONT: o.append(f'<circle cx="{x(1585):.1f}" cy="{y(z):.1f}" r="4" fill="#b03a2e"/>')
lx = X0
for i, (c, n) in enumerate(((A, "aluminium tube"), (P, "pan with liner"), (L, "lamps"), ("#e9d9b8", "loose trays"), ("#c9d9bf", "vines"), ("#b03a2e", "wall bolts"))): box(lx + 465 * i, lx + 465 * i + 50, -130, -80, c); text(lx + 465 * i + 65, -125, n, 12, "start")
text(X0, 2475, "Garden rack on floor plan 5, seen from the walkway. The three low shelves stand opposite and are left out here.", 13, "start"); text(X0, -205, "Design stage: calculated by hand, trial still to come.", 12, "start", "#555")
if __name__ == "__main__": (Path(__file__).resolve().parent.parent / "reports/gate-3/garden-rack.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Arial, sans-serif"><rect width="100%" height="100%" fill="white"/>\n' + "\n".join(o) + "\n</svg>\n", encoding="utf-8")
