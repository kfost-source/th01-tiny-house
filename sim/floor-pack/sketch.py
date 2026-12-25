# SPDX-License-Identifier: GPL-3.0-or-later
"""Sketch of the pack from above and from the side, to scale, from pack.yaml. Writes reports/gate-3/floor-pack.svg."""
from pathlib import Path
import pack as K
M = "MBmax14.3H"; F, S = K.F, []; mx, my, mz = K.B["modules"][M]["size"]; k = .2; X0, Y0 = 40, 60; SIDE = 625
px = lambda x: X0 + (x + 137) * k
py = lambda y: Y0 + (y + 137) * k
pz = lambda z: SIDE + (1000 - z) * k


def r(x, y, w, h, fill, line="#444", extra=""): S.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{line}" {extra}/>')
def t(x, y, s, size=13, anchor="start", fill="#222"): S.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}">{s}</text>')
def ln(x1, y1, x2, y2, c="#c0392b", w=2, more=""): S.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" {more}/>')


L, W, gap = K.module_fit(M); b1 = K.B["bays"]["front"][1]; x0 = b1 - L; mid = F["rail_mid_y"]; one = (W - K.P["gap_halves"]) / 2; ax = F["axle"] - F["pin_to_room"]
t(X0, 30, "Battery in the floor: two finished modules, each in its own sealed tray", 17); t(X0, 49, "From above. Front of the house left, door side below. To scale, room measure in mm", 12)
r(px(-137), py(-137), 4950 * k, 2420 * k, "#fafafa"); t(px(100), py(60), "main room", 12, fill="#888")
for s in (-1, 1): r(px(0), py(mid + s * 750) - 3, 4800 * k, 6, "#9aa5b1")
for a in (ax - 450, ax + 450):
    r(px(a - 150 - 51), py(mid - 900), 102 * k, 1800 * k, "#c9d1d9")
    for y in (mid - 1010, mid + 1010): r(px(a - 390), py(y - 118), 780 * k, 236 * k, "#555")
r(px(120), py(383), 640 * k, 1380 * k, "#d9e8f5"); t(px(440), py(1090), "dirty water", 12, "middle"); r(px(3760), py(500), 675 * k, 1223 * k, "#d9e8f5"); t(px(4097), py(1090), "dirty water", 12, "middle")
r(px(1453 - 51), py(323), 102 * k, 1500 * k, "#c9d1d9")
for i, y in enumerate((mid - W / 2, mid + K.P["gap_halves"] / 2)): r(px(x0), py(y), L * k, one * k, "#f2c57c", "#a15c00"); r(px(x0 + 24), py(y + 24), mx * k, my * k, "#f7ddb0", "#a15c00"); t(px(x0 + L / 2), py(y + one / 2) + 5, f"half {'AB'[i]}, 14 kWh", 12, "middle")
for y in (mid - 60, mid + 60): ln(px(b1), py(y), px(4760), py(y)); 
t(px(3150), py(mid - 130), "gas ducts, one a half", 12, "middle", "#c0392b")
r(px(1040), py(2146), 906 * k, 137 * k, "#8fbf8f"); t(px(1493), py(2146) + 40, "front door", 12, "middle")
r(px(4676), py(700), 137 * k, 760 * k, "#8fbf8f"); t(px(4830), py(1090), "glass door", 12)
t(X0, SIDE + 15, "From the side, through the middle", 12)
r(px(-137), pz(837), 4950 * k, 140 * k, "#eee"); t(px(100), pz(750), "house floor", 12, fill="#666")
S.append(f'<rect x="{px(0):.1f}" y="{pz(699.5):.1f}" width="{4800 * k:.1f}" height="{305 * k:.1f}" fill="none" stroke="#9aa5b1" stroke-dasharray="6 4"/>'); t(px(100), pz(430), "main rail", 12, fill="#666")
z = 697
for n, h in K.B["stack"]:
    if n in ("steel lid", "pads and heat plate", "air gap to the guard"): print(n, "top at", z)
    c = {"fire floor under the house floor": "#c0392b", "module": "#f2c57c", "guard plate": "#333", "steel lid": "#777"}.get(n)
    if c: r(px(x0 - 60 if "fire" in n else x0), pz(z), (L + (120 if "fire" in n else 0)) * k, max(h * k, 1.5), c, c)
    z -= h
low = z
for a in (ax - 450, ax + 450): r(px(a - 201), pz(411), 102 * k, 102 * k, "#c9d1d9"); S.append(f'<circle cx="{px(a):.1f}" cy="{pz(390):.1f}" r="{390 * k:.1f}" fill="none" stroke="#555" stroke-dasharray="3 3"/>')
ln(px(b1), pz(600), px(4860), pz(600)); ln(px(4860), pz(600), px(4860), pz(840)); t(px(4760), pz(870), "up to a pipe over the roof", 12, "end", "#c0392b"); ln(px(-137), pz(0), px(4950), pz(0), "#333", 2); t(px(100), pz(20), "road", 12)
ln(px(x0 + 200), pz(low), px(x0 + 200), pz(0), "#333", 1); t(px(x0 + 215), pz(150), f"{low:.0f} mm free", 12)
out = Path(__file__).parents[2] / "reports/gate-3/floor-pack.svg"; out.write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1130 850" font-family="sans-serif"><rect width="1130" height="850" fill="#fff"/>' + "".join(S) + "</svg>\n", encoding="utf-8", newline="\n")
print(f"tray x {x0:.0f} to {b1}, y {mid - W / 2:.0f} to {mid + W / 2:.0f}, lowest point {low:.1f} above the road")
