# SPDX-License-Identifier: GPL-3.0-or-later
"""Gate 1 job 2: run every case and write the tables.   python sim/moisture/run_all.py   (about 1 minute; needs _scratch/weather from budget_check.py)"""
import json
import numpy as np, pandas as pd
import house as H
from house import A, OPT, PLAN, SITES, simulate, monthly, forcing, geometry, val, HERE, HFG
pd.set_option("display.width", 250, "display.max_columns", 50)
C, F, G = (next(k for k in OPT if k.startswith(x)) for x in "CFG")          # F is the working choice, G is F with its exhaust damper open
R = {}


def year(r, s):
    m = monthly(r, s); w = r.groupby("month").size() / 24; av = lambda c: float((m[c] * w).sum() / w.sum())
    d = {k: av(k) for k in ("plant_vapor_l", "caught_l", "vented_garden_l", "lamps_kwh", "dry_kwh", "cool_kwh", "heat_kwh", "fan_kwh", "frost_kwh", "total_kwh", "solar_kwh", "plant_fill_l", "fresh_l")}
    return d | dict(climate_kwh=d["dry_kwh"] + d["cool_kwh"] + d["heat_kwh"] + d["fan_kwh"], days_on_200l=val("water", "tank_fresh") / d["fresh_l"], rh_ok_pct=float(r.rh_room.between(.4, .6).mean() * 100),
        rh_over60_pct=float((r.rh_room > .6).mean() * 100), rh_under40_pct=float((r.rh_room < .4).mean() * 100), over26_pct=float((r.t_room > 26).mean() * 100), under19_pct=float((r.t_room < 19).mean() * 100),
        garden_over28_pct=float((r.t_garden > 28).mean() * 100), garden_peak_c=float(r.t_garden.max()), plants_stopped_l=av("plants_stopped_l"), months_short=int((m.short_kwh > 0).sum()))


# 1. five ways to dry, five cities
rows = []; keep = {}
for s in SITES:
    d = forcing(s, "full")
    for o in OPT: keep[s, o] = r = simulate(s, "full", o, d=d); rows.append(dict(site=s, option=o) | year(r, s))
T = pd.DataFrame(rows).round(2); T.to_csv(HERE / "options.csv", index=False)
print(T.groupby("option")[["caught_l", "vented_garden_l", "climate_kwh", "total_kwh", "days_on_200l", "rh_ok_pct", "rh_over60_pct", "rh_under40_pct", "garden_over28_pct"]].mean().round(2).to_string())
print(T.pivot(index="site", columns="option", values="rh_ok_pct").rename(columns=lambda c: c[0]).to_string())
print(T[T.option == F].set_index("site")[["climate_kwh", "frost_kwh", "lamps_kwh", "total_kwh", "over26_pct", "garden_over28_pct", "garden_peak_c"]].to_string())

# 2. months: working choice at each growing level, damper shut and open
rows = []
for s in SITES:
    for plan in PLAN:
        for o in (F, G):
            r = simulate(s, plan, o, winter_base=plan == "winter"); m = monthly(r, s).round(2); m.insert(0, "site", s); m.insert(1, "plan", plan); m.insert(2, "option", o); rows.append(m.reset_index())
M = pd.concat(rows); M.to_csv(HERE / "monthly.csv", index=False)
best = {}
for s in SITES:
    L = {}
    for k in range(1, 13):
        for plan in ("full", "rest", "winter"):
            q = M[(M.site == s) & (M.month == k) & (M.plan == plan)].set_index("option"); sh = q.short_kwh
            if sh[F] <= 0: L[k] = plan + ", sealed"; break
            if sh[G] <= 0: L[k] = plan + ", vented"; break
        else: L[k] = f"winter, short {sh[F]:.1f} shut / {sh[G]:.1f} open"
    best[s] = L
R["highest_level_on_the_sun"] = best; print(pd.DataFrame(best).T.to_string())
print(M[(M.plan == "full") & (M.option == F)][["site", "month", "plant_vapor_l", "caught_l", "lamps_kwh", "dry_kwh", "cool_kwh", "heat_kwh", "total_kwh", "solar_kwh", "short_kwh", "fresh_l", "days_on_200l", "room_rh_ok_pct"]].round(1).to_string(index=False))

# 3. how much must the machine remove?  worst day, and each hour's demand
size = {}
for s in SITES:
    r = keep[s, F]; day = (r.cond_garden + r.cond_room).groupby(r.day).sum(); hr = (r.cond_garden + r.cond_room)
    size[s] = dict(worst_day_l=float(day.max()), day_99pct_l=float(day.quantile(.99)), summer_mean_l=float(day[day.index.month.isin([6, 7, 8])].mean()), worst_hour_l=float(hr.max()), hours_at_full_power_pct=float((r.evap_w > .995 * A["hp_evap_w"]).mean() * 100), peak_evap_w=float(r.evap_w.max()), p99_evap_w=float(r.evap_w.quantile(.99)))
