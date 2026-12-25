# SPDX-License-Identifier: GPL-3.0-or-later
"""If the house has no carts: a small sealed lead battery for outages, living at a hookup. CALCULATED from the electrical load list and ASSUMED extras.
  python sim/battery-box/hookup.py             seconds
  python sim/battery-box/hookup.py --energy    three years of weather, SIMULATED with electronics/power/size.py; needs _scratch/weather"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[2] / "electronics/power"))
import size as Z

ESSENTIAL = Z.autonomy(6)["essential_w"]                              # W, controls, two fans low, water valve, escape lights, monitors, contactors, standby, refrigerator
FRIDGE = 29 / Z.C["dcdc"]["eff"]
CONTROLS = 9                                                           # W more than the electrical list, from the control design
PUMPS, LIGHTS = 1000 * .3 / 24 / .93, 1000 * .15 / 24 / .93            # W on average; strict mode, half its lights and devices
FROST = 190 + 30                                                       # W more on the coldest nights: frost heaters of the load list, backup heater's fan and pump
KEEP = {"without the refrigerator": ESSENTIAL - FRIDGE + CONTROLS + PUMPS + LIGHTS, "with it": ESSENTIAL + CONTROLS + PUMPS + LIGHTS}
AGM = dict(ah=110, v=12, kg=32, usd=295.80)                            # Victron AGM Deep Cycle, SOURCED
USABLE, COLD, AGED = .8, .5, .8                                        # share used in a rare outage; at -20 C; left when old. ASSUMED


def bank(n): return dict(kwh=n * AGM["ah"] * AGM["v"] / 1000, usable=n * AGM["ah"] * AGM["v"] / 1000 * USABLE, kg=n * AGM["kg"], usd=n * AGM["usd"])
def hydrogen(cells, amps): return cells * amps * .42                   # litres an hour: all this current makes gas
def gassing(n): return hydrogen(n * 6, .008 * AGM["ah"])               # boost charge, 8 mA per Ah (EN IEC 62485-2 as quoted)
def vent_cm2(n): return 28 * .05 * n * 6 * 8 * AGM["ah"] / 1000        # each of two openings, high and low


def from_hookup():
    """kWh a year from the hookup when the battery is kept full: sun used the hour it comes, the rest bought. Small winter garden with its lamps on, and the full garden. Beside it today's six packs with roof panels only, and with eight ground panels."""
    H, Y = Z.house(); P, E = Z.P, Z.P["power"]; loss = 1 + P["energy_common"]["loss_fraction"]["value"]; out = {}
    big, ground = Z.energy(6, 0), Z.energy(6, 8)
    for c in H.SITES:
        r = {}
        for plan in ("winter", "full"):
            y = Y[c, plan]; load = (y.total_w.values / 1000 + Z.HOT * loss / 24); sun = E["solar_efficiency"]["value"] * E["solar_roof"]["value"] * Y[c, "full"].flat.values / 1000 * .98
            r[plan] = (round((load - sun).clip(0).sum() / len(y) * 8766), round(load.mean() * 24, 1))
        out[c] = dict(small_garden=r["winter"], full_garden=r["full"], six_packs=[(round(b["outside_kwh_year"]), round(b["outside_days_year"]), round(float(b["light_pct"]))) for b in (big[c], ground[c])])
    return out


if __name__ == "__main__":
    for k, w in KEEP.items(): print(f"{k}: {w:.0f} W, {w * .024:.1f} kWh in 24 h, {w * .072:.1f} in 72 h; coldest nights {(w + FROST) * .024:.1f} and {(w + FROST) * .072:.1f}")
    for n in (4, 8):
        b = bank(n); print(f"{n} AGM: {b['kwh']:.1f} kWh, {b['usable']:.1f} usable, {b['kg']} kg, ${b['usd']:,.0f}; hours " + ", ".join(f"{k} {b['usable'] * 1000 / w:.0f}" for k, w in KEEP.items()) + f"; aged {b['usable'] * AGED * 1000 / KEEP['without the refrigerator']:.0f}; at -20 C {b['kwh'] * COLD * 1000 / (KEEP['with it'] + FROST):.0f} h; hydrogen {gassing(n):.0f} L/h, vents {vent_cm2(n):.0f} cm2 each")
    print(f"charger stuck at 35 A on 24 cells: {hydrogen(24, 35):.0f} L of hydrogen an hour, enough for {hydrogen(24, 35) / 40:.0f} m3 of burnable air")
    if "--energy" in sys.argv:
        for name, x in from_hookup().items(): print(name, x)
