# SPDX-License-Identifier: GPL-3.0-or-later
"""Ways to keep a one-minute leak of the whole charge under 25% of the burnable limit where the gas lands on the floor. python sim/moisture/gas_fixes.py
Round plume along a wall as in leak_places.py. Line plume: Q' = k B'^(1/3) z with k = (2a)^(2/3), a = 0.10, in the open and a^(2/3), a = 0.07, along a wall (textbook entrainment, constants from memory, ASSUMED). Hand model, no standard."""
import pandas as pd
import house as H
from garden_leak import AIR, GAS, KG, LFL, leak
from leak_places import plume, ROOM
G = lambda m: 9.81 * (GAS - AIR) / AIR * m / GAS                      # buoyancy, m4/s3, of m kg/s of gas
def trough(length, z, used=1.0, wall=True, kg=KG, minutes=1.0):
    """Gas spills over the whole length of a level trough z metres above the floor; used: share of the length that really spills."""
    m = kg / minutes / 60; L = length * used; return m / ((.07 ** (2 / 3) if wall else .2 ** (2 / 3)) * G(m) ** (1 / 3) * L ** (2 / 3) * z + m / GAS) / LFL


if __name__ == "__main__":
    m = KG / 60; need = KG
    while plume(1.5, need, 1.0) > .25: need -= .001
    rows = [dict(way="now: one flap under the box, 1.5 m up", floor_pct=100 * plume(1.5, KG, 1.0), note="4 minutes: %.0f" % (100 * plume(1.5, KG))),
            dict(way="less gas per unit", floor_pct=25.0, note=f"only with {need:.2f} kg or less"),
            dict(way="sensor and a valve in the liquid line, shut after 15 s", floor_pct=100 * plume(1.5, KG, 1.0), note="the same until it shuts, then the coil's own content"),
            dict(way="fan that always runs, 110 L/s", floor_pct=100 * m / .110 / LFL, note="at the outlet; with the fan stopped as now"), dict(way="the same at 147 L/s", floor_pct=100 * m / .147 / LFL, note="at the outlet"),
            dict(way="no refrigerant indoors", floor_pct=0.0, note="water or air loop to a unit outdoors")]
    for L in (2.0, 3.0, 4.0):
        for z in (1.5, 1.9): rows.append(dict(way=f"trough {L:.0f} m long, {z} m up, along a wall", floor_pct=100 * trough(L, z), note="half of it spills: %.0f, a quarter: %.0f, free of the wall: %.0f" % (100 * trough(L, z, .5), 100 * trough(L, z, .25), 100 * trough(L, z, wall=False))))
    rows.append(dict(way="all of it mixed in the rooms", floor_pct=100 * KG / ROOM / LFL, note=""))
    for w in (0.0, 5.0):
        for q in (0.0, .08, .11):       # garden unit's fan on and its sensor dead: part of its return air is taken from the rooms
            c = r = top = 0.0
            for i in range(4800):
                cr = r / ROOM; f = .6 * .10 * (9.81 * 1.8 * abs((c / 4.2 - cr) / GAS * (GAS - AIR) / AIR - w / 298)) ** .5 if q == 0 else q; d = .25 * f * (c / 4.2 - cr); c += .25 * (m if i < 240 else 0) - d; r += d; top = max(top, c / 4.2)
            rows.append(dict(way=f"garden, fan on, sensor dead, {q * 1000:.0f} L/s of the return air from the rooms, garden {w:.0f} K warmer", floor_pct=100 * top / LFL, note="0 = through the two openings only"))
    T = pd.DataFrame(rows).round(dict(floor_pct=0)); T.to_csv(H.HERE / "gas_fixes.csv", index=False, lineterminator="\n"); print(T.to_string(index=False))
