# SPDX-License-Identifier: GPL-3.0-or-later
"""Fire between the bed windows, the roof panels and the skylight of the shorter gooseneck. HAND SUM, a few textbook formulas.
  python3 sim/fire/roof_fire.py        writes roof_fire.txt here

Places in mm from interior/short/plan.py on gate2/interior-short, commit 374a64e: x from the step to the bed, y from the sun side. CALCULATED from SOURCED formulas and ASSUMED inputs."""
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOF = 2540                             # top of the roof above the floor, ASSUMED: ceiling 2,420 and about 120 of roof
WINDOW = dict(top=2190, high=0.712, wide=0.806)      # opening of a bed window, windows-and-doors.md
BED = dict(area=18.0)                   # m2 of wall, ceiling and mattress round the fire over the bed, ASSUMED: 2.1 x 2.15 x 1.1 m
PANEL = dict(long=2.054, wide=1.093, n=6, mj_m2=(39, 78), ignites=22)      # R1: thin flexible module, MJ/m2 and kW/m2; ours is not measured
FAR = dict(centre=(515, 1709)); SKY = (1654, 3597, 92, 1058); SUN2 = (515, 437)
SPREAD = (2.3, 3.2)                     # mm/s under panels over a roof membrane, gap 80 to 120 mm, R2
FASTER = 10                             # for our gap of 30 mm, ASSUMED: tests with plastic sheet gave up to 38 times, R3
FIRES = 29                              # a year for each GW, R4
DOWN = {"a window each": 53, "one window jammed": 71, "one jammed, both on the ladder": 63}; ALARM = (10, 20)      # s from the alarm until both are on the ground, escape-ladder-design.md on gate2/escape-times, commit c20b4dc; s from the first flame to the alarm, ASSUMED
CURB = .102; RING = .1; COLLAR = .5 * 7.9 + 3 * .1      # m, m, kg/m2: steel 0.5 mm on 3 mm of mineral felt, ASSUMED
CEILING = 1.1                          # m from the mattress to the ceiling, ASSUMED
LAYERS = {"steel foil 0.1 mm, glued": .1 * 7.9, "silica or basalt cloth in fire-retardant resin": .6, "fire-retardant top coat 0.6 mm": .6 * 1.4, "board of calcium silicate, 3 mm": 3 * 1.0, "mineral wool 60 mm": 60 * .1}      # kg/m2 from thickness and density, ASSUMED


SOURCES = {
    "R1": "Thin flexible CIGS module in a cone calorimeter; not our make. https://pmc.ncbi.nlm.nih.gov/articles/PMC6119912/",
    "R2": "Kristensen and others, panels over a roof membrane, 2022. https://link.springer.com/article/10.1007/s10694-022-01228-z",
    "R3": "UK government report on solar panels and roofs, February 2026. https://assets.publishing.service.gov.uk/media/698df118492ea446ea7f433a/Fire_safety_solar_photovoltaic_panels_full_report_February_2026.pdf",
    "R4": "Interview with J. Kristensen, 29 fires a year for each GW. https://www.firescienceshow.com/060-how-pv-panels-change-the-fire-behaviour-of-roofs-with-jens-kristensen/",
    "R5": "BRANZ SR360, flames from windows: Law, Abecassis Empis. https://d39d3mj7qio96p.cloudfront.net/media/documents/SR360_Vertical_external_fire_spread.pdf",
    "R6": "Thomas for the size of a fire that fills a room, Heskestad for the flame over a pan: usual handbook formulas, from memory",
}


def flame_top(high): return 12.8 * .09 ** (2 / 3) * high - high      # Law: 12.8 (R/W)^(2/3) - H with R = 0.09 W H^1.5 kg/s, ASSUMED: as much as the opening's air can burn
def flux(z): return 16 * (1 - math.log(z))      # kW/m2 on the wall z m above the opening, R5, 10 either way
def flashover(a, w, h): return 7.8 * a + 378 * w * h * math.sqrt(h)      # kW, Thomas
def grows(q, a): return math.sqrt(q / a)
def pan_flame(q, d): return .235 * q ** .4 - 1.02 * d      # m, Heskestad
def aside(q, limit, share=.44): return math.sqrt(share * q / (4 * math.pi * limit))      # m from the middle of the fire


