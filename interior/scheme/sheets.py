# SPDX-License-Identifier: GPL-3.0-or-later
"""Color board and lighting plan of scheme A.   python interior/scheme/sheets.py      needs matplotlib
Colors on a screen are not a paint order: pick them from samples in the house's own light."""
import json
from pathlib import Path
import matplotlib; matplotlib.use("svg"); matplotlib.rcParams["svg.hashsalt"] = "th01"
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

HERE = Path(__file__).resolve().parent; INK, SOFT, PAPER = "#26302b", "#6b746e", "#fbfaf6"
# name, screen color, where, kg per m2 as built up, part of the view in %
BOARD = [("Lime white, matte", "#e9e5d9", "walls and ceiling: fire coat, washable", "0.30 kg/m²", 46), ("Warm grey white, satin", "#dedbcf", "upper cupboards, bath door, inner walls", "4.8 + 0.15 kg/m²", 20), ("Pale sand linoleum", "#c3b9a3", "floor of the lower room", "2.5 kg/m²", 10),
         ("Oiled oak, 0.6 mm", "#b98f60", "low fronts, table, headboard", "4.8 + 0.58 kg/m²", 14), ("Dark green grey", "#3c4a43", "worktop, garden frame, handles", "1.5 kg/m² a side", 5), ("Moss green wool", "#4c6143", "seats and bed cover", "0.46 kg/m²", 3), ("Terracotta", "#a9583b", "cups, one cushion, small things only", "", 2)]
LIGHT = [("Worktop and hob", "strip in the front lip, 25 mm behind the edge", "worktop and hob"), ("Table", "small shade on a folding arm, lower edge 1,590 mm", "table"), ("Basin", "two upright strips beside the mirror", "basin"), ("Shower", "sealed strip in the ceiling corner", "shower"), ("Room glow", "strips under worktop and seat edges, light on the floor", "room glow"), ("Bed", "two hooded reading lamps", "reading in bed"), ("Night path", "amber, under stair, bed and bath door edges", "night path")]


