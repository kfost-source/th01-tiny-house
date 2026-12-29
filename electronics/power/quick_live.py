# SPDX-License-Identifier: GPL-3.0-or-later
"""Quick to move, wiring's part: live house with ground straps on, wet insulating mounts, filling the capacitor rows.
python electronics/power/quick_live.py > electronics/power/quick_live.md
Hand sums, CALCULATED on ASSUMED resistances. An electrician judges; nothing here releases anything."""
import math

STRAPS, LEGS = 17., 100.        # frame to soil through six anchors (120 V drives about 7 A, night-and-touch.md) and through steel legs alone, ohm. A
POST, WIRE = 5., 1.             # the utility's own earth rods; a wire of the post or the house, ohm. A
WET = 500.                      # wet body, hand to foot, ohm (electrical-safety.md)
SUN, AC = 122., 120.            # roof row on the coldest morning; post or inverter, V
LIMIT = dict(dc=12., ac=5.)     # frame to stake, night-and-touch.md
FILM = dict(salt=1.0, thick=1e-4)  # S/m and m: dirty salty water, sim/ladders/ladders.py. A
ASK, BODY = 24000., 1000.       # ohm asked from house to whatever a person on the ground can reach; body in that sum


def par(*r): return 1 / sum(1 / x for x in r)


def frame_v(case, earth, body=None, touch=5.):
    """Frame against far soil, V. earth: frame to soil, ohm. body: somebody on wet grass holds the frame as well. touch: the torn wire's end to soil, ohm: 100 in grass, 5 on a metal post or water pipe. A"""
    e = par(earth, body) if body else earth
    if case in ("own power, sound", "own power, live wire on the frame", "post, sound", "transformer, live post earth"): return 0.
    if case == "own power, bared roof plus touches soil": return SUN * e / (e + touch)
    if case == "own power, bared 120 V wire touches soil": return AC * e / (e + touch)
    if case == "post earth broken, live wire on the frame": return AC * e / (e + WIRE + POST)
    if case == "post earth itself live": return AC * e / (e + WIRE)
    raise KeyError(case)


CASES = ("own power, sound", "own power, live wire on the frame", "own power, bared roof plus touches soil", "own power, bared 120 V wire touches soil",
         "post, sound", "post earth broken, live wire on the frame", "post earth itself live", "transformer, live post earth")


def through(case, earth, touch=5.):
    """mA through a wet person on the grass with a hand on the frame."""
    return 1000 * frame_v(case, earth, WET, touch) / WET


def bared(volts, earth):
    """mA through a wet person on the grass who touches a bared live wire of the house: back through soil and straps."""
    return 1000 * volts / (WET + earth)


def film(length_mm, round_mm):
    """Ohm along a wet salted film: length of the way, width of the film (all round the part), mm."""
    return length_mm / (FILM["salt"] * FILM["thick"] * round_mm)


def need_mm(round_mm, count): return ASK * count * FILM["salt"] * FILM["thick"] * round_mm


def body_ma(ohm, volts=SUN): return 1000 * volts / (ohm + BODY)


FARAD, FULL, WORST = 25., 52., 57.   # one row; usual and full battery, V


def fill_min(amps, volts=FULL, leak=0.): return FARAD * volts / (amps - leak) / 60


def hidden(amps, volts=50.):
    """The largest load that a converter of that many amps can still lift to FULL: ohm and watt. Anything heavier is found because FULL stays away."""
    return volts / amps, volts * amps


def fault_for(amps, minutes, volts=FULL):
    """A fault that acts like a resistor and stretches the filling to that many minutes: watt at that voltage. A smaller one stays hidden."""
    lo, hi = volts / amps * 1.000001, 1e6
    for _ in range(200):
        r = math.sqrt(lo * hi); t = -r * FARAD * math.log(1 - volts / (amps * r)) / 60
        lo, hi = (r, hi) if t > minutes else (lo, r)
    return volts ** 2 / r


def main():
    print("# Results of quick_live.py\n\nCALCULATED on ASSUMED resistances, see the file's head.\n\n## Frame against soil, and a wet person on the grass who holds the frame\n")
    print("| Case | Frame, straps / legs only, V | Person, straps / legs only, mA |\n|---|---|---|")
    for c in CASES: print(f"| {c} | {frame_v(c, STRAPS):.0f} / {frame_v(c, LEGS):.0f} | {through(c, STRAPS):.0f} / {through(c, LEGS):.0f} |")
    for t in (100, 30, 10, 5): print(f"\nOwn power, torn roof lead to soil over {t} ohm: frame {frame_v(CASES[2], STRAPS, touch=t):.0f} / {frame_v(CASES[2], LEGS, touch=t):.0f} V, person {through(CASES[2], STRAPS, t):.0f} / {through(CASES[2], LEGS, t):.0f} mA")
    print(f"\nA wet person on the grass touches a bared live wire: roof plus {bared(SUN, STRAPS):.0f} mA with straps, {bared(SUN, LEGS):.0f} on legs; 120 V {bared(AC, STRAPS):.0f} and {bared(AC, LEGS):.0f}.")
    print("\n## Wet salted mounts\n\n| Way | Ohm each | How many side by side | Ohm in all | mA at 122 V | Length each would need, mm |\n|---|---|---|---|---|---|")
    for n, l, r, k in (("bought post insulator, 60 high, 50 thick", 60, math.pi * 50, 4), ("glass-fibre block, 100 x 60, 100 long", 100, 320, 4), ("glass-fibre side piece, 60 x 40, 500 long", 500, 200, 2), ("two side pieces and two rails, about 160 round each, 500 long", 500, 160, 4), ("tip-in flight, front: two beams 80 x 40, 357 from metal to lowest tread", 357, 240, 2), ("the same, rear, 257", 257, 240, 2), ("glass-fibre plate as wide as the step, 720, 300 to the next metal", 300, 720, 1)):
        o = film(l, r); print(f"| {n} | {o:,.0f} | {k} | {o / k:,.0f} | {body_ma(o / k):.1f} | {need_mm(r, k):,.0f} |")
    print("\n## Filling one row of 25 F\n\n| Converter | To 52 V, min | To 57 V, min | Loads over this are found, W | Under this, ohm |\n|---|---|---|---|---|")
    for a in (5, 8, 16, 25): r, w = hidden(a); print(f"| {a} A | {fill_min(a):.1f} | {fill_min(a, WORST):.1f} | {w:.0f} | {r:.1f} |")
    print("\nA fault like a resistor, W, that still passes: " + "; ".join(f"{a} A, stop after {m} min: {fault_for(a, m):.0f} at 52 V, {fault_for(a, m, WORST):.0f} at 57" for a, m in ((5, 10), (8, 4), (8, 6))) + f". A row with 20% more farad fills with 8 A in {1.2 * fill_min(8, WORST):.1f} min.")
    print(f"Converter off for 10 s at FULL: a leak of 1 A lowers the row by {1 * 10 / FARAD:.1f} V. A resistor in place of the converter, 57 V, three time constants in 3 min: {180 / 3 / FARAD:.1f} ohm, {WORST ** 2 / (180 / 3 / FARAD):.0f} W at the start, and the same without end on a dead short.")


if __name__ == "__main__": main()
