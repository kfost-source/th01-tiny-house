# SPDX-License-Identifier: GPL-3.0-or-later
"""Drawing of the garden front from front.yaml.   python interior/front/draw.py -> front.svg"""
from pathlib import Path

import front as F
import upper as V

HERE = Path(__file__).resolve().parent
P, A, S = F.C["place"], F.C["tube"]["a"], F.sizes()
INK, METAL, PANE, SKIRT, SOFT, GREEN = "#26302b", "#8b958f", "#dcebee", "#dedbcf", "#6b746e", "#9db68c"
K = .27                                         # px per mm
OUT = []


def rect(x, y, w, h, fill, stroke=INK, extra=""):
    OUT.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="1" {extra}/>')


def text(x, y, s, size=13, color=INK, anchor="start", weight="normal"):
    OUT.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>')


def line(x1, y1, x2, y2, color=SOFT, dash=""):
    OUT.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="1" stroke-dasharray="{dash}"/>')


def elevation(ox, oy):
    X = lambda x: ox + (x - 1562) * K
    Z = lambda z: oy + (P["ceiling"] - z) * K
    r = lambda x0, x1, z0, z1, fill, extra="": rect(X(x0), Z(z1), (x1 - x0) * K, (z1 - z0) * K, fill, extra=extra)
    x0, x1 = P["x"]; z0, z1 = P["beams_z"]; hi = P["high"]
    r(x0 + A, x1 - A, *F.C["skirt"]["z"], SKIRT)
    r(2560, 2598, 0, z0, METAL)
    for i in range(1, 3):
        line(X(x0 + A + i * S["span"] / 3), Z(z0), X(x0 + A + i * S["span"] / 3), Z(130))
    w, h = S["leaf"]
    for i in (0, 2, 1):
        a = x0 + A + i * (w - F.C["leaves"]["overlap"]); r(a, a + w, z0 + A, z1, PANE, 'fill-opacity=".8"')
        for e in (a, a + w - 25): r(e, e + 25, z0 + A, z1, METAL)
        r(a, a + w, 1000, 1019, METAL); r(a, a + w, z0 + A, z0 + A + 25, METAL); r(a + 25, a + w - 25, *F.C["slot"], INK); r(a, a + w, F.C["slot"][1], F.C["slot"][1] + 25, METAL)
        r(a + w / 2 - 60, a + w / 2 + 60, 1040, 1060, INK)
    for i in range(3):
        a = x0 + A + i * (w - F.C["leaves"]["overlap"])
        for e in (a + 100, a + w - 100): r(e - 12, e + 12, z0 + A - 14, z0 + A + 26, "#b4382a")
    text(X(2590), Z(626), f"slot, always open: {S['slot_cm2']:,.0f} cm²", 11, "#ffffff", "middle")
    for z in (z0, z1): r(x0 + A, x1 - A, z, z + A, METAL)
    for x in (x0, x1 - A): r(x, x + A, 0, P["ceiling"], METAL)
    v = V.U; rz = v["rail"]["z"]; pw, ph, *_ = V.panel(); y = z1 + A
    for i in range(3):
        a = x0 + A + 4 + i * (pw + 4); top = y + 2 + ph; r(a, a + pw, y, top, PANE, 'fill-opacity=".8"'); [r(e, e + 25, y, top, METAL) for e in (a, a + pw - 25)]; r(a, a + pw, y, y + 25, METAL); [r(e - 10, e + 10, y + 2, y + 34, "#b4382a") for e in (a + 100, a + pw - 100)]
    r(x0 + A, x1 - A, rz[0] - 31, rz[1], METAL); r(v["strip"]["x"][0], v["strip"]["x"][1], rz[1], v["strip"]["top"], PANE); r(F.C["free_floor"][1], x1 - A, 2, 128, METAL)
    w2, h2 = S["small"]
    for i in (0, 1):
        a = hi["x"][0] + A + i * (w2 - F.C["leaves"]["overlap"]); lo2 = hi["z"][0] + A; r(a, a + w2, lo2, lo2 + h2, PANE, 'fill-opacity=".8"'); r(a, a + 25, lo2, lo2 + h2, METAL); r(a + w2 - 25, a + w2, lo2, lo2 + h2, METAL)
    for z in (hi["z"][0], hi["z"][1] - A): r(*hi["x"], z, z + A, METAL)
    for x in (hi["x"][0], hi["x"][1] - A): r(x, x + A, *hi["z"], METAL)
    r(hi["x"][0], hi["x"][1], 175, 1255, "#eceae2"); text(X(4113), Z(700), "dosing machine", 12, SOFT, "middle"); text(X(3860), Z(1600), "high shelves", 12, SOFT, "middle"); text(X(4365), Z(1600), "two leaves", 12, SOFT, "middle")
    text(X(2590), Z(2150), f"three panels, {pw:.0f} x {ph:.0f} mm each, lift out", 12, INK, "middle"); text(X(2640), Z(2600), "clear strip up into the skylight", 11, SOFT, "middle")
    text(X(2590), Z(1250), "three leaves, two tracks", 13, INK, "middle"); text(X(2590), Z(1180), f"{w:.0f} x {h:.0f} mm each, lift out", 12, SOFT, "middle")
    text(X(2085), Z(780), "red: two locking pins a leaf", 11, "#b4382a", "middle"); text(X(2085), Z(300), "covers lift off, foot unbolts", 12, SOFT, "middle"); text(X(2080), Z(45), f"130 mm open to x 2,600: {S['air_low_cm2']:,.0f} cm²", 12, INK, "middle")
    line(X(1562), Z(0), X(4640), Z(0), INK); line(X(1562), Z(P["ceiling"]), X(4640), Z(P["ceiling"]), INK)
    text(ox, oy - 44, "Seen from the passage", 15, weight="bold")


