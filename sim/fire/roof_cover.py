# SPDX-License-Identifier: GPL-3.0-or-later
"""Covers that do not burn for the roof round the bed windows: weight and price by area, and what a thin metal sheet does to the heat. HAND SUM.
  python3 sim/fire/roof_cover.py        writes roof_cover.txt here. Prices and weights SOURCED in reports/gate-3/roof-cover.md, December 2026, US dollars unless named, without glue, work, tax and freight"""
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
LONG, WIDE, STRIPS, FOOT = 2.054, 1.093, 15, .060      # panel and glued strips, DEC-044
FREE = 1 - STRIPS * FOOT / LONG                         # share of the roof under a panel that lies between the strips
UNDER2 = 2 * LONG * WIDE * FREE; UNDER6 = 6 * LONG * WIDE * FREE; EDGE = 2 * 2.05 * .35      # m2: under the two front panels, under all six, and the wall and roof edge from the bed windows' top up to the panels, 0.35 m high, ASSUMED
COVERS = {      # kg/m2, $/m2
    "A stainless steel 0.45 mm (26 gauge), a sheet with a pattern": (.45 * 7.9, 512.99 / 2.973),
    "B galvanized steel 0.55 mm (26 gauge)": (.55 * 7.85, None),
    "C aluminium 0.81 mm": (.81 * 2.71, 225.99 / 2.973),
    "D gypsum board with glass mats 6.4 mm (DensDeck Prime), one shop, full price": (5.9, 43.21 / 2.973),
    "E fibre cement 6 mm": (26 / 2.977, 25.74 * 1.3 / 2.977),      # pounds to dollars at 1.3, ASSUMED
    "F coated glass sheet (VersaShield), one layer": (.73, 217 / 32.5),
    "G one layer of F under aluminium 0.81 mm": (.73 + .81 * 2.71, 217 / 32.5 + 225.99 / 2.973),
    "H two layers of F under aluminium 0.81 mm": (1.46 + .81 * 2.71, 2 * 217 / 32.5 + 225.99 / 2.973),
    "I one layer of F under stainless steel 0.45 mm": (.73 + .45 * 7.9, 217 / 32.5 + 512.99 / 2.973),
}
SPREAD = {"aluminium 0.81 mm": (.81e-3, 160, 2710, 900), "steel 0.55 mm": (.55e-3, 50, 7850, 480), "stainless steel 0.45 mm": (.45e-3, 16, 7900, 500)}      # thickness m, W/mK, kg/m3, J/kgK, usual values


def heats(k, flux, limit, h=30.): t, _, rho, c = SPREAD[k]; m = t * rho * c; top = flux * 1000 / h; return None if top <= limit - 20 else -m / h * math.log(1 - (limit - 20) / top)      # s until the sheet passes the limit, C; all heat taken in, h W/m2K back out, nothing into the roof
def reach(k, h=30.): t, lam, *_ = SPREAD[k]; return math.sqrt(lam * t / h)      # m over which a sheet carries heat sideways, fin length


def report():
    o = ["Roof covers. HAND SUM, CALCULATED. Written by sim/fire/roof_cover.py.", "", f"AREAS: between the strips under the two front panels {UNDER2:.2f} m2, under all six {UNDER6:.2f} m2, edge over the bed windows {EDGE:.2f} m2", "", "  cover | kg/m2 | $/m2 | front two and edge, kg | $ | all six and edge, kg | $"]
    for k, (kg, usd) in COVERS.items(): a, b = UNDER2 + EDGE, UNDER6 + EDGE; o.append(f"  {k} | {kg:.1f} | " + ("-" if usd is None else f"{usd:.0f}") + f" | {kg * a:.1f} | " + ("-" if usd is None else f"{usd * a:.0f}") + f" | {kg * b:.0f} | " + ("-" if usd is None else f"{usd * b:.0f}"))
    o += ["", "HEAT THROUGH A THIN SHEET: s until 85 C, where the foam's limit is, and until 300 C, at 33 kW/m2; the roof takes no heat, which is the quickest case", "  sheet | 85 C | 300 C | carries heat sideways, mm"]
    for k in SPREAD: o.append(f"  {k} | {heats(k, 33, 85):.1f} | {heats(k, 33, 300):.0f} | {1000 * reach(k):.0f}")
    grow = {"aluminium": 23.5, "stainless steel": 17, "steel": 12, "glass-fibre skin": 20}; o += ["", "LENGTH CHANGE of a 1.09 m piece over 100 K, mm: " + ", ".join(f"{k} {v * 1e-6 * 100 * 1093:.1f}" for k, v in grow.items()) + ". Against the skin " + ", ".join(f"{k} {abs(v - grow['glass-fibre skin']) * 1e-6 * 100 * 1093:.1f}" for k, v in grow.items() if k != "glass-fibre skin")]
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    text = report(); (HERE / "roof_cover.txt").write_text(text, encoding="utf-8", newline="\n"); print(text)
