# SPDX-License-Identifier: GPL-3.0-or-later
"""Drawing sheet of one half in cut, across the house and along it, with sizes from pack.yaml. Writes reports/gate-3/floor-pack-sheet.svg."""
from pathlib import Path
import pack as K
NAME, SECOND = "RoyPow MBmax14.3H", "EPT 48 V"; B, F, S = K.B, K.F, []; k = .55; P = B["packs"][NAME]; sx, sy, sz = P["size"]; tl, ts, th = K.tray(NAME); bl, bs, _ = K.body(NAME); GL, GS = B["road"]["guard"]; OUT, IN = B["road"]["rail_board"].values(); air = B["air"]; low = K.lowest(NAME); mid = F["rail_mid_y"]
C = {"fire": "#c0392b", "tray": "#f2c57c", "cell": "#f7ddb0", "shield": "#8c5a2b", "guard": "#333", "rail": "#9aa5b1", "arm": "#8a97a5"}
st = B["stack"]; top = F["floor_underside"]; E = B["packs"][SECOND]["size"]; air_low = top - st["above"][0][1]; lid = air_low - st["above"][1][1]; bat = lid - 6; pan = bat - sz - B["open_frame"]["under"]


def view(ox, oy, u0):
    X = lambda u: ox + (u - u0) * k; Z = lambda z: oy + (850 - z) * k
    def r(u0, u1, z0, z1, fill, line="#444", more=""): S.append(f'<rect x="{X(u0):.1f}" y="{Z(max(z0, z1)):.1f}" width="{(u1 - u0) * k:.1f}" height="{max(abs(z1 - z0) * k, 1):.1f}" fill="{fill}" stroke="{line}" {more}/>')
    return X, Z, r


def t(x, y, s, size=13, anchor="start", fill="#222"): S.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}">{s}</text>')
def ln(x1, y1, x2, y2, c="#1f5fa8", more=""): S.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" {more}/>')
def across(x1, x2, y, s): ln(x1, y, x2, y); [ln(x, y - 5, x, y + 5) for x in (x1, x2)]; t((x1 + x2) / 2, y - 5, s, 12, "middle", "#1f5fa8")


