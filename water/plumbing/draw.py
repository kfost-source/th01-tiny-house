# SPDX-License-Identifier: GPL-3.0-or-later
"""Draws all water pipes as one long wall, laid flat, with true heights.  python water/plumbing/draw.py   writes plumbing.svg, and a picture in _scratch"""
from pathlib import Path
import matplotlib; matplotlib.use("Agg"); matplotlib.rcParams["svg.hashsalt"] = "th01"
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon
import empties as C
HERE = Path(__file__).parent; D = C.load(); N = D["nodes"]
Y = lambda z: z * 14 if z <= .8 else 11.2 + (z - .8) * 4          # low part stretched, so that the falls can be seen
COL = dict(c="#1f6fb4", h="#c0281c", m="#e07b16", w="#a0469b"); SIZE = dict(q="3/4", h="1/2", t="3/8")
X = {"AC-102": .9, "DV-103": 1.9, "E-101": 3.1, "EH": 3.1, "VB-103": 2.2, "XV-105": 3.1, "TMV-4": 4.3, "VB-M": 5.1, "TS-105": 5.6, "HC": 7.9, "DV-107": 7.9, "XV-106": 8.4, "VB-HX": 8.9, "CV-101": 5.6, "CH": 6.6, "XV-104": 7.0, "CT": 10.2, "XV-103": 10.2, "VB-T": 10.2,
     "CS": 14.0, "HS": 14.8, "HV-1": 14.4, "VB-B": 14.0, "VB-HB": 14.8, "SM": 15.6, "QV-3": 16.4, "SH-1": 15.6, "CB": 19.0, "HB": 19.8, "TMV-2": 19.4, "VB-BC": 19.0, "VB-BH": 19.8, "BM": 20.4, "BAS": 21.0,
     "HE": 23.4, "CE": 23.4, "HW": 25.0, "DV-105": 25.0, "CW": 26.4, "DV-102": 26.4, "UV-101": 26.4, "FT-101": 26.4, "VB-102": 26.4, "XV-102": 27.4, "VB-104": 28.4, "F-101": 28.9, "PO": 30.6, "DV-104": 30.6, "AC-101": 29.9, "P-101": 31.8, "SJ": 33.1, "DV-106": 33.1, "XV-101": 34.2, "T-101": 34.9,
     "CK": 42.6, "HK": 43.4, "TMV-3": 43.0, "KC2": 41.9, "VB-K": 41.9, "QV-2": 41.2, "VB-HK": 43.9, "KM": 44.9, "QV-1": 45.9, "QV-4": 21.6, "KIT": 45.4}