def report():
    o = []; W = o.append; edge = (ROOF - WINDOW["top"]) / 1000; top = flame_top(WINDOW["high"]); q = flashover(BED["area"], WINDOW["wide"], WINDOW["high"])
    W("Bed windows, roof panels, skylight. HAND SUM, CALCULATED from SOURCED formulas and ASSUMED inputs. Not a proof of safety. Written by sim/fire/roof_fire.py.\n")
    W("FROM A BURNING BED OUT OF THE WINDOW")
    W(f"  roof edge above the window {edge:.2f} m | flame above the window {top:.2f} m | so above the roof edge {top - edge:.2f} m | heat at the roof edge {flux(edge):.0f} kW/m2, 10 either way; the panel may take fire from about {PANEL['ignites']}")
    W(f"  fire big enough for that {q:.0f} kW | after {grows(q, .0469):.0f} s if it grows fast, {grows(q, .0117):.0f} s if medium, from the first real flame")
    touch = [next(k for k in range(5, 999) if pan_flame(k, w) >= CEILING) for w in (.5, 1.)]
    W(f"  flames touch the ceiling over the bed and can lick out of an open window from {touch[0]} to {touch[1]} kW, fire 0.5 to 1 m wide | after {grows(touch[0], .0469):.0f} to {grows(touch[1], .0469):.0f} s if it grows fast, {grows(touch[0], .0117):.0f} to {grows(touch[1], .0117):.0f} s if medium")
    for name, x in DOWN.items(): W(f"  both on the ground, {name}: {x + ALARM[0]} to {x + ALARM[1]} s from the first flame")
    W("\nALONG THE ROOF"); sun = SKY[0] - (SUN2[0] + 1000 * PANEL["long"] / 2); far = FAR["centre"][1] - 1000 * PANEL["wide"] / 2 - SKY[3]
    W(f"  bare roof between panels and skylight opening: {sun:.0f} mm behind sun 2, {far:.0f} mm beside the far row"); a = PANEL["long"] * PANEL["wide"]
    for name, mm in (("one panel, lengthwise", 1000 * PANEL["long"]), ("across to the other bed window", 1300)): W(f"  {name}: {mm / SPREAD[1] / 60:.0f} to {mm / SPREAD[0] / 60:.0f} min as in tests, {mm / SPREAD[1] / FASTER / 60:.1f} to {mm / SPREAD[0] / FASTER / 60:.1f} if {FASTER} times faster")
    W(f"  heat in one panel {PANEL['mj_m2'][0] * a:.0f} to {PANEL['mj_m2'][1] * a:.0f} MJ, in six {PANEL['n'] * PANEL['mj_m2'][0] * a:.0f} to {PANEL['n'] * PANEL['mj_m2'][1] * a:.0f}")
    W(f"\nHOW OFTEN\n  by {FIRES} fires a year for each GW: one in about {1e9 / FIRES / (PANEL['n'] * 430):,.0f} years for our six, on buildings. Shaking and bending on the road not counted")
    l, b = (SKY[1] - SKY[0]) / 1000, (SKY[3] - SKY[2]) / 1000; ring = 2 * RING * (l + b) + 4 * RING ** 2; curb = 2 * (l + b) * CURB; W(f"\nCOLLAR ROUND THE SKYLIGHT\n  ring {ring:.2f} m2 and curb {curb:.2f} m2 at {COLLAR:.1f} kg/m2: {(ring + curb) * COLLAR:.1f} kg")
    W("\nLAYERS UNDER SIX PANELS | kg/m2 | kg whole | kg between the glued strips only"); m2 = PANEL["n"] * a; free = 1 - 15 * .060 / PANEL["long"]
    for k, v in LAYERS.items(): W(f"  {k} | {v:.1f} | {v * m2:.0f} | {v * m2 * free:.0f}")
    W(f"\nHOB\n  111 kW: flames {pan_flame(111, .25):.1f} m high | bare wood may take fire within {aside(111, 12.5):.2f} m of the pan's middle | at 0.355 m {.44 * 111 / (4 * math.pi * .355 ** 2):.0f} kW/m2")
    W("\nSOURCES\n  " + "\n  ".join(f"{k}: {v}" for k, v in SOURCES.items()))
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    text = report(); (HERE / "roof_fire.txt").write_text(text, encoding="utf-8", newline="\n"); print(text)
