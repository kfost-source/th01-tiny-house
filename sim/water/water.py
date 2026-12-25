# SPDX-License-Identifier: GPL-3.0-or-later
"""Concept water system: pressures and flows (WNTR/EPANET), hot water, shower loop, leaks, frost, tank sizes. Writes results.json and results.txt."""
import json, math, os, sys, tempfile, warnings
from pathlib import Path
import yaml
HERE = Path(__file__).parent; ROOT = HERE.parent.parent
I = yaml.safe_load((HERE / "inputs.yaml").read_text(encoding="utf-8")); P = yaml.safe_load((ROOT / "params/th01.yaml").read_text(encoding="utf-8"))
W = {k: v["value"] for k, v in P["water"].items()}
COUNTED = yaml.safe_load((ROOT / "reports/gate-1/params-bumper-pull.yaml").read_text(encoding="utf-8"))["water"]["toilet"]["value"]     # flush water already in the moisture study's water figures
warnings.filterwarnings("ignore", message="Changing the headloss")
BAR = 10.197; CP = 4186 / 3.6e6     # m of water per bar; kWh per kg and K


def kcoef(bar, lmin, d_mm):
    v = lmin / 6e4 / (math.pi * (d_mm / 1000) ** 2 / 4); return bar * 1e5 / (500 * v * v)


def network(open_taps, stretch=1.0, curve=None):
    """Flow, L/min, and pressure, bar, at each open outlet with the pump running."""
    import wntr
    n = wntr.network.WaterNetworkModel(); n.options.hydraulic.inpfile_units = "LPM"; n.options.hydraulic.headloss = "D-W"; n.options.hydraulic.viscosity = 1.0; n.options.time.duration = 0
    h, L, d = I["heights_m"], I["lengths_m"], I["pipe_id_mm"]; ls = I["loss_bar_at_8_l_min"]
    n.add_reservoir("tank", base_head=h["tank_bottom"] + .05); n.add_junction("p", elevation=h["tank_bottom"]); n.add_junction("m", elevation=h["manifold"]); n.add_junction("suction", elevation=h["tank_bottom"])
    n.add_pipe("suction_pipe", "tank", "suction", .5, d["trunk"] / 1000, 0.0015e-3, 2)
    n.add_curve("c", "HEAD", [(q / 6e4, b * BAR) for q, b in sorted(curve or I["pump_curve"])]); n.add_pump("pump", "suction", "p", "HEAD", "c")
    n.add_pipe("trunk", "p", "m", L["trunk"] * stretch, d["trunk"] / 1000, 0.0015e-3, I["fittings_k"] + kcoef(ls["filter"] + ls["lamp"] + ls["main_valve_meter"], 8, d["trunk"]))
    for t in open_taps:
        n.add_junction(t, elevation=h[t]); q, b = I["flows_l_min"][t], I["outlet_bar"][t]
        n.get_node(t).emitter_coefficient = q / 6e4 / math.sqrt(b * BAR)
        n.add_pipe("to_" + t, "m", t, L[t] * stretch, d["branch"] / 1000, 0.0015e-3, I["fittings_k"] + (0 if t == "top_up" else kcoef(ls["mixer"], 8, d["branch"])))
    old = os.getcwd()
    with tempfile.TemporaryDirectory() as td:
        os.chdir(td)
        try: r = wntr.sim.EpanetSimulator(n).run_sim(file_prefix="w")
        finally: os.chdir(old)
    f = r.link["flowrate"].iloc[0] * 6e4; p = r.node["pressure"].iloc[0] / BAR
    i = I["pump_a"]; b = float(p["p"]); amps = next((a0 + (b - b0) * (a1 - a0) / (b1 - b0) for (b0, a0), (b1, a1) in zip(i, i[1:]) if b <= b1), i[-1][1])
    return dict(pump_w=12 * amps, pump_l_min=float(f["pump"]), pump_bar=float(p["p"]), taps={t: dict(l_min=float(f["to_" + t]), bar=float(p[t]), wanted=I["flows_l_min"][t]) for t in open_taps})


def pipe_loss_bar(lmin, length, d_mm, k=0):
    """Hand sum: Darcy with the Blasius friction factor for a smooth pipe."""
    d = d_mm / 1000; v = lmin / 6e4 / (math.pi * d * d / 4); re = v * d / 1e-6; f = 64 / re if re < 2300 else .316 / re ** .25; return (f * length / d + k) * 500 * v * v / 1e5


