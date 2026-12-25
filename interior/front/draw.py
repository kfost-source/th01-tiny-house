# SPDX-License-Identifier: GPL-3.0-or-later
"""Drawing of the garden front from front.yaml.   python interior/front/draw.py -> front.svg"""
from pathlib import Path

import front as F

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
    X = lambda x: ox + (x - 1600) * K
    Z = lambda z: oy + (P["ceiling"] - z) * K
    r = lambda x0, x1, z0, z1, fill, extra="": rect(X(x0), Z(z1), (x1 - x0) * K, (z1 - z0) * K, fill, extra=extra)
    x0, x1 = P["x"]; z0, z1 = P["beams_z"]; hi = P["high"]
    r(x0 + A, x1 - A, *F.C["skirt"]["z"], SKIRT)
    for i in range(1, 3):
        line(X(x0 + A + i * S["span"] / 3), Z(z0), X(x0 + A + i * S["span"] / 3), Z(90))
    w, h = S["leaf"]
    for i in (0, 2, 1):
        a = x0 + A + i * (w - F.C["leaves"]["overlap"]); r(a, a + w, z0 + A, z1, PANE, 'fill-opacity=".8"')
        for e in (a, a + w - 25): r(e, e + 25, z0 + A, z1, METAL)
        r(a + w / 2 - 60, a + w / 2 + 60, z0 + A + 20, z0 + A + 40, INK)
    for z in (z0, z1): r(x0 + A, x1 - A, z, z + A, METAL)
    for x in (x0, x1 - A): r(x, x + A, 0, P["ceiling"], METAL)
    r(x0 + 10, hi["x"][1], 1957, 2105, "#c9d3cd"); r(x0 + A, x1 - A, 2107, P["ceiling"], "#f4f1e8")
    w2, h2 = S["small"]
    for i in (0, 1):
        a = hi["x"][0] + i * (w2 - F.C["leaves"]["overlap"]); r(a, a + w2, hi["z"][0] + 20, 1955, PANE, 'fill-opacity=".8"'); r(a, a + 25, hi["z"][0] + 20, 1955, METAL); r(a + w2 - 25, a + w2, hi["z"][0] + 20, 1955, METAL)
    r(hi["x"][0], hi["x"][1], 175, 1255, "#eceae2"); text(X(4113), Z(700), "dosing machine", 12, SOFT, "middle"); text(X(3860), Z(1600), "high shelves", 12, SOFT, "middle"); text(X(4365), Z(1600), "two leaves", 12, SOFT, "middle")
    text(X(2590), Z(2260), "light strip, two overlapping sheets: air passes", 12, SOFT, "middle"); text(X(3100), Z(2010), "refrigerant spill trough, on brackets", 12, INK, "middle")
    text(X(2590), Z(1250), "three leaves, two tracks", 13, INK, "middle"); text(X(2590), Z(1180), f"{w:.0f} x {h:.0f} mm each, lift out", 12, SOFT, "middle")
    text(X(2590), Z(300), "three lift-off covers", 12, SOFT, "middle"); text(X(2590), Z(25), f"90 mm open for good: {S['low_opening_cm2']:,.0f} cm²", 12, INK, "middle")
    line(X(1600), Z(0), X(4640), Z(0), INK); line(X(1600), Z(P["ceiling"]), X(4640), Z(P["ceiling"]), INK)
    text(ox, oy - 14, "Seen from the passage", 15, weight="bold")


def section(ox, oy):
    k = .27; Y = lambda y: ox + (y - 420) * k; Z = lambda z: oy + (P["ceiling"] - z) * k
    r = lambda y0, y1, z0, z1, fill: rect(Y(y0), Z(z1), (y1 - y0) * k, (z1 - z0) * k, fill)
    y0, y1 = P["y"]; z0, z1 = P["beams_z"]
    r(420, 800, 505, 543, GREEN); r(420, 790, 543, 610, GREEN); text(Y(600), Z(640), "tray", 12, SOFT, "middle"); r(420, 780, 60, 490, "#d5e0e6"); text(Y(600), Z(260), "tank", 12, SOFT, "middle")
    for z in (z0, z1): r(y0, y1, z, z + A, METAL)
    r(y0 + 4, y0 + 17, z0 + A, z1, PANE); r(y0 + 21, y0 + 34, z0 + A, z1, PANE); r(y0 + 15, y0 + 22, 90, z0, SKIRT)
    r(815, 965, 1957, 2105, "#c9d3cd"); r(848, 910, 1885, 1945, "#fbfaf6"); line(Y(879), Z(1885), Y(879), Z(560), SOFT, "4 3"); r(y0 + 5, y0 + 9, 2180, P["ceiling"], "#f4f1e8"); r(y0 + 64, y0 + 68, 2107, 2330, "#f4f1e8"); text(Y(985), Z(2260), "light strip", 12)
    text(Y(985), Z(2020), "trough", 12); text(Y(930), Z(1895), "blind", 12); text(Y(930), Z(1200), "panes", 12); line(Y(840), Z(1215), Y(925), Z(1215)); text(Y(930), Z(555), "lower beam, clear", 12); text(Y(930), Z(495), "of the rack's rail", 12)
    line(Y(420), Z(0), Y(1300), Z(0), INK); line(Y(420), Z(P["ceiling"]), Y(1300), Z(P["ceiling"]), INK); text(ox, oy - 14, "Cut, room on the right", 15, weight="bold")


def main():
    text(24, 34, "Garden front: two posts, two beams, sliding panes", 21, weight="bold")
    text(24, 56, "Shorter gooseneck, first floor plan. Heights in mm: lower beam 545, upper beam 1,917, ceiling 2,440. Nothing is carried by the garden rack.", 13, SOFT)
    elevation(24, 100); section(890, 100)
    (HERE / "front.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1160 780" font-family="Helvetica, Arial, sans-serif"><rect width="1160" height="780" fill="#fbfaf6"/>' + "\n".join(OUT) + "</svg>\n", encoding="utf-8")


if __name__ == "__main__":
    main()