R["size"] = size; print(pd.DataFrame(size).round(1).to_string())

# 4. what moves the answer
rows = []
cases = {"base": {}, "plants give off 0.10 L/mol": dict(vapor_l_mol=.10), "plants give off 0.20 L/mol": dict(vapor_l_mol=.20), "garden exchanges 5 L/s with the room, not 15": dict(garden_leak_l_s=5.),
         "garden held at 60%": dict(garden_rh=.60), "garden allowed 80%": dict(garden_rh=.80), "no moisture recovery in fresh air": dict(erv_moist=0.), "heat pump 20% worse": dict(hp_eta_out=.36, hp_eta_in=.32), "no air-to-air recuperator at the coil": dict(recup=0.),
         "walls 25% leakier to heat": dict(u_roof=.34, u_wall=.36, u_floor=.36), "room buffer 2 instead of 6": dict(moisture_buffer=2.), "shades never used": dict(shade_pass=1.0),
         "all sun through the garden window and over the garden stays there": dict(stay_window=1.0, stay_sky=.71), "much less sun stays in the garden": dict(stay_window=.45, stay_sky=.10),
         "power bay losses stay in the house": dict(loss_heat_share=.9), "bare wheel covers and power bay lining": dict(cover_foam=0., bay_foam=0.), "crops lit as in the first open layout": dict(crop_light="first"), "30 mm of foam under the floor, not 20": dict(box_foam=30.), "15 mm of foam under the floor, not 20": dict(box_foam=15.)}
for k, x in cases.items():
    for s in ("Denver", "Minneapolis", "Atlanta"): rows.append(dict(change=k, site=s) | year(simulate(s, opt=F, a=A | x), s))
for s in ("Denver", "Minneapolis", "Atlanta"): rows.append(dict(change="largest harvest, 141 mol/day", site=s) | year(simulate(s, plan="largest harvest", opt=F), s))
S = pd.DataFrame(rows).round(2); S.to_csv(HERE / "sensitivity.csv", index=False); print(S.pivot(index="change", columns="site", values=["caught_l", "climate_kwh", "total_kwh", "rh_ok_pct", "fresh_l"]).round(1).to_string())
q = S.set_index(["change", "site"]); dm = sum(PLAN["largest harvest"]) - sum(PLAN["full"])
R["per_extra_10_mol"] = {s: dict(vapor_l=1.7, kwh=float((q.total_kwh["largest harvest, 141 mol/day", s] - q.total_kwh["base", s]) / dm * 10)) for s in ("Denver", "Minneapolis", "Atlanta")}

# 4b. machine size, every city; limits lifted to see the true demand
rows = []
for s in SITES:
    for kw in (2.0, 2.8, 3.5, 4.5):
        y = year(simulate(s, opt=F, a=A | dict(hp_evap_w=kw * 1000)), s); rows.append(dict(site=s, coil_kw=kw) | {k: y[k] for k in ("rh_ok_pct", "over26_pct", "total_kwh")})
    for v in (.17, .20):
        r = simulate(s, opt=F, a=A | dict(hp_evap_w=6000., vapor_l_mol=v)); w = r.cond_garden + r.cond_room; day = w.groupby(r.day).sum()
        size[s] |= {f"free_worst_day_l_at_{v}": float(day.max()), f"free_999_hour_l_at_{v}": float(w.quantile(.999))}
Q = pd.DataFrame(rows).round(2); Q.to_csv(HERE / "machine_size.csv", index=False); print(Q.pivot(index="site", columns="coil_kw").to_string()); print(pd.DataFrame(size).round(2).to_string())

# 4c. the year as it would be run: each month at the level the sun can power; wall surfaces that store less; extraction at the shower and stove
rows = []
for s in SITES:
    plan = {k: v.split(",")[0] for k, v in best[s].items()}; d = forcing(s, plan); x = d.copy(); x["src"] = val("moisture", "people") / 24 + (d.src - val("moisture", "people") / 24) * 0.3
    for buf in (6., 2.):
        for lab, f, rh in (("no extraction", d, .53), ("70% of steam extracted", x, .53), ("70% extracted, dry to 50%", x, .50)):
            y = year(simulate(s, opt=F, a=A | dict(moisture_buffer=buf, room_rh_set=rh), d=f), s); rows.append(dict(site=s, room_store=buf, extraction=lab) | {k: y[k] for k in ("rh_ok_pct", "rh_over60_pct", "rh_under40_pct", "over26_pct", "total_kwh", "solar_kwh")})
Y = pd.DataFrame(rows).round(2); Y.to_csv(HERE / "year_as_run.csv", index=False); print(Y.pivot(index="site", columns=["room_store", "extraction"], values=["rh_ok_pct", "rh_under40_pct"]).to_string())

