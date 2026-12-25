# SPDX-License-Identifier: GPL-3.0-or-later
"""Climate units as the only heat at night: lowest steady outdoor temperature with 16 C at the pillow (SAF-14) for 12 hours (evening until useful sun). python sim/moisture/night_limit.py
Bed balance of bed_far_heater.py (curtain, bed fan on, fresh air into the rooms, garden doors open so that the garden unit's heat gets out). Heat and COP of one unit by the maker's sheet, colder by our own line.
Frost on the outdoor coil takes 15% of the heat (normal) or 30% (thick), at the same power (both ASSUMED). A battery half: 15 kWh, used from 90 to 20%, 80% left when aged, 8% lost on the way (ASSUMED). CALCULATED."""
import pandas as pd
import bed_far_heater as F
import house as H
from second_heat import unit_cop, unit_kw
FRESH = 15.0      # L/s of outdoor air without heat recovery; 3.9 stands for the same air through an exchanger that keeps 74%
CASE = "curtain, bed fan on"; NOMINAL = 15.0; WAY = .92


def other(to, half):
    """Night loads beside the unit, kW. Half A: fans, controllers, sensors. Half B: refrigerator, controllers and the frost heaters, 190 W at -20 C and colder (electrical.md), none above 0 C (straight line, ASSUMED)."""
    return .110 if half == "A" else .100 + .040 + .190 * min(1., max(0., -to / 20))


def state(to, units, frost):
    """Bed at full heat; share of full heat that keeps 16 C; electricity of one unit at that share, kW."""
    full = units * unit_kw(to) * frost; best = F.bed(to, CASE, 0., FRESH, full * 1000)[0]; lo, hi = 0.0, 1.0
    for _ in range(30):
        m = (lo + hi) / 2
        if F.bed(to, CASE, 0., FRESH, full * 1000 * m)[0] < 16: lo = m
        else: hi = m
    return best, hi, unit_kw(to) * hi / unit_cop(to)


def night(to, units, frost, age=.8, hours=12, floor=(.20, .20)):
    """One battery night, kWh. Two units give equal heat; one unit alone is the room unit on half A, because the garden unit's heat is not shown to reach the bed. floor: charge at which the unit is switched off, half A, half B."""
    best, share, kw = state(to, units, frost); hold = NOMINAL * age * WAY; draw = [kw + other(to, h) for h in "AB"[:units]]
    use = [q * hours for q in draw]; have = [hold * (.90 - f) for f in floor]; last = [h / q for h, q in zip(have, draw)]
    return dict(units=units, outdoors=to, frost=frost, age=age, off_at="/".join(f"{f:.0%}" for f in floor[:units]), bed=min(best, 16.), holds_kwh=hold, units_kwh=kw * units * hours, uses="/".join(f"{u:.1f}" for u in use), left_pct="/".join(f"{100 * (.90 - u / hold):.0f}" for u in use), hours_until_off=min(last), ok=best >= 16 and min(last) >= hours)


def limit(units, frost, aged=None, hours=12, floor=(.20, .20)):
    t = 0.0
    while t >= -25:
        if (not aged and state(t, units, frost)[0] < 16) or (aged and not night(t, units, frost, aged, hours, floor)["ok"]): return t + .5
        t -= .5
    return -25.0


AS_DRAWN = (.25, .35)            # load shedding of electrical.md: room unit on half A, garden unit on half B

if __name__ == "__main__":
    rows = [dict(units=u, frost=n, shore=limit(u, f), night_mode_new=limit(u, f, 1.0), night_mode_aged=limit(u, f, .8), as_drawn_aged=limit(u, f, .8, floor=AS_DRAWN), as_drawn_aged_cold=limit(u, f, .72, floor=AS_DRAWN)) for u in (2, 1) for n, f in (("normal", .85), ("thick", .70))]
    T = pd.DataFrame(rows); T.to_csv(H.HERE / "night_limit.csv", index=False, lineterminator="\n"); print(T.to_string(index=False))
    N = pd.DataFrame([night(t, u, f, .8, floor=fl) for fl in (AS_DRAWN, (.20, .20)) for u in (2, 1) for t in (0., -5., -10., -15.) for f in (.85, .70)]).round(2); N.to_csv(H.HERE / "night_battery.csv", index=False, lineterminator="\n"); print(N.drop(columns=["age", "holds_kwh"]).to_string(index=False))
    out = []          # what a night mode and the new air exchanger would give; aged, cold battery
    for air, fresh in (("no heat recovery", 15.0), ("exchanger, 74%", 3.9)):
        FRESH = fresh
        for mode, fl in (("as drawn 25/35%", AS_DRAWN), ("night mode, both to 20%", (.20, .20)), ("room unit to 15%, garden unit off", (.15, .35))):
            for u in ((1,) if "15%" in mode else (2, 1)):
                out.append(dict(air=air, mode=mode, units=u, normal=limit(u, .85, .72, floor=fl), thick=limit(u, .70, .72, floor=fl)))
    M = pd.DataFrame(out); M.to_csv(H.HERE / "night_mode.csv", index=False, lineterminator="\n"); print(M.to_string(index=False))