def hot():
    H, S = I["heater"], I["shower"]; o = {}
    for name, c in I["cold_c"].items():
        share = (I["use_c"]["shower"] - c) / (H["hold_c"] - c); o[name] = dict(hot_l_per_shower=S["fresh_l"] * share, two_showers_in_a_row_l=2 * S["fresh_l"] * share, usable_l=H["volume_l"] * H["usable"],
            showers_in_a_row=H["volume_l"] * H["usable"] / (S["fresh_l"] * share), reheat_min=H["volume_l"] * (H["hold_c"] - c) * CP * 60000 / H["w"])
        shower = 2 * S["fresh_l"] * (I["use_c"]["shower"] - c) * CP; sinks = W["sinks"] * I["sinks_hot_share"] * (I["use_c"]["sinks"] - c) * CP
        loop = {k: 2 * S["loop_l_min"] * S["minutes"] * k * CP for k in S["drop_k"]}
        o[name].update(shower_kwh=shower, sinks_kwh=sinks, loop_kwh=loop, standing_kwh=H["standby_w"] * .024, day_kwh=shower + sinks + loop[3] + H["standby_w"] * .024)
    o["loop_heater_w"] = {k: S["loop_l_min"] / 60 * 4186 * k for k in S["drop_k"]}
    o["ordinary_shower_kwh_day"] = 2 * 35 * (40 - 18) * CP
    q = S["loop_l_min"] / 6e4; o["loop_pump_w"] = q * S["loop_bar"] * 1e5 / S["pump_efficiency"]
    ua = H["standby_w"] / (H["hold_c"] - 21); c = H["volume_l"] * 4186; o["tank_after_hours_c"] = {h: 21 + (H["hold_c"] - 21) * math.exp(-ua * h * 3600 / c) for h in (6, 12)}     # heater off, no water drawn
    a = I["pressure_tank"]; gas = a["volume_l"] * (a["precharge_bar"] + 1.013) / (a["cut_out_bar"] + 1.013); grow = H["volume_l"] * (999.8 - 983.2) / 983.2; o["heating_grows_l"] = grow; o["pressure_after_heating_bar"] = (a["cut_out_bar"] + 1.013) * gas / (gas - grow) - 1.013
    v = I["heater_vessel"]; gas = v["volume_l"] * (v["precharge_bar"] + 1.013) / (a["cut_out_bar"] + 1.013); o["pressure_after_heating_own_vessel_bar"] = (a["cut_out_bar"] + 1.013) * gas / (gas - grow) - 1.013      # M-32: zone valve or second valve shut while it heats
    o["loop_rise_k"] = {q: 1700 / (q / 60 * 4186) for q in (8, 4, 2)}
    o["budget_kwh"] = P["energy_full"]["hot_water"]["value"]
    return o


def leak():
    a, l = I["pressure_tank"], I["leak"]; gas = lambda b: a["volume_l"] * (a["precharge_bar"] + 1.013) / (b + 1.013)     # litres of air in the tank at pressure b
    store = gas(a["cut_in_bar"]) - gas(a["cut_out_bar"]); s = 60 / l["rate_l_min"]
    b0 = a["cut_in_bar"]; v = gas(b0) + l["rate_l_min"] * l["sense_s"] / 60; b1 = a["volume_l"] * (a["precharge_bar"] + 1.013) / v - 1.013
    small = gas(a["cut_out_bar"]) + l["rate_l_min"] * l["sense_s"] / 60; b2 = a["volume_l"] * (a["precharge_bar"] + 1.013) / small - 1.013
    return dict(store_l=store, seconds_from_full_to_pump_start=store * s, drop_in_sense_time_bar=[a["cut_out_bar"] - b2, max(0, b0 - max(b1, 0))], isolated_after_s=l["sense_s"] * 3 + l["valve_s"], isolated_quick_valve_stuck_s=l["sense_s"] * 3 + l["main_valve_s"], isolated_quick_valve_stuck_in_frost_s=l["sense_s"] * 3 + l["main_valve_frost_s"], spilled_l=l["rate_l_min"] * (l["sense_s"] * 3 + l["valve_s"]) / 60,
                burst=burst())


