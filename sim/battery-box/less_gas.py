# SPDX-License-Identifier: GPL-3.0-or-later
"""Would a battery that gives off less gas need less distance? The fire thread's still-air sum (sim/fire/open_unit.py) put to other published tests.
  python sim/battery-box/less_gas.py      CALCULATED; still air, evenly mixed, against a wall. Wind, poison and calm nights are not in it."""
import math

DISCOVER = (684 + 197, 5.8)                                            # all gas in L with carbon dioxide, lower limit in % (fire thread)
#      cells that ran away, L of each gas with its limit, L of carbon dioxide
TESTS = {"Pylontech US5000, 4.8 kWh": (15, [(479, 4.0), (812, 2.1), (57, 12.5)], 282), "Anker X1, one 5 kWh module": (4, [(131, 5.0), (17, 12.5)], 50)}
EG4 = 53.5 / 274                                                       # only hydrocarbons are published; the rest ASSUMED in Discover's proportions


def air(litres, limit): return litres / 1000 / (limit / 100)           # m3 just burnable
def reach(volume, share=1): return (3 * volume / share / math.pi) ** (1 / 3)
def mix(gases, inert): total = sum(v for v, _ in gases) + inert; return total, total / sum(v / e for v, e in gases)


def rows():
    out = {"Discover Helios, 16 kWh": (4, air(*DISCOVER)), "EG4 LifePower4 V2, 5 kWh": (2, air(DISCOVER[0] * EG4, DISCOVER[1])),
           "EG4, hydrogen as in SOK's test": (2, air(*mix([(53.5 * 224 / 39, 4.0), (53.5, 5.0)], 0)))}
    for n, (cells, gases, co2) in TESTS.items(): out[n] = (cells, air(*mix(gases, co2)))
    out["sodium NFPP, ONE bare 160 Ah cell"] = (1, air(137.1, 5.9))     # limit SOURCED, maker's page
    return out


#        kWh, kg, litres, price of one; how many for about 30 and 15 kWh
UNITS = {"Discover": (16.08, 136, 103, "$4,273", 2, 1), "EG4": (5.12, 45.2, None, "$1,471", 6, 3), "Zenaji Aeon, titanate": (1.93, 36, 36, "AUD 3,999", 16, 8), "sodium, Green Boat": (4.8, 60, 48, "EUR 2,099", 6, 3),
         "SimpliPhi AmpliPHI 3.8": (3.8, 39, 25, "$3,293", 8, 4), "Victron AGM 220 Ah, 80% used": (2.64 * .8, 65, 30, "AUD 717", 16, 8)}

if __name__ == "__main__":
    for n, (cells, v) in rows().items(): print(f"{n}: {cells} cells, {v:.1f} m3 burnable, {reach(v):.1f} m, quarter of the limit {reach(v, .25):.1f} m")
    for n, (e, kg, lit, money, a, b) in UNITS.items(): print(f"{n}: " + "; ".join(f"{k} = {k * e:.1f} kWh, {k * kg:.0f} kg" + (f", {k * lit} L" if lit else "") for k in (a, b)) + f"; one {money}")
