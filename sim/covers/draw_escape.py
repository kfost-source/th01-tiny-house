# SPDX-License-Identifier: GPL-3.0-or-later
"""Drawing of a way out that opens with its screen, and of the side rail, from covers.yaml. python sim/covers/draw_escape.py [extra picture file]"""
import sys
import matplotlib; matplotlib.use("Agg"); matplotlib.rcParams.update({"svg.hashsalt": "th01", "font.size": 10, "svg.fonttype": "none", "font.family": "DejaVu Sans"})
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as P, Rectangle as R
import covers as K, escape as X

W = K.W["bath"]; T = K.H["wall"]; D = K.depth(); wide, high = W["wide"], W["high"]; FC = {"sash": "#a9d4ea", "roll in its notch": "#f3b67c", "screen, roll and rails": "#f3b67c", "hinge arm": "#555", "push bar and ribs": "#f4c542"}; TO = X.E["open_to"]; SP = X.E["spring"]
fig = plt.figure(figsize=(15, 11)); a = fig.add_axes([.03, .43, .60, .48]); b = fig.add_axes([.66, .43, .32, .48]); c = fig.add_axes([.03, .06, .94, .32])
def note(x, at, to, text, **k): x.annotate(text, at, to, va="center", arrowprops=dict(arrowstyle="-", color="#888", lw=.8), **k)
def dim(x, p, q, text, off=(0, 0), **k): x.annotate("", p, q, arrowprops=dict(arrowstyle="<->", color="#333", lw=.9)); x.text((p[0] + q[0]) / 2 + off[0], (p[1] + q[1]) / 2 + off[1], text, ha="center", va="center", **k)

# ---- from above: shut and open at 90 degrees
still, turns = X.parts(wide)
for k, q in still.items(): a.add_patch(P(q, fc="#d9d4c7" if "wall" in k else "#777" if "seal" in k else "#9aa79a", ec="#333"))
for deg, al in ((0, .35), (30, .25), (TO, 1)):
    for k, q in turns.items(): a.add_patch(P(X.turned(q, deg), fc=FC[k], ec="#333", alpha=al, ls="-" if deg == TO else "--"))
a.plot(X.E["pin"]["x"], X.E["pin"]["y"], "ko", ms=6); cx, cy = X.clear(W); x1 = wide - K.H["fixed_side"] - X.E["stop"]["over"]; q = X.turned([SP["sash"]], TO)[0]
a.plot([SP["frame"][0], q[0]], [SP["frame"][1], q[1]], color="#7b1fa2", lw=3); note(a, (SP["frame"][0] * .7 + q[0] * .3, SP["frame"][1] * .7 + q[1] * .3), (240, 130), "gas spring at the head\npushes the window open")
dim(a, (x1 - cx, -T - 75), (x1, -T - 75), f"way out {cx:.0f} x {cy:,}", (0, -18)); dim(a, (0, -T - 125), (wide, -T - 125), f"hole {wide}", (0, -18))
note(a, (2, 0), (-400, 190), "hinge pin at the wall's\nouter edge"); note(a, (-60, 420), (-400, 420), "screen, up or down,\nturns with the window"); note(a, (60, 330), (240, 480), "glass"); note(a, (110, 420), (260, 330), "push bar, far half only"); note(a, (wide - 24, -90), (wide + 60, -T - 95), "far side opens outwards\nby 14 mm, or it jams")
a.text(-400, 640, "OUTDOORS", weight="bold"); a.text(-400, -T - 60, "ROOM", weight="bold"); a.set_xlim(-410, wide + 300); a.set_ylim(-T - 160, 660); a.set_aspect("equal"); a.axis("off"); a.set_title(f"Bath window from above: shut, 30° and {TO}° open", loc="left", weight="bold")

