# SPDX-License-Identifier: GPL-3.0-or-later
"""Gate 0: recalculate the baseline budgets independently of the brief.

Run from the project folder:  python reports/gate-0/budget_check.py
Writes budget_results.json and climate_monthly.csv beside this file.
Weather: NASA POWER hourly data for 2023 to 2025, five public city centers, fetched once and kept in _scratch.
These are three real years, not a typical-year file (the PVGIS service was down on 2026-12-24).
Everything here is CALCULATED from ASSUMED inputs unless a line says otherwise. Not a simulation.
"""
import csv, gzip, json, sys
from pathlib import Path
import numpy as np, pandas as pd, pvlib, requests

HERE = Path(__file__).resolve().parent; ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "params"))
from check_params import check, load  # noqa: E402

P = load(HERE / "params-gate0.yaml")   # the first baseline, frozen, so this record does not move
errs, _ = check(P); assert not errs, errs
v = lambda *k: __import__("functools").reduce(lambda d, x: d[x], k, P)["value"]
S = lambda k: sum(x["value"] for x in P[k].values())
R = {}

# ---- my own inputs, all ASSUMED unless marked -------------------------------------------------
A = dict(
    roof_edge_loss=0.08,        # frames, seams, walkway
    roof_other=0.5,             # m2 for Starlink, vents, hatch
    pv_light_w_m2=193.0,        # SOURCED pv magazine: 430 W glass-free module, 19.3 %
    pv_glass_w_m2=225.0,        # good rigid glass module
    pv_light_kg_m2=4.8, pv_glass_kg_m2=11.0, pv_hardware_kg=60.0,
    pack_kwh=5.12, pack_kg=45.2,  # SOURCED maker page: 48 V 100 Ah rack battery
    battery_box_kg=45.0,
    par_share=0.45, mol_per_mj=4.57, glass_par=0.60,
    wall_landing=0.45, sky_landing=0.50,  # share of entering light that lands on the crop
    dehum_l_kwh=2.8, dehum_low=2.0, dehum_high=3.5,  # 3.55 is SOURCED for a large unit at 27 C / 60 %
    garden_exhaust=30.0,        # L/s, from the brief
    ngt_dry=162.5, ngt_full=221.9,  # SOURCED: dosing machine 3.11.0 readme
    people_kwh=2.0, heat_pump_cop=2.5, cooling_cop=3.5, shade_stops=0.75, cool_above_c=18.0,
    grey_yield_shower_basin=32.0,  # L/day: shower 24 + about 8 of the 20 L at sinks
)

# ---- mass --------------------------------------------------------------------------------------
dry = S("mass_budget"); ready = dry + S("load_budget")
cap = v("limits", "loaded_mass")
packs = int(np.ceil(v("power", "battery_nominal") / A["pack_kwh"] - 1e-9))
batt = packs * A["pack_kg"] + A["battery_box_kg"]
roof = v("shell", "body_length") * v("shell", "body_width") * 1e-6
roof_free = roof * (1 - A["roof_edge_loss"]) - v("sun", "skylight") - A["roof_other"]
pv_area = v("power", "solar_total") * 1000 / A["pv_light_w_m2"]
pv_light = pv_area * A["pv_light_kg_m2"] + A["pv_hardware_kg"]
pv_glass = v("power", "solar_total") * 1000 / A["pv_glass_w_m2"] * A["pv_glass_kg_m2"] + A["pv_hardware_kg"]
garden_items = dict(trays_frames=70, lights=15, pumps_tanks=20, glazed_enclosure=30, mushroom_chamber=20)  # ASSUMED
garden = sum(garden_items.values())
k, t = v("materials", "core", "conductivity"), v("shell", "wall_core") / 1000
u_wall = 1 / (0.17 + t / k)
t_need = (1 / v("shell", "u_opaque") - 0.17) * k * 1000
t_need_joint = (1 / (v("shell", "u_opaque") / 1.2) - 0.17) * k * 1000
area_op = v("shell", "opaque_area")
skin_kg = 2 * v("shell", "wall_skin") / 1000 * v("materials", "skin", "density") * area_op
core = lambda mm, rho: mm / 1000 * rho * area_op
R["mass"] = dict(dry=dry, ready=ready, ready_lb=ready * 2.20462, margin=cap - ready, margin_pct=100 * (cap - ready) / cap,
    battery_packs=packs, battery_kwh=packs * A["pack_kwh"], battery_recalc=batt,
    solar_area_m2=pv_area, solar_recalc_light=pv_light, solar_recalc_glass=pv_glass,
    garden_without_doser=garden, garden_with_doser=garden + A["ngt_dry"],
    u_wall_75mm_no_frames=u_wall, core_needed_mm=t_need, core_needed_with_joints_mm=t_need_joint,
    shell_skins_core_45=skin_kg + core(75, 45), shell_skins_core_needed_80=skin_kg + core(t_need, 80))
