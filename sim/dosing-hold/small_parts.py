# SPDX-License-Identifier: GPL-3.0-or-later
"""Hand sums for the leak tray, its rails and the bracket of the drain valve.      python sim/dosing-hold/small_parts.py

CALCULATED with sizes from cad/route/dosing_hold.yaml. Road: 3 g up or down with gravity, factor 1.5; the tray travels empty. Parked: tray full to the rim. Aluminium 6061-T6, yield 240 N/mm2 and 69,000 N/mm2 stiff, book values (ASSUMED). One rail or screw takes two thirds of the load, because the tray reaches further out behind it. Drain's flow and the leak tape's times: reports/gate-3/garden-draft12.md, section 7 (ASSUMED there).
"""
import math
from pathlib import Path
import yaml
D = yaml.safe_load((Path(__file__).resolve().parents[2] / "cad/route/dosing_hold.yaml").read_text(encoding="utf-8")); E, G, SF, YIELD = 69e3, 9.81, 1.5, 240; T, V = D["tray"], D["valve"]
TROUGH = yaml.safe_load((Path(__file__).resolve().parents[2] / "cad/route/garden_pipes.yaml").read_text(encoding="utf-8"))["trough"]; STOP = 3 + 10      # s: tape's unit and valve, both ASSUMED by wiring; an open coupling runs 7.5 l a minute
TRAY_KG, VALVE_KG, ACID = 1.8, .5, 4.5                                          # tray with rails, valve with a piece of hose; litres of the largest bottle, SOURCED: reports/gate-3/garden-draft12.md, section 7


def channel(w, h, k):
    """Height of the middle and second moment of a U that is open upward."""
    A = [(w * k, k / 2, w * k ** 3 / 12), (2 * k * (h - k), (h + k) / 2, 2 * k * (h - k) ** 3 / 12)]; c = sum(a * z for a, z, _ in A) / sum(a for a, *_ in A); return c, sum(i + a * (z - c) ** 2 for a, z, i in A)


def trough():
    """Litres level, and with the house 1 degree off along both directions at once."""
    b, w = TROUGH["box"], TROUGH["wall"]; L, B, H = b[3] - b[0] - 2 * w, b[4] - b[1] - 2 * w, b[5] - b[2] - w; s = math.tan(math.radians(1)); return L * B * H / 1e6, L * B * (H - s * (L + B) / 2) / 1e6


def results():
    L, B, H = T["x"][1] - T["x"][0] - 2 * T["t"], T["y"][1] - T["y"][0] - 2 * T["t"], T["z"][1] - T["z"][0] - T["t"]; tilt = lambda s: L * B * (H - s * L / 2) / 1e6; full = tilt(0); span = T["screw_y"] - 252; c, I = channel(*T["rail"]); one = (full + TRAY_KG) * G * .67
    x = [T["x"][0], *T["rail_x"], T["x"][1]]; wide = x[2] - x[1]; q = ACID * G / (L * B)                  # N/mm2 of water from one bottle
    c2, I2 = channel(V["x"][1] - V["x"][0], V["lip"], V["t"]); f = VALVE_KG * G * 4 * SF; arm = D["apron"]["y"] - D["apron"]["lip"] - 582; t = T["t"]
    return {"tray holds level, l": full, "tray holds with the house 1 degree off along its length, l": tilt(math.tan(math.radians(1))), "floor sags between the rails with one bottle, mm": 5 * q * wide ** 4 / (384 * E * t ** 3 / 12), "a rail sags, tray full, mm": 5 * one * span ** 3 / (384 * E * I), "a rail's stress, tray full, factor 1.5, N/mm2": SF * one * span / 8 / I * (T["rail"][1] - c),
            "litres before the leak stops itself: wet at 0.5, shut 15 s later, 7.5 a minute": .5 + 7.5 * 15 / 60, "trough under the coupling, l": trough()[0], "trough, 1 degree off both ways, l": trough()[1], "an open coupling loses until the valve is shut, l": 7.5 * STOP / 60, "the same in 15 s, l": 7.5 * 15 / 60, "pull on one M6 screw on the road, N": TRAY_KG * G * 4 * SF * .67, "valve's bracket on the road, N/mm2": f * arm / I2 * (V["lip"] - c2), "bracket where it hangs, flat, N/mm2": f * arm / ((V["x"][1] - V["x"][0]) * V["t"] ** 2 / 6), "bracket's end moves on the road, mm": f * arm ** 3 / (3 * E * I2)}


if __name__ == "__main__":
    for n, v in results().items(): print(f"{n}: {v:.2f}")
