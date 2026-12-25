# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Side view and tight-turn view of the chosen gooseneck. Run:  python sim/gooseneck/draw.py     writes gooseneck.png. CALCULATED from inputs.yaml; the truck is a plain outline."""
import math
import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon
from study import C, HERE, LO, W, H, turn, height
o = next(v for k, v in C["options"].items() if k.startswith("C ")); b = C["bed"]; ca, ro, wb = b["cab_to_axle"]["long"] / 1000, b["rear_overhang"] / 1000, C["trucks"]["heavy-duty, long bed"]["wheelbase"]; ah = b["pin_ahead"] / 1000
import json; r = json.loads((HERE / "results.json").read_text()); ax_ = next(x["axle_m"] for x in r["cases"] if x["option"].startswith("C ") and x["mass"] == "likely" and x["share"] == o["share"])
ink, soft, blue, orange, grey = "#191919", "#666666", "#257de0", "#f47230", "#d9d9d9"; plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "text.color": ink})
f, (p, q) = plt.subplots(2, 1, figsize=(13, 11), gridspec_kw=dict(height_ratios=[1, 1.15]))
A = ah                                                            # truck's rear axle behind the pin
p.plot([-6.2, 9], [0, 0], color=soft, lw=1); cab = A - ca
p.add_patch(Polygon([(A - wb - .95, .5), (A - wb - .95, 1.25), (cab - 2.0, 1.35), (cab - 1.45, 2.0), (cab, 2.0), (cab, .5)], fc=grey, ec=soft)); p.add_patch(Rectangle((cab + .03, .75), ca + ro - .03, b["tailgate"] / 1000 - b["sag"] / 1000 - .75, fc=grey, ec=soft))
for x in (A, A - wb): p.add_patch(Circle((x, .41), .41, fc="#8a8a8a", ec=ink))
for x in (ax_ - .45, ax_ + .45): p.add_patch(Circle((x, .37), .37, fc="#8a8a8a", ec=ink))
under = height()["neck_underside"] / 1000; roof = .70 + H + .147
p.add_patch(Polygon([(-o["nose"], under), (-o["nose"], roof), (o["neck"] + o["body"], roof), (o["neck"] + o["body"], .70), (o["neck"], .70), (o["neck"], under)], fc="#e8f1fc", ec=blue, lw=2)); p.add_patch(Rectangle((o["neck"], .45), o["body"], .25, fc="#fde6da", ec=orange)); p.plot([0, 0], [1.05, under], color=orange, lw=4); p.plot([-o["nose"] + .14, o["neck"]], [LO["floor"]] * 2, color=blue, lw=1.5); p.plot([o["neck"] + .14, o["neck"] + o["body"] - .14], [.837] * 2, color=blue, lw=1.5)
for x, y, t in ((1.0, 2.6, f"deck: {LO['inside_top'] - LO['floor']:.2f} m headroom\nfloor 1.90 m above the road"), (5.3, 2.2, "lower room: 5.68 m long, 2.44 m high\nfloor 0.84 m above the road")): p.text(x, y, t, ha="center", va="center")
p.annotate("", (-o["nose"], -.35), (o["neck"] + o["body"], -.35), arrowprops=dict(arrowstyle="<->", color=ink)); p.text(4, -.62, f"trailer {o['nose'] + o['neck'] + o['body']:.1f} m", ha="center"); p.annotate("", (0, -.85), (ax_, -.85), arrowprops=dict(arrowstyle="<->", color=soft)); p.text(ax_ / 2, -1.12, f"pin to axle centre {ax_:.2f} m", ha="center", color=soft)
p.set_title("Side view, on a rated heavy-duty truck with an 8 ft bed", loc="left", fontweight="bold")
t = turn(o, "long"); th = math.radians(90); R = np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]])
def body(x0, x1, w, **k): q.add_patch(Polygon((R @ np.array([(x0, -w), (x1, -w), (x1, w), (x0, w)]).T).T, **k))
q.add_patch(Rectangle((A - wb - .95, -b["width"] / 2000), wb + .95 - ca, b["width"] / 1000, fc=grey, ec=soft)); q.add_patch(Rectangle((cab + .03, -b["width"] / 2000), ca + ro - .03, b["width"] / 1000, fc="#efefef", ec=soft))
body(-o["nose"], o["neck"], W / 2, fc="#e8f1fc", ec=blue, lw=2, alpha=.75); body(o["neck"], o["neck"] + o["body"], W / 2, fc="#cfe2fa", ec=blue, lw=2, alpha=.75); q.plot(0, 0, "o", color=orange, ms=9)
q.annotate(f"{t['cab_gap']} mm between\ncab and house at the\ntightest angle", (cab + .05, .1), (-5.6, 2.0), arrowprops=dict(arrowstyle="->", color=ink)); q.annotate(f"{t['corner_gap']} mm between the truck's\ncorner and the lower front wall", (.9, 1.75), (2.0, 2.6), arrowprops=dict(arrowstyle="->", color=ink)); q.set_title("From above, a 90 degree turn", loc="left", fontweight="bold")
for x in (p, q): x.set_aspect("equal"); x.axis("off")
p.set_xlim(-6.4, 9); p.set_ylim(-1.3, 4); q.set_xlim(-6.4, 9); q.set_ylim(-1.4, 8.4)
f.text(.02, .01, "CALCULATED from assumed sizes. Concept only, not a safety approval.", color=soft, fontsize=8); f.savefig(HERE / "gooseneck.png", dpi=110, bbox_inches="tight", facecolor="white")
