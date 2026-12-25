# SPDX-License-Identifier: GPL-3.0-or-later
"""Drawing of the chosen screen, from covers.yaml. python sim/covers/draw.py [extra picture file]"""
import sys
import matplotlib; matplotlib.use("Agg"); matplotlib.rcParams.update({"svg.hashsalt": "th01", "font.size": 9, "svg.fonttype": "none", "font.family": "DejaVu Sans"})
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle as R
import covers as K

W, S, H = K.W, K.S, K.H; d = K.depth(); w = W["bed, sun"]; T = H["wall"]; F = H["frame_side"]; h = w["high"]; roll = K.roll_mm(w, S["edge_mm"][1])
WALL, FRAME, SASH, GLASS, FAB, ALU, CORD, DIM = "#d9d4c7", "#9aa79a", "#c3cdc0", "#a9d4ea", "#e0852f", "#555", "#b3261e", "#333"
fig = plt.figure(figsize=(16, 11.4)); a = fig.add_axes([0.03, 0.10, 0.36, 0.80]); b = fig.add_axes([0.42, 0.44, 0.56, 0.46]); c = fig.add_axes([0.42, 0.10, 0.56, 0.28])


def dim(x, p, q, text, off=(0, 0), **k): x.annotate("", p, q, arrowprops=dict(arrowstyle="<->", color=DIM, lw=.9)); x.text((p[0] + q[0]) / 2 + off[0], (p[1] + q[1]) / 2 + off[1], text, ha="center", va="center", color=DIM, fontsize=9, **k)
def note(x, at, to, text, ha="left"): x.annotate(text, at, to, ha=ha, va="center", fontsize=9, arrowprops=dict(arrowstyle="-", color="#888", lw=.8))


# ---- section: outdoors left. The middle of the window is cut out
cut = 330; top = cut; z0 = 0.0      # sill of the hole at 0, head of the hole at cut
for lo, hi in ((-90, 0), (cut, cut + 90)): a.add_patch(R((0, lo), T, hi - lo, fc=WALL, ec="#333")); 
for lo, sgn in ((0, 1), (cut, -1)):
    a.add_patch(R((d, min(lo, lo + sgn * 30)), H["frame_deep"], 30, fc=FRAME, ec="#333")); a.add_patch(R((d, min(lo + sgn * 36, lo + sgn * F)), H["frame_deep"], F - 36, fc=SASH, ec="#333"))
for x, t in ((d + 24, 6.2), (d + 42.2, 4.4)): a.add_patch(R((x, F - 18), t, cut - 2 * F + 36, fc=GLASS, ec="#336", lw=.8))
a.add_patch(R((d, cut - F), H["head_notch"], F, fc="#fff", ec="#333", lw=.8))      # notch for the roll
cy, cz = 3.5 + roll / 2, cut - 6 - roll / 2
a.add_patch(Circle((cy, cz), roll / 2, fc="#f6d3b0", ec=FAB, lw=1.4)); a.add_patch(Circle((cy, cz), S["tube"]["od"] / 2, fc="#eee", ec=ALU, lw=1.4)); xf = d - 4
a.plot([xf, xf], [cz, 88], color=FAB, lw=2.6); a.add_patch(R((xf - 6, 64), 12, 26, fc=ALU, ec="k"))
a.plot([1.5, 1.5, 18], [cut - 3, cut - F + 2, cut - F + 2], color=ALU, lw=2.4)
a.add_patch(R((d - 16, 27), 14, 34, fc="#fff", ec=CORD, lw=1.4)); a.add_patch(R((d - 2, 41), T - d + 8, 6, fc=ALU, ec="k", lw=.6)); a.add_patch(R((T + 7, 40), 8, 60, fc="#fff", ec="#333")); [a.add_patch(R((T, lo), 6, 28, fc="#777", ec="#333")) for lo in (16, cut - 44)]; a.add_patch(R((T, 118), 45, 26, fc="#f4c542", ec="#333"))
a.plot([2, 2], [cut + 20, 0], color="k", lw=1, ls="-.")
note(a, (2, cut + 15), (-150, cut + 50), "hinges at the SIDE, their\nline at the outer edge: sash\nswings out, screen and all"); note(a, (cy - 8, cz + 6), (-150, cut - 30), f"screen rolled up, {roll:.0f} mm,\nspring in the tube, no motor")
note(a, (1.5, cut - F + 12), (-150, cut - 90), "aluminium strip, 1 mm"); note(a, (xf, 170), (-150, 185), "white open-weave fabric,\nedges held in rails\non the sash"); note(a, (xf - 4, 78), (-150, 95), "bottom bar"); note(a, (d - 12, 42), (-150, 60), "reel for the tapes"); note(a, (40, 0), (-150, 25), "sill slopes outwards")
note(a, (d + 60, 200), (T + 70, 215), "glass"); note(a, (d + 50, 58), (T + 70, -22), "sash: everything\nis fixed to it"); note(a, (d + 40, 14), (T + 70, -70), "fixed frame; far side needs\na taper of 14 mm"); note(a, (T + 15, 80), (T + 70, 70), "flat folding crank; the reel\nand its tapes are outside"); note(a, (T + 45, 131), (T + 70, 140), "push bar: one push\nopens the window")
dim(a, (0, cut + 105), (T, cut + 105), f"wall {T}", (0, 9)); dim(a, (0, -105), (d, -105), f"{d} free", (0, -10)); dim(a, (d, -105), (T, -105), f"frame {H['frame_deep']}", (0, -10))
for z in (150, 158): a.plot([-8, T + 32], [z, z + 6], color="#fff", lw=5 if z == 150 else 0, zorder=5)
a.text(-150, cut + 118, "OUTDOORS", weight="bold"); a.text(T + 70, cut + 118, "ROOM", weight="bold"); a.set_xlim(-155, T + 175); a.set_ylim(-125, cut + 135); a.set_aspect("equal"); a.axis("off"); a.set_title("Cut through a bed window, screen down (middle left out)", loc="left", weight="bold")

