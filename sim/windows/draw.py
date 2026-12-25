# SPDX-License-Identifier: GPL-3.0-or-later
"""Drawing of the escape window we would build: cut through its far side, the view from the room, and the rear glass door with a cut through its upright. python sim/windows/draw.py [extra picture file]"""
import sys
import matplotlib; matplotlib.use("Agg"); matplotlib.rcParams.update({"svg.hashsalt": "th01", "font.size": 10, "svg.fonttype": "none", "font.family": "DejaVu Sans"})
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as P, Rectangle as R
import windows as W, escape as X
F = W.C["frame"]["own frame"]; G = W.C["glass"]["triple laminated"]; t, D, fx, gp, lf, bite = (F[k] for k in ("wall", "deep", "fixed", "gap", "leaf", "bite")); FACE, WALL = X.E["face"], X.WALL; N = X.E["taper"]
fig = plt.figure(figsize=(21, 9.6)); a = fig.add_axes([.02, .09, .36, .80]); b = fig.add_axes([.39, .09, .33, .80]); c = fig.add_axes([.73, .07, .15, .82]); d = fig.add_axes([.885, .25, .11, .45])
def note(x, at, to, text, **k): x.annotate(text, at, to, va="center", arrowprops=dict(arrowstyle="-", color="#888", lw=.8), **k)
def dim(x, p, q, text, off=(0, 0), **k): x.annotate("", p, q, arrowprops=dict(arrowstyle="<->", color="#333", lw=.9)); x.text((p[0] + q[0]) / 2 + off[0], (p[1] + q[1]) / 2 + off[1], text, ha="center", va="center", **k)
def bar(poly, inner): a.add_patch(P(poly, fc="#7d9a7d", ec="#333")); a.add_patch(P(inner, fc="#efe6c8", ec="none"))

# ---- cut from above through the far side: x to the right into the wall, y up is outdoors, 0 = outer face of the wall
a.add_patch(R((0, -WALL), 70, WALL, fc="#efe6c8", ec="#333")); a.add_patch(R((0, -1.2), 70, 1.2, fc="#7d9a7d")); a.add_patch(R((0, -WALL), 70, .8, fc="#7d9a7d"))
y0, y1 = -FACE - D, -FACE; k = N * t / D
bar([(-fx, y0), (0, y0), (0, y1), (-fx + N, y1)], [(-fx + t, y0 + t), (-t, y0 + t), (-t, y1 - t), (-fx + N + t, y1 - t)])
e = -fx - gp; bar([(e - lf, y0), (e, y0), (e + N, y1), (e - lf, y1)], [(e - lf + bite, y0 + t), (e - t, y0 + t), (e + N - t, y1 - t), (e - lf + bite, y1 - t)])
y = y1 - 14; edge = e - lf + bite; pack = [G["outer"][0], 12.6, G["thin"], 12.6, sum(G["inner"])]; a.add_patch(R((edge - 1, y - sum(pack) - 3), 4, sum(pack) + 6, fc="#444")); a.add_patch(R((-190, y - sum(pack)), 190 + edge - 1, sum(pack), fc="#f4fafc", ec="none"))
for i, w in enumerate(pack):
    a.add_patch(R((-190, y - w), 190 + edge - 1, w, fc="#6fb3d6", ec="#246") if i % 2 == 0 else R((edge - 11, y - w), 10, w, fc="#888", ec="none")); y -= w
