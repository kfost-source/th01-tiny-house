# SPDX-License-Identifier: GPL-3.0-or-later
"""How much the walls and furniture soak up (3 to 6 times the air's moisture) against SYS-006: 40 to 60% for 95% of the hours. python sim/moisture/wall_storage.py
SIMULATED on the old body, garden shut, two climate units and the dehumidifier."""
import pandas as pd
import house as H
H.OPT["F"] = dict(vent=0, split=2, cold=0, erv=1); rows = []
for plan in ("full", "winter"):
    for s in H.SITES:
        for store, dry_from in ((6., .53), (4., .53), (3., .53), (3., .47), (4., .47), (5., .47)):
            r = H.simulate(s, plan, "F", H.A | dict(hp_evap_w=5200.0, moisture_buffer=store, room_rh_set=dry_from), winter_base=plan == "winter"); q = r.rh_room
            rows.append(dict(plan=plan, site=s, store=store, dry_from=dry_from, in_band_pct=((q >= .4) & (q <= .6)).mean() * 100, over_60_pct=(q > .6).mean() * 100, over_70_pct=(q > .7).mean() * 100, under_40_pct=(q < .4).mean() * 100, total_kwh_day=r.total_w.mean() * .024))
T = pd.DataFrame(rows).round(2); T.to_csv(H.HERE / "wall_storage.csv", index=False, lineterminator="\n"); print(T.to_string(index=False))
