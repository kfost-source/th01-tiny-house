# SPDX-License-Identifier: GPL-3.0-or-later
"""Climate units as the only heat at night: lowest steady outdoor temperature with 16 C at the pillow (SAF-14) for 10 hours. python sim/moisture/night_limit.py
Bed balance of bed_far_heater.py (curtain, bed fan on, fresh air into the rooms, garden doors open so that the garden unit's heat gets out). Heat and COP of one unit by the maker's sheet, colder by our own line.
Frost on the outdoor coil takes 15% of the heat (normal) or 30% (thick), at the same power (both ASSUMED). A battery half: 15 kWh, 90 to 20%, 80% left when aged, 8% lost on the way; fans, frost heaters and controls 130 W on each half (ASSUMED). CALCULATED."""
import pandas as pd
import bed_far_heater as F
import house as H
from second_heat import unit_cop, unit_kw
CASE = "curtain, bed fan on"; HALF = 15 * .70 * .92; OTHER = .130


def state(to, units, frost):
    """Bed at full heat; share of full heat that keeps 16 C; electricity of one unit at that share, kW."""
    full = units * unit_kw(to) * frost; best = F.bed(to, CASE, 0., 10., full * 1000)[0]; lo, hi = 0.0, 1.0
    for _ in range(30):
        m = (lo + hi) / 2
        if F.bed(to, CASE, 0., 10., full * 1000 * m)[0] < 16: lo = m
        else: hi = m
    return best, hi, unit_kw(to) * hi / unit_cop(to)


def limit(units, frost, aged=None, hours=10):
    t = 0.0
    while t >= -25:
        best, share, kw = state(t, units, frost)
        if best < 16 or (aged and (kw + OTHER) * hours > HALF * aged): return t + .5
        t -= .5
    return -25.0


if __name__ == "__main__":
    rows = [dict(units=u, frost=n, shore=limit(u, f), battery_new=limit(u, f, 1.0), battery_aged=limit(u, f, .8)) for u in (2, 1) for n, f in (("normal", .85), ("thick", .70))]
    T = pd.DataFrame(rows); T.to_csv(H.HERE / "night_limit.csv", index=False, lineterminator="\n"); print(T.to_string(index=False))
    for t in (0, -5, -10, -15, -20):
        for u in (2, 1):
            b, s, k = state(t, u, .85); print(t, u, f"heat {u * unit_kw(t) * .85:.2f} kW, bed {b:.1f}, share {s:.2f}, each {k:.2f} kW, hours aged {HALF * .8 / (k + OTHER):.1f} new {HALF / (k + OTHER):.1f}")