over = (batt - v("mass_budget", "battery")) + (garden + A["ngt_dry"] - v("mass_budget", "garden_doser"))
shell_extra = skin_kg + core(t_need, 80) - v("mass_budget", "shell")   # PET foam walls that reach the U-value, before frames
R["mass"].update(ready_pet_walls=ready + over + shell_extra, margin_pet_walls_pct=100 * (cap - ready - over - shell_extra) / cap)
R["mass"].update(ready_recalc=ready + over, margin_recalc=cap - ready - over, margin_recalc_pct=100 * (cap - ready - over) / cap)
for f in ("tongue_fraction_min", "tongue_fraction_max"):
    R["mass"]["lb_" + f + "_at_cap"] = v("limits", f) * cap * 2.20462
    R["mass"]["lb_" + f + "_at_ready"] = v("limits", f) * ready * 2.20462
R["mass"]["parked"] = ready - v("load_budget", "travel_water") + v("water", "parked_total")

# ---- roof --------------------------------------------------------------------------------------
R["roof"] = dict(total=roof, free=roof_free, needed_light=v("power", "solar_roof") * 1000 / A["pv_light_w_m2"],
    needed_glass=v("power", "solar_roof") * 1000 / A["pv_glass_w_m2"],
    fits_light_kw=roof_free * A["pv_light_w_m2"] / 1000, fits_glass_kw=roof_free * A["pv_glass_w_m2"] / 1000,
    foldout_m2_light=v("power", "solar_fold") * 1000 / A["pv_light_w_m2"])

# ---- energy sums, battery, heat loss ------------------------------------------------------------
lf = v("energy_common", "loss_fraction")
full, wint = S("energy_full") * (1 + lf), S("energy_winter") * (1 + lf)
ua = (area_op * v("shell", "u_opaque") * (1 + v("shell", "joint_allowance"))
      + (v("sun", "south_glass") + v("sun", "skylight") + v("sun", "other_glass")) * v("sun", "u_window")
      + v("air", "fresh_air") * 1.2 * (1 - v("air", "heat_recovery")) + v("air", "leakage") * v("air", "volume") / 3600 * 1206)
use = v("power", "battery_usable")
R["energy"] = dict(full=full, winter=wint, ua_w_k=ua, heat_at_minus20=ua * 41,
    days_full=use / full, days_winter=use / wint, saver_limit_new=use / 3, saver_limit_aged_80pct=use * 0.8 / 3,
    peak_vapor=v("moisture", "plant_vapor") + v("moisture", "people") + v("moisture", "shower_cooking"))
vap = R["energy"]["peak_vapor"]
R["energy"]["dehum_implied_l_per_kwh"] = vap / v("energy_full", "dehumidify")
R["energy"]["dehum_no_free_air_kwh"] = {n: vap / A[n] for n in ("dehum_high", "dehum_l_kwh", "dehum_low")}
R["energy"]["dehum_only_recovered_14L_kwh"] = v("water", "vapor_recovered") / A["dehum_l_kwh"]

# ---- light and food -----------------------------------------------------------------------------
mol_kwh = v("garden", "led_efficacy") * v("garden", "led_on_canopy") * 3.6
Z = P["garden"]["zones"]
mol = {z: Z[z]["area"]["value"] * Z[z]["light"]["value"] for z in Z}
lo, hi = (sum(Z[z][y]["value"] for z in Z) for y in ("yield_low", "yield_high"))
kcal = dict(sun_wall=0.22, shelves=0.22, root_trays=0.80, microgreens=0.30, mushrooms=0.33)  # kcal/g, ASSUMED typical
mid_kcal = sum(kcal[z] * (Z[z]["yield_low"]["value"] + Z[z]["yield_high"]["value"]) / 2 for z in Z)
R["food"] = dict(low=lo, high=hi, mid=(lo + hi) / 2, target=800, kcal_mid=mid_kcal, share_of_4400=mid_kcal / 4400,
    straw_kg_year=52, mol_needed=mol, all_led_kwh=sum(mol.values()) / mol_kwh,
    shelf_and_micro_led_kwh=(mol["shelves"] + mol["microgreens"]) / mol_kwh,
    sun_mol_implied=sum(mol.values()) - v("energy_full", "garden_lights") * mol_kwh)

