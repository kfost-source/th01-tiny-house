# SPDX-License-Identifier: GPL-3.0-or-later
"""Second look at the bed ladder's plate, 240 x 250 x 5 mm: its lower bolt in an endless row where every bolt pulls the same (the older, careful sum), alone, and with the neighbour as it really is; skins of 18 and 11 GPa. SIMULATED with CalculiX (edge.py), neighbours added by share.
Run: python sim/fixings/bed_piece.py"""
import edge as E
import fixing as F
ASKED, NEXT, UP = 2.4, 1.1, 1.2          # kN: harder lower bolt; the other bolt of the same pivot, ASSUMED from 3.5 kN for both; load along the wall, away from the hole or toward it

if __name__ == "__main__":
    for skin in (18000., 11000.):
        E.SKIN = skin
        for al in (UP / ASKED, -UP / ASKED):
            use = [ASKED * 2 * E.run(160, 240, 250, 5, s=s, web=5., along=al)["both"] for s in (250, None)]; real = use[1] + (use[0] - use[1]) / 2 * NEXT / ASKED
            print(f"skin {skin / 1000:.0f} GPa, {UP} kN {'away from' if al > 0 else 'toward'} the hole with {ASKED} out: share of the allowed pull {use[0]:.2f} in an endless row, {use[1]:.2f} alone, {real:.2f} with one neighbour at {NEXT} kN", flush=True)
