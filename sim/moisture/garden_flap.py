# SPDX-License-Identifier: GPL-3.0-or-later
"""The garden fan's flap: gaps of the drawn one (house draft 10), two hanging leaves on a rubber seat instead, air through what stays open, springs, weight; the exchanger's carrier; the leak trays with a drain hose beside them.
Report: reports/gate-3/garden-flap.md. python sim/moisture/garden_flap.py   (1 second). CALCULATED by hand from ASSUMED inputs; nothing measured. mm, plan axes."""
import math
import leak_tray as L
import night_noise as N

SLOT = .0866                                                      # m2, open for good, middle z 643
IN = dict(x=(1606, 2042), z=(2191, 2349))                         # inside of the fan's part of the box
OLD = dict(x=(1609, 2039), z=((2194.5, 2269.5), (2270.5, 2345.5)), thick=1)      # drawn blades, shut: 430 x 75 round axles at z 2,232 and 2,308
WINDOW = dict(x=(1618, 2030), z=((2203, 2259), (2281, 2337)))     # holes in the seat plate
LEAF = dict(x=(1609, 2039), z=((2194, 2268), (2272, 2346)), y=(885, 886), axis_y=889, axis_down=2)
SEAL_N_M, SEAL_GAP = 15.0, .05                                    # N/m of soft silicone lip pressed 2 mm; mm of gap left on average along it: ASSUMED
DRIVE = 2.5                                                       # Nm, motor and spring, Belimo TF24, SOURCED
CLASS1 = .0203                                                    # m3/s per m2 at 250 Pa, AMCA leakage class 1 (4 cfm/ft2), SOURCED: Johnson Controls' page
GAPS = {"over the two panels": 16 * 1512, "entrance sheet to ceiling": 42 * 764, "rail to solid ceiling": 30 * 124, "entrance sheet to sun wall": 40 * 408, "rear sheets to sun wall": 40 * 1123, "over the rail to the sun wall": 27 * 764}      # mm2, garden_front.yaml of draft 10; a lower bound
area = lambda x, z: (x[1] - x[0]) * (z[1] - z[0])


def chimney(top, kelvin=10.0, height=1.63, slot=SLOT):
    """L/s through an upper opening (m2) and the slot below, garden warmer than the rooms."""
    pa = 1.2 * 9.81 * height * kelvin / 295; a = .6 / math.sqrt(1 / top ** 2 + 1 / slot ** 2); return 1000 * a * math.sqrt(2 * pa / 1.2)


def turn(p, deg):
    """A leaf's point (y, z) relative to its axis, after opening."""
    t = math.radians(deg); y, z = p; return y * math.cos(t) - z * math.sin(t), y * math.sin(t) + z * math.cos(t)