# ---- one screen from outdoors
bw = w["wide"]; b.add_patch(R((-90, -90), bw + 180, h + 180, fc=WALL, ec="none")); b.add_patch(R((0, 0), bw, h, fc=FRAME, ec="#333")); b.add_patch(R((36, 36), bw - 72, h - 72, fc=SASH, ec="#333")); b.add_patch(R((F, F), bw - 2 * F, h - 2 * F, fc=GLASS, ec="#336"))
mid = 330; b.add_patch(R((64, mid), bw - 128, h - F - mid, fc="#f3b67c", ec=FAB, alpha=.85)); b.add_patch(R((36, h - F), bw - 72, F - 36, fc="#bbb", ec="#333")); b.add_patch(R((64, mid - 28), bw - 128, 28, fc=ALU, ec="k"))
for x in (36, bw - 66): b.add_patch(R((x, 64), 30, h - F - 64, fc="#ddd", ec="#333", lw=.8))
for x, s in ((74, 1), (bw - 74, -1)): b.plot([x, x, bw - 56], [mid - 28, 44 + 5 * s, 44 + 5 * s], color=CORD, lw=1.6); b.add_patch(Circle((x, 44), 7, fc="#fff", ec=CORD))
b.add_patch(Circle((bw - 56, 44), 18, fc="#fff", ec=CORD, lw=1.6)); b.add_patch(Circle((bw - 56, 44), 5, fc=CORD))
note(b, (bw - 45, 560), (bw + 130, 640), "side rails hold the\nfabric's edges"); note(b, (bw - 120, 500), (bw + 130, 500), "fabric"); note(b, (bw - 200, 44), (bw + 130, 130), "flat tape over small rollers"); note(b, (bw - 56, 44), (bw + 130, 10), "reel in the recess, turned\nby the crank in the room:\nit pulls the screen down,\nthe spring lifts it"); note(b, (bw - 200, h - 35), (bw + 130, h - 20), "roll behind its strip")
dim(b, (0, h + 115), (bw, h + 115), f"hole {bw}", (0, 28)); dim(b, (-115, 0), (-115, h), f"hole {h}", (-28, 0), rotation=90); b.set_xlim(-170, bw + 620); b.set_ylim(-110, h + 170); b.set_aspect("equal"); b.axis("off"); b.set_title("The same screen from outdoors, half down", loc="left", weight="bold")

# ---- all seven
x = 0
for k, q in W.items():
    c.add_patch(R((x, 0), q["wide"], q["high"], fc=GLASS, ec=CORD if q["escape"] else "#336", lw=2.4 if q["escape"] else 1)); c.add_patch(R((x, q["high"] - F), q["wide"], F, fc="#bbb", ec="#333", lw=.6)); c.add_patch(R((x + 20, q["high"] * .55), q["wide"] - 40, q["high"] * .45 - F, fc="#f3b67c", ec=FAB, lw=.8))
    c.text(x + q["wide"] / 2, -60, f"{k}\n{q['wide']:,} x {q['high']:,}\n{K.screen_kg(q):.1f} kg", ha="center", va="top", fontsize=9); x += q["wide"] + 330
c.set_xlim(-60, x - 250); c.set_ylim(-560, 1620); c.set_aspect("equal"); c.axis("off"); c.set_title(f"All seven to one scale, {K.total_kg():.0f} kg with the hardware of the ways out. Red edge: way out", loc="left", weight="bold")
fig.suptitle("TH-01 sun screens: one design, seven sizes", x=0.03, ha="left", fontsize=16, weight="bold"); fig.text(0.03, 0.035, "Concept, nothing built or tested. Sizes in mm. Hole sizes and the frame's place are ASSUMED; the shell and layout work must confirm them. Not for making parts.", fontsize=10, color="#b3261e")
fig.savefig(K.HERE / "screen.svg", metadata={"Date": None})
for f in sys.argv[1:]: fig.savefig(f, dpi=110)
