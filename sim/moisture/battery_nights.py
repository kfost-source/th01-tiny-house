# SPDX-License-Identifier: GPL-3.0-or-later
"""27 kWh of lithium in two halves: what one night at a given low takes, the charge needed at bedtime, and what is left after one failure. python sim/moisture/battery_nights.py
Uses night_limit.py. Lamps, dehumidifier and water heater locked off. Steady outdoor temperature equal to the low for 12 hours. Aged and cold battery: 72% of the label (ASSUMED). CALCULATED."""
import pandas as pd
import house as H
import night_limit as N
HALF, SHAPE, WAY, FLOOR, SPARE = 13.5, .72, .92, .20, 2.0     # kWh on the label of one half; aged and cold; losses on the way; switch-off; hours left over at the end

rows = []
for air, fresh in (("no heat recovery", 15.0), ("exchanger, 74%", 3.9)):
    N.FRESH = fresh
    for to in (2., 0., -5., -10., -15.):
        for name, f in (("normal", .85), ("thick", .70)):
            hold = HALF * SHAPE * WAY; b2, s2, k2 = N.state(to, 2, f); b1, s1, k1 = N.state(to, 1, f); a, b = k2 + N.other(to, "A"), k2 + N.other(to, "B"); one = k1 + N.other(to, "A")
            need = (12 + SPARE) * max(a, b) / hold + FLOOR
            # one half dead at bedtime: the room unit and both halves' small loads on the half that is left (needs a change-over switch)
            alone = k1 + N.other(to, "A") + N.other(to, "B")
            rows.append(dict(air=air, low=to, frost=name, night_kwh_from_battery=12 * (a + b) / WAY, bedtime_charge_pct=100 * need, bed_two_units=min(b2, 16), hours_two_from_full=(1 - FLOOR) * hold / max(a, b),
                             bed_one_unit=min(b1, 16), hours_one_unit_own_half=(1 - FLOOR) * hold / one, hours_one_unit_both_halves_tied=2 * (1 - FLOOR) * hold / alone, hours_one_half_dead=(1 - FLOOR) * hold / alone))
T = pd.DataFrame(rows).round(1); T.to_csv(H.HERE / "battery_nights.csv", index=False, lineterminator="\n"); print(T.to_string(index=False))
