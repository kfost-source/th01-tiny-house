# SPDX-License-Identifier: GPL-3.0-or-later
"""The rooms' climate unit in front of the closed garden's rear end, and a refrigerant leak in floor plan 5. python sim/moisture/rooms_unit_air.py   (2 seconds)
Hand sums only: flat jet out of the unit, the cold-night balance of bed_three_zones.py with part of the warm air drawn straight back in, the falling gas of gas_fixes.py. CALCULATED from mostly ASSUMED inputs, nothing measured."""
import csv, math, pathlib
import bed_three_zones as B
from garden_leak import AIR, GAS, KG, LFL
from gas_fixes import box, trough
from leak_places import plume

UNIT_X, UNIT_Y = 4.476, (.030, .759)                 # m; unit's front, floor plan 5
END = {"plan 5 as drawn": 3.620, "garden end moved forward": 3.170}
HOOD_X, HOOD_Y, PAN_X, BAY_X, BAY_Y = 3.621, 1.656, 3.988, 3.366, 1.536
SLOT = (.66, .055)                                   # m, outlet of the unit, ASSUMED
FLOW = dict(high=.111, low=.064)                     # m3/s, SOURCED, maker's sheet
CAP_K, STOP_C = .01, 30.0                            # share of the heat lost for each K of return air over 20 C; highest set temperature: over it the unit throttles. First ASSUMED, second SOURCED
FANS = .098                                          # m3/s, four small mixing fans, lower end; the same amount must come back
FLOOR, GARDEN_FLOOR, ROOM = 4.676 * 2.146, 1.608 * .804, 27.9     # m2, m2, m3
DRAFT = .2                                           # m/s at a hood from which it begins to spill, SOURCED (PMC4551065)


def jet(s, q):
    """Highest speed after s metres of a flat jet, m/s, and share of room air drawn along (0 = none)."""
    w, h = SLOT; u = q / (w * h); core = 6 * h; flat = u * min(1.0, 2.4 * math.sqrt(h / s)); far = 6 * w            # beyond six widths it is round and falls faster
    return (flat if s < far else flat * math.sqrt(far / s)) if s > core else u, .62 * math.sqrt(s / h) - 1


def hood_side(end, q):
    """Speed where the turned stream passes the hood's side: way to the end wall, along it, across the aisle. The lower figure lets it spread in height too."""
    s0 = UNIT_X - end; s = s0 + (.804 - sum(UNIT_Y) / 2) + (HOOD_Y - .804); u, _ = jet(s, q); return u * math.sqrt(SLOT[0] / (SLOT[0] + .22 * s)) * .5, u


def night(to, bed, back, fans, case):
    """Rear, front, heat needed. fans: m3/s blown forward under the ceiling on top of what warmth moves."""
    keep = B.swap; B.swap = lambda size, d, cd: keep(size, d, cd) + (1000 * fans * B.RHO * d if size == B.AISLE else 0.0)
    try: return B.night(to, bed, "door open, bed fan on", **case)
    finally: B.swap = keep


def returns(rear, need, back, units):
    """Air at the unit's inlet: the share `back` of it is its own warm outflow."""
    return rear + back / (1 - back) * need / units / (1000 * FLOW["high"] * B.RHO)


def limit(units, back, fans=0.0, bed=18.0, case="careful"):
    c = B.CASES[case]; to = 15.0; why = "-"
    while to > -30:
        rear, front, need = night(to - .5, bed, back, fans, c); inlet = returns(rear, need, back, units); have = B.gives(to - .5, units, c["frost"]) * (1 - CAP_K * max(0, inlet - 20))
        if rear > 27: why = "rear over 27 C"; break
        if inlet > STOP_C: why = "unit throttles"; break
        if need > have: why = "heat"; break
        to -= .5
    rear, front, need = night(to, bed, back, fans, c); return dict(lowest_c=to, stopped_by=why, rear_c=round(rear, 1), front_c=round(front, 1), inlet_c=round(returns(rear, need, back, units), 1), heat_w=round(need))


def edge(z1, z2, length, area, minutes, used=1.0):
    """Percent of the burnable limit: on the board z1 below the unit, and on the floor after spilling over the board's edge, z2 above the floor. First what arrives, then with the gas already lying there drawn in again."""
    m = KG / minutes / 60; a = min(GAS / LFL, plume(z1, KG, minutes)); q = m / a / LFL + m / trough(length, z2, used, minutes=minutes) / LFL - m / GAS; f = m / q / LFL
    return 100 * a, 100 * f, 100 * f * box(length, z2, area, used, minutes=minutes) / trough(length, z2, used, minutes=minutes)


