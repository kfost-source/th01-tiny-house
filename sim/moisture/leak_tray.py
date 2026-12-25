# SPDX-License-Identifier: GPL-3.0-or-later
"""A catch tray with fans under each climate unit, the garden's slot, and a dryer in a box under the floor (looked at and dropped). python sim/moisture/leak_tray.py   (1 second)
Hand sums, CALCULATED from mostly ASSUMED inputs; nothing measured. Boxes in mm: x from the front, y from the sun side, z from the floor, floor plan 5 (gate2/interior-short 5844de14)."""
import csv, math, pathlib
from garden_leak import AIR, GAS, KG, LFL
from leak_places import plume

ROOM, GARDEN = 27.9, 3.15                        # m3
UNIT = dict(x=(4476, 4676), z=1998, length=729)
TRAY = {"rooms' unit": dict(pan_y=(0, 809), box_y=(80, 660), fans=4), "garden's unit": dict(pan_y=(1337, 2146), box_y=(1600, 2090), fans=3)}
LIP, PAN_Z, PAN_LOW, BOX_Z = 60, 1950, 1935, 1870   # lip ahead of the unit's front; top of the lip; underside of the pan over the glass door; underside with the fans
END = 50                                         # the pan reaches this far past the unit's ends; at the sun and door side the wall closes it at 30
FAN = dict(q=.0389, p=20.4, dba=24.6, w=1.56, kg=.19)             # one 140 mm fan: free flow m3/s, highest pressure Pa, dB(A), W, kg; SOURCED, noctua.at NF-A14 PWM; the 1 m is ASSUMED
SHEET, LOSS = .0008 * 2700, 1.8                  # kg/m2, aluminium 0.8 mm; pressure losses of gap, bends and grille in velocity heads of the gap, ASSUMED
MIDDLE = 1.4                                     # middle of a stream against its average, as on the worktop
rows = []; add = lambda **k: (rows.append(k), print(" | ".join(f"{a}: {b}" for a, b in k.items())))
pct = lambda c: round(100 * c / LFL)


def flow(fans, gap):
    """m3/s of `fans` running fans that breathe through the gap (m2) between unit and lip. Straight fan curve from free flow to highest pressure."""
    lo, hi = 0.0, fans * FAN["q"]
    for _ in range(60):
        q = (lo + hi) / 2; have = FAN["p"] * (1 - q / (fans * FAN["q"])); lo, hi = (q, hi) if have > LOSS * .6 * (q / gap) ** 2 else (lo, q)
    return q


