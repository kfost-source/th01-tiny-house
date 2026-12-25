# SPDX-License-Identifier: GPL-3.0-or-later
"""Sketch of a battery (first word on the command line, or RoyPow) in its two places, from above and from the side, to scale, from pack.yaml. Writes reports/gate-3/floor-pack-<maker>.svg."""
import sys
from pathlib import Path
import pack as K
NAME = next(n for n in K.B["packs"] if n.startswith(sys.argv[1] if len(sys.argv) > 1 else "RoyPow MBmax"))
B, F, S = K.B, K.F, []; k = .2; X0, Y0, SIDE = 60, 60, 640
px = lambda x: X0 + (x + 137) * k
py = lambda y: Y0 + (y + 137) * k
pz = lambda z: SIDE + (1000 - z) * k


def r(x0, x1, y0, y1, fill, line="#444", extra="", f=py): S.append(f'<rect x="{px(x0):.1f}" y="{min(f(y0), f(y1)):.1f}" width="{(x1 - x0) * k:.1f}" height="{max(abs(f(y1) - f(y0)), 1.2):.1f}" fill="{fill}" stroke="{line}" {extra}/>')
def t(x, y, s, size=12, anchor="start", fill="#222"): S.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}">{s}</text>')
def way(pts, w, f=py): S.append(f'<polyline points="{" ".join(f"{px(a):.1f},{f(b):.1f}" for a, b in pts)}" fill="none" stroke="#c0392b" stroke-width="{w}" stroke-linejoin="round"/>')


long, short, _ = K.body(NAME); P = B["packs"][NAME]; size = P["size"]; n = P["n"]; layers = P.get("layers", 1); mid = F["rail_mid_y"]; ax = F["axle"] - F["pin_to_room"]; d = B["duct"]; pipe = d["pipe"]["outside"] * k
xs = [a for a, _ in B["places"]["split"].values()]; ys = [mid - long / 2] * 2
t(X0, 26, f"{NAME}: {K.packs(NAME)} batteries, one between the axle tubes, one behind the wheels" + ("" if layers == 1 else f", {layers} layers"), 17); t(X0, 45, "From above, front of the house left, door side below. To scale. Drawn from the maker's outside size; plugs and valves not drawn")
r(-137, F["body_rear"], -137, 2283, "#fafafa")
for s in (-1, 1): r(0, 4800, mid + s * 750 - 15, mid + s * 750 + 15, "#9aa5b1")
for a in (2533, 3703): r(a - 51, a + 51, mid - 721, mid + 721, "#dfe4ea")
for a in (ax - 450, ax + 450):
    r(a - 201, a - 99, mid - 900, mid + 900, "#c9d1d9")
    for y in (mid - 1010, mid + 1010): r(a - 390, a + 390, y - 118, y + 118, "#666")
for y in ys[:1]:
    for x in xs:
        for e in (x, x + short - 60): r(e, e + 60, mid - 750, mid + 750, "#8a97a5")
r(3370, 3650, 380, 780, "#d9e8f5", extra='stroke-dasharray="4 3"'); t(px(3510), py(600), "drains", 11, "middle")
r(120, 760, 383, 1763, "#d9e8f5"); t(px(440), py(1090), "dirty water", 11, "middle"); r(1860, 2460, 383, 1763, "#d9e8f5"); t(px(2160), py(1090), "dirty water 2,", 11, "middle"); t(px(2160), py(1160), "moved here", 11, "middle")
tl, ts, _ = K.tray(NAME); GL, GS = B["road"]["guard"]; OUT = B["road"]["rail_board"]["outside"]; backs = (sum(K.between_tubes()) / 2, 3584 + GS / 2)      # the rear guard hangs on the rear axle tube and on the rear half's rear cross tube
for m in backs: r(m - GS / 2, m + GS / 2, mid - GL / 2, mid + GL / 2, "#777", "#333", 'fill-opacity="0.35"')
for s in (-1, 1): r(2300, 4300, mid + s * (750 + OUT / 2) - 15, mid + s * (750 + OUT / 2) + 15, "#8c5a2b", "#5c3a1a")
for i, (x, y) in enumerate(zip(xs, ys)):
    r(x + (short - ts) / 2, x + (short + ts) / 2, y + (long - tl) / 2, y + (long + tl) / 2, "#555" if P.get("open") else "#f2c57c", "#444"); deep, across = (size[1], size[0]) if n == 1 else (size[0], size[1])
    for q in range(n): v = y + (long - n * across - (n - 1) * 10) / 2 + q * (across + 10); r(x + (short - deep) / 2, x + (short + deep) / 2, v, v + across, "#f7ddb0", "#a15c00")
    t(px(x + short / 2), py(y + long / 2), "AB"[i], 20, "middle"); t(px(x + short / 2), py(y + long / 2) + 17, f"{n * layers * P['kwh']:.1f} kWh", 11, "middle")
