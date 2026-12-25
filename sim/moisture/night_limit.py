# SPDX-License-Identifier: GPL-3.0-or-later
"""Climate units as the only heat at night: lowest steady outdoor temperature with 16 C at the pillow (SAF-14) for 10 hours. python sim/moisture/night_limit.py
Bed balance of bed_far_heater.py (curtain, bed fan on, fresh air into the rooms, garden doors open so that the garden unit's heat gets out). Heat and COP of one unit by the maker's sheet, colder by our own line.
Frost on the outdoor coil takes 15% of the heat (normal) or 30% (thick), at the same power (both ASSUMED). A battery half: 15 kWh, used from 90 to 20%, 80% left when aged, 8% lost on the way (ASSUMED). CALCULATED."""
import pandas as pd
import bed_far_heater as F
import house as H
from second_heat import unit_cop, unit_kw
CASE = "curtain, bed fan on"; NOMINAL = 15.0; WAY = .92


def other(to, half):
    """Night loads beside the unit, kW. Half A: fans, controllers, sensors. Half B: refrigerator, controllers and the frost heaters, 190 W at -20 C and colder (electrical.md), none above 0 C (straight line, ASSUMED)."""
    return .110 if half == "A" else .100 + .040 + .190 * min(1., max(0., -to / 20))


def state(to, units, frost):
    """Bed at full heat; share of full heat that keeps 16 C; electricity of one unit at that share, kW."""
    full = units * unit_kw(to) * frost; best = F.bed(to, CASE, 0., 10., full * 1000)[0]; lo, hi = 0.0, 1.0
    for _ in range(30):
        m = (lo + hi) / 2
        if F.bed(to, CASE, 0., 10., full * 1000 * m)[0] < 16: lo = m
        else: hi = m
    return best, hi, unit_kw(to) * hi / unit_cop(to)


def night(to, units, frost, age=.8, hours=10):
    """One battery night. Two units share the heat so that both halves end together; one unit alone is taken on the worse half B. kWh."""
    best, share, kw = state(to, units, frost); hold = NOMINAL * age * WAY; swing = hold * .70; full = unit_kw(to) / unit_cop(to); need = kw * units
    if units == 1: draw = [need + other(to, "B")]
    else:
        a = min(full, max(0., (need + other(to, "B") - other(to, "A")) / 2)); b = max(0., need - a); draw = [a + other(to, "A"), b + other(to, "B")]
    use = [q * hours for q in draw]; left = [100 * (.90 - u / hold) for u in use]
    return dict(units=units, outdoors=to, frost=frost, age=age, bed=min(best, 16.), holds_kwh=hold, from_90_to_20=swing, unit_kwh=need * hours, worst_half_uses=max(use), left_pct=min(left), hours_to_20=swing / max(draw), ok=best >= 16 and max(use) <= swing)


def limit(units, frost, aged=None, hours=10):
    t = 0.0
    while t >= -25:
        if (not aged and state(t, units, frost)[0] < 16) or (aged and not night(t, units, frost, aged, hours)["ok"]): return t + .5
        t -= .5
    return -25.0


if __name__ == "__main__":
    rows = [dict(units=u, frost=n, shore=limit(u, f), battery_new=limit(u, f, 1.0), battery_aged=limit(u, f, .8)) for u in (2, 1) for n, f in (("normal", .85), ("thick", .70))]
    T = pd.DataFrame(rows); T.to_csv(H.HERE / "night_limit.csv", index=False, lineterminator="\n"); print(T.to_string(index=False))
    N = pd.DataFrame([night(t, u, f, a) for u in (2, 1) for t in (0., -5., -10., -15., -20.) for f in (.85, .70) for a in (.8,)]).round(2); N.to_csv(H.HERE / "night_battery.csv", index=False, lineterminator="\n"); print(N.to_string(index=False))