S = X.E["stop"]; a.add_patch(R((-fx - S["over"], y0 - S["thick"] - 8), S["over"] + fx, S["thick"], fc="#7d9a7d", ec="#333")); a.add_patch(R((-fx, y0 - 8), fx, 8, fc="#7d9a7d", ec="#333"))
for q in ((-fx - 7, y0 - 4), (-fx - gp / 2 + 2, y0 + 30), (-fx - gp / 2 + 7, y1 - 14)): a.add_patch(matplotlib.patches.Circle(q, 3.8, fc="#fff", ec="#b3261e", lw=2))
note(a, (-fx - 7, y0 - 4), (-150, y0 - 32), "three hollow rubber seals"); note(a, (-fx + 12, -70), (18, -118), "fixed frame"); note(a, (e - 8, -60), (-120, 14), "leaf: strips of 3.2 mm glass-fibre\nsheet glued round foam")
note(a, (-150, -FACE - 16), (-185, 22), "3.2 mm tempered"); note(a, (-165, -FACE - 14 - 17), (-190, y0 - 12), "1.1 mm thin pane, and inside\n2 x 3.2 mm tempered, glued"); a.text(-188, 40, "OUTDOORS", weight="bold"); a.text(-188, -WALL - 12, "ROOM", weight="bold"); a.text(35, -65, "wall", ha="center")
dim(a, (62, 0), (62, y1), f"{FACE}", (-7, 0)); dim(a, (-fx, y0 - 24), (0, y0 - 24), f"{fx}", (0, -5)); dim(a, (e - lf, y0 - 24), (e, y0 - 24), f"{lf}", (0, -5)); dim(a, (-100, y0), (-100, y1), f"{D}", (-7, 0)); a.set_xlim(-195, 75); a.set_ylim(-WALL - 18, 46); a.set_aspect("equal"); a.axis("off"); a.set_title("Cut through the side that opens, seen from above", loc="left", weight="bold")

# ---- from the room
w, h = W.HOLE["bed, sun"]; f = fx + gp; b.add_patch(R((0, 0), w, h, fc="#7d9a7d", ec="#333")); b.add_patch(R((f, f), w - 2 * f, h - 2 * f, fc="#a9bda9", ec="#333")); s = F["sight"][0]; b.add_patch(R((s, s), w - 2 * s, h - 2 * s, fc="#cfe6f1", ec="#246")); B = X.E["bar"]
x0, x1 = w / 2, w - B["far_end"]; b.add_patch(R((x0, h / 2 - 45), x1 - x0, 90, fc="#f4c542", ec="#333")); b.add_patch(R((x0, h / 2 - 5), x1 - x0, 62, fc="none", ec="#b3261e", lw=2, hatch="//")); 
for yy in (100, h / 2 - 20, h - 150): b.add_patch(R((w - f - 30, yy), 40, 40, fc="#333")); b.plot([x1 - 20, w - f - 10], [h / 2, yy + 20], color="#333", lw=1.5, ls="--"); _ = b.add_patch(R((w - f - 42, yy + 10), 12, 20, fc="#b3261e", ec="none")); b.add_patch(R((4, yy), 60, 40, fc="#999", ec="#333"))
b.plot([-45, -45], [100, 500], color="#e0852f", lw=7, solid_capstyle="round"); b.plot([60, 560], [h - 52, h - 52], color="#7b1fa2", lw=4)
b.plot([w + 59, w + 59], [-20, h + 60], color="#246", lw=4, ls=(0, (2, 1)))
for xx in (w - 391, w + 59): b.add_patch(R((xx - 40, -250), 80, 120, fc="none", ec="#246", lw=1.6, ls="--"))
note(b, (w / 2 + 10, h / 2 + 45), (w / 2 - 370, h / 2 + 60), "red flap, glows in the\ndark. Down, it blocks\nthe bar: lift, then push"); note(b, (w / 2 + 40, h / 2 - 30), (w / 2 - 330, h / 2 - 150), "push bar, one cable\nto each latch"); b.plot([w - f - 44] * 2, [110, h - 130], color="#b3261e", lw=2.5); b.add_patch(R((w / 2 + 130, h / 2 + 115), 150, 50, fc="none", ec="#b3261e", lw=2, hatch="//")); b.plot([w / 2 + 145, w - f - 44], [h / 2 + 140] * 2, color="#b3261e", lw=5); note(b, (w / 2 + 150, h / 2 + 140), (w / 2 - 370, h - 160), "red loop under its own cover:\nfrees all three latches if\none jams. Pinned for driving")
note(b, (-45, 180), (-250, -60), "grab bar on the wall,\none each side"); note(b, (300, h - 52), (120, h + 85), "gas spring"); note(b, (34, 105), (60, -110), "three hinges, at the\nfront edge"); note(b, (w + 59, h + 40), (w - 420, h + 85), "outside: post on the wall, to hold on to"); note(b, (w - 420, -235), (w - 700, -205), "outside: plates of\nthe ladder")
dim(b, (0, -300), (w, -300), f"hole {w}", (0, -28)); dim(b, (-190, 0), (-190, h), f"{h}", (-45, 0)); b.set_xlim(-270, w + 130); b.set_ylim(-350, h + 140); b.set_aspect("equal"); b.axis("off"); b.set_title("Bed window from the room", loc="left", weight="bold")