# ---- water --------------------------------------------------------------------------------------
fresh = sum(v("water", x) for x in ("shower", "sinks", "drinking", "plants_net", "toilet", "cleaning"))
withgrey = fresh - v("water", "toilet") - v("water", "cleaning")
reuse = v("water", "toilet") + v("water", "cleaning")
grey = A["grey_yield_shower_basin"]                       # shower and basin water goes to the greywater tank
black = v("water", "sinks") + v("water", "shower") - grey + v("water", "toilet")   # kitchen and toilet to the sealed tank
waste_tank = v("water", "parked_total") - v("water", "tank_fresh") - v("water", "tank_grey") - v("water", "garden_water")
novap = withgrey + v("water", "vapor_recovered")
R["water"] = dict(fresh=fresh, with_reuse=withgrey, days_from_200L=v("water", "tank_fresh") / withgrey,
    with_reuse_no_vapor=novap, days_from_200L_no_vapor=v("water", "tank_fresh") / novap,
    black_per_day=black, waste_tank_implied=waste_tank, days_to_full_waste=waste_tank / black,
    grey_made=grey, grey_used=reuse, days_to_full_grey=v("water", "tank_grey") / (grey - reuse))

# ---- weather ------------------------------------------------------------------------------------
SITES = {"Denver": (39.74, -104.99), "Minneapolis": (44.98, -93.27), "Seattle": (47.61, -122.33),
         "Phoenix": (33.45, -112.07), "Atlanta": (33.75, -84.39)}
cache = ROOT / "_scratch" / "weather"; cache.mkdir(parents=True, exist_ok=True)
rows = []


def nasa(lat, lon, year):
    names = dict(ALLSKY_SFC_SW_DWN="ghi", ALLSKY_SFC_SW_DNI="dni", ALLSKY_SFC_SW_DIFF="dhi", T2M="temp_air",
                 RH2M="relative_humidity", PS="pressure")
    r = requests.get("https://power.larc.nasa.gov/api/temporal/hourly/point", timeout=180, params={
        "parameters": ",".join(names), "community": "RE", "longitude": lon, "latitude": lat, "start": f"{year}0101",
        "end": f"{year}1231", "format": "JSON", "time-standard": "UTC"}); r.raise_for_status()
    d = pd.DataFrame(r.json()["properties"]["parameter"]).rename(columns=names)
    d.index = pd.to_datetime(d.index, format="%Y%m%d%H", utc=True)
    d = d.mask(d <= -900).interpolate(limit=6); d["pressure"] *= 1000
    print(lat, lon, year, "missing hours", int(d.isna().any(axis=1).sum()))
    return d