if __name__ == "__main__":
    gap = area(IN["x"], IN["z"]) - sum(area(OLD["x"], z) for z in OLD["z"]); print("drawn flap, open when shut, cm2:", round(gap / 100, 1))
    per = [2 * (WINDOW["x"][1] - WINDOW["x"][0] + 9 + z[1] - z[0] + 9) / 1000 for z in WINDOW["z"]]; leak = sum(per) * SEAL_GAP / 1000; free = sum(area(WINDOW["x"], z) for z in WINDOW["z"]) / 1e6
    print("lap of the leaves on the seat, mm:", [(a[0] - b[0], b[1] - a[1]) for a, b in zip(WINDOW["z"], LEAF["z"])], WINDOW["x"][0] - LEAF["x"][0], LEAF["x"][1] - WINDOW["x"][1])
    q = CLASS1 * area(IN["x"], IN["z"]) / 1e6; limit = q / (.6 * math.sqrt(2 * 250 / 1.2)); print(f"seal {sum(per):.2f} m, gap left {1e4 * leak:.1f} cm2; limit by class 1: {1000 * q:.2f} L/s at 250 Pa = {1e4 * limit:.2f} cm2; at 25 Pa {1000 * .6 * limit * math.sqrt(2 * 25 / 1.2):.2f} L/s; windows {1e4 * free:.0f} cm2")
    for what, a in (("leaf seal as designed", limit), ("drawn flap", gap / 1e6), ("flap stuck open", free), ("the slot of 866 cm2 comes on top of each; other upper gaps as drawn", sum(GAPS.values()) / 1e6)): print(f"  {what}: {1e4 * a:.0f} cm2, chimney with the garden 10 K warmer {chimney(a):.1f} L/s, 3 K {chimney(a, 3):.1f}")
    for p in ((-3, -72), (-3, 2), (-4, -72), (-4, 2)): print("  leaf's corner open 80 degrees, y", round(LEAF["axis_y"] + turn(p, 80)[0], 1), "z from its axis", round(turn(p, 80)[1], 1))
    print("  most that the upper lip presses towards the seat while turning, mm:", round(max(LEAF["y"][0] - (LEAF["axis_y"] + turn((-4, 2), d)[0]) for d in range(0, 81)), 2))
    w, h = .43, .074; need = 2 * (SEAL_N_M * w * .0685 + 2 * SEAL_N_M * .065 * .035); print(f"spring: both leaves need {need:.2f} Nm at the seat, drive gives {DRIVE}, factor {DRIVE / need:.1f}")
    print("gaps, cm2:", {k: round(v / 100) for k, v in GAPS.items()}, "together", round(sum(GAPS.values()) / 100))
    for d in (4, 6): t = 500 * need / 2 * 430 / (79000 * math.pi * d ** 4 / 32); print(f"  axle of {d}: far end lags {math.degrees(t):.1f} degrees, {72 * t:.1f} mm at the leaf's foot; the lip is pressed 2")
    print(f"slot alone, both ways at once: {1000 * .6 / 3 * 1.397 * math.sqrt(9.81 * 10 / 295 * .062 ** 3):.1f} L/s at 10 K, {1000 * .6 / 3 * 1.397 * math.sqrt(9.81 * 3 / 295 * .062 ** 3):.1f} at 3 K")
    v = .06 / free; pa = 1.5 * .6 * v * v; fan = N.garden_fan(60, blades=free / 3); print(f"60 L/s: {v:.2f} m/s in the windows; three fans at speed {fan[0]:.2f}, {fan[1]:.0f} Pa, {fan[2]:.1f} dBA, {fan[3]:.1f} W; 30 L/s {N.garden_fan(30, blades=free / 3)[2]:.1f} dBA")
    s = 2.7; parts = {"box 1 mm": s * (2 * .52 * .135 + 3 * .135 * .16 + .52 * .16 - .43 * .146), "seat plate": s * (.436 * .158 - free + .02), "two leaves": s * 2 * (.43 * .074 + .02 * .43), "two axles, 6 mm": .9 * math.pi * .003 ** 2 * 7850, "seal": sum(per) * .04, "link, two switches, two springs": .14, "drive": .62, "three fans": .63, "grille, leaf guard": .3, "fixed sheet 769 x 190": s * (.769 * .190 - .435 * .146 + 2 * .944 * .015), "channel for the film panel under it": .77 * .3, "screws, sealant, gland": .15}
    print({k: round(v, 2) for k, v in parts.items()}, "together", round(sum(parts.values()), 2), "kg; booked 3.4. First film panel shorter: about", round(-1.22 * (1 - (2 * .769 + 2 * .209 + .769) / (2 * .769 + 2 * .399 + .769)), 2))
    m = 14.5 + .55 + .8 + .5; bar = m * 9.81 * 3 * 1.5 / 4 * .065; z3 = .65; print(f"exchanger, tray, bars, water {m:.1f} kg: {.43 * m / 14.5:.2f} kN a point by the ceiling list's sum (0.43 for 14.5), 0.77 allowed; bar 30 x 30 x 3 bends with {bar:.1f} Nm, {bar / z3:.0f} MPa; two bars {2 * .66 * .46:.2f} kg")
    for block in (0, 16): keep = .0818 - block / 1e4; q3, q4 = (1000 * L.flow(n, keep) if L.FAN.update(q=N.G2["q"], p=N.G2["p"]) is None else 0 for n in (3, 4)); print(f"leak trays, {block} cm2 of the gap behind a hose: garden's unit {q3:.0f} L/s, rooms' {q4:.0f}")
