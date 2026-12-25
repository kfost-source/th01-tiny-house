# SPDX-License-Identifier: GPL-3.0-or-later
"""How finely do 10, 5 and 2.5 cm cells see the fires of the first simulations? D* / cell, HAND SUM, written before any result was seen.
  python3 sim/fire/fds_cells.py        writes fds_cells.txt here. About 4 cells is coarse and 16 fine (from memory of the US regulator's fire model study, NUREG-1824, UNREAD)"""
from pathlib import Path

HERE = Path(__file__).resolve().parent; CELLS = (.10, .05, .025)
BED = {"bed fire, cases 1 and 2": (.00293, 23), "bed fire, hard start": (.0117, 17)}      # kW/s2; alarm in s after ignition, fds_forecast.txt
MODEL = {"bed space": (2.45, 2.146, 1.377), "piece of the lower room behind the door": (.6, 2.146, 1.377)}      # m; bed space from bed-fire.md, the piece ASSUMED


def width(kw): return (kw / (1.2 * 1.005 * 293 * 9.81 ** .5)) ** .4      # D* in m, air at 20 C


def report():
    o = ["Fire's characteristic width D* over the cell size. CALCULATED. Written by sim/fire/fds_cells.py.", "  fire | kW | D*, m | cells at 10 / 5 / 2.5 cm"]
    rows = [(f"{k}, {s} s after the alarm", g * (a + s) ** 2) for k, (g, a) in BED.items() for s in (0, 28, 42, 58)] + [("pan or oil fire on the hob", 300.)]
    o += [f"  {k} | {q:.0f} | {width(q):.2f} | " + " / ".join(f"{width(q) / c:.1f}" for c in CELLS) for k, q in rows]
    v = sum(a * b * c for a, b, c in MODEL.values()); o += [f"  small model, {v:.1f} m3 | cells at 10 / 5 / 2.5 cm | " + " / ".join(f"{v / c ** 3:,.0f}" for c in CELLS)]
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    text = report(); (HERE / "fds_cells.txt").write_text(text, encoding="utf-8", newline="\n"); print(text)