def board():
    f = plt.figure(figsize=(12, 6.4), facecolor=PAPER); a = f.add_axes([0, 0, 1, 1]); a.set_xlim(0, 120); a.set_ylim(0, 64); a.axis("off")
    a.text(4, 58.5, "Quiet oak: colors and surfaces", size=20, color=INK, weight="bold"); a.text(4, 55, "Bars show about how much of the view each one takes. Screen colors are a guide; choose from samples.", size=10.5, color=SOFT)
    x = 4
    for n, c, *_, share in BOARD: w = 112 * share / 100; a.add_patch(Rectangle((x, 44), w, 8, fc=c, ec="none")); x += w
    for i, (n, c, where, kg, share) in enumerate(BOARD):
        x, y = 4 + (i % 4) * 28.4, 24 - (i // 4) * 21; a.add_patch(FancyBboxPatch((x, y + 5.6), 26.4, 10.4, boxstyle="round,pad=0,rounding_size=.6", fc=c, ec="#d6d2c6", lw=.8)); a.text(x, y + 3.2, n, size=11.5, color=INK, weight="bold"); a.text(x, y + 1.0, where, size=8.8, color=SOFT); a.text(x, y - 1.2, " ".join(z for z in (kg, f"about {share}% of the view") if z).replace("² about", "², about").replace("side about", "side, about"), size=8.8, color=SOFT)
    a.text(89.2, 15.6, "Three rules", size=11.5, color=INK, weight="bold"); a.text(89.2, 13.6, "1. Wood only where a hand goes.\n2. Pale above 1,100 mm, warm below.\n3. The garden is the only strong color.", size=9.6, color=SOFT, va="top", linespacing=1.6); f.savefig(HERE / "a-color-board.svg", facecolor=PAPER); plt.close(f)


def light():
    p = json.loads((HERE / "plans" / "short.json").read_text()); r = json.loads((HERE / "results.json").read_text())["short"]["lamps"]; B = {k: v["box"] for k, v in p["boxes"].items()}
    f = plt.figure(figsize=(13, 8), facecolor=PAPER); a = f.add_axes([.02, .40, .96, .50]); a.set_aspect("equal"); a.set_xlim(-2650, 5000); a.set_ylim(-280, 2420); a.axis("off"); f.text(.03, .94, "Lighting plan, seen from above", size=20, color=INK, weight="bold"); f.text(.03, .905, "Shorter gooseneck. Deck over the truck on the left, rear window on the right. All lamps 24 V, 3,000 K dimming to 1,800 K.", size=10.5, color=SOFT)
    a.add_patch(Rectangle((p["F0"], 0), p["length"] - p["F0"], p["W"], fc="white", ec=INK, lw=2.2)); a.plot([0, 0], [0, p["W"]], color=INK, lw=1)
    for n, t in (("bed", "Bed"), ("stairs", "Stairs"), ("shower", "Shower"), ("toilet", "Toilet"), ("basin", ""), ("linen cabinet", ""), ("root trays, vines above", "Garden"), ("stacked shelves", "Shelves"), ("kitchen", "Sink"), ("hob cupboard", "Hob"), ("low shelves", ""), ("third mushroom box", ""), ("table", "Table"), ("sun bench", "Seat"), ("far bench", "Stool"), ("clothes shelf", "Clothes"), ("cleaning, mushrooms", "")):
        q = B[n]; g = n in ("root trays, vines above", "stacked shelves", "low shelves", "third mushroom box"); a.add_patch(Rectangle((q[0], q[2]), q[1] - q[0], q[3] - q[2], fc="#e4ecdc" if g else "#f0ede4", ec="#a9ada3", lw=.8)); dy = {"Hob": -120, "Sink": -120, "Table": -190, "Garden": -120}.get(t, 0); a.text((q[0] + q[1]) / 2 + {"Stairs": 355, "Table": 160}.get(t, 0), (q[2] + q[3]) / 2 + dy, t, size=9, color=SOFT, ha="center", va="center")
    W, N, k, h, b, s, d, t = "#e2952b", "#b4501e", B["kitchen"], B["hob cupboard"], B["bed"], B["stairs"], p["bath_door"], B["table"]
    def line(x, y, c=W, lw=5): a.plot(x, y, color=c, lw=lw, solid_capstyle="round", zorder=5)
    def tag(n, x, y): a.text(x, y, str(n), size=10, weight="bold", color="white", ha="center", va="center", zorder=7, bbox=dict(boxstyle="circle,pad=.25", fc=INK, ec="none"))
    line([k[0] + 60, k[1] - 60], [k[2] + 320] * 2); line([h[0] + 60, h[1] - 60], [h[2] + 320] * 2); tag(1, h[0] + 300, h[2] + 460); tag(1, k[0] + 200, k[2] + 460)
    a.scatter([(t[0] + t[1]) / 2], [(t[2] + t[3]) / 2 + 160], s=190, color=W, zorder=5); line([(t[0] + t[1]) / 2] * 2, [560, (t[2] + t[3]) / 2 + 160], INK, 1.5); tag(2, t[1] - 90, t[3] - 140)
    y = B["basin"]; [line([y[0] + 20 + i * 250] * 2, [y[2] + 60, y[2] + 140]) for i in (0, 1)]; tag(3, (y[0] + y[1]) / 2, y[3] - 90); line([60, 760], [60, 60]); tag(4, 140, 200)
    line([k[0] + 20, k[1] - 20], [k[2] - 25] * 2, "#f2c37a", 4); line([h[0] + 20, h[1] - 20], [h[2] - 25] * 2, "#f2c37a", 4); line([1640, 3560], [830, 830], "#f2c37a", 4); tag(5, 2600, 1000)
    for v in (b[2] + 400, b[2] + 1120): a.scatter([b[0] + 90], [v], s=80, color=W, zorder=5); tag(6, b[0] + 240, v)
    line([b[0] + 100, b[1] - 60], [b[3] + 25] * 2, N, 3); [line([s[1] - i * 235] * 2, [s[2] + 50, s[3] - 50], N, 3) for i in range(4)]; line([d[1] + 20] * 2, [d[2] + 30, d[3] - 30], N, 3); tag(7, -900, b[3] + 170); tag(7, 1300, 1400)
    line([1600, 3580], [806, 806], "#51724a", 2.5); line([3585, 3585], [545, 800], "#51724a", 2.5); line([3620, 4610], [548, 548], "#51724a", 2.5); line([3018, 3733], [1540, 1540], "#51724a", 2.5)
    a.text(2590, 560, "green lines: blind that holds the garden's light back", size=8.8, color="#3f5c39", ha="center")
    X = (.03, .16, .52, .62, .72); f.text(X[0], .37, "Lamp", size=10.5, weight="bold", color=INK); f.text(X[1], .37, "Where and how", size=10.5, weight="bold", color=INK); f.text(X[2], .37, "Full power", size=10.5, weight="bold", color=INK); f.text(X[3], .37, "Per day", size=10.5, weight="bold", color=INK); f.text(X[4], .37, "Evening rule", size=10.5, weight="bold", color=INK)
    rule = ["dim after cooking", "up to 70%", "up to 80%, then the night path", "", "about a third from sunset", "one side at a time", "on by movement, 1,800 K"]
    for i, (n, how, key) in enumerate(LIGHT): y = .335 - i * .037; f.text(X[0], y, f"{i + 1}  {n}", size=10, color=INK); f.text(X[1], y, how, size=10, color=SOFT); f.text(X[2], y, f"{r[key]['watts']} W", size=10, color=SOFT); f.text(X[3], y, f"{r[key]['wh_day']} Wh", size=10, color=SOFT); f.text(X[4], y, rule[i], size=10, color=SOFT)
    f.text(X[0], .06, f"All together {r['total_w']} W with every lamp full on, about {r['wh_day']} Wh a day. Calculated by hand from the wanted light level; no light simulation was run.", size=10, color=INK); f.savefig(HERE / "a-lighting-plan.svg", facecolor=PAPER); plt.close(f)


if __name__ == "__main__": board(); light()