# ---- rear door from the room, and a cut through its upright
door = W.PICK["rear door"]; w, h = W.HOLE["rear door"]; c.add_patch(R((0, 0), w, h, fc="#7d9a7d", ec="#333")); c.add_patch(R((f, f), w - 2 * f, h - 2 * f, fc="#a9bda9", ec="#333")); c.add_patch(R((s, s), w - 2 * s, h - 2 * s, fc="#cfe6f1", ec="#246")); c.add_patch(R((s, 960), w - 2 * s, 60, fc="#f4c542", ec="#333")); c.add_patch(R((s, 985), w - 2 * s, 50, fc="none", ec="#b3261e", lw=2, hatch="//"))
for xx in (f + 7, w - f - 27): c.add_patch(R((xx, f), 20, h - 2 * f, fc="#c0504d", ec="none"))
for yy in (110, h / 2 - 20, h - 150): c.add_patch(R((w - f - 30, yy), 40, 40, fc="#333")); c.plot([w - s - 20, w - f - 10], [990, yy + 20], color="#333", lw=1.5, ls="--"); c.add_patch(R((4, yy), 60, 40, fc="#999", ec="#333"))
note(c, (w / 2, 990), (120, 1230), "push bar with flap,\nthree cables"); note(c, (w - f - 17, 600), (170, 500), "carbon strips\nin both uprights,\nfull height"); note(c, (w - f - 10, 130), (170, 250), "three latches,\nthree hinges"); dim(c, (0, -60), (w, -60), f"hole {w}", (0, -45)); dim(c, (-60, 0), (-60, h), f"{h:,}", (-55, 0), rotation=90); c.set_xlim(-170, w + 20); c.set_ylim(-130, h + 20); c.set_aspect("equal"); c.axis("off"); c.set_title("Rear glass door from the room", loc="left", weight="bold")
K = W.C["upright"]["strips"]; d.add_patch(P([(0, 0), (lf, 0), (lf + N, D), (0, D)], fc="#7d9a7d", ec="#333")); d.add_patch(P([(bite + t, t), (lf - t, t), (lf + N - t, D - t), (bite + t, D - t)], fc="#efe6c8", ec="none")); d.add_patch(R((t, t), bite, D - 14 - 36.7 - t - 3, fc="#efe6c8", ec="none")); thick = sum(G["outer"]) + G["gap"] + G["thin"] + W.C["glass"]["triple tempered"]["inner"][0]; d.add_patch(R((-6, D - 14 - thick - 1), bite + 6, thick + 2, fc="#f4fafc", ec="#246"))
for x, y in ((bite + t + .4, D - t - K["out"][1]), (t, t)): d.add_patch(R((x, y), *K["in"], fc="#333", ec="#c0504d"))
note(d, (bite + t + 6, D - t - 4), (lf + 20, D + 2), f"carbon strip\n{K['out'][0]} x {K['out'][1]} mm"); note(d, (t + 6, t + 3), (lf + 20, 4), "the same,\nscrews go\nbeside it"); d.text(-6, D + 8, "outdoors"); d.text(-6, -12, "room"); d.text(-4, D - 34, "glass", fontsize=8); d.set_xlim(-8, 100); d.set_ylim(-18, D + 18); d.set_aspect("equal"); d.axis("off"); d.set_title("Its upright, cut", loc="left", weight="bold")
q = W.PICK["bed, sun"]; fig.suptitle(f"TH-01: escape window in our own frame, about {sum(W.kg(q)):.0f} kg, way out {W.way(q)[0]:.0f} x {W.way(q)[1]:.0f} mm, and rear glass door, about {sum(W.kg(door)):.0f} kg", x=.03, ha="left", fontsize=16, weight="bold"); fig.text(.03, .025, "Concept, nothing built or tried. Sizes in mm. Hole sizes are ASSUMED. Places of latches, hinges, cables and ladder parts are sketched. Not for making parts.", color="#b3261e")
fig.savefig(W.HERE / "escape-window.svg", metadata={"Date": None})
for f in sys.argv[1:]: fig.savefig(f, dpi=110)
