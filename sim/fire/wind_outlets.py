# SPDX-License-Identifier: GPL-3.0-or-later
"""Battery gas let out low at the rear, flush with the roof or from a raised pipe: how much of it reaches doors and windows. Hand sums, no simulation, no test.
  python3 sim/fire/wind_outlets.py      writes wind_outlets.txt
Rules: ASHRAE Handbook 2019, HVAC Applications, chapter 46, equations 1 to 5, 8, 18, 22, read through a page reader. Made for buildings larger than ours."""
import math
from pathlib import Path
import open_unit as O

HERE = Path(__file__).resolve().parent
WIDE, LONG, HIGH = 2.42, 7.79, 3.45           # m, house from plan gooseneck-7400 (af72790); height over the road, panels included, CALCULATED 0.837 + 2.635
FLOOR = .837
GAS = {"one fast cell of 220 L, or two of 115 L, in 30 s": .22 / 30, "four fast cells of 220 L in 30 s": .88 / 30}      # m3/s, all gas, carbon dioxide included. 220: Discover's test; 115: by energy, ASSUMED
WIND = 1.0                                    # m/s, light air, ASSUMED. Half of it doubles every figure
SPREAD = {"building rule": (.15, .10), "older rule": (.08, .06)}      # width and height, share of the distance. First: 0.75 and 0.5 of a turbulence of 0.2, ASSUMED for a place with trees and houses; second: open_unit.yaml
HF = {"low": 12, "careful": 200}              # g for each kWh, open_unit.yaml
KWH = {k: v * 30 / .22 for k, v in GAS.items()}                       # kWh of cells failing, 1 kWh for 220 L
PIPE = .125                                   # m, ASSUMED
RAISED = 1.5                                  # m above the panels, ASSUMED
OUT = {"low": (5.0, -.3), "roof": (5.0, 2.635)}      # place along the house and height over its floor, m; both in the middle of the width
# openings, from the plan, mm to m: along, lowest and highest edge, side
OPEN = {"kitchen window": (4.376, 1.0, 1.86, "door side"), "front door": (1.946, 0, 2.05, "door side"), "bath window": (1.16, .92, 2.1, "sun side"), "air inlet of the bed": (.3, 2.25, 2.35, "door side"), "bed window, door side": (-.85, 1.39, 2.19, "door side"), "bed window, sun side": (-1.1, 1.39, 2.19, "sun side")}
PEAK = (900 / 30) ** .2                       # the building rule gives means over 10 to 15 minutes; its 0.2 power for a release of 30 s


def zones(across):
    """Recirculation behind the edges: scaling length, height above the roof, length of the wake, m."""
    a, b = sorted((HIGH, LONG if across else WIDE)); r = a ** .67 * b ** .33; return r, .22 * r, r


def string(outlet, opening):
    """Shortest way around the house's skin from outlet to opening, m."""
    (x, z), (u, low, top, _) = OUT[outlet], OPEN[opening]; v = min(max(z, low), top)      # nearest edge
    if outlet == "low": return math.hypot(x - u + WIDE / 2, v - z)       # around the rear corner, along the side
    return math.hypot(x - u, WIDE / 2 + z - v)                          # over the roof edge and down


def share(q, s, spread, over=0):
    """Gas in the air, %, s m along the wind; over: height of the plume's middle above the opening, m."""
    y, z = (k * s for k in SPREAD[spread]); return (PEAK if spread == "building rule" else 1) * 100 * q / (math.pi * WIND * y * z) * math.exp(-over ** 2 / (2 * z * z))


CO = 1e4 * O.G["co"] / (O.burnable() + O.G["co2"])      # ppm of carbon monoxide for each % of gas
def down(q): return max(0, PIPE * (3 - q / (math.pi * PIPE ** 2 / 4) / WIND))      # the wind behind the pipe pulls weak gas down by so much, m
def wake(q): return 3 * 100 * q / (WIND * HIGH * LONG)                 # %, gas mixed into the lee of the long side, three times the average. ASSUMED
def raised(q, opening):
    """Raised pipe at the rear: the plume passes above; or a crosswind catches it in the wake. The larger, %."""
    x, z = OUT["roof"]; u, _, v, _ = OPEN[opening]; return max(share(q, math.hypot(x - u, WIDE / 2), "building rule", RAISED - down(q) + z - v), wake(q))


def hf(percent, name, end):
    """ppm of hydrogen fluoride that goes with this share of the gas."""
    return percent * 1e4 * HF[end] * KWH[name] / 20 * .024 / (GAS[name] * 30)


def report():
    l = O.limit(); o = [f"Battery gas around the house, wind {WIND} m/s. CALCULATED by hand; nothing is a safe distance. Burning limit {l:.1f} %, our mark a quarter: {l / 4:.2f} %; hydrogen fluoride: 30 ppm is a danger to life (from memory)", ""]
    for n, a in (("wind along the house", False), ("wind across", True)): r, h, w = zones(a); o.append(f"{n}: eddy over the roof {h:.1f} m high, wake behind the house {w:.1f} m long")
    for n, q in GAS.items():
        o += ["", f"{n} | way low / roof, m | low at the rear, % (older rule) | flush with the roof | raised {RAISED} m | hydrogen fluoride, ppm, low end: low / raised | carbon monoxide, ppm: low / raised"]
        for k in OPEN:
            a, b = string("low", k), string("roof", k); x, y, z = share(q, a, "building rule"), share(q, b, "building rule"), raised(q, k)
            o.append(f"{k} | {a:.1f} / {b:.1f} | {x:.2f} ({share(q, a, 'older rule'):.1f}) | {y:.2f} ({share(q, b, 'older rule'):.1f}) | {z:.2f} | {hf(x, n, 'low'):.0f} / {hf(z, n, 'low'):.0f} | {x * CO:.0f} / {z * CO:.0f}")
        r, h, _ = zones(True); o.append(f"pipe must end {h + down(q) + WIDE / 2 / 5:.1f} m above the panels to clear the eddy in a crosswind")
        x = share(q, string("low", "front door"), "building rule"); o.append(f"share of the gas that a hood may lose at floor level, front door: {l / 4 / x * 100:.0f} % for burning, {30 / hf(x, n, 'low') * 100:.1f} % for hydrogen fluoride, low end")
    return "\n".join(o) + "\n"


if __name__ == "__main__": (HERE / "wind_outlets.txt").write_text(report(), encoding="utf-8"); print(report())
