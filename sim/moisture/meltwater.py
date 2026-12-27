# SPDX-License-Identifier: GPL-3.0-or-later
"""Meltwater of the two outdoor units, third design: both units about 350 higher, warm trays with foam, the upper one drains into the lower one, and one pipe runs through the wall into the sink's drain and the rear dirty tank. How much water by the hour's weather, heat of the trays, falls, levels when something is blocked, weight; other ways beside it. And the garden's slot as house draft 11 draws it.
Report: reports/gate-3/meltwater.md. python sim/moisture/meltwater.py   (20 seconds, needs _scratch/weather). CALCULATED from ASSUMED inputs; nothing measured. mm, plan axes; the road lies at z -845."""
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LOSS, ROOM, COP, COIL, SAFE = 55.0, 21.0, 2.5, 8.0, 1.5     # W/K of the house with its fresh air (36.5 + about 18); C; heat got for each unit of power; K that the coil is colder than the air; on top for warm water, open doors, defrosting. No help from sun, lamps, people. ASSUMED
LOWER, UPPER = (340, 835), (1005, 1500)                    # units with their feet, z; in draft 11: 0 to 495 and 645 to 1,140
TRAY = dict(x=370, y=720, rim=35, sheet=.6, foam=20, cable=75)               # W of cable lying in each tray
TANK, OTHER = 63.0, 21.0                                   # L to the 90% stop; L a day from kitchen and basin: reports/gate-3/plumbing-three-points.md
SLOT = {"slot in the three leaves, stiles taken off": 868, "straight past the root tray's rim": 727, "smallest way over the rim, turning upward": 789}     # cm2, measured in the drawing's solids every 10 mm

ps = lambda t: 611.2 * math.exp((22.46 * t / (272.62 + t)) if t < 0 else (17.62 * t / (243.12 + t)))
wet = lambda p, bar: .622 * p / (bar - p)


def water(t, rh, bar):
    """kg/h of frost and dew on both outdoor coils: the share of the coil's cold that takes out water, from the air's own humidity."""
    q = max(0.0, LOSS * (ROOM - t) * SAFE) * (1 - 1 / COP); s = t - COIL; dw = max(0.0, wet(ps(t) * rh / 100, bar) - wet(ps(s), bar)); lat = (2.834e6 if s < 0 else 2.5e6) * dw; return q * lat / (lat + 1010 * COIL) / 2.6e6 * 3600


def tray_w(out, plate=2.0, air=12.0):
    """W that one tray loses at this outdoor temperature with its whole floor kept at `plate`: open to moving air above, foam below and round."""
    a = TRAY["x"] * TRAY["y"] / 1e6; rim = 2 * (TRAY["x"] + TRAY["y"]) * TRAY["rim"] / 1e6; return (a * air + a * 1 / (.02 / .034 + .08) + rim * (air + 1.5)) * (plate - out)


if __name__ == "__main__":
    import pandas as pd
    print("water of both units by the weather, L a day (hours under 10 C; every hour of the year with heating):")
    for site in ("Atlanta", "Denver", "Minneapolis", "Phoenix", "Seattle"):
        f = ROOT / f"_scratch/weather/{site}.csv"
        if not f.exists(): print("  weather file missing:", site); continue
        d = pd.read_csv(f, index_col=0, parse_dates=True); d["w"] = [water(t, r, p) if t < 10 else 0 for t, r, p in zip(d.temp_air, d.relative_humidity, d.pressure)]
        day = d.w.resample("D").sum(); ice = d.w.where((d.temp_air <= 1)).fillna(0).resample("D").sum(); cold = d.w[d.temp_air < -15]
        print(f"  {site:12} wettest day {day.max():.1f}, 99 of 100 days under {day.quantile(.99):.1f}, wettest hour {d.w.max():.2f} L; falling while it freezes (1 C and less) {ice.max():.1f} on the worst day, {ice.rolling(7).sum().max():.0f} in the worst week; under -15 C at most {0 if cold.empty else cold.max():.2f} an hour; with the rest of the water and 3 L of drying the tank lasts {TANK / (OTHER + 3 + day.max()):.1f} days on such days")
    print("frost by its own humidity at 90%, L/h both units:", {t: round(water(t, 90, 101325), 2) for t in (2, 0, -5, -10, -20)})
    print("one tray, whole floor at +2 C, W:", {t: round(tray_w(t)) for t in (0, -5, -10, -15, -20, -37)}, "; the cable of 75 W holds the whole floor at 0 C down to", round(next(t / 10 for t in range(0, -500, -1) if tray_w(t / 10, 0) > TRAY["cable"]), 1), "C, at +2 down to", round(next(t / 10 for t in range(0, -500, -1) if tray_w(t / 10) > TRAY["cable"]), 1))
    print("  the same with stronger wind (25 W/m2 K): at 0 C down to", round(next(t / 10 for t in range(0, -500, -1) if tray_w(t / 10, 0, 25.0) > TRAY["cable"]), 1), "C")
    rise = .02 * .43 * 1000; room = .37 * .72 * (25 - rise / 2 - 1); full = water(0, 90, 101325); print(f"dead cable: room up to the notch about {room:.1f} L; {room / (full / 2):.0f} h if both units share the work, {room / full:.0f} h if one does it all. Both units flat out, 3.65 kW: {water(0, 90, 101325) / (LOSS * ROOM * SAFE) * 3650:.1f} L/h at 0 C")
    print(f"cables: lower 2.8 m {2.8 * 30:.0f} W, upper with its boot 3.4 m {3.4 * 30:.0f} W, together {6.2 * 30:.0f} W, {6.2 * 30 / 115:.1f} A at 115 V; boot loses {2 * math.pi * .034 / math.log(55 / 25) * .64 * 12:.1f} W at -10 C")
    for n, u, old in (("lower", LOWER, 0), ("upper", UPPER, 645)): rim = u[0] - 45; print(f"{n} unit z {u}, {u[0] - old} higher; tray's rim {rim}, notch {rim - 10}, floor {rim - 35} at its lowest, foam and wall arm under {rim - 55}")
    print(f"highest point {UPPER[1] + 845} over the road, was {1140 + 845}; house's middle of weight up {25 * (340 + 360) / 5665:.1f} mm; free between the units {UPPER[0] - LOWER[1]}, upper arm's underside {UPPER[0] - 100 - 40 - LOWER[1]} over the lower unit")
    s = 2.7; area = .37 * .72 + 2 * (.37 + .72) * .035
    parts = {"drip cap": .1, "two trays, 0.6 sheet": 2 * s * .6 * area, "foam 20 and its skin": 2 * 35 * .02 * area + .1, "cables 6.2 m": .62, "one wall sleeve with foam": .1, "warm boot 0.64 m, pipe indoors 0.75 m": .4, "dry trap, backwater valve, tee": .35, "eight short metal posts instead of tall rubber": .2, "two sets: thermostat, reset cut-out, heat fuse, thermometer, water contact": .4, "two ground-fault breakers, wire": .35, "out: tray, lip and cable of draft 11": -1.2}
    print({k: round(v, 2) for k, v in parts.items()}, f"together {sum(parts.values()):.2f} kg")
    for k, a in SLOT.items(): print(f"{k}: {a} cm2;", ", ".join(f"{l} L/s {.6 * (l / 1000 / (.6 * a / 1e4)) ** 2:.1f} Pa" for l in (30, 60)))