for name, (lat, lon) in SITES.items():
    f = cache / f"{name}.csv"
    stored = ROOT / "data" / "weather" / f"{name}.csv.gz"        # the project's own copy first, NASA only if there is none
    if not f.exists() and stored.exists(): f.write_bytes(gzip.decompress(stored.read_bytes()))
    if not f.exists():
        d = pd.concat([nasa(lat, lon, y) for y in (2023, 2024, 2025)]); d.to_csv(f)
    d = pd.read_csv(f, index_col=0); d.index = pd.DatetimeIndex(pd.to_datetime(d.index, utc=True))
    d = d.dropna(); month = d.index.tz_convert("Etc/GMT%+d" % round(-lon / 15)).month
    sp = pvlib.solarposition.get_solarposition(d.index + pd.Timedelta("30min"), lat, lon); sp.index = d.index
    poa = lambda tilt: pvlib.irradiance.get_total_irradiance(tilt, 180, sp.apparent_zenith, sp.azimuth, d.dni, d.ghi, d.dhi,
        albedo=0.2, model="isotropic").poa_global.fillna(0) / 1000
    flat, tilt, south = poa(0), poa(50), poa(90)
    pw = 611.2 * np.exp(17.62 * d.temp_air / (243.12 + d.temp_air)) * d.relative_humidity / 100
    w = 622 * pw / (d.pressure - pw)
    w_in, w_gar = 8.6, 13.2       # g/kg at 21 C / 55 % and 24 C / 70 %
    vent = 1.2 * v("air", "fresh_air") * 3.6 / 1000 * (w_in - w)                      # L/h, may be negative
    gar = np.maximum(0, 1.2 * A["garden_exhaust"] * 3.6 / 1000 * (w_gar - w))
    need = vap / 24
    left = np.clip(need - vent - gar, 0, None); free = need - vent - left
    for m in range(1, 13):
        q = month == m; days = q.sum() / 24; day = lambda s: float(s[q].sum() / days)
        fl, ti, so = day(flat), day(tilt), day(south); T = float(d.temp_air[q].mean())
        eff = v("power", "solar_efficiency")
        par = 3.6 * A["par_share"] * A["mol_per_mj"] * A["glass_par"]
        wall = v("sun", "south_glass") * so * par * A["wall_landing"] / Z["sun_wall"]["area"]["value"]
        sky = v("sun", "skylight") * fl * par * A["sky_landing"] / Z["root_trays"]["area"]["value"]
        led = (mol["shelves"] + mol["microgreens"]
               + max(0, Z["sun_wall"]["light"]["value"] - wall) * Z["sun_wall"]["area"]["value"]
               + max(0, Z["root_trays"]["light"]["value"] - sky) * Z["root_trays"]["area"]["value"]) / mol_kwh
        deh = day(left) / A["dehum_l_kwh"]
        base = S("energy_full") - v("energy_full", "garden_lights") - v("energy_full", "dehumidify") - v("energy_full", "heat_cool")
        gain = v("sun", "shgc_south") * v("sun", "south_glass") * so
        loss = ua * (21 - T) * 24 / 1000
        full_wo_heat = (base + led + deh) * (1 + lf)
        free_heat_full = full_wo_heat * 0.95 + A["people_kwh"] + gain - loss - day(free) * 0.68
        # Below 18 C average the house is assumed to shed surplus heat with outdoor air, so no compressor cooling.
        cool = max(0.0, free_heat_full - A["shade_stops"] * gain) / A["cooling_cop"] if T > A["cool_above_c"] else 0.0
        w_base = (S("energy_winter") - v("energy_winter", "heat_cool")) * (1 + lf)
        heat_w = max(0, loss - w_base * 0.9 - A["people_kwh"] - gain)
        rows.append(dict(site=name, month=m, t_avg_c=T, sun_flat_kwh_m2=fl, sun_tilt50=ti, sun_south_wall=so,
            pv_brief_kwh=eff * (v("power", "solar_roof") * fl + v("power", "solar_fold") * ti),
            pv_roof_that_fits_kwh=eff * (min(v("power", "solar_roof"), R["roof"]["fits_light_kw"]) * fl + v("power", "solar_fold") * ti),
            sun_wall_mol_m2=wall, skylight_mol_m2=sky, garden_led_kwh=led,
            water_left_for_machine_l=day(left), dehumidifier_kwh=deh, surplus_heat_full_growing_kwh=free_heat_full,
            cooling_electric_kwh=cool, full_growing_kwh=full_wo_heat + max(cool, v("energy_full", "heat_cool")) * (1 + lf),
            winter_heat_needed_kwh=heat_w, winter_heat_electric_kwh=heat_w / A["heat_pump_cop"],
            winter_mode_kwh=w_base + heat_w / A["heat_pump_cop"] * (1 + lf)))
D = pd.DataFrame(rows); D.round(2).to_csv(HERE / "climate_monthly.csv", index=False)
season = {"summer": [6, 7, 8], "spring_fall": [3, 4, 5, 9, 10, 11], "winter": [12, 1, 2]}
cols = ["pv_brief_kwh", "pv_roof_that_fits_kwh", "garden_led_kwh", "dehumidifier_kwh", "surplus_heat_full_growing_kwh",
        "cooling_electric_kwh", "full_growing_kwh", "winter_heat_electric_kwh", "winter_mode_kwh"]
R["climate"] = {s: {site: D[(D.site == site) & D.month.isin(m)][cols].mean().round(2).to_dict() for site in SITES} for s, m in season.items()}
R["assumptions"] = A | {"garden_items_kg": garden_items}


def rnd(o):
    if isinstance(o, dict): return {k: rnd(x) for k, x in o.items()}
    return round(float(o), 3) if isinstance(o, (float, np.floating)) else o


(HERE / "budget_results.json").write_text(json.dumps(rnd(R), indent=1), encoding="utf-8")
if __name__ == "__main__":
    out = rnd(R); clim = out.pop("climate"); out.pop("assumptions"); print(json.dumps(out, indent=1))
    for s in season: print(s); print(pd.DataFrame(clim[s]).T.to_string())
