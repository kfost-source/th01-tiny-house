# SPDX-License-Identifier: GPL-3.0-or-later
"""Wind on the six roof panels, and what holds them (SAF-08, VT-07, list point N-12).
python sim/roof-mounts/mounts.py [--write]     (seconds, plain Python)
CALCULATED by hand formulas. Inputs carry their source; nothing is measured on this house. --write renews results.csv."""
import csv, math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; RHO = 1.225; G = 9.81
P = dict(length=2.054, width=1.093, kg=7.3, n=6, budget_kg=14.0,        # Sunman SMF430F, reports/gate-1/1c-roof-plan.md; budget with mount
         test_pa=2400.0, test_pitch=(2.054 - 2 * 0.040) / 4)            # manual 2024B: -2,400 Pa with at least five supports, so 493 mm apart
CP = {"old guess, 1.4": 1.4, "measured, 1.7": 1.7, "upper, 2.5": 2.5}   # net pull on a panel parallel to the roof, share of the gust's pressure
GUST = {"SAF-08, 105 km/h + 20 m/s": 105 / 3.6 + 20, "55 mph + 20 m/s": 24.6 + 20, "parked, 45 m/s": 45.0}; WORST = 105 / 3.6 + 20
GLUE = dict(design_mpa=0.17, kg_m3=1360, wide_mm=10, thick_mm=4)        # Sikasil SG-20 sheet: design tension for passing loads. The panel maker asks 10 mm or more, 3 to 10 mm thick
ENDS = (0.040, 0.110)                   # first two lines from each end: if the first opens, the second is near. The maker allows 50 mm of free end
HAT = dict(top=20, web=25, foot=20, t=1.0, kg_m3=1850)                  # glass-fibre hat strip, mm; its feet are laminated to the roof skin
WIRE = dict(break_kn=5.15, ea_kn=440.0, kg_m=0.031, ends_kg=0.06, every=0.153, across=12, along=2)        # stainless 1x19, 2.5 mm: breaking load and weight from s3i.co.uk/1x19.php; stiffness from their 107.5 kN/mm2, metal area about 4.1 mm2 ASSUMED. They deform from half the breaking load on. 30 g an end ASSUMED. They cross in the 12 wide spaces between strips, so every 153 mm
WIRE3 = dict(WIRE, break_kn=5.15 * 1.44, ea_kn=440.0 * 1.44)        # 3 mm for the first and last wire, scaled by area, ASSUMED: they carry more, see end_wire_m
HOOK = dict(wide=80, foot=160, foot_wiring=120, arm=38, up=60, n=12, t=(5.0, 6.0), yields=450.0, kg_m3=7850)      # mm; flat duplex steel hook beside the skylight, idea of the wiring thread (reports/gate-3/wiring-plans.md, 449db77a): 5 thick at the inner wires, 6 at the two end wires; foot under the glass fibre of the roof
CORE = dict(pull_mpa=1.1)               # Divinycell H45, least value, maker's sheet
LINES = 15; EDGE_STRIP = dict(wide=40, t=2.0)      # mm; flat glass-fibre strip along both long sides, laminated to the roof skin, holds the wires' ends low down


def pull_pa(speed, cp): return 0.5 * RHO * speed ** 2 * cp
def even(lines): return (P["length"] - 2 * 0.040) / (lines - 1)          # evenly spread, as the maker shows
def closed(lines): return (P["length"] - 2 * ENDS[1]) / (lines - 3)       # with a second line close to each end
def panel_holds_pa(gap): return P["test_pa"] * P["test_pitch"] / gap      # same load per metre of glue line as in the maker's test. An estimate: bending alone would allow the square of it
def glue_factor(pa, gap): return GLUE["design_mpa"] / (pa * gap / (GLUE["wide_mm"] / 1000) / 1e6)
def end_line(lines, pa):                  # first line open: the second carries the free end and half its own gap, by the same load per metre
    return P["test_pa"] * P["test_pitch"] / (pa * (ENDS[1] + closed(lines) / 2))


def wire(pa, gap, i=WIRE):
    """All glue on top of the strips gone: the panel lifts and hangs on the wires alone. Taut wire over the width: rise (mm), pull (kN), factor on its breaking load."""
    w = pa * gap / 1000; L = P["width"]; f = (3 * w * L ** 4 / (64 * i["ea_kn"])) ** (1 / 3); t = w * L ** 2 / (8 * f)
    return f * 1000, t, i["break_kn"] / t


def end_wire_m(): return ENDS[1] + closed(LINES)        # no wire fits between the two strips 70 mm apart, so the first wire holds the panel from its end to half way to the next wire


def hook(pull_kn, up_kn, t, foot=None):
    """Hook at the skylight: bending of the plate, N/mm2; times to yield; pull on the roof's foam at the heel of its foot, N/mm2, as an even wedge."""
    h = HOOK; foot = foot or h["foot"]; m = pull_kn * 1000 * h["arm"]; s = m / (h["wide"] * t ** 2 / 6); return s, h["yields"] / s, 6 * m / h["wide"] / foot ** 2 + up_kn * 1000 / h["wide"] / foot


