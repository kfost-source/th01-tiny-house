# SPDX-License-Identifier: GPL-3.0-or-later
"""Four solar leads over the roof's door-side edge and through the wall into the power bay: ways compared by geometry, the pick drawn to scale.
   python electronics/power/roof_edge.py          prints the table, writes roof-edge.svg
CALCULATED from the shell's sizes. Corner of the outer skins = (0, 0); y goes in towards the house, z down. Sketch, NOT FOR CONSTRUCTION; design stage, test planned."""
import math
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
WALL, ROOF = 135, 122                       # mm, foam and skins: outer face to inner face (floor plan 5)
SKIN, ROOF_TOP, BAY_TOP = 2, 2562, 2420     # saddle's glass fibre, A; heights over the floor
COVER = 2                                   # A  flush cover over the channel: the house gets no wider
STIFF = dict(d=8.0, ri=64.0)                # 8 AWG as assumed before, 8 times its thickness
FINE = dict(d=8.9, ri=45.0)                 # Helukabel SOLARFLEX-X H1Z2Z2-K UL, 1 x 10 mm2, 8 AWG: 8.3 to 8.9 mm, 5 times that when fixed, S
K_FOAM, R_IN, R_OUT, T_IN, T_OUT, DEW = .029, .25, .04, 21., -10., 11.6      # W/mK A, near PVC 0.030 and XPS 0.029; still corner and dew point as in reports/gate-1/shell-joints.md


def saddle(d, ri):
    """The skins' corner is cut round so that a lead lies on a saddle. Centre of the bend measured from the corner, and how deep the cut goes on the diagonal."""
    rc = ri + d / 2; a = rc + COVER + d / 2; b = rc - SKIN - d / 2                                             # lead lies on the saddle's skin on top, behind the flush cover at the wall
    cut = math.hypot(a, b) - (ri - SKIN); return dict(centre=(a, b), rc=rc, cut=cut, along_roof=a, along_wall=b, channel=COVER + d + SKIN)


def pocket(d, ri):
    """A square notch, as deep as the bend needs."""
    s = saddle(d, ri); deep = s["along_roof"]; return dict(cut=math.hypot(deep, s["along_wall"]), along_roof=deep, along_wall=s["along_wall"], channel=deep)


def slant(d, ri, deg=45):
    """A tube at a slant through the roof under the panel: how high the lead stands up while it bends, and the hole's length in the skin."""
    rc = ri + d / 2; return dict(rise=rc * (1 - math.cos(math.radians(deg))) + d / 2, hole=(d + 12) / math.sin(math.radians(deg)), run=ROOF / math.tan(math.radians(deg)))


def inside_c(foam_mm):
    """Inner surface behind the thinnest foam, heat straight through; the corner itself is colder, so shell still has to run its own model."""
    r = R_IN + foam_mm / 1000 / K_FOAM + R_OUT; return T_IN - (T_IN - T_OUT) * R_IN / r


def wall_box(d, ri, up=10):
    """Down the channel, then in and slightly up, so that water runs out: depth and height of the box in the wall, mm. The lowest point stays outside."""
    rc = ri + d / 2; return dict(deep=COVER + d + rc * (1 + math.sin(math.radians(up))), high=rc + d + 40, drop=rc * (1 - math.cos(math.radians(up))) )


def ways():
    """name: bend mm, cut on the diagonal mm, least foam left in the wall mm, inner surface C, what speaks for and against."""
    ps, ss, sf, sl = pocket(**STIFF), saddle(**STIFF), saddle(**FINE), slant(**FINE); full = math.hypot(WALL, ROOF)
    return {
        "1. Square pocket, stiff 8 AWG": dict(bend=64, cut=ps["cut"], left=min(WALL - ps["channel"], full - ps["cut"]), note="Cuts through the glued corner of wall and roof; sharp inner corners in the foam"),
        "2. Rounded saddle, stiff 8 AWG": dict(bend=64, cut=ss["cut"], left=min(WALL - ss["channel"], full - ss["cut"]), note="Works; larger cut, and the lead is only good to 90 °C"),
        "3. Tube at a slant through the roof, under the panel": dict(bend=45, cut=0, left=0, note=f"The lead rises {sl['rise']:.0f} of the 25 mm; but the hole, {sl['hole']:.0f} mm long, sits under a glued panel where nobody can see or mend a leak, right above the power bay"),
        "4. Rounded saddle, fine-stranded lead": dict(bend=45, cut=sf["cut"], left=min(WALL - sf["channel"], full - sf["cut"]), note="**CHOSEN.** Smallest cut, seen and mended from a ladder, lead for 120 °C at the copper"),
    }


def table():
    o = ["| Way | Bend, mm | Cut into the corner, diagonal, mm | Least foam left, mm | Inside surface at -10 °C outdoors | For and against |", "| --- | --- | --- | --- | --- | --- |"]
    for n, w in ways().items(): o.append(f"| {n} | {w['bend']} | {w['cut']:.0f} | {f'{w['left']:.0f}' if w['left'] else 'hole'} | {f'{inside_c(w['left']):.1f} °C' if w['left'] else '–'} | {w['note']} |")
    return "\n".join(o) + "\n"


