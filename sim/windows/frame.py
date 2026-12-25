# SPDX-License-Identifier: GPL-3.0-or-later
"""Heat through our own window frame, with vacuum glass and with a thin triple pane, on the shell study's grid.
python sim/windows/frame.py          writes frame.csv, about 10 s"""
import csv, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent / "covers"), str(HERE.parent / "shell-joints")]
import frame_notch as F, joints as J  # noqa: E402

VACUUM = J.glazing; U_TRIPLE = .69; PANES = (3.2, 1.1, 6.4); GAP = 12.6
F.MAT["filled"] = GAP / 1e3 / ((1 / U_TRIPLE - .17 - sum(PANES) / 1e3) / 2)      # conductivity of each gap that gives the maker's U in the middle of the pane


def triple(x, y0, y1, order=None):
    b, p = [], x
    for i, t in enumerate(PANES):
        b.append((p, p + t, y0, y1, "glass")); p += t
        if i < 2: b += [(p, p + GAP, y0, y1, "filled"), (p, p + GAP, y0, y0 + 10, "spacer")]; p += GAP
    return b, p - x


def run(glass, opens, mesh):
    """Coldest inside surface, U of 70 mm of frame with all edge losses in it, heat balance."""
    J.glazing = triple if glass == "thin triple" else VACUUM; ug = U_TRIPLE if glass == "thin triple" else 1 / (.17 + 10.4e-3 + .2e-3 / F.MAT["vac"] + 12e-3 / F.MAT["gap"])
    try: r = J.solve(F.build(0, "vac out", opens), F.MAT, {J.IN: .13, J.OUT: .04}, {J.IN: J.T_IN, J.OUT: J.T_OUT}, *mesh, dim=2)
    finally: J.glazing = VACUUM
    wall = 1 / (.17 + (J.OD + J.ID) / 1e3 / F.MAT["grp"] + J.WC / 1e3 / F.MAT["xps"]); flow = r["air"][J.IN]["q"] / (J.T_IN - J.T_OUT)      # W/mK
    return float(r["air"][J.IN]["ts"].min()), (flow - .4 * wall - .39 * ug) / .07, ug, float(r["balance"])


if __name__ == "__main__":
    rows = [("glass", "window", "grid", "coldest inside surface C", "U of the frame with its edges", "U of the glass", "heat balance W")]
    for glass in ("vacuum and laminated", "thin triple"):
        for opens in ("", "three seals"):
            for grid, mesh in (("usual", J.MESH[2]), ("finer", J.FINER[2])):
                t, u, ug, b = run(glass, opens, mesh); rows.append((glass, "opens" if opens else "fixed", grid, f"{t:.1f}", f"{u:.2f}", f"{ug:.2f}", f"{abs(b):.3f}"))
    with open(HERE / "frame.csv", "w", newline="", encoding="utf-8") as f: csv.writer(f, lineterminator="\n").writerows(rows)
    for r in rows: print(*r, sep=" | ")
