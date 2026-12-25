# SPDX-License-Identifier: GPL-3.0-or-later
"""The open bay round one half of the floor battery: grating or plate below it, and what a fire from below does to a bare battery. HAND SUM.
  python3 sim/fire/under_floor.py      writes under_floor.txt here. Sizes: floor-pack-sheet.svg, gate2/floor-pack 32eeccb"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE)]
import barrier as R  # noqa: E402
import blast as B  # noqa: E402

BAY = [1.442, .770, .297]          # m, between the rails, along the guard, guard's board to fire floor
PACK = [.800, .465, .247]; GUARD = .858 * .770; STRIPS = 2 * .292 * .770
CLEAR = .5                         # share of a grating that is holes, ASSUMED
OPEN = {"plate, one strip shut by ice or mud": STRIPS / 2, "plate, both strips open": STRIPS, "plate and half of both ends": STRIPS + BAY[0] * BAY[2], "road study's slotted guard e4ab36d, below only": .42, "the same with both ends, 0.35 each": 1.12, "slotted guard, cross tubes high, 0.27 a side": .96, "the same with 20 mm of air over the guard, 0.24 a side": .90, "grating, half of it holes": STRIPS + CLEAR * GUARD, "grating and half of both ends": STRIPS + CLEAR * GUARD + BAY[0] * BAY[2]}
KG, CP, EPS = 112, 1000., .8       # battery; J/kgK; soot and steel, ASSUMED
FIRES = {"grass, 1 min at 800 C": (800, 60), "tire or car beside it, 10 min at 650 C below": (650, 600), "the same, 30 min": (650, 1800)}


def heat(c, s, area):
    """Mean rise of the battery, K, bottom and nothing else heated; its own warming slows it."""
    t = 308.; dt = 1.
    for _ in range(int(s / dt)): t += dt * area * (EPS * 5.67e-8 * ((c + 273) ** 4 - t ** 4) + 25 * (c + 273 - t)) / (KG * CP)
    return t - 273


def report():
    keep = B.I["pack"], B.I["packs"]; B.I["pack"], B.I["packs"] = PACK, 1
    try:
        free = B.volume(BAY) - B.volume(PACK); o = ["Bay round one half of the floor battery. HAND SUM by a rule made for larger, emptier rooms; CALCULATED from SOURCED and ASSUMED inputs. No test, nothing here is safe. Written by sim/fire/under_floor.py.",
             f"\nfree air in the bay {free * 1000:.0f} L; burnable after {free * 1000 * B.I['lel']:.0f} L of gas, one 280 Ah cell gives about 210. So one cell fills it, whatever lies below.",
             "\n1 IF THAT GAS LIGHTS: opening, m2 | highest pressure, bar, slow gas / fast gas"]
        for n, a in OPEN.items():
            p = dict(inside=BAY, open=a, whole=False, across=[BAY[0], BAY[2]]); o.append(f"  {n} | {a:.2f} | {B.pressure(p, 'low', True):.2f} / {B.pressure(p, 'high', True):.2f}")
    finally: B.I["pack"], B.I["packs"] = keep
    o.append("\n2 FIRE FROM BELOW, bare battery over a grating, start at 35 C: mean temperature of the whole battery, C. The cells next to the flame are much hotter")
    for n, (c, s) in FIRES.items(): o.append(f"  {n} | {heat(c, s, PACK[0] * PACK[1]):.0f}")
    o.append("\n3 FIRE FLOOR, microporous boards in mm, steel 0.5 both sides: kg/m2 | minutes until its cold side passes 75 C, no heat leaving it, at 800 C / 1,000 C from the start | the same with open air above")
    for k in ((20,), (20, 5), (20, 10), (20, 15), (20, 20)):
        n = " + ".join(map(str, k)); R.I["layers"].update({f"micro of {m}": R.I["layers"]["micro 20"] | dict(mm=m) for m in k}); R.I["builds"][n] = ["steel 0.5"] + [f"micro of {m}" for m in k] + ["steel 0.5"]; hold = lambda x, air: next((m for m, t in enumerate(R.heat(n, x, 120, air)[0]) if t > 75), "over 120")
        o.append(f"  {n} | {R.mass(n):.1f} | {hold('shell', False)} / {hold('jet', False)} | {hold('shell', True)} / {hold('jet', True)}"); del R.I["builds"][n]
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    text = report(); (HERE / "under_floor.txt").write_text(text, encoding="utf-8", newline="\n"); print(text)