# 4d. one machine lost in the hottest and the coldest month
fail = {}
for s, m in (("Atlanta", 7), ("Phoenix", 7), ("Minneapolis", 1)):
    cold = m == 1; d = forcing(s, "winter" if cold else "full"); alone = next(k for k in OPT if k[0] == ("B" if cold else "A"))      # in winter the garden rests and the damper is shut
    off = d.copy(); off["lamp"] = 0.; off["vapor_kg"] = d.vapor_kg * .25     # lamps off: some sun and night vapor remain, ASSUMED
    for lab, f, o, a in (("all working", d, F, A), ("mini-split lost, lamps on", d, alone, A | dict(hp_evap_w=1., hp_heat_w=0.)), ("mini-split lost, lamps off", off, alone, A | dict(hp_evap_w=1., hp_heat_w=0.))):
        r = simulate(s, opt=o, a=a, d=f, winter_base=cold); r = r[r.month == m]; fail[f"{s} month {m}, {lab}"] = dict(room_mean_c=round(r.t_room.mean(), 1), room_peak_c=round(r.t_room.max(), 1), room_low_c=round(r.t_room.min(), 1), garden_peak_c=round(r.t_garden.max(), 1), room_over60_pct=round(float((r.rh_room > .6).mean() * 100), 0))
R["failures"] = fail; print(pd.DataFrame(fail).T.to_string())

# 5. checks: water and heat books close, timestep
chk = {}
for s in ("Denver", "Atlanta"):
    r = keep[s, F]; inn = r.vapor.sum() + r.people_vapor.sum(); out = r.cond_garden.sum() + r.cond_room.sum() + r.lost_vent.sum() + r.lost_garden.sum(); st = r.store.iloc[-1] - r.store.iloc[0]
    f = year(simulate(s, opt=F, dt=60.), s); c = year(r, s); chk[s] = dict(water_in_kg=float(inn), water_out_kg=float(out + st), gap_pct=float(100 * (inn - out - st) / inn), total_kwh_5min=c["total_kwh"], total_kwh_1min=f["total_kwh"], rh_ok_5min=c["rh_ok_pct"], rh_ok_1min=f["rh_ok_pct"], climate_kwh_5min=c["climate_kwh"], climate_kwh_1min=f["climate_kwh"])
R["checks"] = chk; print(json.dumps(chk, indent=1))
w = M[(M.plan == "winter") & (M.option == F) & M.month.isin([12, 1, 2])]; print("winter mode\n" + w[["site", "month", "plant_vapor_l", "caught_l", "lamps_kwh", "dry_kwh", "heat_kwh", "total_kwh", "solar_kwh", "short_kwh", "fresh_l", "room_rh_ok_pct", "rh_under40_pct"]].round(1).to_string(index=False))
fs = M[(M.plan == "full")].pivot(index=["site", "month"], columns="option", values=["total_kwh", "fresh_l"]).groupby("site").mean(); print("damper shut and open, year means\n" + fs.round(1).to_string())

# 6. frames and glass inside the garden enclosure (SYS-005): highest U-value that stays above the dew point.
#    inside surface resistance 0.13 m2K/W where air washes the glass, 0.25 in corners and behind leaves or shades (ISO 13788 practice, from memory, UNREAD)
p = 101325.; dewpt = lambda t, rh: float(H.dewpoint(H.wrh(t, rh, p), p))
R["condensation"] = {f"{name}, outside {to} C, surface {rs}": round((t - dewpt(t, rh)) / rs / (t - to), 2) for name, t, rh in (("room 21 C 55%", 21., .55), ("garden 22 C 70%", 22., .70), ("garden 22 C 55%", 22., .55)) for to in (-10, -20, -30) for rs in (.13, .25)}
print(json.dumps(R["condensation"], indent=1))

# 7. tanks, no greywater reuse
grey = 32.0                                          # shower 24 and basin 8, as in Gate 0
use = {n: float(T[T.option == o].fresh_l.mean()) for n, o in (("vented", G), ("sealed", F))}
black = val("water", "sinks") - 8 + val("water", "toilet") + val("water", "drinking") - val("moisture", "people") - val("moisture", "shower_cooking") + H.RINSE + val("water", "cleaning")   # what is drunk or cooked ends here, less what goes into the air
waste = val("water", "tank_waste")
jul = M[(M.plan == "full") & (M.option == F) & (M.site == "Atlanta") & (M.month == 7)].iloc[0]
R["tanks"] = dict(days_waste_if_spare_caught_water_goes_there=waste / (black + float(jul.spare_caught_l)), spare_caught_atlanta_july_l=float(jul.spare_caught_l), fresh_l_day=use, shower_and_basin_l_day=grey, kitchen_toilet_rinse_l_day=black, days_grey=val("water", "tank_grey") / grey, days_waste=waste / black, waste_tank_l=waste, days_fresh={k: val("water", "tank_fresh") / v for k, v in use.items()})
print(json.dumps(R["tanks"], indent=1)); R["inputs"] = A; R["geometry"] = geometry()
json.dump(R, open(HERE / "results.json", "w"), indent=1)