(ya, yb), yp, (ra, rb), rise = d["leave_y"], d["pass_y"], d["under_bar_y"], d["rise"]["x"]
way([(xs[0] + short - B["air"] - B["arms"]["wide"], ya), (3430, ya), (3430, yp), (4720, yp), (4720, ra), (rise[0], ra), (rise[0], d["rise"]["y"])], pipe * .7); way([(xs[1] + short - B["air"] - B["arms"]["wide"], yb), (4560, yb), (4560, rb), (rise[1], rb), (rise[1], d["rise"]["y"])], pipe * .7)
t(px(5150), py(-20), "two gas pipes", 12, fill="#c0392b"); t(px(5150), py(-20) + 15, "up over the roof", 12, fill="#c0392b")
r(1040, 1946, 2146, 2283, "#8fbf8f"); t(px(1493), py(2146) + 44, "front door", 12, "middle"); r(4676, 4813, 700, 1460, "#8fbf8f"); t(px(4905), py(1090), "glass door")
r(4818, 4890, -60, 2206, "#777"); f0 = B["fuse_box"]; r(*f0["x"], *f0["y"], "#c9b6e4", "#6b4fa0"); t(px(5040), py(1980), "fuse box, on the wall"); t(px(4905), py(2270), "guard bar")
t(X0, SIDE + 5, "From the side"); r(-137, F["body_rear"], 697, 837, "#eee", f=pz); t(px(100), pz(745), "house floor", 11, fill="#666")
r(0, 4800, *F["rail_z"], "none", "#9aa5b1", 'stroke-dasharray="6 4"', pz); t(px(100), pz(430), "main rail", 11, fill="#666")
low = K.lowest(NAME); s = B["stack"]; above = [q[1] for q in s["above"]]; top = F["floor_underside"]
for a, b in ((K.between_tubes()[0] - 14, K.between_tubes()[1] + 14), (3754, 4364)): r(a, b, top - above[0], top - sum(above[:2]), "#c0392b", "#c0392b", f=pz)
for x in xs:
    z = top - sum(above[:2]); floor = low + sum(q[1] for q in s["below"][1:]); r(x + (short - ts) / 2, x + (short + ts) / 2, z, floor, "#f2c57c", "#a15c00", f=pz)
for m in backs: r(m - GS / 2, m + GS / 2, low + 27, low + 47, "#8c5a2b", "#5c3a1a", f=pz); r(m - GS / 2, m + GS / 2, low, low + 27, "#333", f=pz)
for a in (ax - 450, ax + 450): r(a - 201, a - 99, 284, 436, "#c9d1d9", f=pz); S.append(f'<circle cx="{px(a):.1f}" cy="{pz(390):.1f}" r="{390 * k:.1f}" fill="none" stroke="#555" stroke-dasharray="3 3"/>')
way([(xs[1] + short - B["air"] - B["arms"]["wide"], d["run_z"]), (rise[0], d["run_z"]), (rise[0], 1000)], pipe, pz); r(4818, 4890, 560, 660, "#777", f=pz)
S.append(f'<line x1="{px(-137)}" x2="{px(4950)}" y1="{pz(0)}" y2="{pz(0)}" stroke="#333" stroke-width="2"/>'); t(px(100), pz(25), "road", 11); m = px(xs[1] + short * .8)
S.append(f'<line x1="{m}" x2="{m}" y1="{pz(low)}" y2="{pz(0)}" stroke="#333"/>'); t(m + 6, pz(150), f"{low:.0f} mm free")
t(px(100), pz(-90), "Red under the floor: the fire floor. Orange: battery. Brown: fire board on rails and guard. Dark: the guard. Draft: hand sums, no test. Not shown fit to sleep over.", 12)
out = Path(__file__).parents[2] / f"reports/gate-3/floor-pack-{NAME.split()[0].lower()}.svg"; out.write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1290 880" font-family="sans-serif"><rect width="1290" height="880" fill="#fff"/>' + "".join(S) + "</svg>\n", encoding="utf-8", newline="\n")
