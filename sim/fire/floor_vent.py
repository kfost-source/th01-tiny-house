# SPDX-License-Identifier: GPL-3.0-or-later
"""A tight battery pack in the floor with a duct: where its gas may come out, how much may fail at once, what pressure and leaks follow, and what a filter for hydrogen fluoride in the duct would change. HAND SUM, no simulation, no test.
  python3 sim/fire/floor_vent.py      writes floor_vent.txt here"""
import math, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE)]
import battery_spec as S  # noqa: E402
import on_board as B  # noqa: E402
import open_unit as O  # noqa: E402

HF = 36.                     # g a kWh, the higher of two readings, unburnt iron phosphate, Sturk 2019 (the lower: 16)
SALT = (90, 160)             # g a kWh: all fluorine of the salt / of salt and binder turned into hydrogen fluoride. CALCULATED from ASSUMED 0.8 mol of salt and 0.1 kg of binder a kWh
FILTER = (0., .90, .99)      # share of hydrogen fluoride held back. ASSUMED cases
REAR = (B.X1, 1.073)
WAYS = ("front door", "bath window", "bed window door side", "bed window sun side")
HOSE = 10.                   # m, a pipe laid out on the ground straight behind the house. ASSUMED
# peak: 110 g/s when the valve of a 280 Ah cell bursts, 326 C just above it (mecc-xpower.com page on a 280 Ah test); gas and vapour of 35 g a mole ASSUMED
PEAK, HOT, MOLE, MU = 110 / 280, 326 + 273, 35., 3.0e-5
RHO = MOLE / 1000 * 101325 / 8.314 / HOT                  # kg/m3, hot
BED = {"area": .15, "deep": .10, "grain": .003, "void": .40, "kg_l": .75}      # activated alumina. ASSUMED
LID, FREE = .43, 30.         # m2 of lid and litres of free air in one half's tray, before filling: sim/floor-pack/pack.yaml, branch gate2/floor-pack 471623c
# % of all gas in the air at the front door and at the nearer bed window for 220 L in 30 s, light wind: reports/gate-3/gas-in-wind.md (branch gate3/battery-carts, 798aac7), building rule
WIND = {"low at the rear edge": (1.68, .58), "flush with the roof, or a raised pipe that was not raised": (2.45, .83), "raised pipe": (.08, .08)}
CABIN = 34.                  # m3 of air in the house, params/th01.yaml


def rear_distance(way, back=0.): return math.dist((REAR[0] + back, REAR[1]), B.EXITS[way])
def poison_kwh(allowed_g, held): return allowed_g / HF / (1 - held)
def gas_kwh(litres): return litres / S.GAS
def cases():
    """Outlet: grams of hydrogen fluoride and litres of all gas that may come out, for (30, 300) s, scaled and flat mark, light wind."""
    out = {}
    for n, x in (("low at the rear edge", rear_distance("front door")), (f"end of a pipe {HOSE:.0f} m behind the house", rear_distance("front door", HOSE))):
        out[n] = [(S.grams(x, S.mark(S.HARM, s), s), S.grams(x, S.HARM, s), S.litres(x, s)) for s in S.TIMES]
    f = lambda ppm, s: ppm / 1e6 / (S.PIPED / 100) * (s / 30) / 24 * 20      # the raised pipe's factor belongs to 30 s; more time, less a second
    out["raised pipe, 1.5 m above the panels"] = [(f(S.mark(S.HARM, s), s), f(S.HARM, s), O.limit() / 4 / S.PIPED * s / 30) for s in S.TIMES]
    return out


def ppm(share, held): return share / 100 * HF / 20 * 24 / S.GAS * (1 - held) * 1e6      # hydrogen fluoride that comes with this share of gas, %
def layer(m=1.): L, W, H = B.X1 - B.X0, B.Y1 - B.Y0, 3.47; return (L + 2 * m) * (W + 2 * m) * (H + m) - L * W * H      # m3 of air within m of the walls and roof


def ergun(v):
    e, d = BED["void"], BED["grain"]; return BED["deep"] * (150 * MU * (1 - e) ** 2 * v / (e ** 3 * d * d) + 1.75 * RHO * (1 - e) * v * v / (e ** 3 * d))
