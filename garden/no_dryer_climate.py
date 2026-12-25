# SPDX-License-Identifier: GPL-3.0-or-later
"""What the climate machines use more when the garden has no dryer, by city, month and amount of plants.   python garden/no_dryer_climate.py   (about 3 minutes, one process)
Climate study's house for floor plan 5 (sim/moisture/short_house.py), 30 L/s between garden and rooms. With a dryer: "both", damper in use. Without: one climate unit cools and dries while the other heats.
"mol" is the light on all plants a day, sun and lamps; "lamp_mol" the lamps' part. SIMULATED from ASSUMED inputs."""
from pathlib import Path
import sys
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sim/moisture"))
import short_house as S
LEVELS = (("none", 1.0), ("shelves", .8), ("full", .3), ("full", .6), ("full", 1.0))


SETS = (.44, .50)      # room humidity at which drying starts. The study uses 44% everywhere; without a dryer that costs much power and helps little where plants are few or the air is dry


def main():
    rows = []
    for site in S.H.SITES:
        for plan, lamps in LEVELS:
            d = S.forcing(site, plan, lamps=lamps); q = {"with": S.simulate(site, 30, "both", True, d)} | {k: S.simulate(site, 30, "none", False, d, room_rh_set=k) for k in SETS}; days = d.groupby("month").size() / 24; lamp = (d.lamp + d.lamp_room).groupby(d.month).sum() / days / 1000
            kwh = {k: sum(r.groupby("month")[c].sum() for c in ("dry_w", "cool_w", "heat_w", "fan_w")) / days / 1000 for k, r in q.items()}; band = {k: 100 * r.rh_room.between(.4, .6).groupby(r.month).mean() for k, r in q.items()}; cold = {k: r.t_room.groupby(r.month).min() for k, r in q.items()}
            for m in range(1, 13):
                best = .50 if kwh[.50][m] < kwh[.44][m] and band[.50][m] >= min(95.0, band[.44][m] - 1) else .44      # the cheaper setting, unless the house gets damper for it
                rows.append(dict(site=site, month=m, plants=plan, lamps=lamps, mol=(d.vapor_kg + d.vapor_room).groupby(d.month).sum()[m] / days[m] / S.A["vapor_l_mol"], lamp_mol=lamp[m] * S.H.MOLKWH, with_dryer_kwh=kwh["with"][m], kwh_44=kwh[.44][m], kwh_50=kwh[.50][m], in_band_with=band["with"][m], in_band_44=band[.44][m], in_band_50=band[.50][m], coldest_room_c=cold[best][m], dries_from=best, without_kwh=kwh[best][m], in_band_without=band[best][m]))
        print(site, flush=True)
    T = pd.DataFrame(rows).round(3); T["more_kwh"] = (T.without_kwh - T.with_dryer_kwh).round(3); T.to_csv(Path(__file__).parent / "no_dryer_climate.csv", index=False, lineterminator="\n")
    print(T.groupby(["plants", "lamps", "site"], sort=False)[["mol", "lamp_mol", "with_dryer_kwh", "kwh_44", "kwh_50", "without_kwh", "more_kwh", "in_band_with", "in_band_44", "in_band_50", "in_band_without", "dries_from"]].mean().round(2).to_string())


if __name__ == "__main__": main()
