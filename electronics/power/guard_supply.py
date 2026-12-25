# SPDX-License-Identifier: GPL-3.0-or-later
"""Draw what feeds each hard-wired protection and what happens when that feed is lost, from guard_supply.yaml.   python electronics/power/guard_supply.py"""
from pathlib import Path
import matplotlib; matplotlib.use("Agg"); matplotlib.rcParams["svg.hashsalt"] = "th01"; matplotlib.rcParams["svg.fonttype"] = "none"
import matplotlib.pyplot as plt, yaml
HERE = Path(__file__).resolve().parent; C = yaml.safe_load(open(HERE / "guard_supply.yaml", encoding="utf-8")); S = C["supplies"]; G = C["guards"]
COL = dict(zip(S, ("#b3261e", "#1b6e3c", "#1f4e9c", "#a86400", "#6a3d9a", "#4d4d4d", "#00798c", "#8c2d62", "#7a5c00"))); LET = dict(zip(S, "123456789")); G.sort(key=lambda g: list(S).index(g["from"][0])); H = 5.6; top = len(G) * H
fig, ax = plt.subplots(figsize=(24, 15)); ax.set_xlim(0, 240); ax.set_ylim(-3, top + 12); ax.axis("off")
ax.text(0, top + 10, "TH-01: what feeds each hard-wired protection, and what happens when that feed is lost", fontsize=17, weight="bold", va="center")
ax.text(0, top + 6.8, "Concept, not for construction. Rule: a relay coil takes its power from the same supply as the thing it cuts. A relay must be held in to let that thing run.", fontsize=11, va="center")
for x, t in ((0, "SUPPLY"), (48, "FED BY"), (62, "PROTECTION"), (117, "WHAT IT CUTS OR SOUNDS"), (172, "FEED LOST OR WIRE BROKEN")): ax.text(x, top + 2.6, t, fontsize=11, weight="bold", va="center")
ys = {k: top - (i + .5) * top / len(S) for i, k in enumerate(S)}
for k, y in ys.items(): ax.add_patch(plt.Rectangle((0, y - 5), 38, 10, fc="white", ec=COL[k], lw=2.5)); ax.text(1.2, y + 3.4, LET[k], fontsize=13, weight="bold", color=COL[k], va="center"); ax.text(20, y, S[k], ha="center", va="center", fontsize=9)
for i, g in enumerate(G):
    y = top - (i + .5) * H; c = COL[g["from"][0]]
    for n, k in enumerate(g["from"]): ax.add_patch(plt.Rectangle((48 + 6.2 * n, y - 2.45), 5.6, 4.9, fc=COL[k], ec="none")); ax.text(50.8 + 6.2 * n, y, LET[k], color="white", fontsize=12, weight="bold", ha="center", va="center")
    for x, w, t in ((61, 52, g["name"]), (116, 52, g["cuts"]), (171, 68, g["lost"])): ax.add_patch(plt.Rectangle((x, y - 2.45), w, 4.9, fc="#fdecea" if x == 171 and g.get("open") else "white", ec=c, lw=1.2)); ax.text(x + 1, y, t, fontsize=8.3, va="center", linespacing=1.15)
ax.text(171, -1.6, "Shaded: not solved, or people lose something they need. See reports/gate-3/guard-supply.md", fontsize=9, va="center")
for e in ("svg", "png"): fig.savefig(HERE / f"guard-supply.{e}", bbox_inches="tight", dpi=95, metadata={"Date": None} if e == "svg" else None)
unknown = [k for g in G for k in g["from"] if k not in S]; print("guard-supply.svg and .png written,", len(G), "protections"); assert not unknown, unknown
