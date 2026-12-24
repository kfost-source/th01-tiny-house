# SPDX-License-Identifier: GPL-3.0-or-later
"""How strong must a backup heater be, what does it burn, and what does extraction at shower and stove cost in heat? DEC-017. SIMULATED from ASSUMED inputs.
python sim/moisture/backup_heat.py     (seconds; needs _scratch/weather from budget_check.py)"""
import json
import numpy as np, pandas as pd
import house as H
from house import A, simulate, forcing, geometry, val, HERE
pd.set_option("display.width", 220)
B, F = (next(k for k in H.OPT if k[0] == x) for x in "BF")
DIESEL = .49 / 4.0; DIESEL_KG = .84                                        # L per kWh of heat, Webasto Air Top Evo 40 sheet at full output; kg/L
PROPANE = .142 / 1.9                                                       # kg per kWh of heat, Propex HS2000 brochure
HOOD, BATH = (95., .5), (25., 1.)                                          # L/s and hours a day: stove hood, shower fan. ASSUMED
g = geometry(); fresh = val("air", "fresh_air") * 1.2 * 1.005; leak = val("air", "leakage") * g["vol"] / 3600 * 1206; ua = g["ua"]
hand = {f"hold {t} C at {o} C outside, W": round((ua + leak + fresh * f) * (t - o)) for t, o in ((10, -20), (18, -25), (18, -34)) for f in (.25,)} | {f"the same without heat recovery, {t} C at {o} C, W": round((ua + leak + fresh) * (t - o)) for t, o in ((10, -20), (18, -25), (18, -34))}
R = {"hand": hand}; print(json.dumps(hand, indent=1)); rows = []
lost = dict(hp_evap_w=1., garden_heat_w=0., heat_cold_loss=0.)              # only the backup heats, and only the room
cop = lambda t: np.clip(.40 * 318 / (45 - t + 8), 1.3, 4.5)                # the model books heat-pump electricity; this turns it back into heat
for s in ("Minneapolis", "Denver", "Seattle"):
    d = forcing(s, "winter"); dark = d.copy(); dark["lamp"] = 0.; dark["vapor_kg"] = d.vapor_kg * .25
    for state, f, x, base in (("mini-split lost, rest works", d, {}, None), ("all power lost, no heat recovery", dark, dict(ervs=0., dehum_w=1.), 0.)):
        for hold in (0, 10, 18, 20):
            for size in ((0.,) if not hold else (9000., 4000., 2000.)):
                r = simulate(s, opt=B, a=A | lost | x | dict(hp_heat_w=size, heat_set=hold + .7), d=f, winter_base=True, base_w=base); q = r.heat_w * cop(r.temp_air); day = q.groupby(r.day).sum() / 1000; j = r.month == 1
                rows.append(dict(site=s, state=state, hold_c=hold, heater_w=size, peak_hour_w=q.max(), hour_99pct_w=q.quantile(.99), worst_day_kwh=day.max(), jan_day_kwh=q[j].mean() * .024, jan_mean_c=r.t_room[j].mean(), low_c=r.t_room.min(), garden_low_c=r.t_garden.min(),
                                 worst_day_diesel_l=day.max() * DIESEL, jan_day_diesel_l=q[j].mean() * .024 * DIESEL, worst_day_propane_kg=day.max() * PROPANE))
T = pd.DataFrame(rows).round(2); T.to_csv(HERE / "backup_heat.csv", index=False); print(T.to_string(index=False))

# air thrown out by the hood and the shower fan: heat it takes, and what the heat pump pays, winter mode
ex = {}
for s in H.SITES:
    d = forcing(s, "winter"); x = d.copy(); lps = np.select([d.hour == 18, d.hour.isin([7, 21])], [HOOD[0] * HOOD[1], BATH[0] * BATH[1] / 2], 0.); people = val("moisture", "people") / 24
    out = lps * 1.206 * np.clip(20.5 - d.temp_air, 0, None); x["sun_room"] = d.sun_room - out; x["src"] = people + (d.src - people) * .3
    a, b = (simulate(s, opt=F, d=q, winter_base=True) for q in (d, x)); j = d.month == 1
    ex[s] = dict(january_heat_out_kwh_day=float(out[j].mean() * .024), january_extra_electricity_kwh_day=float((b.total_w - a.total_w)[j].mean() * .024), year_extra_electricity_kwh_day=float((b.total_w - a.total_w).mean() * .024))
R["extraction, hood 95 L/s for half an hour and shower fan 25 L/s for an hour a day"] = ex; print(pd.DataFrame(ex).T.round(2).to_string())
json.dump(R, open(HERE / "backup_heat.json", "w", newline="\n"), indent=1)
