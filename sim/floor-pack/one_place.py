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
t(90, 30, "DEC-055: both MG RS230 in one place, mm. Front of the house left", 19, "start"); t(90, 52, "Hand sums and the maker's manual. Battery's measures from the maker's drawing, plugs' length from its pictures. Not built, not shown fit to sleep over.", 12, "start")
side(2450, 3850, 699.5, 720, "#d8c9a8"); t(X(3150), Z(724), "house floor", 12); side(T0, T1, 648.5, 689.5, "#e8a08a"); t(X(3150), Z(664), "fire floor 41, air above it 10", 12)
side(T0, T0 + 80, 558, 638, "#6f7f8f"); side(T1 - 80, T1, 558, 638, "#6f7f8f"); side(T0 + 80, T1 - 80, 558, 638, "none", 'stroke-dasharray="5 4"'); t(X(3570), Z(608), "side beam", 12)
side(2779, x1, hi - 64, hi, "#d9a441"); side(2812, 3361, lo, hi, "#f7c97a"); t(X(3086), Z(500), "battery box 549 x 288", 15); side(2700, 3405, 283.5, 320.5, "#999"); t(X(3050), Z(296), "guard, underside 284", 12); side(2699, 2774, 354.5, 638, "#1e7d4f", 'fill-opacity=".45"'); side(2664, 2699, 558, 638, "#1e7d4f", 'fill-opacity=".45"'); side(2777, 2812, 474, 544, "#111"); side(3361, 3394, 474, 544, "#111"); side(3397, 3405, 354.5, 646, "#1e7d4f"); side(3405, 3409, 354.5, 470, "#1e7d4f"); side(3381, 3401, 354.5, 379.5, "#1e7d4f"); side(2699, 2835, 348.5, 354.5, "#111"); side(3345, 3401, 348.5, 354.5, "#111"); side(2584, 2764, 638, 642, "#b03a2e"); side(2584, 2764, 554, 558, "#b03a2e"); side(3405, 3445, 446, 596, "#1e7d4f", 'fill-opacity=".45"'); t(X(2736), Z(378), "leg", 11); t(X(3086), Z(440), "black: cradle, its blocks against the box", 12)
for x in (2736.5, 3391): side(x - 8.5, x + 8.5, 320.5, 348.5, "#1e7d4f")
side(x1 + 8, x1 + 76, 596, 646, "#1e7d4f"); t(X(x1 + 38), Z(614), "bar", 11)
for a in (2593, 3493): side(a - 51, a + 51, 238, 390, "#c9d1d9"); t(X(a), Z(309), "axle", 12)
o = H["outlet"]; S.append(f'<path d="M{X(x1)} {Z(o)} L{X(3544)} {Z(500)} L{X(3775)} {Z(431)} L{X(3850)} {Z(431)}" stroke="#4a90c2" stroke-width="{82 * k:.0f}" stroke-opacity=".55" fill="none"/>'); t(X(3590), Z(481), "gas pipe 82", 12); side(2680, 2812, H["plugs"][0], 604, "none", 'stroke-width="2" stroke-dasharray="3 3"'); side(2682, 2722, 470, H["plugs"][0], "none", 'stroke-dasharray="3 3"'); t(X(2600), Z(522), "plugs, dotted,", 11); t(X(2600), Z(504), "between the legs", 11)
t(X(3850), Z(222), f"{H['over axle tube']:.0f} over the axle,", 12, "end"); t(X(3850), Z(200), f"{H['under rear tube']:.0f} under the cross tube", 12, "end")
for y in (mid - 750, mid + 750): top(2450, 3850, y - 4, y + 4, "#9aa5b1")
for a in (2593, 3493): top(a - 51, a + 51, mid - 750, mid + 750, "#e3e8ec")
for a in (T0, T1 - 80): top(a, a + 80, mid - 750, mid + 750, "#6f7f8f")
for s in (-1, 1): y = mid + s * 244.5; top(x0, x1, y - 194.5, y + 194.5, "#f7c97a"); t(X((x0 + x1) / 2), Y(y) + 5, f"{x0} to {x1}, y {y - 194.5:.0f} to {y + 194.5:.0f}", 13); top(x1 + 11, x1 + 79, mid - 460, mid + 460, "#1e7d4f"); [top(2664, 2774, c, c + 75, "#1e7d4f") or top(2777, 2812, c, c + 75, "#111") or top(3361, 3394, c + (3 if c < y else 0), c + (75 if c < y else 72), "#111") for c in (y - 194.5, y + 119.5)]; [top(2680, 2812, y - 194.5 + c - 20, y - 194.5 + c + 20, "none", 'stroke-width="2" stroke-dasharray="3 3"') for c in (107, 282)]; top(T0 + 80, T1 - 80, mid + s * 480 - 20, mid + s * 480 + 20, "#8b99a6"); top(2584, 2764, mid + s * 480 - 40, mid + s * 480 + 40, "#b03a2e", 'fill-opacity=".6"'); [top(3381, 3401, c, c + 20, "#1e7d4f") for c in (y - 214.5, y + 194.5)]; top(x1, 3850, y - 41, y + 41, "#4a90c2", 'fill-opacity=".55"')
t(X(2624), Y(mid + 750) + 20, "cross tube 2,584 to 2,664", 12); t(X(3692), Y(mid + 750) + 20, "cross tube 3,652 to 3,732", 12); t(X(3150), Y(mid + 750) + 20, "red: welded corner. 100 between the batteries stays empty", 12)
Path(__file__).parents[2].joinpath("reports/gate-3/floor-battery-dec-055.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1300 1300" font-family="sans-serif"><rect width="1300" height="1300" fill="#fff"/>'.replace("1300 1300", "1300 1290") + "".join(S) + "</svg>\n", encoding="utf-8", newline="\n")