def burst():
    """Litres out of a torn pipe behind both valves with all taps shut: 5 s to notice at the pump's full flow, then the pump stops and both valves are told to shut. The pressure tank's store is counted in every case, because it runs out during the 5 s; the drinking tank runs on by its height alone."""
    a, l = I["pressure_tank"], I["leak"]; store = a["volume_l"] * (a["precharge_bar"] + 1.013) * (1 / (a["precharge_bar"] + 1.013) - 1 / (a["cut_out_bar"] + 1.013)); run = l["burst_l_min"] / 60 * 5
    slow = .6 * math.pi * (I["pipe_id_mm"]["trunk"] / 1000) ** 2 / 4 * math.sqrt(2 * 9.81 * .45) * 1000      # L/s by height, no pipe loss, so the high side
    return dict(both_valves_work=run + store + l["burst_l_min"] / 60 * l["valve_s"], quick_valve_stuck_open=run + store + slow * l["main_valve_s"], quick_valve_stuck_in_frost=run + store + slow * l["main_valve_frost_s"], main_valve_stuck_open=run + store + l["burst_l_min"] / 60 * l["valve_s"], both_stuck_l_per_minute=slow * 60,
                before_the_quick_valve=run + store + slow * l["main_valve_s"], before_it_main_valve_stuck_l_per_minute=slow * 60)


def frost():
    F = I["freeze"]; o = {}
    pipe = lambda di, do, air: (math.pi * di ** 2 / 4 * 1000 * 4186) / (F["h_w_m2k"] * math.pi * do) * math.log((F["room_c"] - air) / (0 - air)) / 3600
    for air in F["air_c"]:
        side = (0.2 / .4) ** .5; area = 2 * side * side + 4 * side * .4
        o[str(air)] = dict(small_pipe_h=pipe(.0089, .0127, air), trunk_h=pipe(.0123, .0159, air), full_200_l_tank_h=200 * 4186 / (F["h_w_m2k"] * area) * math.log((F["room_c"] - air) / (0 - air)) / 3600)
    vol = lambda d, L: math.pi * d * d / 4 * L * 1000; L = I["lengths_m"]; o["water_in_drinking_pipes_l"] = vol(.0123, L["trunk"] + .5) + vol(.0089, 2 * (L["kitchen"] + L["basin"] + L["shower_fresh"]) + L["top_up"] + L["heater"])
    o["hot_dead_leg_l"] = {t: vol(.0089, L[t]) for t in ("kitchen", "basin", "shower_fresh")}
    o["drain_200_l_min"] = {f"{d} mm valve": 200 / 1000 / .4 * math.sqrt(2 / 9.81) * (math.sqrt(.9) - math.sqrt(.5)) / (.6 * math.pi * (d / 1000) ** 2 / 4) / 60 for d in (19, 25)}   # 0.4 m deep tank, 0.5 m of fall below it
    return o


def tanks():
    sealed = W["shower"] + W["sinks"] + W["drinking"] + W["plants_net"] + W["toilet"] + W["cleaning"]; m = json.loads((ROOT / "sim/moisture/results.json").read_text(encoding="utf-8"))["tanks"]
    extra = I["old_nutrient_l_week"] / 7 + I["toilet_l_day"] - COUNTED + I["dosing_rinse_l_day"] - 1.0; fresh = {k: v + extra for k, v in m["fresh_l_day"].items()}; grey = m["shower_and_basin_l_day"]; waste = m["kitchen_toilet_rinse_l_day"] + extra; k = I["tank_kg_per_l"]; rows = []; a = I["tanks"][0]; h = I["house"]
    for f, g, w in I["tanks"]:
        kg = (f + g + w - sum(a)) * (k["shell"] + k["straps"]) + (g + w - a[1] - a[2]) * k["frost_cover"]; days = [min(f / fresh["sealed"], g / grey, w / waste), min(f / fresh["vented"], g / grey, w / waste)]
        rows.append(dict(fresh=f, grey=g, waste=w, days_shut=days[0], days_open=days[1], road_empty_extra_kg=kg, road_kg=h["provisional_kg"] + kg, margin_pct=100 * (1 - (h["provisional_kg"] + kg) / h["cap_kg"]),
             road_with_drinking_tank_full_kg=h["provisional_kg"] + kg + f - 30, parked_extra_kg=kg + f - a[0], parked_all_tanks_full_kg=h["provisional_kg"] + kg - 55 + f + g + w + W["garden_water"] + W["tank_catch"], refill_min_at_10_l_min=f / 10))
    s, r = fresh["sealed"], I["reuse"]
    return dict(use=dict(sealed=s, vented=fresh["vented"], sum_of_shared_numbers=sealed, grey=grey, waste=waste), rows=rows, per_extra_day=dict(tank_l=s + grey + waste, road_kg=(s + grey + waste) * (k["shell"] + k["straps"]) + (grey + waste) * k["frost_cover"]),
                reuse_plant=dict(days_gained=a[0] / (s - r["saves_l_day"]) - a[0] / s, kg=r["kg"], kg_per_day_gained=r["kg"] / (a[0] / (s - r["saves_l_day"]) - a[0] / s)))


