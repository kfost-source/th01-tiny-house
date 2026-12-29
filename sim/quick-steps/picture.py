# SPDX-License-Identifier: GPL-3.0-or-later
"""Side view of the turning flight in use, upright and lying, and the release of its gas springs, from turnover.yaml. Writes turnover.svg."""
import importlib.util
from pathlib import Path
import matplotlib; matplotlib.use("svg")
import matplotlib.pyplot as plt
HERE = Path(__file__).resolve().parent; sp = importlib.util.spec_from_file_location("t", HERE / "turnover.py"); E = importlib.util.module_from_spec(sp); sp.loader.exec_module(E); plt.rcParams.update({"svg.hashsalt": "th01", "font.size": 9})
import math


def flight(ax, d, a, color, alpha=1):
    t = lambda q: [E.turn(p, a) for p in q]
    for r in E.treads(d): q = t([r[0], r[1], r[3], r[2]]); ax.fill(*zip(*q), color=color, alpha=alpha, lw=0)
    b = E.beam(d); ax.fill(*zip(*t([b[0], b[1], b[3], b[2]])), color=color, alpha=.45 * alpha, lw=0); ax.fill(*zip(*t(E.T[d]["plate"]["outline"])), fc=color, ec="black", lw=.7, alpha=.7 * alpha)


def house(ax, d, low=-845):
    ax.fill([-1700, 0, 0, -1700], [0, 0, -145, -145], color="0.8"); ax.plot([-1700, 1000], [-845, -845], color="0.3") if low < -800 else None
    if d == "rear": b = E.T[d]["bar"]; ax.fill([b["along"][0], b["along"][1], b["along"][1], b["along"][0]], [b["z"][0], b["z"][0], b["z"][1], b["z"][1]], color="0.35"); ax.annotate("guard bar", (148, -300), (-330, -330), fontsize=8, arrowprops=dict(arrowstyle="-")) if low < -800 else None
    ax.plot(*E.PV, "ko", ms=4)


def spring(ax, d, a, free=False):
    f, an, r, a0, (lo, hi), *_ = E.springs(d); c = (E.PV[0] + r * math.cos(math.radians(a0 + a)), E.PV[1] + r * math.sin(math.radians(a0 + a))); L = math.dist(c, an); k = (c[0] - L * .45, c[1] - L * .3) if free else an      # unhooked: hangs from the flight, whatever its length
    ax.fill([an[0] - 20, an[0] + 20, an[0] + 20, an[0] - 20], [0, 0, an[1] + 12, an[1] + 12], color="0.45", alpha=.6); ax.plot([an[0], an[0] - 12], [an[1], 200], color="red", lw=2); ax.plot(an[0] - 12, 195, "o", mfc="none", color="red", ms=9)
    ax.plot([E.PV[0], c[0]], [E.PV[1], c[1]], color="black", lw=2.5); ax.plot([c[0], k[0]], [c[1], k[1]], color="tab:green" if free else "tab:red", lw=3); ax.plot(*k, "o", color="tab:green" if free else "tab:red"); return an, k


def main():
    fig, (a, b, c) = plt.subplots(1, 3, figsize=(15, 6.4), gridspec_kw=dict(width_ratios=[2.6, 1, 1]))
    house(a, "rear"); full = E.lying("rear")[0]
    for ang, col, al in ((0, "tab:blue", 1), (110, "0.55", .45), (full, "tab:orange", 1)): flight(a, "rear", ang, col, al)
    a.text(330, 40, "in use"); a.text(-120, 1290, "on its way"); a.text(-1450, 430, "lying, for the road"); a.text(-1650, -100, "floor"); a.text(-1650, -830, "ground"); a.set_title("Rear flight, seen from the side (mm)"); a.set_xlabel("out of the house, 0 at the wall's outer face")
    for ax, free in ((b, False), (c, True)):
        house(ax, "rear", 0); flight(ax, "rear", 60, "0.6", .5); an, k = spring(ax, "rear", 60, free)
        ax.annotate("red strap", (an[0] - 12, 240), (-590, 330), arrowprops=dict(arrowstyle="-"))
        ax.annotate("pin holds the spring's\neye on its post" if not free else "pin out: the spring\nhangs loose, at any length", an if not free else k, (-600, 1130), arrowprops=dict(arrowstyle="-"))
        ax.set_xlim(-620, 720); ax.set_ylim(-160, 1330); ax.set_title("Stuck: spring still holds" if not free else "Both red straps pulled")
    for ax in (a, b, c): ax.set_aspect("equal"); ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); fig.savefig(HERE / "turnover.svg", metadata={"Date": None}); fig.savefig(Path(__import__("tempfile").gettempdir()) / "turnover.png", dpi=80)


if __name__ == "__main__": main()
