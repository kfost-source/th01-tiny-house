# SPDX-License-Identifier: GPL-3.0-or-later
"""Drawing of DEC-055: both MG RS230 in one place, side view and plan. Writes reports/gate-3/floor-battery-dec-055.svg."""
from pathlib import Path
import pack as K
import pack_ways as W
S, k, mid = [], .8, K.F["rail_mid_y"]; H = W.pipe_heights(); lo, hi = H["battery"]; (T0, T1), (x0, x1) = W.ONE["room"], W.ONE["battery"]; X = lambda x: 90 + (x - 2450) * k; Z = lambda z: 90 + (740 - z) * k; Y = lambda y: 560 + (y - 300) * k * .55
def r(x, y, w, h, fill, line="#444", more=""): S.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{line}" {more}/>')
def t(x, y, s, size=13, a="middle"): S.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}" text-anchor="{a}" fill="#222">{s}</text>')
def side(a, b, z0, z1, fill, more=""): r(X(a), Z(z1), (b - a) * k, (z1 - z0) * k, fill, more=more)
def top(a, b, y0, y1, fill, more=""): r(X(a), Y(y0), (b - a) * k, (y1 - y0) * k * .55, fill, more=more)
t(90, 30, "DEC-055: both MG RS230 in one place, mm. Front of the house left", 19, "start"); t(90, 52, "Hand sums and the maker's manual. Plug and outlet heights measured in its pictures. Not built, not shown fit to sleep over.", 12, "start")
side(2450, 3850, 699.5, 720, "#d8c9a8"); t(X(3150), Z(724), "house floor", 12); side(T0, T1, 648.5, 689.5, "#e8a08a"); t(X(3150), Z(664), "fire floor 41, air above it 10", 12)
side(T0, T0 + 80, 558, 638, "#6f7f8f"); side(T1 - 80, T1, 558, 638, "#6f7f8f"); side(T0 + 80, T1 - 80, 558, 638, "none", 'stroke-dasharray="5 4"'); t(X(3570), Z(608), "side beam", 12)
side(x0, x1, lo, hi, "#f7c97a"); t(X((x0 + x1) / 2), Z(500), "battery 653 x 288", 15); side(2700, 3405, 283.5, 320.5, "#999"); t(X(3050), Z(296), "guard, lowest point 284", 12); side(x0 - 8, x0, lo - 4, 638, "#1e7d4f"); side(x1, x1 + 8, lo - 4, 465, "#1e7d4f"); side(x1, x1 + 8, 589, 638, "#1e7d4f")
side(x0 - 76, x0 - 8, 596, 646, "#1e7d4f"); side(x1 + 8, x1 + 76, 596, 646, "#1e7d4f"); t(X(x1 + 38), Z(614), "bar", 11); t(X(x0 - 38), Z(614), "bar", 11)
for a in (2593, 3493): side(a - 51, a + 51, 284, 436, "#c9d1d9"); t(X(a), Z(355), "axle", 12)
o = H["outlet"]; S.append(f'<path d="M{X(x1)} {Z(o)} L{X(3544)} {Z(500)} L{X(3775)} {Z(431)} L{X(3850)} {Z(431)}" stroke="#4a90c2" stroke-width="{82 * k:.0f}" stroke-opacity=".55" fill="none"/>'); t(X(3590), Z(481), "gas pipe 82", 12); side(x0 - 55, x0, H["plugs"][0], H["plugs"][1], "#c0392b"); t(X(2690), Z(533), "plugs", 11)
t(X(3850), Z(330), f"{H['over axle tube']:.0f} over the axle,", 12, "end"); t(X(3850), Z(308), f"{H['under rear tube']:.0f} under the cross tube", 12, "end")
for y in (mid - 750, mid + 750): top(2450, 3850, y - 4, y + 4, "#9aa5b1")
for a in (2593, 3493): top(a - 51, a + 51, mid - 750, mid + 750, "#e3e8ec")
for a in (T0, T1 - 80): top(a, a + 80, mid - 750, mid + 750, "#6f7f8f")
for s in (-1, 1): y = mid + s * 244.5; top(x0, x1, y - 194.5, y + 194.5, "#f7c97a"); t(X((x0 + x1) / 2), Y(y) + 5, f"{x0} to {x1}, y {y - 194.5:.0f} to {y + 194.5:.0f}", 13); top(x0 - 76 if s < 0 else x1 + 8, x0 - 8 if s < 0 else x1 + 76, mid - 460, mid + 460, "#1e7d4f"); top(T0 + 80, T1 - 80, mid + s * 480 - 20, mid + s * 480 + 20, "#8b99a6"); top(x1, 3850, y - 41, y + 41, "#4a90c2", 'fill-opacity=".55"')
t(X(2624), Y(mid + 750) + 20, "cross tube 2,584 to 2,664", 12); t(X(3692), Y(mid + 750) + 20, "cross tube 3,652 to 3,732", 12); t(X(3150), Y(mid + 750) + 20, "100 between the batteries stays empty", 12)
Path(__file__).parents[2].joinpath("reports/gate-3/floor-battery-dec-055.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1300 1300" font-family="sans-serif"><rect width="1300" height="1300" fill="#fff"/>'.replace("1300 1300", "1300 1290") + "".join(S) + "</svg>\n", encoding="utf-8", newline="\n")
