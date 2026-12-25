# SPDX-License-Identifier: GPL-3.0-or-later
"""If the house has no carts: a small sealed lead battery for outages, living at a hookup. CALCULATED from the electrical load list and ASSUMED extras.
  python sim/battery-box/hookup.py             seconds
  python sim/battery-box/hookup.py --energy    three years of weather, SIMULATED with electronics/power/size.py; needs _scratch/weather"""
import math, sys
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


# the box: behind the wheels, middle line, x 3,857 to 4,467. kg, ASSUMED but the batteries
BOX = {4: {"batteries": 128, "tray, slots, cover": 8, "foam on sides and below": 2, "shield under the floor": 9, "cables, fuses, cut-off, sensors": 7, "warmers": 1}, 8: {"batteries": 256, "tray, slots, cover": 13, "foam on sides and below": 4, "shield under the floor": 15, "cables, fuses, cut-off, sensors": 10, "warmers": 2}}
SLOTS_CM2 = 2 * 80 * 4                                                 # two slots of 0.8 m x 40 mm, high; as much open mesh low down
W_K, WASH, KJ_KG = 3.3, 8.3, .9                                        # heat leak of the tray, W/K; more if the full air flow of the hydrogen sum (23 m3/h) passes the batteries; heat held by lead batteries. ASSUMED
SAFE = ESSENTIAL - FRIDGE + CONTROLS                                   # W: controls, monitors, fans low, water valve, escape lights and radio; no pumps, no room lights
ALARM_WH, ALARM_W, ESCAPE_W, SIRENS = 12.8 * 20 * .8, .85 + .3, 6, 15              # the alarm battery of the control design


def percent_hydrogen(amps, strings=1): return 100 * strings * hydrogen(24, amps) / 1000 / (SLOTS_CM2 / 28)      # air change by the rule A = 28 Q, 0.1 m/s through the openings
def cools_to(hours, leak=W_K, air=-20, start=5, n=8): return air + (start - air) * math.exp(-hours * 3600 * leak / (AGM["kg"] * n * KJ_KG * 1000))
def cold_kwh(n, soaked): return bank(n)["kwh"] * (.6 * .5 if soaked else .8 * .6)            # capacity left (0.6 at -18 C, SOURCED Lifeline) x share that may be used: half must stay in at -20 C or it freezes


# hookup and no house battery: what one 12 V lead battery must carry when the post fails. W on average over 24 h, ASSUMED from the load list
SMALL = {"alarms and phone link": ALARM_W, "escape lights, 90 minutes": ESCAPE_W * 1.5 / 24, "one fresh-air fan, low": 7.5, "controllers, battery and gas monitors": 21 + 8, "backup heater's fan and pump": 30}
DC24 = {"controllers": 12, "fans": 15, "valve": 10, "lights and radio": 36, "monitors": 8, "server": 45, "pumps": 60, "dosing machine": 36, "refrigerator": 29}
POST_W = 120 * 24                                                      # a 30 A post, 80% for long use


def small_battery(): w = sum(SMALL.values()); return w, w * 24, AGM["ah"] * AGM["v"] * USABLE / w      # W, Wh a day, hours one battery lasts new and warm


def grid(along, across, room=(610, 1400), wall=30, gap=7):
    """Batteries that fit in one layer between the rails behind the wheels, as rows and columns. Room from layout's plan if the grey water tank goes elsewhere."""
    return int((room[0] - 2 * wall + gap) // (along + gap)), int((room[1] - 2 * wall + gap) // (across + gap))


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
    from ways import LIKELY, NOW, hitch
    for n, parts in BOX.items(): kg = sum(parts.values()); h = hitch(kg, (4160,)); t = LIKELY - NOW[0] + kg; print(f"box for {n}: {kg} kg, house {t}, hitch {h:.0f} kg, {h / t:.1%}")
    print("hydrogen in the box: " + ", ".join(f"{a} A stuck {hydrogen(24, a):.0f} L/h one string {percent_hydrogen(a):.1f}%, both {percent_hydrogen(a, 2):.1f}%" for a in (.88, 20, 35)))
    print("eight batteries, unheated in -20 C from 5 C: " + ", ".join(f"{h} h {cools_to(h):.0f} C, in the full air flow {cools_to(h, W_K + WASH):.0f}" for h in (12, 24, 48)) + f"; to hold 5 C {25 * W_K:.0f} or {25 * (W_K + WASH):.0f} W")
    for n in (4, 8): print(f"{n} at -20 C: " + "; ".join(f"{k} " + " to ".join(f"{cold_kwh(n, q) * 1000 / w:.0f}" for q in (True, False)) + " h" for k, w in (("safety only", SAFE), ("with frost heaters and heater fan", SAFE + FROST))))
    print(f"safety loads {SAFE:.0f} W; alarm battery: alarms {ALARM_WH / ALARM_W:.0f} h, with escape lights and radio {ALARM_WH / (ALARM_W + ESCAPE_W):.0f} h, sirens sounding too {ALARM_WH / (ALARM_W + ESCAPE_W + SIRENS):.0f} h, half of that at -20 C")
    print(f"carts, 32 kWh, 90% used, -20 C, loads with refrigerator, frost heaters and 110 W for both jackets: {32 * 900 / (KEEP['with it'] + FROST + 110):.0f} h")
    w, wh, h = small_battery(); print(f"no house battery: one 12 V battery carries {w:.0f} W, {wh:.0f} Wh a day, lasts {h:.0f} h, without the heater {AGM['ah'] * AGM['v'] * USABLE / (w - 30):.0f} h; stuck at 5 A {hydrogen(6, 5):.0f} L hydrogen an hour; 24 V loads {sum(DC24.values())} W; hob and room unit with them {1800 + 1000 + sum(DC24.values())} W of {POST_W} at the post")
    for kg in (0, 45): h = hitch(kg, (4160,)); t = LIKELY - NOW[0] + kg; print(f"{kg} kg in the battery place: house {t}, hitch {h:.0f} kg, {h / t:.1%}")
    print("behind the wheels, rows and columns, narrow side along the house:", grid(171, 330), "long side along:", grid(330, 171))
    for x in (1210, 1550, 4162): h = hitch(310, (x,)); t = LIKELY - NOW[0] + 310; print(f"310 kg at x {x}: hitch {h:.0f} kg, {h / t:.1%}, axles as drawn")
    if "--energy" in sys.argv:
        for name, x in from_hookup().items(): print(name, x)