def flush():        # litres an air-charged tank gives between its two pressures, and the longest flow at the toilet's 11.4 L/min
    f = I["flush_tank"]; v = f["volume_l"] * (1 - (f["low_bar"] + 1.013) / (f["high_bar"] + 1.013)); return dict(store_l=v, seconds_at_11_4_l_min=v / 11.4 * 60)


def waste():        # what the waste tank still takes: days to 95%, room for a dosing batch cut short, weight if nobody empties it
    use = tanks()["use"]["waste"]; full = I["waste_tank_holds_l"] * I["waste_full"]; return dict(litres_at_95=full, per_day=use, days_to_95=full / use, days_at_12_l_flush=full / (use + 4), level_that_still_takes_33_l=full - 33, days_to_that_level=(full - 33) / use, spill_after_power_cut_l=dict(pump_cut_by_switch=0.9, without=33), forgotten_full_kg=full, road_kg_with_it_full=I["house"]["provisional_kg"] + full)


def short_leak():   # both fail-shut valves close: what is left between valve and leak, against the pressure tank left open to the leak
    l = I["leak"]; return dict(pressure_tank_feeds_leak_s=leak()["store_l"] / l["rate_l_min"] * 60, with_second_valve_s=l["valve_s"] + 5, torn_25_mm_fitting_l_s=0.6 * math.pi * .025 ** 2 / 4 * math.sqrt(2 * 9.81 * .45) * 1000, pan_drain_50_mm_l_s=0.6 * math.pi * .050 ** 2 / 4 * math.sqrt(2 * 9.81 * .06) * 1000)


def garden_spill():     # nutrient loops leave the tray before a level sensor can see it
    return dict(level_drop_mm_in_60_s=I["leak"]["rate_l_min"] / 1000 / (W["garden_water"] / 1000 / .35) * 1000)


CASES = [["kitchen"], ["shower_fresh"], ["top_up"], ["basin", "kitchen"], ["shower_fresh", "kitchen"], ["shower_fresh", "kitchen", "top_up"]]
if __name__ == "__main__":
    R = dict(network={f"{' + '.join(c)}, pipes x{s}": network(c, s) for s in (1, 2) for c in CASES}, hand_trunk_bar_at_8=pipe_loss_bar(8, 3, 12.3), hot=hot(), leak=leak(), frost=frost(), tanks=tanks(), garden=garden_spill(), flush=flush(), waste=waste(), short_leak=short_leak())
    rnd = lambda x: {k: rnd(v) for k, v in x.items()} if isinstance(x, dict) else [rnd(v) for v in x] if isinstance(x, list) else round(x, 3) if isinstance(x, float) else x
    R = json.loads(json.dumps(rnd(R))); (HERE / "results.json").write_text(json.dumps(R, indent=1) + "\n", encoding="utf-8", newline="\n")
    out = ["PRESSURE AND FLOW, pump running"] + [f"{n:50s} pump {r['pump_l_min']:5.1f} L/min at {r['pump_bar']:.2f} bar | " + ", ".join(f"{t} {v['l_min']:.1f} of {v['wanted']}" for t, v in r["taps"].items()) for n, r in R["network"].items()]
    out += ["", "TANKS"] + [f"{r['fresh']}/{r['grey']}/{r['waste']} L: {r['days_shut']:.1f} days damper shut, {r['days_open']:.1f} open; road empty +{r['road_empty_extra_kg']:.0f} kg, {r['road_kg']:.0f} kg, margin {r['margin_pct']:.1f}%; road with drinking tank full {r['road_with_drinking_tank_full_kg']:.0f}; parked +{r['parked_extra_kg']:.0f} kg, every tank full {r['parked_all_tanks_full_kg']:.0f} kg; fill {r['refill_min_at_10_l_min']:.0f} min" for r in R["tanks"]["rows"]]
    (HERE / "results.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n"); print("\n".join(out)); print(json.dumps({k: R[k] for k in R if k not in ("network",)}, indent=None)[:7200])