# ---- side rail, enlarged
r = K.C["rail"]; co, sp, tp = r["cover"], r["spacer"], r["tape"]["mm"]; h = sp["high"]; w = co["wide"]
b.add_patch(R((-6, -4), w + 26, 4, fc="#c3cdc0", ec="#333")); b.add_patch(R((0, 0), sp["wide"], h, fc="#bbb", ec="#333")); b.add_patch(R((0, h), w, co["thick"], fc="#999", ec="#333")); b.add_patch(R((w - 2, h - co["lip"]), 2, co["lip"], fc="#999", ec="#333"))
for y in (0, h - tp): b.add_patch(R((sp["wide"], y), w - sp["wide"] - 2, tp, fc="#2f7fb5", ec="none"))
b.add_patch(R((w - 9, tp + .25), 5, 2.0, fc="#e0852f", ec="#333")); b.plot([w - 5, w + 19], [tp + .5, tp + .5], color="#e0852f", lw=3); b.add_patch(R((3.4, -4), 3.2, h + co["thick"] + 4, fc="#555", ec="k"))
note(b, (15, h + 1), (4, 14.5), f"angle 30 x 15 x 2, short leg\ncut to a lip of {co['lip']}"); note(b, (2, 2), (-7, -8.5), f"flat bar {sp['wide']} x {h:.0f}"); note(b, (5, h + 2), (-6, 10.5), "M4 screw every 150"); note(b, (w - 6, 2), (6, -8.5), "half zip,\nup to 2.0"); note(b, (22, .2), (17, -11), "slippery tape 0.5"); note(b, (w + 12, tp + .6), (w + 4, 10), "fabric; the\nwind pulls it\nthis way")
b.annotate("", (w + 19, 5), (w + 8, 5), arrowprops=dict(arrowstyle="->", color="#b3261e", lw=2)); b.set_xlim(-8, w + 22); b.set_ylim(-14, 17); b.set_aspect("equal"); b.axis("off"); b.set_title(f"Side rail, {K.rail()['kg_m']:.2f} kg per metre, {K.rail()['high']:.0f} mm high", loc="left", weight="bold")

# ---- inside view of the opened ways: clear sizes against the oval of SYS-011
x = 0
for k, q in X.OUT.items():
    cx, cy = X.clear(q); f = K.H["fixed_side"] + X.E["stop"]["over"]
    c.add_patch(R((x, 0), q["wide"], q["high"], fc="#fff", ec="#333", lw=1.4)); c.add_patch(R((x + f, f), q["wide"] - 2 * f - cx, cy, fc="#a9d4ea", ec="#333")); c.add_patch(R((x + q["wide"] - f - cx, f), cx, cy, fc="#e3f1dc", ec="#2f7d32"))
    lie = cx > 610; ow, oh = (610, 432) if lie else (432, 610); c.add_patch(matplotlib.patches.Ellipse((x + q["wide"] - f - cx / 2, f + cy / 2), ow, oh, fill=False, ec="#b3261e", lw=1.6))
    c.text(x + q["wide"] / 2, -40, f"{k}\nway {cx:.0f} x {cy:,}", ha="center", va="top"); x += q["wide"] + 420
c.text(x - 300, 700, "Seen from the room, window open at 100°.\nGreen: way out. Blue: the open window,\nat the rear also the machine's wall.\nRed: the oval of 610 x 432 mm\nthat must pass (SYS-011).", va="center"); c.set_xlim(-40, x + 900); c.set_ylim(-260, 1230); c.set_aspect("equal"); c.axis("off"); c.set_title("The four ways out to one scale", loc="left", weight="bold")
fig.suptitle("TH-01: a window that opens after one push, screen and all", x=.03, ha="left", fontsize=16, weight="bold"); fig.text(.03, .02, "Concept, nothing built or tried. Sizes in mm. Hole sizes are ASSUMED. Not for making parts.", color="#b3261e")
fig.savefig(K.HERE / "escape.svg", metadata={"Date": None})
for f in sys.argv[1:]: fig.savefig(f, dpi=110)