def main():
    m = KG / 60; full = KG / (ROOM + GARDEN)
    for name, t in TRAY.items():
        long = (t["pan_y"][1] - t["pan_y"][0]) / 1000; slant = math.hypot(LIP, UNIT["z"] - PAN_Z) / 1000; gap = UNIT["length"] / 1000 * slant + .26 * math.hypot(END, UNIT["z"] - PAN_Z) / 1000 + .26 * .03
        area = long * .26 + (long + .52) * .045 + 2 * (.2 + (t["box_y"][1] - t["box_y"][0]) / 1000) * (PAN_LOW - BOX_Z) / 1000; kg = area * SHEET + .3 + .4 + .2
        add(what="tray", unit=name, gap_cm2=round(1e4 * gap), sheet_m2=round(area, 2), tray_kg=round(kg, 1), fans=t["fans"], fans_kg=round(t["fans"] * FAN["kg"], 1), watts=round(t["fans"] * FAN["w"], 1), dBA_1m=round(FAN["dba"] + 10 * math.log10(t["fans"]), 1))
        for run in range(t["fans"], 0, -1):
            q = flow(run, gap)
            for minutes in (1.0, .5): s = m / minutes / q; add(what="leak caught by the tray, unit's fan off", unit=name, fans_running=run, minutes=minutes, l_s=round(1000 * q), gap_m_s=round(q / gap, 1), out_of_the_fans_pct=pct(s), with_room_filled_pct=pct(s + full), middle_pct=pct(MIDDLE * s + full))
        q = flow(t["fans"], gap); add(what="a quarter of the gas misses the tray, one minute", unit=name, under_it_at_1_m_pct=round(100 * plume(1.0, KG / 4, 1.0)), middle_pct=round(140 * plume(1.0, KG / 4, 1.0)))
    add(what="lip and louvre", steepest_blow_deg_below_level=round(math.degrees(math.atan2(UNIT["z"] - PAN_Z, LIP))), if_the_slot_lies_80_mm_back=round(math.degrees(math.atan2(UNIT["z"] - PAN_Z, LIP + 80))), pan_over_door_hole_mm=PAN_LOW - 1930)
    for what, fall in (("all fans dead, no tray", .998), ("all fans dead, gas pours out of the tray's fan holes", (BOX_Z - 1000) / 1000)): add(what=what, water_cabinet_pct=round(100 * plume(fall, KG, 1.0)), middle_pct=round(140 * plume(fall, KG, 1.0)))
    for q in (.147, .111, .064):
        for back in (0.0, .35): s = m / q / (1 - back); add(what="unit's own fan on, the tray does nothing for it", l_s=round(1000 * q), drawn_back=back, stream_pct=pct(s), with_room_filled_pct=pct(s + full), middle_pct=pct(MIDDLE * s + full))
    for w in (1, 2, 3, 5): add(what="drain pipe outdoors without a fan", wind_m_s=w, wind_pushes_pa=round(.5 * 1.25 * w * w * .8, 1), gas_pulls_pa_half_mixed=round(((GAS - AIR) / 2) * 9.81 * .2, 1), gas_pulls_pa_pipe_full=round(((GAS - AIR) / 2) * 9.81 * 1.0, 1))
    add(what="fan that blows it outdoors all day", l_s=30, heat_lost_w_at_25_k=round(30 * 1.21 * 25))
    for q in (30, 91):
        for free in (866, 433): v = q / 1000 / (free / 1e4); add(what="garden's slot", l_s=q, free_cm2=free, m_s=round(v, 2), pa=round(.6 * (v / .6) ** 2, 1))
    for c in (.10, .30, .57):
        for t in (30, 60): add(what="room gas drawn into the garden by its fan, 30 L/s", seconds=t, at_slot_pct=round(100 * c), garden_pct=round(100 * c * (1 - math.exp(-.030 * t / GARDEN))))
    add(what="slot alone, garden 10 K warmer", exchange_l_s=round(1000 * .6 * .0866 / 3 * math.sqrt(9.81 * .062 * 10 / 295), 1))
    for kg in (.2, .3, .4): add(what="dryer's own R-32 into its air, one minute", kg=kg, stream_pct=round(100 * kg / 60 / .061 / .307), rooms_mixed_pct=round(100 * kg / ROOM / .307, 1))
    x, y, z = .465, .740, .300; a = 2 * (x * y + x * z + y * z); steel, wool = a * 7.85 * 1.0, a * .025 * 60; duct = 3.0; dryer = 20.9; all_ = steel + wool + duct + dryer
    hitch = lambda kg, at: kg * (3173 - at) / 5610
    add(what="dryer under the floor", box_m2=round(a, 2), steel_1_mm_kg=round(steel, 1), wool_kg=round(wool, 1), ducts_flaps_kg=duct, dryer_kg=dryer, all_kg=round(all_, 1), more_than_24_kg=round(all_ - 24, 1), hitch_kg_more=round(hitch(all_, 1162) - hitch(24, 1387), 1), heat_lost_w_at_25_k=round(a * 25 / (.025 / .04 + .17)))


if __name__ == "__main__":
    main(); keys = list(dict.fromkeys(k for r in rows for k in r))
    with open(pathlib.Path(__file__).with_name("leak_tray.csv"), "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, keys, lineterminator="\n"); w.writeheader(); w.writerows(rows)