def section(ox, oy):
    k = .27; Y = lambda y: ox + (y - 420) * k; Z = lambda z: oy + (P["ceiling"] - z) * k
    r = lambda y0, y1, z0, z1, fill: rect(Y(y0), Z(z1), (y1 - y0) * k, (z1 - z0) * k, fill)
    y0, y1 = P["y"]; z0, z1 = P["beams_z"]
    r(420, 800, 505, 543, GREEN); r(420, 790, 543, 610, GREEN); text(Y(600), Z(640), "tray", 12, SOFT, "middle"); r(420, 780, 60, 490, "#d5e0e6"); text(Y(600), Z(260), "tank", 12, SOFT, "middle")
    for z in (z0, z1): r(y0, y1, z, z + A, METAL)
    lo, up = F.C["slot"]; [r(a, a + 19, u, v, c) for a in (y0 - 2, y0 + 21) for u, v, c in ((z0 + A, lo - 2, METAL), (up, up + 25, METAL), (up + 25, z1, PANE))]; text(Y(930), Z(632), "slot, open", 12); r(y0 + 15, y0 + 22, 130, z0, SKIRT)
    rz = V.U["rail"]["z"]; r(y0 + 10, y0 + 29, z1 + A, rz[0] - 16, PANE); r(y0 + 6, y0 + 32, rz[0] - 31, rz[1], METAL); r(y0 + 17, y0 + 21, rz[1], V.U["strip"]["top"], PANE); r(850, 910, 2375, 2435, "#fbfaf6"); line(Y(879), Z(2375), Y(879), Z(690), SOFT, "4 3")
    text(Y(930), Z(2150), "lift-out panel", 12); text(Y(930), Z(2385), "blind's tube", 12); text(Y(930), Z(1200), "panes", 12); line(Y(840), Z(1215), Y(925), Z(1215)); text(Y(930), Z(555), "lower beam, clear", 12); text(Y(930), Z(495), "of the rack's rail", 12)
    line(Y(420), Z(0), Y(1300), Z(0), INK); line(Y(420), Z(P["ceiling"]), Y(1300), Z(P["ceiling"]), INK); text(ox, oy - 44, "Cut, room on the right", 15, weight="bold")


def main():
    text(24, 34, "Garden front: two posts, two beams, sliding panes", 21, weight="bold")
    text(24, 56, "Tenth version: clear film without fluorine; slot open at 612 to 674, floor gap open to x 2,600. Heights in mm: lower beam 545, upper beam 1,917, ceiling 2,440. Nothing is carried by the garden rack.", 13, SOFT)
    elevation(24, 130); section(890, 130)
    (HERE / "front.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1160 810" font-family="Helvetica, Arial, sans-serif"><rect width="1160" height="810" fill="#fbfaf6"/>' + "\n".join(OUT) + "</svg>\n", encoding="utf-8")


if __name__ == "__main__":
    main()
