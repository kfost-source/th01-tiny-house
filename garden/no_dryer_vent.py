# SPDX-License-Identifier: GPL-3.0-or-later
"""Would a small fan that blows damp garden air outdoors replace the dryer?   python garden/no_dryer_vent.py   (about 4 minutes, one process)
Same house as no_dryer_climate.py, without a dryer, plus an exhaust of 30 or 60 L/s that runs when the garden is damp, outdoor air is drier and it is over 2 C outdoors. The air it draws in from outdoors is counted as heat and damp. SIMULATED from ASSUMED inputs; a first look, no hole for it is in floor plan 5."""
from pathlib import Path
import sys
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sim/moisture"))
import short_house as S
WAYS = {"no fan": (0, 30.0), "30 L/s": (1, 30.0), "60 L/s": (1, 60.0)}


def main():
    rows = []
    for site in S.H.SITES:
        for lamps in (.6, 1.0):
            d = S.forcing(site, "full", lamps=lamps)
            for n, (v, flow) in WAYS.items():
                S.H.OPT["Ns"] = dict(vent=v, split=2, cold=0, erv=1); r = S.simulate(site, 30, "none", d=d, garden_vent_l_s=flow); q = S.row(r)
                rows.append(dict(site=site, lamps=lamps, fan=n, **{k: q[k] for k in ("in_band_pct", "over60_pct", "under40_pct", "garden_max_c", "garden_min_c", "room_min_c", "total_kwh")}, climate_kwh=sum(q[k] for k in ("dry_kwh", "cool_kwh", "heat_kwh")), damp_out_l=r.lost_garden.mean() * 24))
        print(site, flush=True)
    T = pd.DataFrame(rows).round(2); T.to_csv(Path(__file__).parent / "no_dryer_vent.csv", index=False, lineterminator="\n")
    for c in ("in_band_pct", "over60_pct", "under40_pct", "climate_kwh", "total_kwh", "garden_min_c", "garden_max_c", "damp_out_l"): p = T.pivot_table(index=["lamps", "fan"], columns="site", values=c, sort=False); p["mean"] = p.mean(axis=1); print(c); print(p.round(1).to_string())


if __name__ == "__main__": main()