if __name__ == "__main__":
    rows = []; add = lambda **k: (rows.append(k), print(" | ".join(f"{a}: {b}" for a, b in k.items())))
    for name, end in END.items():
        for f, q in FLOW.items():
            u, drawn = jet(UNIT_X - end, q); a, b = hood_side(end, q); add(what="air", case=name, fan=f, free_m=round(UNIT_X - end, 2), at_end_wall_m_s=round(u, 1), room_air_drawn_times=round(drawn, 1), beside_hood_m_s=f"{a:.1f} to {b:.1f}", passes_hood_side_by_m=round(HOOD_X - end, 2), before_pan_m=round(PAN_X - end, 2))
    for case in ("careful", "middle"):
        for units in (2, 1):
            for back in (0.0, .2, .35, .5):
                for fans in (0.0, FANS): add(what="cold", case=case, units=units, back=back, mixing_fans=fans > 0, **limit(units, back, fans, case=case))
    m = KG / 60
    for minutes in (1.0, 4.0):
        for n, z1, z2, L in (("rooms' unit, down to the water cabinet's top", .998, 1.0, .73), ("garden's unit, over the worktop", 1.098, .90, .8)):
            for A in (FLOOR - GARDEN_FLOOR, 6.0):                      # whole floor beside the garden; without the furniture
                for used in (1.0, .5): p = edge(z1, z2, L, A, minutes, used); add(what="leak, fans off", case=n, minutes=minutes, floor_m2=round(A, 1), edge_used=used, on_board_pct=round(p[0]), first_on_floor_pct=round(p[1]), end_on_floor_pct=round(p[2]))
    for minutes in (1.0, 4.0):                                       # rooms' unit, frozen floor plan 5: what lies under it. Middle of a round plume 1.4 times its average, as on the worktop
        for n, z in (("face of a person at the machine's screen, 1.60 m", 1.60), ("their hands, 1.10 m", 1.10), ("top of the water cabinet, pump and lamp, 1.00 m", 1.0), ("floor", 0.0)): v = 100 * min(GAS / LFL, plume(1.998 - z, KG, minutes)); add(what="leak, fans off, stream under the rooms' unit", case=n, minutes=minutes, average_pct=round(v), middle_pct=round(min(100 * GAS / LFL, 1.4 * v)))
    for q in (.110, .073, .055): add(what="leak in one minute, gas fans catch all of it", l_s=round(1000 * q), stream_pct=round(100 * m / q / LFL), with_the_room_filled_pct=round(100 * m / q / LFL + 100 * KG / (ROOM + 3.15) / LFL))
    add(what="leak, all mixed", rooms_pct=round(100 * KG / ROOM / LFL, 1), rooms_and_garden_pct=round(100 * KG / (ROOM + 3.15) / LFL, 1))
    for back in (0.0, .35, .5): add(what="leak in one minute, unit's fan on", back=back, stream_pct=round(100 * m / FLOW["high"] / LFL / (1 - back)))
    layer = KG / ((FLOOR - GARDEN_FLOOR) * .3); add(what="garden", all_gas_in_a_0_3_m_layer_outside_pct=round(100 * layer / LFL), garden_if_that_layer_flows_in_0_3_m_deep_pct=round(100 * KG / (FLOOR * .3) / LFL), garden_mixed_from_it_pct=round(100 * KG / (FLOOR * .3) * GARDEN_FLOOR * .3 / 3.15 / LFL, 1))
    gp = 9.81 * (GAS - AIR) / AIR * layer / GAS; add(what="garden", inflow_through_floor_gap_l_s=round(1000 * .6 * .0255 * math.sqrt(2 * gp * .3)), fill_0_3_m_min=round(GARDEN_FLOOR * .3 / (.6 * .0255 * math.sqrt(2 * gp * .3)) / 60, 1))
    for hood in (0, 47, 75):                                         # L/s of outdoor air for the hood, lid on and off (hood-air.md)
        for minutes in (15, 30):
            t = wall = 0.0                                             # change of the air and of the heavy parts, K; stores as in house.py, heat of the pan not counted
            for _ in range(minutes * 60): t, wall = t - (1854 + hood * B.RHO * (30 + t) - 150 * (wall - t)) / 1e6, wall - 150 * (wall - t) / 2.5e6
            add(what="both units off for cooking at -10 C", hood_l_s=hood, minutes=minutes, air_cools_k=round(-t, 1))
    q = limit(2, .35); add(what="cold", case="careful, fan on low", units=2, back=.35, inlet_c=round(q["rear_c"] + .35 / .65 * q["heat_w"] / 2 / (1000 * FLOW["low"] * B.RHO), 1))
    keys = list(dict.fromkeys(k for r in rows for k in r)); out = pathlib.Path(__file__).with_name("rooms_unit_air.csv")
    with open(out, "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, keys, lineterminator="\n"); w.writeheader(); w.writerows(rows)
