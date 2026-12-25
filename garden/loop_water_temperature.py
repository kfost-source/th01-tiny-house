# SPDX-License-Identifier: GPL-3.0-or-later
"""How warm does the nutrient water get without any chiller? (M-18)   python garden/loop_water_temperature.py
Garden air of the house model with the garden plan and the outside screens; the water of a covered 43 L loop follows the garden air with a time constant of 12 h (ASSUMED: 43 L, about 4 W/K to the air and the trays). SIMULATED air, CALCULATED water; three years, five cities."""
import numpy as np, pandas as pd
import outside_screens as O  # noqa: F401
import spare_weight_days as D
from spare_weight import H, KEEP

if __name__ == "__main__":
    rows, more = [], []
    for s in D.SITES:
        r = H.simulate(s, "largest harvest", KEEP["damper in use"]); w = r.t_garden.ewm(alpha=1 - np.exp(-1 / 12), adjust=False).mean(); july = w[r.month.isin([6, 7, 8])]
        rows.append(dict(site=s, mean=w.mean(), highest=w.max(), lowest=w.min(), over22_pct=100 * (w > 22).mean(), over24_pct=100 * (w > 24).mean(), over25_pct=100 * (w > 25).mean(), over26_pct=100 * (w > 26).mean(), under18_pct=100 * (w < 18).mean(), summer_mean=july.mean(), air_highest=r.t_garden.max()))
    for s in ("Phoenix", "Denver"):                                                    # what cooling the garden to 24 instead of 27 C does and costs
        for t in (27.0, 24.0):
            r = H.simulate(s, "largest harvest", KEEP["damper in use"], a=H.A | dict(garden_max_t=t)); w = r.t_garden.ewm(alpha=1 - np.exp(-1 / 12), adjust=False).mean(); q = r.month.isin([6, 7, 8]); k = lambda x: (x.cool_w + x.dry_w + x.fan_w).mean() * 24 / 1000
            more.append(dict(site=s, garden_max_t=t, water_highest=w.max(), over24_pct=100 * (w > 24).mean(), kwh_day_year=k(r), kwh_day_summer=k(r[q])))
    M = pd.DataFrame(more).round(2); M.to_csv(D.HERE / "loop_water_cooling.csv", index=False, lineterminator="\n"); print(M.to_string(index=False)); T = pd.DataFrame(rows).round(1); T.to_csv(D.HERE / "loop_water_temperature.csv", index=False, lineterminator="\n"); print(T.to_string(index=False))
