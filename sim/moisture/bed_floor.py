# SPDX-License-Identifier: GPL-3.0-or-later
"""Raised bed's floor of 65 mm PVC foam (shell thread, 2026-12-25): heat lost, and damp on the floor under the mattress. python sim/moisture/bed_floor.py   (1 second)
Steady hand sums, one direction, no corners. CALCULATED from ASSUMED inputs, nothing measured."""
import csv, math, pathlib

K_PVC, K_XPS = .035, .035                   # W/mK; firm PVC foam and XPS, middle of usual sheets, ASSUMED
RSI, RSE = .17, .04                         # m2K/W, heat going down; ISO 6946 as commonly quoted
SKIN = 2 * .0012 / .3                       # two glass-fibre skins
MATTRESS, BED, DECK = 3.0, 1.53 * 2.03, 2.65 * 2.146      # m2K/W with bedding and a slat base (ASSUMED); m2; m2
ROOM, RHO_CP = 20.0, 1.21                   # C at the bed, W per L/s and K
FLOORS = {"135 mm XPS, as counted until now": .135 / K_XPS, "65 mm PVC": .065 / K_PVC, "65 mm PVC + 25 mm XPS on top": .065 / K_PVC + .025 / K_XPS, "65 mm PVC + 40 mm XPS on top": .065 / K_PVC + .040 / K_XPS}
psat = lambda t: 610.94 * math.exp(17.625 * t / (t + 243.04)) if t >= 0 else 611.15 * math.exp(22.452 * t / (t + 272.55))


def u(r, beam=False): return 1 / (RSI + r + SKIN + (0 if beam else RSE))     # over a steel beam: the beam taken at outdoor temperature right against the skin


def under(r, to, air, beam=False):
    """Coldest floor surface under the bed, C. air: L/s of room air led through the gap under the slats; it cools on its way, the far end counts. air None: mattress straight on the floor."""
    out = r + SKIN + (0 if beam else RSE)
    if air is None: return ROOM - (ROOM - to) * (.10 + MATTRESS) / (.10 + MATTRESS + out)
    g, k = 1 / (RSI + out), 1 / (MATTRESS + RSI); mix = (g * to + k * ROOM) / (g + k); end = mix + (ROOM - mix) * (math.exp(-(g + k) * BED / (RHO_CP * air)) if air else 0); return end - (end - to) * RSI / (RSI + out)


if __name__ == "__main__":
    rows = []
    for n, r in FLOORS.items():
        print(f"{n}: U {u(r):.2f} W/m2K, over a beam {u(r, True):.2f}; whole deck {u(r) * DECK:.2f} W/K, at 25 K {u(r) * DECK * 25:.0f} W")
        for to in (0, -5, -10, -20):
            for air in (None, 0, 5, 10, 20):
                t = under(r, to, air, True); rows.append(dict(floor=n, outdoors_c=to, air_under_bed_l_s="mattress on the floor" if air is None else air, coldest_c=round(t, 1), **{f"rh_there_pct_room_{h}": round(100 * h / 100 * psat(ROOM) / psat(t)) for h in (45, 50, 60)}))
    for q in rows: print(" | ".join(str(v) for v in q.values()))
    with open(pathlib.Path(__file__).with_name("bed_floor.csv"), "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, rows[0], lineterminator="\n"); w.writeheader(); w.writerows(rows)