def draw():
    k, ox, oy = 2.2, 210, 170; X = lambda y: ox + y * k; Y = lambda z: oy + z * k; o = []
    T = lambda x, y, t, s=13, w="normal", a="start", c="#222": o.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{s}" text-anchor="{a}" fill="{c}" font-weight="{w}">{escape(t)}</text>')
    path = lambda p, st, wd, fill="none", ex="": o.append(f'<path d="{p}" stroke="{st}" stroke-width="{wd}" fill="{fill}" {ex}/>')
    s = saddle(**FINE); (a, b), rc, ri, d = s["centre"], s["rc"], FINE["ri"], FINE["d"]; r = ri - SKIN; ch = s["channel"]; bx = wall_box(**FINE); top = BAY_TOP and ROOF_TOP - BAY_TOP; hole = top + 50; low = hole + bx["drop"]; end = low + 110
    def arc(q): return f"A{q * k:.1f} {q * k:.1f} 0 0 0 "
    # foam and skins with the corner cut round, the channel, the box in the wall
    cb = low - rc                                                   # where the lead starts to turn into the wall
    path(f"M{X(330)} {Y(0)}H{X(a)}L{X(a)} {Y(b - r)}{arc(r)}{X(a - r):.1f} {Y(b):.1f}V{Y(cb - 10)}H{X(bx['deep'])}V{Y(low + 25)}H{X(0)}V{Y(end)}H{X(WALL)}V{Y(ROOF)}H{X(330)}Z", "#666", 1.5, "#f3ead3")
    path(f"M{X(WALL)} {Y(ROOF)}V{Y(end)}M{X(WALL)} {Y(ROOF)}H{X(330)}M{X(330)} {Y(0)}H{X(a)}", "#3b6e3b", 4)
    path(f"M{X(330)} {Y(b - r)}H{X(a)}{arc(r)}{X(a - r):.1f} {Y(b):.1f}V{Y(cb - 10)}", "#3b6e3b", 4)
    path(f"M{X(0)} {Y(b)}V{Y(low + 25)}", "#1f4e9c", 4)              # flush cover
    zt = b - rc; yc = a - rc; g = math.radians(10); ex, ez = yc + rc * (1 + math.sin(g)), cb + rc * math.cos(g)
    path(f"M{X(300)} {Y(zt)}H{X(a)}{arc(rc)}{X(yc):.1f} {Y(b):.1f}V{Y(cb):.1f}{arc(rc)}{X(ex):.1f} {Y(ez):.1f}L{X(WALL + 45):.1f} {Y(ez - (WALL + 45 - ex) * math.tan(g)):.1f}", "#b3261e", d * k)
    o.append(f'<rect x="{X(48)}" y="{Y(-43)}" width="{282 * k}" height="{18 * k}" fill="#34495e"/>'); T(X(70), Y(-31), "panel, its edge 48 mm in from the wall's face", 12.5, c="#fff")
    path(f"M{X(a)} {Y(b)}L{X(a - rc * .707):.1f} {Y(b - rc * .707):.1f}", "#222", 1, ex='stroke-dasharray="4 3"'); T(X(a) + 6, Y(b) + 4, f"bend {ri:.0f} mm at the inside of the lead", 12.5)
    T(X(WALL) + 14, Y(ROOF) + 22, "inner skin, room side", 12.5); T(X(WALL + 60), Y(ROOF - 30), "roof 120 foam", 12.5); T(X(30), Y(end) - 8, "wall 135", 12.5)
    T(20, Y(b) + 30, "flush cover,", 12.5); T(20, Y(b) + 46, "white, screwed", 12.5); T(20, Y(low) + 6, "box in the wall:", 12.5); T(20, Y(low) + 22, f"{bx['deep']:.0f} deep, 60 wide,", 12.5); T(20, Y(low) + 38, "open slot below", 12.5); T(20, Y(low) + 54, "for water", 12.5)
    T(X(WALL) + 100, Y(ez) - 34, "sealed gland, hole rises inwards 10°:", 12.5); T(X(WALL) + 100, Y(ez) - 18, "water runs out. Then metal box to the cut-offs", 12.5)
    T(20, 32, "TH-01 Roof leads over the roof's edge, section seen along the house", 20, "bold"); T(20, 54, "Sketch, NOT FOR CONSTRUCTION. Design stage, tests planned. mm, to scale. Leads, saddle and box sizes: roof_edge.py. Shell has to check strength and warmth.", 12.5, c="#b02020")
    x = X(330) + 30; T(x, 200, "Seen from above, four leads:", 14, "bold")
    for i in range(4): o.append(f'<rect x="{x + 60 + i * (d + 1) * k:.1f}" y="230" width="{d * k:.1f}" height="150" fill="#b3261e"/>')
    w = 4 * d + 3 + 4; o.append(f'<rect x="{x + 60 - 2 * k:.1f}" y="230" width="{w * k:.1f}" height="150" fill="none" stroke="#3b6e3b" stroke-width="3"/>')
    T(x, 404, f"saddle {w:.0f} wide inside, flanges 25 a side:", 12.5); T(x, 420, f"{w + 50:.0f} mm between two wire ends 153 apart", 12.5)
    H = Y(end) + 30; return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1240 {H:.0f}" width="1240" height="{H:.0f}" font-family="Arial, Helvetica, sans-serif"><!-- SPDX-License-Identifier: CERN-OHL-S-2.0. Written by roof_edge.py, do not edit --><rect width="100%" height="100%" fill="#fff"/>' + "\n".join(o) + "</svg>\n"


if __name__ == "__main__":
    print(table()); print({n: {k: (tuple(round(x, 1) for x in v) if isinstance(v, tuple) else round(v, 1)) for k, v in f.items()} for n, f in dict(chosen=saddle(**FINE), box=wall_box(**FINE)).items()}); (HERE / "roof-edge.svg").write_text(draw(), encoding="utf-8", newline="\n")
