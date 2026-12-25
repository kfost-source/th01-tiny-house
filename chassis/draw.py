# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Plan and side view of the chassis with the boxes it carries. Run:  python chassis/draw.py     writes chassis/chassis.png"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle as R, Patch
from chassis_model import F, HERE, K, exhaust, frame, gear, house
fr, ho, ge = frame(), house(), {**gear(K.v("layout", "axle_x")), "exhaust": exhaust()[0]}; fig, ax = plt.subplots(2, 1, figsize=(13, 8.4), gridspec_kw=dict(height_ratios=[2.5, 1.2]))
col = lambda k: "#e07a5f" if "tray" in k else "#cdb75a" if k == "backup heater" else "#c4c4c4" if not k.startswith("TH01") else "#5b6770" if "rail" in k else "#2f6f9f" if "leg" in k else "#8a99a5" if k[9:12] == "FRM" else "#222222"; box = {"exhaust": "#c9a400", "battery box": "#e07a5f", "treated greywater": "#5aa9e6", "waste tank": "#5aa9e6"}
for a, (u, v) in zip(ax, (("X", "Y"), ("X", "Z"))):
    for group, z in ((ho, 1), (ge, 2), (fr, 3)):
        for k, p in group.items():
            if k.startswith("wheel cover") or (k == "floor" and v == "Y"): continue
            b = p.bounding_box(); q = (getattr(b.min, u), getattr(b.min, v)); s = (getattr(b.size, u), getattr(b.size, v)); c = box.get(k, "#ead9bd" if k == "floor" else col(k)); t = "tyre" in k
            if "leg" in k and v == "Y":
                l, w = F["leg"], 89; g = 1 if "0012" in k else -1; (x0, x1), (y0, y1) = l["x"], l["y"]; a.add_patch(Polygon([(x0, g * y0), (x1, g * y1), (x1, g * (y1 - w)), (x0, g * max(y0 - w, 0))], fc=c, ec="#111", lw=.6, zorder=z)); continue
            a.add_patch(R(q, *s, fc="none" if t and v == "Y" else c, ec="#111", lw=.6, zorder=z, alpha=.9, hatch="..." if t else None))
            if k in box and k != "exhaust" and v == "Y": a.text(q[0] + s[0] / 2, q[1] + s[1] / 2, k, ha="center", va="center", fontsize=9, zorder=5)
    a.plot(0, 0 if v == "Y" else F["top"] - 200, "o", c="#b00020", ms=8, zorder=6); a.set_aspect("equal"); a.set_xlim(-200, 8700); a.set_xlabel("mm behind the hitch ball")
ax[0].add_patch(R((1800, -1210), 6700, 2420, fill=False, ec="#999", ls="--")); ax[0].set_ylim(1300, -1300); ax[0].set_title("From above, sun side at the top. Dashed: the house", loc="left"); ax[1].axhline(0, c="#444"); ax[1].set_ylim(-60, 900); ax[1].set_title("From the side", loc="left")
ax[1].legend(handles=[Patch(fc="#5b6770", label="main rails"), Patch(fc="#2f6f9f", label="tongue"), Patch(fc="#8a99a5", label="other frame parts"), Patch(fc="#e07a5f", label="battery"), Patch(fc="#5aa9e6", label="tanks"), Patch(fc="#ead9bd", label="floor"), Patch(fc="#c9a400", label="heater and exhaust"), Patch(fc="#222222", label="axles, hangers, web plates"), Patch(fc="#c4c4c4", label="heater fuel")], ncol=5, loc="upper center", bbox_to_anchor=(.5, -.35), frameon=False)
fig.text(.01, .01, "Concept only. Not reviewed by a trailer engineer.", fontsize=8, color="#555"); fig.tight_layout(); fig.savefig(HERE / "chassis.png", dpi=130, facecolor="white")
