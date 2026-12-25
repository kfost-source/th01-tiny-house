# SPDX-License-Identifier: GPL-3.0-or-later
"""Drawing of the escape window we would build: cut through its far side, and the view from the room. python sim/windows/draw.py [extra picture file]"""
import sys
import matplotlib; matplotlib.use("Agg"); matplotlib.rcParams.update({"svg.hashsalt": "th01", "font.size": 10, "svg.fonttype": "none", "font.family": "DejaVu Sans"})
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as P, Rectangle as R
import windows as W, escape as X
F = W.C["frame"]["own frame"]; G = W.C["glass"]["triple laminated"]; t, D, fx, gp, lf, bite = (F[k] for k in ("wall", "deep", "fixed", "gap", "leaf", "bite")); FACE, WALL = X.E["face"], X.WALL; N = X.E["taper"]
fig = plt.figure(figsize=(15, 9.6)); a = fig.add_axes([.03, .09, .50, .80]); b = fig.add_axes([.56, .09, .42, .80])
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
for yy in (100, h / 2 - 20, h - 140): b.add_patch(R((w - f - 30, yy), 40, 40, fc="#333")); b.plot([x1 - 20, w - f - 10], [h / 2, yy + 20], color="#333", lw=1.5, ls="--"); _ = yy == h / 2 - 20 or b.add_patch(R((4, yy), 60, 40, fc="#999", ec="#333"))
b.add_patch(R((w - f - 34, h / 2 - 160), 48, 44, fc="#7b1fa2")); b.plot([-45, -45], [h / 2 - 150, h / 2 + 150], color="#e0852f", lw=7, solid_capstyle="round"); b.plot([60, 560], [h - 52, h - 52], color="#7b1fa2", lw=4)
note(b, (w / 2 + 130, h / 2 + 45), (w / 2 - 330, h / 2 + 200), "red flap, glows in the dark:\nlift it, then push the bar"); note(b, (w / 2 + 40, h / 2 - 30), (w / 2 - 330, h / 2 - 150), "push bar, frees the three\nlatches and the catch"); note(b, (w - 45, 120), (w - 330, -75), "three latches, two of them\nmust be enough"); note(b, (w - 30, h / 2 - 140), (w + 45, h / 2 - 190), "catch: holds\nthe window at\nup to 100 mm\nif a latch lets\ngo by itself")
note(b, (-45, h / 2 - 150), (-150, -75), "grab handle on the wall"); note(b, (300, h - 52), (120, h + 85), "gas spring"); note(b, (34, 140), (60, -150), "hinges"); note(b, (w - 45, h - 140), (w - 330, h + 85), "lock for the road, outside, red;\nno ladder can hang while it is on")
dim(b, (0, -215), (w, -215), f"hole {w}", (0, -28)); dim(b, (-190, 0), (-190, h), f"{h}", (-45, 0)); b.set_xlim(-270, w + 260); b.set_ylim(-270, h + 140); b.set_aspect("equal"); b.axis("off"); b.set_title("Bed window from the room", loc="left", weight="bold")
q = W.PICK["bed, sun"]; fig.suptitle(f"TH-01: escape window in our own frame, about {sum(W.kg(q)):.0f} kg, way out {W.way(q)[0]:.0f} x {W.way(q)[1]:.0f} mm", x=.03, ha="left", fontsize=16, weight="bold"); fig.text(.03, .025, "Concept, nothing built or tried. Sizes in mm. Hole size is ASSUMED. Catch, flap and lock are asked for by the bed fire study and not worked out. Not for making parts.", color="#b3261e")
fig.savefig(W.HERE / "escape-window.svg", metadata={"Date": None})
for f in sys.argv[1:]: fig.savefig(f, dpi=110)