def hooks():
    """Glue of the panel gone, wind of SAF-08: each wire's pull, kN, times to breaking, and its hook."""
    out = {}
    for c, cp in (("1.7", 1.7), ("2.5", 2.5)):
        for n, gap, w, t in (("inner", WIRE["every"], WIRE, HOOK["t"][0]), ("end", end_wire_m(), WIRE3, HOOK["t"][1])):
            q = pull_pa(WORST, cp); _, p, k = wire(q, gap, w); out[n, c] = (p, k, *hook(p, q * gap * P["width"] / 2000, t))
    return out


def hooks_kg(): h = HOOK; one = lambda t: (h["foot"] + h["up"]) * h["wide"] * t * 1e-9 * h["kg_m3"]; return (h["n"] - 2) * one(h["t"][0]) + 2 * one(h["t"][1])
def hat_kg_m(): h = HAT; return (h["top"] + 2 * h["web"] + 2 * h["foot"]) * h["t"] * 1e-6 * h["kg_m3"]
def bead_kg_m(): return GLUE["wide_mm"] * GLUE["thick_mm"] * 1e-6 * GLUE["kg_m3"]
def mount_kg(lines=LINES):
    strips = lines * P["width"] * (hat_kg_m() + 0.04 + bead_kg_m()); w = WIRE        # 0.04 kg/m of resin under the feet, ASSUMED
    wires = w["across"] * (1.2 * w["kg_m"] + w["ends_kg"]) + w["along"] * (2.2 * w["kg_m"] + w["ends_kg"])
    return strips + wires + 2 * P["length"] * EDGE_STRIP["wide"] * EDGE_STRIP["t"] * 1e-6 * HAT["kg_m3"]
def tubes_kg(lines, bolts): return lines * P["width"] * (0.446 + 2.5 * bead_kg_m()) + 0.06 * bolts        # 1 x 1 x 1/16 in aluminium tube, 0.30 lb/ft


def temps(air=45.0, sun=1000.0, gap=True, making_power=False):
    """Panel and roof skin on a still, hot day, degC. Still air 8 W/m2K on top, 5 on each face of the gap, air in the gap half way between outdoors and its faces. All ASSUMED."""
    heat = sun * (0.90 - (0.18 if making_power else 0)); sky = air - 12; tp = ts = air; rad = lambda a, b: 0.85 * 5.67e-8 * ((a + 273.15) ** 4 - (b + 273.15) ** 4)
    for _ in range(4000):
        tg = (air + (tp + ts) / 2) / 2; up = 8 * (tp - air) + rad(tp, sky); down = (5 * (tp - tg) + rad(tp, ts) * .9) if gap else 0
        tp += (heat - up - down) * .01; ts = ts + ((rad(tp, ts) * .9 - 5 * (ts - tg)) * .01) if gap else tp
    return tp, ts


def rows():
    out = []
    for kind, n, s in [("maker's 5, even", 5, even(5)), ("12 with double ends", 12, closed(12)), ("15 with double ends", 15, closed(15))]:
        for g, v in GUST.items():
            for c, cp in CP.items():
                q = pull_pa(v, cp); f, t, w = wire(q, WIRE["every"])
                out.append(dict(lines=kind, gap_mm=round(s * 1000), gust=g, pull=c, pa=round(q), panel=round(panel_holds_pa(s) / q, 2), panel_with_3g=round(panel_holds_pa(s) / (q + 3 * G * P["kg"] / (P["length"] * P["width"])), 2), inner_line_open=round(panel_holds_pa(2 * s) / q, 2),
                                end_line_open=round(end_line(n, q), 2) if n > 5 else None, glue=round(glue_factor(q, s), 2), wire_on_breaking=round(w, 2), wire_rise_mm=round(f)))
    return out


if __name__ == "__main__":
    r = rows(); print(*r[0], sep=" | ")
    for x in r: print(*x.values(), sep=" | ")
    for n in (12, 15): print(f"{n} strips: {mount_kg(n):.2f} kg a panel")
    for n, b in ((5, 0), (10, 8)): print(f"{n} tubes, {b} bolts: {tubes_kg(n, b):.2f} kg a panel")
    print(f"six panels with mounts {6 * (mount_kg() + P['kg']):.1f} kg, budget {6 * P['budget_kg']:.0f}")
    print(f"skin on foam: {CORE['pull_mpa'] / (pull_pa(WORST, 2.5) * closed(LINES) / 0.040 / 1e6):.0f}")
    for k, v in hooks().items(): print("hook", *k, "pull kN / wire to breaking / plate MPa / to yield / foam MPa", *(round(x, 2) for x in v))
    print(f"{HOOK['n']} hooks {hooks_kg():.1f} kg")
    for g in (True, False):
        for p in (True, False): print("gap" if g else "flat", "making power" if p else "switched off", [round(t) for t in temps(gap=g, making_power=p)])
    if "--write" in sys.argv:
        with open(HERE / "results.csv", "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, r[0], lineterminator="\n"); w.writeheader(); w.writerows(r)