def duct(ah, cells, d, length=7., bends=4, bed=True):
    """Hot flow m3/s, speed m/s, pressure in the pack kPa when the valves of so many cells burst together."""
    q = PEAK * ah * cells / 1000 / RHO; v = q / (math.pi * d * d / 4); p = .5 * RHO * v * v * (1.5 + .3 * bends + .03 * length / d)
    return q, v, (p + (ergun(q / BED["area"]) if bed else 0)) / 1000
def leak(area_cm2, kpa): return .6 * area_cm2 / 1e4 * math.sqrt(2 * kpa * 1000 / RHO)      # m3/s, hot


def report():
    o = ["Gas of a tight battery pack in the floor, led away by a duct. HAND SUM, CALCULATED from ASSUMED and SOURCED inputs; no simulation, no test. No amount and no distance here is safe. Written by sim/fire/floor_vent.py."]
    o.append(f"Counted with {HF:.0f} g of hydrogen fluoride and {S.GAS:.0f} L of gas a kWh, light wind of 1 m/s. Marks: 95 ppm of hydrogen fluoride (flat) or scaled to the time (ASSUMED), a quarter of the burnable limit {O.limit():.1f} %")
    o.append(f"  sense check: {HF:.0f} g a kWh is {HF / 20 * 24 / S.GAS:.0%} of all the gas; all fluorine in the salt could give about {SALT[0]} g, with the binder {SALT[1]}")
    o.append("\n1 THE MOST THAT MAY FAIL, kWh, by outlet. Poison: scaled mark (flat mark), without filter / 90 % held / 99 % held | burnable gas")
    for n, two in cases().items():
        for s, (a, b, l) in zip(S.TIMES, two): o.append(f"  {n}, all in {s} s | " + " / ".join(f"{poison_kwh(a, h):.2f} ({poison_kwh(b, h):.2f})" for h in FILTER) + f" | {gas_kwh(l):.2f}")
    o.append("  one cell: 50 Ah 0.16, 100 Ah 0.32, 280 Ah 0.90, 314 Ah 1.00 kWh")
    o.append("  front door decides for the first two; distances m: " + ", ".join(f"{w} {rear_distance(w):.1f} / {rear_distance(w, HOSE):.1f}" for w in WAYS))
    o.append("\n2 CALM NIGHT, low outlet: air needed to thin the hydrogen fluoride to 95 ppm, m3, and radius of a half ball of that air, m, filter 0 / 90 / 99 %")
    for kwh in (.32, 1.0, 4.0):
        v = [HF * kwh * (1 - h) / 20 * .024 / 95e-6 for h in FILTER]; o.append(f"  {kwh} kWh | " + " / ".join(f"{x:.0f} m3, {(3 * x / 2 / math.pi) ** (1 / 3):.1f} m" for x in v))
    g = O.G; t = O.burnable() + g["co2"]; m = (g["h2"] * 2 + g["thc"] * 16 + g["co"] * 28 + g["co2"] * 44) / t; o.append(f"  dry gas weighs {m:.0f} g a mole against 29 for air: lighter also when cold, if hydrocarbons are counted as methane; with a tenth of electrolyte vapour of 90 g a mole {.9 * m + 9:.0f}")
    o.append("\n3 PRESSURE IN THE PACK when valves burst, hot gas at 326 C, duct of 7 m with 4 bends, with a filter of " + f"{BED['area']} m2 x {BED['deep']} m, grains {BED['grain'] * 1000:.0f} mm (without filter) | force on a lid of {LID} m2")
    for ah, c in ((100, 1), (280, 1), (280, 2), (280, 4), (314, 1), (314, 2), (314, 4)):
        for d in (.05, .08, .10):
            q, v, p = duct(ah, c, d); o.append(f"  {c} x {ah} Ah, {d * 1000:.0f} mm | {q * 1000:.0f} L/s, {v:.0f} m/s | {p:.1f} ({duct(ah, c, d, bed=False)[2]:.1f}) kPa | {p * LID * 1000 / 9.81:.0f} kg")
    o.append("\n4 LEAKS while the burst lasts: hot L/s through one gap of 1 cm2, and its share of the flow of one 314 Ah cell")
    for p in (1, 5, 10, 30): q = leak(1, p); o.append(f"  {p} kPa | {q * 1000:.1f} L/s | {q / duct(314, 1, .1)[0]:.1%}")
    for n, level in (("our limit indoors, 3 ppm", 3), ("lasting harm, 95 ppm", 95)): a = level / 1e6 * CABIN / .024 * 20; o.append(f"  into the rooms, {n}: {a:.2f} g in all of {CABIN:.0f} m3 | {a / HF:.2%} of one 314 Ah cell")
    a = S.grams(2.5, S.HARM, 30), S.grams(2.5, S.mark(S.HARM, 30), 30); o.append(f"  into the space under the floor, 30 s, front door 2.5 m: {a[0]:.2f} g flat, {a[1]:.1f} scaled | {a[0] / HF:.1%} and {a[1] / HF:.0%} of one 314 Ah cell")
    o.append("\n5 A BLAST IN THE PACK")
    lo, hi = O.limit() / 100, .40; w = [-math.log(1 - x) * FREE for x in (lo, hi)]; q = PEAK * 314 / 1.2
    o.append(f"  {FREE:.0f} L of free air burns when {w[0]:.1f} to {w[1]:.0f} L of gas are in it (upper limit 40 % ASSUMED): from {w[0] / q:.2f} to {w[1] / q:.1f} s after a 314 Ah cell bursts, longer with a slow one")
    o.append(f"  shut in, such a mix gives about 7.4 bar: {740 * LID * 1000 / 9810:.0f} tonnes on the lid. No duct of 80 or 100 mm empties it in time")
    o.append(f"  with nitrogen under 6.7 % of oxygen it does not burn: {FREE * math.log(20.9 / 5):.0f} L of nitrogen for one fill down to 5 %; a day's warming by 20 K breathes {FREE * 20 / 293:.1f} L")
    o.append("\n6 THE FILTER"); kg = BED["area"] * BED["deep"] * 1000 * BED["kg_l"]; v = duct(314, 1, .1)[0] / BED["area"]
    o.append(f"  {BED['area'] * BED['deep'] * 1000:.0f} L, {kg:.0f} kg of grains; hot gas of one 314 Ah cell passes at {v:.1f} m/s and stays {BED['deep'] * BED['void'] / v:.2f} s at the peak; loaded with {HF:.0f} g it holds {HF / kg / 10:.2f} % of its weight, with all 27 kWh {27 * HF / kg / 10:.0f} %")
    o.append(f"  published filter: 36 L of grains, 1,640 ppm in, 3 ppm out: {1 - 3 / 1640:.1%} held; ours is {36 / (BED['area'] * BED['deep'] * 1000):.1f} times smaller and would get up to {HF / 20 * 24 / S.GAS * 1e6:.0f} ppm")
    o.append("\n7 ONE CELL IN 30 s, light wind: hydrogen fluoride in ppm at the front door / nearer bed window, filter holding 0 | 90 | 99 %. Half the wind doubles it")
    for ah in (100, 280, 314):
        for n, w in WIND.items(): o.append(f"  {ah} Ah, {n} | " + " | ".join(" / ".join(f"{ppm(x * S.kwh(ah), h):.0f}" for x in w) for h in FILTER))
    o.append(f"\n8 CALM, and the gas of a raised pipe sinks round the house instead of rising: mean in the {layer():.0f} m3 of air within 1 m of walls and roof, ppm, filter 0 / 90 / 99 %")
    for ah in (100, 280, 314): o.append(f"  one {ah} Ah cell | " + " / ".join(f"{HF * S.kwh(ah) * (1 - h) / 20 * .024 / layer() * 1e6:.0f}" for h in FILTER))
    o.append("\n9 THE ONE ASSUMED FACTOR: raised pipe in a crosswind, gas in the lee of the house so many times the average, one cell in 30 s, ppm, filter 0 / 90 / 99 %")
    for ah in (100, 280):
        for k in (1, 3, 10): o.append(f"  {ah} Ah, factor {k} | " + " / ".join(f"{ppm(.08 * k / 3 * S.kwh(ah), h):.0f}" for h in FILTER))
    o.append("  one 280 Ah cell passes 95 ppm at factor 3 without a filter if its gas takes at least " + f"{30 * ppm(.08 * S.kwh(280), 0) / 95:.0f} s")
    o.append("\n10 WIND ON THE RAISED PIPE, 1.5 m x 0.11 m, drag 1.2 (ASSUMED)")
    for v in (22, 45): f = .5 * 1.2 * v * v * 1.2 * 1.5 * .11; o.append(f"  {v} m/s | {f:.0f} N, {f * .75:.0f} Nm at the joint")
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    text = report(); (HERE / "floor_vent.txt").write_text(text, encoding="utf-8", newline="\n"); print(text)
