# SPDX-License-Identifier: GPL-3.0-or-later
"""Ways to keep a one-minute leak of the whole charge under 25% of the burnable limit where the gas lands on the floor. python sim/moisture/gas_fixes.py
Round plume along a wall as in leak_places.py. Line plume: Q' = k B'^(1/3) z with k = (2a)^(2/3), a = 0.10, in the open and a^(2/3), a = 0.07, along a wall (top-hat; published values 0.11 +-15% free and about 0.076 along a wall, so ours are on the cautious side). `box` adds what the first sum leaves out: the gas already lying in the room is drawn in again. Averages across the plume, its middle is richer. Hand model, no standard."""
import numpy as np
import pandas as pd
import house as H
from garden_leak import AIR, GAS, KG, LFL, leak
from leak_places import plume, ROOM
G = lambda m: 9.81 * (GAS - AIR) / AIR * m / GAS                      # buoyancy, m4/s3, of m kg/s of gas
def trough(length, z, used=1.0, wall=True, kg=KG, minutes=1.0):
    """Gas spills over the whole length of a level trough z metres above the floor; used: share of the length that really spills."""
    m = kg / minutes / 60; L = length * used; return m / ((.07 ** (2 / 3) if wall else .2 ** (2 / 3)) * G(m) ** (1 / 3) * L ** (2 / 3) * z + m / GAS) / LFL

def box(length, z, area, used=1.0, wall=True, kg=KG, minutes=1.0, dz=.05, dt=.25):
    """The same trough in still rooms of the given floor area: percent of the limit where it lands, at the end of the leak."""
    n = round(z / dz); q0 = kg / minutes / 60 / GAS; L = length * used; c = np.zeros(n); a = .07 if wall else .2; gp = 9.81 * (GAS - AIR) / AIR; top = 0.0       # layers from the floor up
    for _ in range(int(minutes * 60 / dt)):
        q = q0 / L; s = q0 / L; mom = q * (gp * q) ** (1 / 3); Q = [q0]
        for i in range(n - 1, -1, -1):
            u = mom / q; e = a * u * dz; width = q * q / mom; mom += gp * max(s / q - c[i], 0) * width * dz; s += e * c[i]; q += e; Q.append(q * L)
        W = np.array(Q[::-1]); up = np.empty(n + 1); up[0] = W[0] * s / q; up[1:] = W[1:] * c; new = c + dt / (area * dz) * (up[:-1] - up[1:] - (W[:-1] - W[1:]) * c); c = new; top = max(top, s / q)
    return top * GAS / LFL      # top is a share of the volume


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
    for A in (10.0, 13.8, 16.2): rows.append(dict(way=f"trough 3 m long, 1.5 m up, still rooms of {A} m2, gas on the floor drawn in again", floor_pct=100 * box(3, 1.5, A), note="half of it spills: %.0f, a quarter: %.0f" % (100 * box(3, 1.5, A, .5), 100 * box(3, 1.5, A, .25))))
    q0 = m / GAS; hole = lambda q, rho, area: (q / (.6 * area)) ** 2 / (2 * 9.81 * (rho - AIR) / rho) * 100      # cm of gas needed above the holes
    for A in (55e-4, 200e-4): rows.append(dict(way=f"holes of {A * 1e4:.0f} cm2 in all", floor_pct=float("nan"), note="depth in the trough: pure gas %.1f cm, mixed one to one with air in the box %.0f cm" % (hole(q0, GAS, A), hole(2 * q0, (GAS + AIR) / 2, A))))
    rows.append(dict(way="all of it mixed in the rooms", floor_pct=100 * KG / ROOM / LFL, note=""))
    for w in (0.0, 5.0):
        for q in (0.0, .08, .11):       # garden unit's fan on and its sensor dead: part of its return air is taken from the rooms
            c = r = top = 0.0
            for i in range(4800):
                cr = r / ROOM; f = .6 * .10 * (9.81 * 1.8 * abs((c / 4.2 - cr) / GAS * (GAS - AIR) / AIR - w / 298)) ** .5 if q == 0 else q; d = .25 * f * (c / 4.2 - cr); c += .25 * (m if i < 240 else 0) - d; r += d; top = max(top, c / 4.2)
            rows.append(dict(way=f"garden, fan on, sensor dead, {q * 1000:.0f} L/s of the return air from the rooms, garden {w:.0f} K warmer", floor_pct=100 * top / LFL, note="0 = through the two openings only"))
    T = pd.DataFrame(rows).round(dict(floor_pct=0)); T.to_csv(H.HERE / "gas_fixes.csv", index=False, lineterminator="\n"); print(T.to_string(index=False))
