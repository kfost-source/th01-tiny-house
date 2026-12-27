# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""How cold does the inside get behind wiring's saddle for the roof leads (reports/gate-3/wiring-plans.md, "Over the roof's edge")? Section through wall and roof with the corner cut round, the channel and the box in the wall, taken as if they ran the whole length of the wall: harder than the real cut of 47 to 60 mm. Air in cut, channel and box counted as outdoor air. SIMULATED.
Run: python sim/shell-joints/roof_leads_heat.py"""
import sys
from pathlib import Path
import numpy as np
sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[2] / "electronics/power")]
import joints as J                          # noqa: E402
import roof_edge as E                       # noqa: E402
from heat import IN, OUT, solve             # noqa: E402

ROOF_TOP = 2562


def section(cut=True, fill=0., box=True):
    """Drawn upside down as in joints.py: roof at the bottom, outdoors at the left. fill: foam put back behind the box, mm."""
    b, mark = J.wall_roof("chosen"); s = E.saddle(**E.FINE); (a, c), ri, ch = s["centre"], E.FINE["ri"], s["channel"]; q = E.wall_box(**E.FINE); r = ri - E.SKIN
    if cut:
        n = 14
        for i in range(n):                  # everything outside the arc round (a, c) is outdoors, in steps; saddle's skin of 2 behind it
            y0, y1 = c * i / n, c * (i + 1) / n; ym = (y0 + y1) / 2; xx = a - np.sqrt(max(r ** 2 - (c - ym) ** 2, 0)) if c - ym < r else a; b += [(-J.AIR, xx + E.SKIN, y0, y1, "grp"), (-J.AIR, xx, y0, y1, OUT)]
        top, low = ROOF_TOP - 2443, ROOF_TOP - 2344; b += [(-J.AIR, ch, c, top, "grp"), (-J.AIR, ch - E.SKIN, c, top, OUT)]
        if box: b += [(-J.AIR, q["deep"] - fill, top - E.SKIN, low + E.SKIN, "grp"), (-J.AIR, q["deep"] - E.SKIN - fill, top, low, OUT)]
    return b, mark


def inside(rs_in, t_out=J.T_OUT, **k):
    b, _ = section(**k); r = solve(b, J.K, {IN: rs_in, OUT: .04}, {IN: J.T_IN, OUT: t_out}, 6, 1.0); o = r["air"][IN]; i = o["ts"].argmin(); return o["ts"][i], o["pos"][i][:2].round(), o["q"]


if __name__ == "__main__":
    print(f"room {J.T_IN} C, {J.RH:.0%}: dew point {J.dew(J.T_IN, J.RH):.1f} C; garden air {J.dew(*J.GARDEN):.1f}")
    for n, k in {"corner as it is": dict(cut=False), "corner cut round, channel, no box": dict(box=False), "with the box, 69 deep": {}, "with a box 55 deep": dict(fill=14.)}.items():
        for w, rs in (("still corner", .25), ("behind things in the bay", .50)): t, p, q = inside(rs, **k); print(f"{n}, {w}: coldest inside {t:.1f} C at {p[0]:.0f} from the wall's outside, {p[1]:.0f} under the roof's top; {q:.1f} W for each metre of wall")
