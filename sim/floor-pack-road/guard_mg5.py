# SPDX-License-Identifier: GPL-3.0-or-later
"""Version 5 of the guard: cures for the sheet between two runners under a 30 mm stone, by hand. CALCULATED from the runs of version 4 (rerun/guard_mg3.txt, guard_mg4.txt, SIMULATED). The new runs, guard_mg5_run.py, decide.
  python sim/floor-pack-road/guard_mg5.py       prints and writes guard_mg5.txt
What the runs show: with each finer mesh the largest strain grows as the cells shrink, at a slot's edge so that strain times cell stays the same. Between two slots the cells' real sizes differ from their names, so there the product is only an estimate. The steel gives way in a band one cell wide, whatever the cell. That product is a slip in mm, and it belongs to the load.
Averaged over a fixed LENGTH the strain is slip / LENGTH, the same for every mesh. That is the measure from here on."""
from pathlib import Path
import numpy as np
from guard_mg import CHOSEN, HIGH, LONG, WELD, YIELD, weight
from guard_mg3 import V3

LENGTH, LIMIT = 2.5, .12          # mm over which the strain is averaged, for every sheet: the thickness of the thinnest; S700MC stretches 12% or more over 5.65 roots of its area (EN 10149-2, 3 mm and up)
SEEN = {"at a slot's edge": {"kN at 12%": 36.8, "slip": .12 * 7 / 3, "at 40 kN": {3.5: .102, 7 / 3: .159}}, "between two slots": {"kN at 12%": 43.9, "slip": .12 * 7 / 3, "at 40 kN": {3.5: .068, 7 / 3: .101}}}          # largest strain by cell, 2.5 mm sheet, finer runs
POWER = .77, 1.06          # the tear load grew with the sheet from 2 to 2.5 mm by these powers of its thickness (rerun/guard_mg3.txt: between slots and at a slot's edge)
WATCH = .08          # stricter mark, printed only: about what DNV-RP-C208's form gives for the strongest steels it covers
EDGE = "at a slot's edge"; SLOT = (14, 16.5, 50); CORNER = 2.          # corners rounded, radius; the runs keep them sharp, the harder case
V5 = V3 | dict(top=3., slot=SLOT); V5_4, V5_LIGHT = V5 | dict(top=4.), V5 | dict(t=2.)


def slips(place):
    """Slip in mm at 40 kN from each of the two fine meshes."""
    return [h * e for h, e in SEEN[place]["at 40 kN"].items()]


def tears(place, limit=LIMIT):
    """kN at which the mean strain over LENGTH reaches the limit in the 2.5 mm sheet: on the line through the finest run's two points."""
    s = SEEN[place]; a, b = (s["kN at 12%"], s["slip"]), (40., slips(place)[-1]); return a[0] + (LENGTH * limit - a[1]) * (b[0] - a[0]) / (b[1] - a[1])


def slots(w, corner=CORNER):
    """Open area of the slots, m2, with rounded corners."""
    sx, sy, every = w["slot"]; return (w["n"] - 1) * len(np.arange(65, 655, every)) * (sx * sy - (4 - np.pi) * corner ** 2) / 1e6


def cures():
    """name: (kg more than version 4, kN at a slot's edge from and to, kN between two slots from and to, verdict). From and to: the two POWERs of the thickness."""
    e, b = tears("at a slot's edge"), tears("between two slots"); base = weight(V3)[0]; gap, long = CHOSEN["pitch"] - CHOSEN["foot"], 618.; n = V3["n"] - 1; holes = n * 12
    by = lambda t: tuple(tuple(v * (t / 2.5) ** p for p in POWER) for v in (e, b)); same = ((e, e), (b, b)); steel = 7.85e-6
    return {
        "0. as in version 4, sheet 2.5": (0., *same, "FAIL at a slot's edge"),
        "1. top sheet 3 mm, runners stay 2.5": (weight(V5)[0] - base, *by(3.), "chosen"),
        "1b. the same with runners of 2 mm": (weight(V5_LIGHT)[0] - base, *by(3.), "lightest; a stone on a 2 mm runner comes close to the limit, so its own runs come first"),
        "2. top sheet 4 mm": (weight(V5_4)[0] - base, *by(4.), "held ready if 3 mm fails"),
        "3. a second strip 33 wide and 2.5 thick under the sheet in every gap": ((n * long * 33 - holes * 14 * 16) * 2.5 * steel, (2 * e, 2 * e), (2 * b, 2 * b), "strong, but heavier than 1 and 13 m of weld right where it tears"),
        "4. rim 5 wide and 2.5 thick round each slot": (holes * (24 * 26 - 14 * 16) * 2.5 * steel, (e * 1.5, 2 * e), (b, b), "light on paper, but 132 small rims with 13 m of weld right where the sheet strains most; nothing gained between two slots"),
        "5. slots only where no stone fits": (0., (b, b), (b, b), "every gap is open to a stone; the best it could give is the sheet without slots"),
        "6. runners 48 wide, gaps 28": (V3["n"] * 2 * 6 * 2.5 * long * steel, (e, e), (b, b), "keeps out a flat stone of 30, a point of 26 meets the same sheet"),
        "7. a bridge 34 x 20 x 4 under each slot": (holes * gap * 20 * 4 * steel, (b, b), (b, b), "the stone goes in beside it, heavier than 1")}


def shear(w, kN=40., d=30.):
    """Shear along the two webs beside the stone, N/mm2, as if the stone's two sides carried all, and its share of the strength beside a weld."""
    s = kN * 500 / (d * w.get("top", w["t"])); return s, s / (YIELD * WELD / 3 ** .5)


def table():
    out = ["largest strain times cell at 40 kN, mm: " + "; ".join(f"{p} " + " and ".join(f"{v:.3f}" for v in slips(p)) for p in SEEN) + "", f"mean over {LENGTH} mm reaches {100 * LIMIT:.0f}% in the 2.5 mm sheet at: " + ", ".join(f"{p} {tears(p):.1f} kN" for p in SEEN), "CURES, stone 30 mm, 40 kN asked: kg more, kN at a slot's edge, kN between two slots"]
    out += [f"  {n}: {kg:+.1f} kg; {a[0]:.0f} to {a[1]:.0f}; {b[0]:.0f} to {b[1]:.0f}; {v}" for n, (kg, a, b, v) in cures().items()]
    out.append(f"with {100 * WATCH:.0f}% instead of {100 * LIMIT:.0f}: the 2.5 mm sheet {tears(EDGE, WATCH):.0f} kN at a slot's edge, the 3 mm sheet " + " to ".join(f"{tears(EDGE, WATCH) * 1.2 ** p:.0f}" for p in POWER))
    out.append(f"slots: version 4 {slots(V3, 0):.4f} m2 with sharp corners, {slots(V3):.4f} with corners of {CORNER:g}; version 5 {slots(V5):.4f}")
    out.append("shear along the webs if two sides of 30 mm carry all of 40 kN: " + ", ".join(f"{n} {shear(w)[0]:.0f} N/mm2, {100 * shear(w)[1]:.0f}% of yield" for n, w in (("2.5 mm", V3), ("3 mm", V5)))); return "\n".join(out) + "\n"


if __name__ == "__main__": T = table(); Path(__file__).with_name("guard_mg5.txt").write_text(T, encoding="utf-8"); print(T)
