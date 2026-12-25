# SPDX-License-Identifier: GPL-3.0-or-later
"""Two Discover units upright under the neck: does the gas of a battery fire run off, how much shade is there, what happens to the hitch?
  python sim/battery-box/neck_gas.py      Hand sums, CALCULATED from ASSUMED release times and layout's undrawn places. No wind, no flame, no heat in the gas."""
import math
from ways import AXLE, LIKELY, NOW, PIN, axles_forward_mm, hitch

BURNABLE = {"hydrogen": (335, 2), "hydrocarbons": (274, 25), "carbon monoxide": (75, 28)}      # litres from four cells, SOURCED (fire test); g/mol, hydrocarbons ASSUMED
LITRES = sum(v for v, _ in BURNABLE.values()); MOL = sum(v * m for v, m in BURNABLE.values()) / LITRES
DILUTE = 9500 / LITRES                    # air and gas per litre of gas at the lower limit, from 9 to 10 m3 of explosive air
LONG, WIDE, BEAM, BAY = 2.45, 2.15, 0.203, 0.787      # m: neck, depth of the steel beams, clear width between them
EDGE = 2 * LONG + WIDE                    # open on three sides


def layer(seconds, mixed):
    """Depth in m of the layer under a smooth flat floor while the gas leaves over three open edges (critical flow), gas already mixed 1 to `mixed`."""
    q = LITRES / 1000 / seconds * mixed; g = 9.81 * (1 - MOL / 28.96) / mixed
    return (q / (0.544 * EDGE * math.sqrt(g))) ** (2 / 3)


def shaded_to(elevation, inset, floor=1761, top=1577, bottom=677):
    """Share of the unit's height in the neck's shade, sun square to an edge `inset` mm away."""
    return min(1, max(0, (top - floor + inset * math.tan(math.radians(elevation))) / (top - bottom)))


def neck(extras, climate_moved=True):
    """Hitch load, share and weight. Units at x -277; the 25 kg climate unit goes to the rear wall."""
    kg = LIKELY - NOW[0] + 272 + extras; new = hitch(272 + extras, (-277,))
    if climate_moved: new -= 25 * (4998 + 322) / (AXLE - PIN)
    return kg, new, new / kg


if __name__ == "__main__":
    print(f"{LITRES} L burnable, {MOL:.0f} g/mol, lower limit at 1 to {DILUTE:.0f}")
    for s in (10, 60, 240):
        print(f"all gas in {s:3d} s: layer " + ", ".join(f"{layer(s, m) * 1000:.0f} mm at 1:{m:.0f} ({layer(s, m) * LONG * WIDE * 1000:.0f} L)" for m in (1, 5, DILUTE)))
    print(f"bay between the beams holds {BAY * LONG * BEAM * 1000:.0f} L; slope inside the beams' depth 1 in {LONG / BEAM:.0f}")
    for e in (30, 45, 60): print(f"sun {e} deg: shaded from the side {shaded_to(e, 710):.0%}, from the front {shaded_to(e, 2050):.0%}")
    for x in (130, 190): kg, h, part = neck(x); print(f"extras {x} kg: house {kg} kg, hitch {h:.0f} kg, {part:.1%}; axles forward for 21%: {axles_forward_mm(h - .21 * kg, kg):.0f} mm, back to 1,125 kg: {axles_forward_mm(h - 1125, kg):.0f} mm")
