# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""One picture of all models from the same camera: Blender as the solid image, the FreeCAD edges and the corners read from STEP (and Onshape, when there) on top."""
import json
import numpy as np


def draw(W, out, legs):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    c = json.loads((W / "camera.json").read_text()); R = np.array([c["right"], c["up"]]); mid = np.array(c["mid"]); h = c["span"] / 2; to = lambda q: (np.asarray(q, float) - mid) @ R.T
    fig, ax = plt.subplots(figsize=(8, 8)); ax.imshow(plt.imread(W / "blender_view.png"), extent=(-h, h, -h, h), interpolation="nearest"); first = True
    for lines in json.loads((W / "edges_fc.json").read_text()).values():
        for e in lines: q = to(e); ax.plot(q[:, 0], q[:, 1], color="#c2410c", lw=.6, label="FreeCAD edges" if first else None); first = False
    for (n, leg), s in zip(legs.items(), (dict(marker="o", s=22, edgecolors="#1d4ed8"), dict(marker="s", s=40, edgecolors="#15803d"))):
        v = [x for r in leg["parts"] for x in r["corners"] + r["centers"]]; q = to(v); ax.scatter(q[:, 0], q[:, 1], facecolors="none", linewidths=.7, label=f"{n} corners and hole centers", **s)
    ax.set_aspect("equal"); ax.axis("off"); ax.legend(loc="lower left", fontsize=8, frameon=True); ax.set_title("Test parts, not the house. Solid image: Blender", fontsize=9) if "test" in str(W) else None
    fig.savefig(out, dpi=150, bbox_inches="tight"); plt.close(fig)
