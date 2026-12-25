# SPDX-License-Identifier: GPL-3.0-or-later
"""Both climate units on the rear wall: how cold may it get outdoors before the bed is too cool? python sim/moisture/bed_three_zones.py
Steady balance rear - front - bed, solved backwards from the wanted bed temperature. Plain Python. CALCULATED; most inputs ASSUMED, nothing measured.
Corrected after a separate reviewer: all fresh air (15 L/s) goes to the rooms, bed fan 20 L/s, loss of the shorter body, thicker frost, return air of the fan hinders the exchange in the doorway."""
import csv, math, pathlib
RHO = 1.207                                   # W per L/s and K
UB = 7.41                                     # W/K: raised part (bed_space.py)
FRONT = 1.6 / 4.68                            # share of the low body in front of the garden
AISLE, DOOR = (.69, 2.4), (.448, 1.141)       # m; doorway of DEC-056
FAN, FRESH = 20.0, 15.0                       # L/s: bed fan; outdoor air, all of it into the rooms (machines.md)
CASES = {"careful": dict(shell=1.15, rec=0.0, cd=.4, frost=.70, ur=32.0), "middle": dict(shell=1.0, rec=.6, cd=.6, frost=.85, ur=29.0)}
WAYS = ("door open, bed fan on", "door open, bed fan off", "door shut, 20 L/s through a passage of its own", "door shut, no fan, 43 cm2 of leaks")


def swap(size, d, cd):
    """W carried through an opening by warm air above and cool air below; d in K."""
    w, h = size
    return cd / 3 * w * h * math.sqrt(9.81 * h * d / 290) * 1000 * RHO * d


def past(free, out):
    """L/s of warm air still coming in through a doorway that also lets `out` L/s leave; free: exchange without that."""
    f = 2 ** 1.5 * free
    if free <= 0 or out >= f: return 0.0
    a, b = .5, 1.0
    for _ in range(50):
        m = (a + b) / 2
        if f * (m ** 1.5 - (1 - m) ** 1.5) < out: a = m
        else: b = m
    return f * (1 - a) ** 1.5


def link(way, d, cd):
    if way.startswith("door open"):
        fan = FAN if "fan on" in way else 0.0; free = swap(DOOR, d, cd) / RHO / d if d > 0 else 0.0
        return RHO * d * (fan + past(free, fan))
    return .8 * .55 * d + (FAN * RHO * d if "20 L/s" in way else 1000 * .4 / 3 * .0043 * math.sqrt(9.81 * 1.1 * d / 290) * RHO * d)


def solve(need, f):
    """Temperature step that carries `need` W."""
    if need <= 0: return 0.0
    a, b = 0.0, 200.0
    for _ in range(60):
        m = (a + b) / 2
        if f(m) < need: a = m
        else: b = m
    return b


def night(to, bed, way, shell, rec, cd, frost, ur):
    """Rear and front temperature and heat needed, for a wanted bed temperature. Two sleepers of 70 W."""
    qb = max(0.0, UB * shell * (bed - to) - 140)
    front = bed + solve(qb, lambda d: link(way, d, cd))
    qf = qb + (ur * shell * FRONT + FRESH * RHO * (1 - rec)) * (front - to)
    rear = front + solve(qf, lambda d: swap(AISLE, d, cd))
    return rear, front, qf + ur * shell * (1 - FRONT) * (rear - to) - 60


def gives(to, units, frost): return units * 1000 * (1.82 + .034 * (to + 15)) * frost


def limit(bed, way, units, case, warmest=27.0):
    to = 15.0; why = "-"
    while to > -30:
        rear, front, need = night(to - .5, bed, way, **case)
        if rear > warmest: why = "rear over 27 C"; break
        if need > gives(to - .5, units, case["frost"]): why = "heat"; break
        to -= .5
    return to, why


if __name__ == "__main__":
    rows = []
    for name, case in CASES.items():
        for way in WAYS:
            for bed in (18, 16):
                for units in (2, 1):
                    to, why = limit(bed, way, units, case); rear, front, need = night(to, bed, way, **case)
                    rows.append(dict(case=name, way=way, bed_c=bed, units=units, lowest_outdoors_c=to, stopped_by=why, front_c=round(front, 1), rear_c=round(rear, 1), heat_w=round(need)))
    out = pathlib.Path(__file__).with_name("bed_three_zones.csv")
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, rows[0], lineterminator="\n"); w.writeheader(); w.writerows(rows)
    for r in rows: print(*r.values(), sep=" | ")