def half(r, u0, wide, box, cell, floor, guard):
    """Floor, fire floor, tray, battery, board and guard; u0: front of the room of one half."""
    r(*floor, 837, top, "#eee"); r(*floor, air_low, lid, C["fire"]); a, b = guard; c = u0 + wide / 2; r(c - box / 2, c + box / 2, pan + 4, pan, "#555"); [r(c + e * box / 2 - (4 if e > 0 else 0), c + e * box / 2 + (0 if e > 0 else 4), bat, pan, "#555") for e in (-1, 1) if box > cell]; r(c - cell / 2, c + cell / 2, bat, bat - sz, C["cell"], "#a15c00"); posts = [a + 20 + (b - a - 40) * i / 4 for i in range(5)] if b - a > 800 else (u0 + 30, u0 + wide - 30); [r(e - 20, e + 20, 558, low + 27, "none", "#5c6875", 'stroke-dasharray="3 3"') for e in posts]
    a, b = guard; r(a, b, low + 27, low, "none", C["guard"]); [r(a + 6 + i * 34, a + 22 + i * 34, low + 27, low, C["guard"], C["guard"]) for i in range(int((b - a - 6) // 34))]


t(40, 34, "Floor battery, one half in cut: an open frame for any of three batteries, none chosen", 20); t(40, 56, "Millimetres. DRAFT: hand sums, nothing tested, not shown fit to sleep over. Battery sizes from the makers' papers; plugs, valves and bolts are not published and not drawn.", 13)
t(40, 92, "Across the house, seen from ahead", 15); X, Z, r = view(40, 100, 250); u0 = mid - bl / 2; half(r, u0, bl, tl, sx, (mid - 720, mid + 720), (mid - GL / 2, mid + GL / 2)); [(r(*e, air_low + 4, air_low, "#1e7d4f", "#1e7d4f"), r(*sorted((mid + v * 719, mid + v * 715)), top, air_low, "none", "#1e7d4f", 'stroke-dasharray="2 2"')) for v, e in ((-1, (mid - 715, mid - 685)), (1, (mid + 685, mid + 715)))]; a = B["arms"]; h2 = a["wide"]
r(mid - 750, mid + 750, a["z"] + 40, a["z"] - 40, "none", "#5c6875", 'stroke-dasharray="3 3"')
for s in (-1, 1): r(mid + s * 750 - 29 * (s > 0), mid + s * 750 + 29 * (s < 0), *F["rail_z"], C["rail"]); r(min(mid + s * 750, mid + s * tl / 2), max(mid + s * 750, mid + s * tl / 2), a["z"] + 40, a["z"] - 40, C["arm"]); r(*sorted((mid + s * 750, mid + s * (750 + OUT))), 700, low + 67, C["shield"]); r(*sorted((mid + s * 721, mid + s * (721 - IN))), a["z"] - 40, 395, C["shield"])
pipe = B["duct"]; S.append(f'<circle cx="{X(pipe["pass_y"]):.1f}" cy="{Z(pipe["run_z"]):.1f}" r="{40 * k:.1f}" fill="none" stroke="{C["fire"]}" stroke-width="3"/>'); t(X(1700), Z(415), "gas pipe of", 12, "middle", C["fire"]); t(X(1700), Z(388), "the front half", 12, "middle", C["fire"])
ln(X(250), Z(0), X(1900), Z(0), "#333", 'stroke-width="2"'); t(X(260), Z(18), "road", 12); t(X(mid), Z(bat - sz / 2) + 5, f"RoyPow MBmax14.3H {sx} x {sy} x {sz}, {P['kg']} kg, {P['kwh']:.1f} kWh", 14, "middle"); t(X(mid), Z(bat - sz / 2) + 25, f"or EPT 48 V {E[0]} x {E[1]} x {E[2]}, {B['packs'][SECOND]['kg']} kg, {B['packs'][SECOND]['kwh']:.1f} kWh (dashed)", 14, "middle"); t(X(mid), Z(bat - sz / 2) + 45, "or MG RS230 653 x 389 x 288, 95 kg, 11.8 kWh (lowest point 284, 300 asked)", 13, "middle"); r(mid - E[0] / 2, mid + E[0] / 2, bat, bat - E[2], "none", "#1f5fa8", 'stroke-dasharray="6 4"'); t(X(mid), Z(770), "house floor", 12, "middle"); t(X(300), Z(712), "rail", 12)
across(X(mid - sx / 2), X(mid + sx / 2), Z(255), f"{sx} battery"); across(X(mid - tl / 2), X(mid + tl / 2), Z(205), f"{tl:.0f} frame"); across(X(mid - GL / 2), X(mid + GL / 2), Z(155), f"{GL} guard"); across(X(mid - K.width() / 2), X(mid + K.width() / 2), Z(85), f"{K.width():,.0f} clear between the rails"); ln(X(u0 + 40), Z(low), X(u0 + 40), Z(0)); t(X(u0 + 48), Z(110), f"{low:.0f} free", 12, fill="#1f5fa8")
t(1030, 92, "Along the house, front left", 15); X, Z, r = view(1030, 100, 2580); u0 = B["places"]["split"]["one between the axle tubes"][0]; f = K.between_tubes(); half(r, u0, bs, ts, sy, f, (u0 + bs / 2 - GS / 2, u0 + bs / 2 + GS / 2)); [r(e, e + h2, a["z"] + 40, a["z"] - 40, C["arm"]) for e in (u0, u0 + bs - h2)]
for c in (f[0] - 14 - 51, f[1] + 14 + 51): r(c - 51, c + 51, 436, 284, C["rail"])
ln(X(2560), Z(0), X(3600), Z(0), "#333", 'stroke-width="2"'); t(X(2585), Z(445), "axle tube", 12); t(X(u0 + bs / 2), Z(bat - sz / 2) + 5, "half A", 14, "middle"); r(u0 + bs / 2 - E[1] / 2, u0 + bs / 2 + E[1] / 2, bat, bat - E[2], "none", "#1f5fa8", 'stroke-dasharray="6 4"'); across(X(u0 + bs / 2 - sy / 2), X(u0 + bs / 2 + sy / 2), Z(255), f"{sy} battery"); r(f[0], f[0] + 4, top, air_low, "#1e7d4f", "#1e7d4f"); across(X(u0), X(u0 + bs), Z(205), f"{bs:.0f} with air and tubes"); across(X(u0 + bs / 2 - GS / 2), X(u0 + bs / 2 + GS / 2), Z(155), f"{GS} guard"); r(3370, 3428, 560, 640, "#d9e8f5"); t(X(3490), Z(600), "drains", 12)
y = 640; t(40, y, "From the house floor down", 15)
col = [["open air under the house floor", 20], ["fire floor", 41], ["straps over the battery", 6], ["battery", sz], ["steel frame", 4]] + st["below"][1:]
for i, (n, h) in enumerate(col): t(40, y + 24 + 20 * i, n); t(330, y + 24 + 20 * i, f"{h:g}", 13, "end")
t(40, y + 34 + 20 * (i + 1), f"lowest point over the road"); t(330, y + 34 + 20 * (i + 1), f"{low:.0f}", 13, "end")
w = K.weight(NAME, "one between, one behind"); t(400, y, "Weight of both halves, kg", 15); rows = [(q, v) for q, v in w.items() if v]
for i, (n, v) in enumerate(rows): t(400, y + 24 + 17 * i, n, 12); t(850, y + 24 + 17 * i, f"{v:.0f}", 12, "end")
t(400, y + 30 + 17 * len(rows), f"together, at least (EPT {sum(K.weight(SECOND, 'one between, one behind').values()):.0f}, MG RS230 {sum(K.weight('MG RS230', 'one between, one behind').values()):.0f})", 13); t(850, y + 30 + 17 * len(rows), f"{sum(w.values()):.0f}", 13, "end")
xa, xb = [q[0] for q in B["places"]["split"].values()]; t(930, y, "Places", 15); notes = [f"Half A: x {xa:,.0f} to {xa + bs:,.0f}, between the axle tubes", f"Half B: x {xb:,.0f} to {xb + bs:,.0f}, behind the wheels", "Both centred between the rails, y 1,073", "Dark grey: open steel frame; nothing gas-tight round the battery", "Green: edges of the air gap, steel mesh and a strip 30 x 4 that swells shut in heat", "The gap is closed by a steel angle at its end towards the front door", "Red: fire floor 41, steel, two microporous boards, steel; no screw through it", f"Brown: fire board outside the rails {OUT}, inside {IN}", "Open ahead, behind and 292 wide on each side from below", "Black: guard, a slotted steel plate on five posts a cross tube (road study)", "Keep both ends of each bay open for gas: no drain, cable, box or jacket there", "Grey: steel tubes 80 x 60 x 4, ends touching the rail webs, no gap", "x from the inside of the front wall, y from the inside of the sun-side wall", "Source: sim/floor-pack/pack.yaml. TH-01, 2026-12-25"]
for i, n in enumerate(notes): t(930, y + 24 + 20 * i, n)
out = Path(__file__).parents[2] / "reports/gate-3/floor-pack-sheet.svg"; out.write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1640 1010" font-family="sans-serif"><rect width="1640" height="1010" fill="#fff"/>' + "".join(S) + "</svg>\n", encoding="utf-8", newline="\n")
