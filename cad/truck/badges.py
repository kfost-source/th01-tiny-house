# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Name on tailgate and doors, in a plain typeface. Drawn only with --badges, and that build stays in _scratch: the name belongs to its maker, so it is in no published file until the owner of the project says so."""
from shapes_t import *
from skin import kept, lower


def parts():
    pl = Plane(origin=(1500, 0, 1035), x_dir=(0, 1, 0), z_dir=(1, 0, 0)); o = {}; A, B = kept("paint", lambda: lower(0)), kept("proud1", lambda: lower(2, 2))
    for i, c in enumerate("RIVIAN"): t = extrude(pl * Pos((i - 2.5) * 118, 0) * Text(c, 92, font="Arial", font_style=FontStyle.BOLD), -600); o[f"Letter {i + 1} on the tailgate"] = (one((t & B) - A), "SILVER", 0)
    return o