def main():
    f, a = plt.subplots(figsize=(34, 17)); P = lambda n: (X[n], Y(N[n]["z"])); T = lambda x, y, s, **k: a.text(x, y, s, **(dict(fontsize=11, ha="center", va="center", zorder=9) | k))
    for x0, x1, t in ((-.3, 8.7, "HEATER BAY, under the stairs"), (8.7, 12.4, "TOILET, front wall"), (12.4, 17.6, "SHOWER, sun wall"), (17.6, 22.4, "BASIN"), (22.4, 34.5, "WATER BAY beside the drinking tank"), (34.5, 40.3, "DRINKING TANK, then on\nto the kitchen (rear wall)"), (40.3, 47.6, "KITCHEN, far side")):
        a.add_patch(Rectangle((x0, 0), x1 - x0, Y(2.35), fc="#f7f7f4" if int(x0 * 10) % 2 else "#eef2f4", ec="#c9c9c9", lw=1, zorder=0)); T((x0 + x1) / 2, Y(2.24), t, fontsize=12.5, weight="bold", color="#333")
    a.add_patch(Rectangle((-.3, -.5), 47.9, .5, fc="#d8cdb8", ec="none", zorder=0)); T(38.2, -.25, "floor", fontsize=11, color="#6b5b3a")
    for z in (0, .1, .2, .3, .4, .5, .6, .7, .8, 1.2, 1.6, 2.0): a.plot([-.3, 47.6], [Y(z)] * 2, color="#dddddd", lw=.7, zorder=.5); T(-.5, Y(z), f"{z:.1f} m", ha="right", fontsize=10.5, color="#555")
    # big things
    a.add_patch(Rectangle((2.5, Y(.12)), 1.2, Y(.5) - Y(.12), fc="#ffe3d6", ec=COL["h"], lw=2, zorder=3)); T(3.1, Y(.31), "E-101\nheater\n15 L\n65 °C", fontsize=11)
    a.add_patch(Rectangle((34.9, Y(.175)), 5.0, Y(.5) - Y(.175), fc="#d9ebf8", ec=COL["c"], lw=2, zorder=1.5)); T(37.4, Y(.38), "T-101 drinking water, 200 L\nthe pipes pass beside and below it", fontsize=11)
    a.add_patch(Rectangle((28.5, Y(.12)), .8, Y(.42) - Y(.12), fc="white", ec=COL["c"], lw=2, zorder=3)); T(28.9, Y(.27), "F-101\n5 µm\nfilter", fontsize=10)
    a.add_patch(Rectangle((26.05, Y(.23)), .7, Y(.37) - Y(.23), fc="#efe6ff", ec="#6a3fb0", lw=2, zorder=6)); T(26.4, Y(.30), "UV-101", fontsize=9.5, zorder=9)
    for n, t in (("AC-102", "AC-102\n5 L"), ("AC-101", "AC-101\n5 L")): x, y = P(n); a.add_patch(Circle((x, y + .75), .62, fc="white", ec="#444", lw=1.8, zorder=4)); T(x, y + .75, t, fontsize=9)
    # pipes: slope first, then straight up or down
    seen = set()
    for q in C.pipes(D):
        u, v = q["a"], q["b"]
        if q["bore"] == "vessel": continue
        p, r = P(u), P(v); c = COL[q["kind"]]; lw = dict(q=5, h=3.6, t=2.6)[q["bore"]]
        if u == "TS-105": pts = [p] + [(5.75 + i * .28 + (.32 if i % 2 else 0), p[1] + (r[1] - p[1]) * (i + .5) / 7.5) for i in range(7)] + [r]
        elif u == "F-101" and v == "PO": pts = [(28.9, Y(.12)), (28.9, Y(.085)), (30.6, Y(.075))]; a.plot([28.9, 29.45, 29.45, 30.6], [p[1] + .25, p[1] + .25, Y(.13), r[1]], color=c, lw=lw, zorder=2)
        elif u == "CV-101" and v == "E-101": pts = [p, (4.5, p[1]), (4.5, Y(.13)), (3.7, Y(.13))]
        elif u == "TMV-4" and v == "CH": pts = [(4.3, p[1]), (4.3, Y(.50)), (6.6, Y(.49)), r]
        elif (u, v) in (("DV-103", "E-101"), ("E-101", "DV-103")): pts = [(2.5, Y(.125)), (1.9, Y(.115)), P("DV-103")]
        elif u == "AC-102": pts = [(.9, p[1] + .2), (.9, Y(.135)), (2.5, Y(.13))]
        elif u == "VB-HK": pts = [p, (43.9, Y(.60)), (43.0, Y(.60))]
        elif u == "KC2" and v == "TMV-3": pts = [p, (43.0, p[1])]
        elif u in ("CK",) or u == "HK": pts = [p, r]
        elif abs(p[0] - r[0]) < .01 or q["m"] > .52 and u not in ("TMV-2", "HV-1"): pts = [p, r]
        elif u in ("TMV-2", "HV-1", "TMV-3") and v in ("CB", "HB", "CS", "HS", "CK", "HK"): pts = [p, (r[0], p[1]), r]
        else: pts = [p, (r[0], p[1]), r] if p[1] > r[1] and u != "VB-M" else [p, r]
        a.plot(*zip(*pts), color=c, lw=lw, zorder=2 + (q["kind"] != "c") * .2, solid_joinstyle="round")
        if q["m"] >= .25 and not q.get("coil") and u not in ("CV-101", "TMV-4", "XV-101", "F-101", "UV-101", "P-101", "CE", "HE"):
            fall = (N[u]["z"] - N[v]["z"]) / q["m"]; k = max(zip(pts, pts[1:]), key=lambda s: abs(s[0][0] - s[1][0]) + abs(s[0][1] - s[1][1])); m = ((k[0][0] + k[1][0]) / 2, (k[0][1] + k[1][1]) / 2); flat = abs(k[0][0] - k[1][0]) > 1.2
            s = f"{SIZE[q['bore']]} in, {q['m']:.2g} m" + (f", falls {fall * 100:.1f}%" if fall < .12 else "")
            if flat: T(m[0] + (0 if u not in ("HK", "CK") else 1.6), m[1] + (.24 if q["kind"] == "m" else -.24), s, fontsize=9.5, color=c, bbox=dict(fc="white", ec="none", pad=.4, alpha=.85))
            else: T(m[0] + (-.16 if q["kind"] == "c" else .16), m[1] + (.9 if u == "XV-103" else 0), f"{SIZE[q['bore']]} in, {q['m']:.2g} m", fontsize=9, color=c, rotation=90, bbox=dict(fc="white", ec="none", pad=.3, alpha=.85))
    T(7.3, Y(.60) - .1, "delay coil, 1/2 in,\n4 m, falls all the way", fontsize=10, color=COL["m"])
    # symbols
    def valve(n, label, dx=0, dy=.42, col="#222", ha="center", tri=.2):
        x, y = P(n); a.add_patch(Polygon([(x - tri * 1.2, y - tri), (x - tri * 1.2, y + tri), (x + tri * 1.2, y - tri), (x + tri * 1.2, y + tri)], fc=col, ec="white", lw=.8, zorder=7)); T(x + dx, y + dy, label, fontsize=10, ha=ha, bbox=dict(fc="white", ec="none", pad=.3, alpha=.85))
    for n, l, dx, dy, ha in (("XV-101", "XV-101 main,\nspring, + hand valve", -.1, 1.0, "center"), ("XV-102", "XV-102\nhouse valve", 0, .8, "center"), ("XV-105", "XV-105 hot valve", -.35, .55, "right"), ("XV-103", "XV-103", .4, .0, "left"), ("XV-104", "XV-104", -.1, -.36, "left"), ("QV-1", "QV-1", .4, 0, "left"), ("QV-2", "QV-2", -.4, 0, "right"), ("QV-3", "QV-3", .4, 0, "left"), ("QV-4", "QV-4", .4, 0, "left"), ("XV-106", "XV-106\n2nd hot valve", .0, -.75, "center")): valve(n, l, dx, dy, ha=ha)
    for n, l, dx, dy in (("TMV-4", "TMV-4\n45 °C", -.1, .68), ("TMV-2", "TMV-2\n43 °C", 0, -.75), ("TMV-3", "TMV-3\n43 °C", 0, -.75), ("HV-1", "HV-1 shower\nvalve, 43 °C", 0, -.7)):
        x, y = P(n); a.add_patch(Circle((x, y), .3, fc="#fff3c4", ec="#222", lw=2, zorder=7)); T(x, y, "M", fontsize=11, weight="bold"); T(x + dx, y + dy, l, fontsize=10, bbox=dict(fc="white", ec="none", pad=.3, alpha=.85))
    for n, l, dx, dy in (("P-101", "P-101\npump", 0, .75), ("TS-105", "TS-105, 106\ntwo trips 48 °C", .3, .85), ("FT-101", "FT-101", -.75, .1)): x, y = P(n); a.add_patch(Circle((x, y), .27, fc="white", ec="#222", lw=2, zorder=7)); T(x, y, n[0], fontsize=10, weight="bold"); T(x + dx, y + dy, l, fontsize=10, bbox=dict(fc="white", ec="none", pad=.3, alpha=.85))
    valve("CV-101", "CV-101\n2 checks", .1, .62, col=COL["c"])
    for n in [n for n, v in N.items() if v.get("air")]:
        x, y = P(n); a.add_patch(Polygon([(x - .22, y + .12), (x + .22, y + .12), (x, y + .5)], fc="#18a558", ec="white", zorder=8)); dx, ha = (.28, "left") if n not in ("VB-103", "VB-B", "VB-BC", "VB-K", "VB-102") else (-.28, "right"); n != "VB-M" and T(x + dx, y + .34, n, fontsize=8.8, color="#0c6b38", ha=ha); n == "VB-M" and T(x - .05, y - .28, n, fontsize=8.8, color="#0c6b38")
    for n in [n for n, v in N.items() if v.get("drain")]:
        x, y = P(n); a.plot([x, x], [y, -2.0], color="#0b8f8f", lw=4, zorder=2); a.add_patch(Rectangle((x - .3, y - .22), .6, .44, fc="#0b8f8f", ec="white", zorder=8)); a.annotate("", (x, -2.5), (x, -1.9), arrowprops=dict(arrowstyle="-|>", color="#0b8f8f", lw=2.5)); T(x + .42, y - (.12 if n != "DV-105" else -.45), n, fontsize=10, ha="left", weight="bold", color="#066", bbox=dict(fc="white", ec="none", pad=.3))
    x = 39.4; a.plot([x, x], [Y(.175), -2.0], color="#0b8f8f", lw=4, zorder=2); a.add_patch(Rectangle((x - .3, Y(.11)), .6, .44, fc="#0b8f8f", ec="white", zorder=8)); a.annotate("", (x, -2.5), (x, -1.9), arrowprops=dict(arrowstyle="-|>", color="#0b8f8f", lw=2.5)); T(x - .4, Y(.12), "DV-101 frost, and\nHV-101 by hand, 1 in", fontsize=10, ha="right", weight="bold", color="#066", bbox=dict(fc="white", ec="none", pad=.3))
    for n, l, dx in (("KIT", "Kitchen tap", 0), ("BAS", "Basin tap\non or off, 2.2 L/min", 0), ("SH-1", "Fixed head,\nstop valve\nbelow", 0)): x, y = P(n); a.add_patch(Polygon([(x - .3, y + .1), (x + .3, y + .1), (x + .18, y - .2), (x - .18, y - .2)], fc=COL["w"], ec="white", zorder=8)); T(x + dx + (1.25 if n == "SH-1" else 0), y + (.48 if n != "SH-1" else -.55), l, fontsize=11, weight="bold", color=COL["w"])
    a.add_patch(Rectangle((8.85, Y(.60) - .35), 1.15, .7, fc="white", ec="#0f97b8", lw=2, zorder=5)); T(9.42, Y(.60), "T-402 flush\ncup, open", fontsize=9); T(9.0, Y(.70), "25 mm\nof air", fontsize=9, color="#0f97b8")
    a.plot([10.2, 9.55, 9.55], [Y(.78), Y(.78), Y(.63)], color=COL["c"], lw=2.4, ls=":", zorder=6)
    for z, t in ((.46, "TPV-103"), (.35, "PSV-101\n4 bar")): a.add_patch(Polygon([(2.5, Y(z) - .2), (2.5, Y(z) + .2), (2.15, Y(z))], fc=COL["h"], ec="white", zorder=8)); T(2.1, Y(z), t, fontsize=9, ha="right", color=COL["h"])
    # used water
    br, gr = "#7a4a1e", "#6b6b6b"
    for x0, x1, t, c in ((22.6, 27.8, "T-301 grey tank, 120 L, stops at 90%", gr), (8.9, 13.4, "T-401 waste tank, 120 L, stops at 90%", br)): a.add_patch(Rectangle((x0, -5.0), x1 - x0, 1.0, fc="white", ec=c, lw=2.5, zorder=4)); T((x0 + x1) / 2, -4.5, t.replace(", stops", ",\nstops"), fontsize=10.5, color=c)
    for pts, c, t, at in (([(16.2, 0), (16.2, -2.9), (23.4, -3.4), (23.4, -4)], gr, "D1 shower 1 1/2 in, 2.9 m, falls 3.1%", (20.4, -3.55)), ([(21.6, 0), (21.6, -3.27)], gr, "D2 basin\n1 1/4 in", (22.5, -2.3)), ([(46.6, 0), (46.6, -3.0), (14.2, -4.55), (13.4, -4.55)], br, "D3 kitchen 1 1/2 in, 3.9 m, falls 2.1%. NOT ACCEPTED: ends 90 mm below the tank's top, sewage would stand in it", (37.5, -4.2)), ([(11.6, 0), (11.6, -4)], br, "D4 toilet 3 in", (12.6, -3.3)), ([(36.4, 0), (36.4, -3.48)], br, "D5 garden tray\nNOT ACCEPTED here:\nneeds its own line", (38.0, -1.2))):
        a.plot(*zip(*pts), color=c, lw=4, zorder=2, ls="-"); T(*at, t, fontsize=10, color=c, bbox=dict(fc="white", ec="none", pad=.4))
    for x, t in ((16.2, "QV-3 and pan"), (21.6, ""), (46.6, "QV-1, QV-2 and sink")): a.add_patch(Rectangle((x - .3, -.45), .6, .4, fc="#333", ec="white", zorder=5)); t and T(x, .3, t, fontsize=9)
    for x in (22.6 + 4.6, 9.4): a.annotate("", (x, -5.7), (x, -5.0), arrowprops=dict(arrowstyle="-|>", color="#444", lw=2.5)); T(x + .25, -5.45, "to sewer, 3 in valve", fontsize=10, ha="left")
    # legend
    y = -7.0; lx = 0
    for c, t, w in ((COL["c"], "cold", 3), (COL["h"], "hot, 60 °C and more", 5), (COL["m"], "hot main, 45 °C", 4.6), (COL["w"], "mixed, 43 °C", 4), (gr, "grey", 2.6), (br, "waste", 3)): a.plot([lx, lx + .9], [y, y], color=c, lw=5); T(lx + 1.05, y, t, ha="left", fontsize=12); lx += w + 1.0
    a.add_patch(Polygon([(lx, y - .2), (lx + .5, y - .2), (lx + .25, y + .25)], fc="#18a558")); T(lx + .7, y, "VB air inlet, opens by itself", ha="left", fontsize=12); a.add_patch(Rectangle((lx + 7.2, y - .22), .6, .44, fc="#0b8f8f")); T(lx + 8.0, y, "DV frost drain, opens near 3 °C without power, or by its knob; outlet hose 0.2 m under the floor", ha="left", fontsize=12)
    T(-.3, -8.0, "M thermostatic mixer. XV-104 feeds the garden. Wired guards of the heater are listed in plumbing.yaml.   QV purge valve: runs by itself after a day without use, through open air into the drain.\nEvery drinking pipe falls 2.5% or more toward its own drain, so it still empties with the house 1° out of level.  Heights below 0.8 m are drawn 3.5 times larger than those above; lengths are not to scale.", ha="left", fontsize=12)
    a.set_title("TH-01 plumbing, shorter gooseneck: every pipe, laid out along the wall. Concept, on paper only. Not reviewed by a plumber. Do not build from it.", fontsize=17, loc="left"); a.set_xlim(-2, 48); a.set_ylim(-8.6, Y(2.4)); a.axis("off")
    f.savefig(HERE / "plumbing.svg", bbox_inches="tight", metadata={"Date": None}); png = HERE.parent.parent / "_scratch/plumbing.png"; png.parent.mkdir(exist_ok=True); f.savefig(png, dpi=100, bbox_inches="tight", metadata={"Software": None})


if __name__ == "__main__": main()
