# SPDX-License-Identifier: GPL-3.0-or-later
"""Size the electrical system and check it.   python electronics/power/size.py [--packs 6] [--shelves 0] [--quick]

--packs   battery packs of 5.12 kWh. Solar panels are on the roof only (DEC-093): `strings` in system.yaml
--shelves extra lamp-lit shelves in m2, 2.5 kWh/day each for lamps and drying (moisture report)
--weight  only rewrite the weight table
--sweep   compare a list of battery sizes over three years of weather
Needs _scratch/weather (made by reports/gate-0/budget_check.py) unless --quick. Writes results.json and tables.md when run on the standard size.
"""
import re
import argparse, json, math, os, sys
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent.parent
P = yaml.safe_load(open(os.environ.get("TH01_PARAMS", ROOT / "reports/gate-1/params-gooseneck-8600.yaml"), encoding="utf-8"))
C = yaml.safe_load(open(HERE / "system.yaml", encoding="utf-8"))
HOUSE_HOT = yaml.safe_load(open(ROOT / "reports/gate-1/params-bumper-pull.yaml", encoding="utf-8"))["energy_full"]["hot_water"]["value"]      # the climate model reads this frozen file, not th01.yaml
HOT = C["hot_water_kwh"] - HOUSE_HOT       # kWh/day the house model does not know yet; its small warming effect is left out
for _e in ("energy_full", "energy_winter"): P[_e]["hot_water"]["value"] = C["hot_water_kwh"]
B, PV, INV = C["battery"], C["panel"], C["inverter"]
#      mm2, ohm/km at 75 C, A at 75 C, A at 90 C. Copper; the usual US table for three wires in a raceway at 30 C, typed from memory: ASSUMED until read
AWG = {14: (2.08, 10.1, 20, 25), 12: (3.31, 6.33, 25, 30), 10: (5.26, 3.98, 35, 40), 8: (8.37, 2.55, 50, 55), 6: (13.3, 1.61, 65, 75), 4: (21.2, 1.01, 85, 95),
       2: (33.6, 0.636, 115, 130), -1: (53.5, 0.400, 150, 170), -2: (67.4, 0.317, 175, 195), -3: (85.0, 0.251, 200, 225)}
FLOOR = 23.6 / 5.12                                                # the floor battery of DEC-055, counted in packs
SHELF_KWH = 2.5                                                    # kWh/day for one more m2 of shelves, lamps and drying, moisture report
SMALL = {14: 15, 12: 20, 10: 30}                                   # largest fuse on small wires
name = lambda a: f"{a} AWG" if a > 0 else f"{-a}/0 AWG"


def roof_kw(): return sum(z["s"] * z["p"] for z in C["strings"].values() if z["where"] == "roof") * PV["w"] / 1000


def strings():
    """Open voltage on the coldest morning, working voltage when hot, and short-circuit current, against each controller."""
    out = {}
    for n, s in C["strings"].items():
        m = C["mppt"][s["mppt"]]; cold = PV["voc"] * (1 + PV["tc_voc"] * (C["cold_c"] - 25)); hot = PV["vmp"] * (1 + PV["tc_pmax"] * (C["hot_cell_c"] - 25))
        r = dict(controller=s["mppt"], half=s["half"], watts=s["s"] * s["p"] * PV["w"], v_cold=s["s"] * cold, v_cold_max=s["s"] * cold * (1 + PV["tol"]), v_hot=s["s"] * hot * (1 - PV["tol"]), v_work=s["s"] * PV["vmp"], isc=s["p"] * PV["isc"], v_limit=m["v_max"], isc_limit=m["isc_max"], w_limit=m["w48"])
        r["ok"] = r["v_cold_max"] < m["v_max"] and r["v_hot"] > B["v_full"] + 5 and r["isc"] * 1.25 <= m["isc_max"] and r["watts"] <= m["w48"]
        r["fuse_needed"] = (s["p"] - 1) * PV["isc"] * 1.25 > PV["fuse"]         # what the other strings can push back into one panel
        r["better_panel_isc"] = m["isc_max"] / 1.25 / s["p"]; out[n] = r
    return out


def peaks():
    L = {l["n"]: l for l in C["loads"]}; out = {}
    for n, t in C["together"].items():
        run = sum(L[x]["run"] for x in t["with"]) + t.get("bars", 0); limit = INV["w25" if t.get("cold") else "w40"]; start = max(run - L[x]["run"] + L[x]["peak"] for x in t["with"])
        out[n] = dict(run_w=run, start_w=start, share_of_hot_rating=run / INV["w40"], ok=run <= limit and start <= INV["w_peak"])
    return out


def faults(packs):
    """Battery short-circuit current, before anything limits it. Full battery, bolted fault, no arc. The halves run apart, so only one half feeds a fault."""
    out = {}; lead = 2 * 0.8 * AWG[2][1] * .8 + 0.5; main = 2 * 2.5 * AWG[-1][1] * .8 + 0.5     # mohm: cable cold (0.8 of the hot value) plus 0.5 for joints and fuse, ASSUMED
    branch = 2 * .8 * AWG[12][1] * .8 + 1; lamp = 2 * 6 * AWG[12][1] * .8 + 1                    # 48 to 24 V converter terminals; far end of a lamp cable
    for r in B["r_pack_mohm"]:
        one = r + lead; v = B["v_full"]; h = packs / 2; f = lambda extra: v / (one / h + extra)
        out[f"{r} mohm"] = dict(at_one_pack_from_others_ka=v / (one / (h - 1) + .5), half_bus_ka=f(main), if_tied_ka=v / ((one / h + main) / 2), per_pack_bus_a=f(main) * 1000 / h, per_pack_converter_a=f(main + branch) * 1000 / h, per_pack_lamp_end_a=f(main + lamp) * 1000 / h)
    return out


def limits(packs):
    """Shore sharing, charging current and the case with one battery half lost. All settings live in the machines themselves, not in the server."""
    sol = {h: sum(s["set_a"] for s in C["strings"].values() if s["half"] == h) for h in "AB"}; ch = INV["charge_set_a"]; tr = C["truck"]["w"] / B["v_nom"]; h = packs / 2
    dc = dc_half(); inv = INV["w25"] / INV["eff"] / B["v_low"]; lost = inv + 2 * dc
    return dict(shore={n: dict(sum_a=x["A"] + x["B"], ok=x["A"] + x["B"] <= .8 * x["post"] and all(a == 0 or a >= 9.5 for a in (x["A"], x["B"]))) for n, x in C["shore_limits"].items()},
        charge_per_pack={"A, with truck": (sol["A"] + ch + tr) / h, "B": (sol["B"] + ch) / h, "one pack lost in A, its sun off": (ch + tr) / (h - 1), "one pack lost in B": (sol["B"] + ch) / (h - 1), "one pack lost in A, nothing switched off": (sol["A"] + ch + tr) / (h - 1)}, charge_ok=max((sol["A"] + ch + tr) / h, (sol["B"] + ch) / h, (ch + tr) / (h - 1), (sol["B"] + ch) / (h - 1)) <= B["charge_good"] and max(sol["A"] + ch + tr, sol["B"] + ch) <= B["charge_floor"], charge_per_half={"A, with truck": sol["A"] + ch + tr, "B": sol["B"] + ch},
        one_half_lost=dict(main_a=lost, need_a=1.25 * lost, fuse=150, ok=1.25 * lost <= 150, both_inverters_a=lost + inv))


def dc_half(): return C["dcdc"]["w"] / C["dcdc"]["eff"] / B["v_low"] + max(C["lamp_share"].values()) * 760 / B["v_low"] + 95 / B["v_low"]      # converter full, the larger lamp bank, half the frost heating


def circuits(packs):
    lo = B["v_low"]; ess = [l for l in C["loads"] if l["n"].startswith("Essential")]
    dc = dc_half()
    inv = INV["w25"] / INV["eff"] / lo; A = dict(pack=B["amps_max"], half=inv + dc, inv=inv, m35=35, pv1=PV["isc"] * 1.25, pv2=2 * PV["isc"] * 1.25, lamp=max(C["lamp_share"].values()) * 760 / lo, dcdc=C["dcdc"]["w"] / C["dcdc"]["eff"] / lo,
        ess=sum(l["peak"] for l in ess if l["bus"] == "24 V") / 24.2 / 2, bar24=9, conv24=C["dcdc"]["amps"], dose=237 / 24.2, fridge=120 / 24.2, frost=95 / lo, truck=C["truck"]["w"] / C["truck"]["eff"] / C["truck"]["v"], shore=24, out=INV["w25"] / 120, split=15.4, hob=15, small=1000 / 120, sock=12)
    rows = []
    for c in C["circuits"]:
        a, (mm2, r, a75, a90) = A[c["a"]], AWG[c["awg"]]; big = c["dev"].lower().startswith("class t"); amp = a90 if big else a75
        cap = min(amp, SMALL.get(c["awg"], 1e9)) if c["src"] != "panels" else amp
        need = a * (1.0 if c["a"] in ("pack", "m35", "shore", "split") else 1.25)       # 25% for loads that last hours; not where the limit is a setting or a maker's worst figure
        drop = 2 * c["m"] * r / 1000 * a; rows.append(c | dict(amps=a, need=need, wire=name(c["awg"]), mm2=mm2, ampacity=cap, drop_v=drop, drop_pct=100 * drop / c["v"], heat_w=drop * a, ok=need <= c["fuse"] + .05 and c["fuse"] <= cap and ("maker" not in c or c["maker"][0] <= c["fuse"] <= c["maker"][1])))
    return rows


WET_RH = 85.0                 # % relative humidity: a day with one hour this damp between midnight and 11 counts as dew or wet grass. ASSUMED; the weather files have no rain and no dew


def dry_days(city):
    """For older studies alone (DEC-093 took the ground panels out): days on which panels on the ground were allowed, dry ones."""
    H, _ = house(); w = H.weather(city).reset_index(drop=True); return w[w.hour <= 10].groupby("day").relative_humidity.max() < WET_RH


def energy(packs, ground=0, shelves=0.0, cities=None, dry_only=False, link_w=0., roof_size=None, keep=False, only=None, more_sun=None, day=None, own=None, swing=False):
    """Three years, hour by hour. Each month grows the largest garden its average day can power; lamps go to half below 45% charge and off below 35%.
    Outside power (shore or truck) is taken only to stay at 20% charge.
    link_w: a small isolated converter that carries this much from the fuller half to the emptier one while they are over 10% apart, 13% lost (ASSUMED).
    ground, dry_only: panels on the ground, for older studies alone; the design has none (DEC-093).
    roof_size: another roof, kW, than the one in `strings`. keep: the garden runs at full plan every month and its lamps are never cut; outside power fills the gap.
    roof_size also splits the roof evenly between the halves, three panels each. only: this garden level every month. more_sun: city to kW each hour before losses, shared evenly.
    day: take the daily uses beyond lamps, pumps and climate from the table `daily` in system.yaml ("now" or "saving") instead of th01.yaml's lump values; what the full plan has more in automation and fans than the winter one is the garden's own and stays. own: city to (kW on A, kW on B) hour by hour, instead of the model's loads. swing: the third pair of roof panels goes at 6 and 14 h to the emptier half."""
    os.environ.setdefault("NUMBA_CACHE_DIR", str(ROOT / "_scratch/numba")); import numpy as np
    H, Y = house(); out = {}; roof = roof_size or roof_kw(); eff = P["power"]["solar_efficiency"]["value"]
    cap = packs * B["pack_kwh"]; more = lambda k, f: shelves * (.5 if k == "winter" else 1) * SHELF_KWH / 15 * ((f.hour >= H.A["lamp_on"]) & (f.hour < H.A["lamp_off"])).values * 15 / (H.A["lamp_off"] - H.A["lamp_on"])
    for s in cities or H.SITES:
        r = {k: Y[s, k] for k in ("winter", "rest", "half", "full")}; f = r["full"]; use = f.day.map(dry_days(s)).fillna(False).values.astype(float) if dry_only else 1.; tot = {k: r[k].total_w.values / 1000 + more(k, f) + HOT * (1 + P["energy_common"]["loss_fraction"]["value"]) / 24 for k in r}; lk = {k: r[k].lamp.values * 1.09 / 1000 + more(k, f) for k in r}; pv = eff * (roof * f.flat.values + ground * PV["w"] / 1000 * f.tilt50.values * use) / 1000 + (eff * more_sun(s) if more_sun else 0.)
        mon = f.month.values; level = {}; ex = {k: dict(A=0., B=0.) for k in ("full", "half", "rest", "winter")}
        if day:
            dd = daily(day).values(); gg = 1 + P["energy_common"]["loss_fraction"]["value"]
            for k in ex: w, v = ({a: b["value"] for a, b in P[z].items()} for z in ("energy_winter" if k == "winter" else "energy_full", "energy_winter")); w["automation"] = v["automation"]; w["fans"] = v["fans"]; ex[k] = dict(A=(sum(x["A"] for x in dd) - gg * (w["hot_water"] + w["automation"] + w["room_devices"] + w["fans"] / 2)) / 24, B=(sum(x["B"] for x in dd) - gg * (w["cooking"] + w["fridge"] + w["fans"] / 2)) / 24)
        for m in range(1, 13):
            sel = mon == m; ok = [k for k in ("full", "half", "rest", "winter") if tot[k][sel].mean() + ex[k]["A"] + ex[k]["B"] <= pv[sel].mean()]; level[m] = only or "full" if keep or only else ok[0] if ok else "winter"
        n = len(f); load = {h: np.empty(n) for h in "AB"}; lamp = {h: np.empty(n) for h in "AB"}; g = 1 + P["energy_common"]["loss_fraction"]["value"]
        for m, k in level.items():
            q = mon == m; x = r[k]; e = {a: b["value"] / 24 for a, b in P["energy_winter" if k == "winter" else "energy_full"].items()}
            a = x.lamp.values * C["lamp_share"]["A"] / 1000 + more(k, f) / g * C["lamp_share"]["A"] + x.heat_w.values / 1000 + x.cool_w.values / 2000 + x.frost_w.values / 2000 + e["hot_water"] + e["automation"] + e["room_devices"] + e["fans"] / 2
            tot_k = tot[k]; b = tot_k / g - a; load["A"][q] = a[q] * g + ex[k]["A"]; load["B"][q] = b[q] * g + ex[k]["B"]                    # B: refrigerator, dehumidifier, coil fan, half the cooling, hob, pumps, the other fan, the other lamps
            for h in "AB": lamp[h][q] = lk[k][q] * C["lamp_share"][h]
        if own: load = dict(zip("AB", own[s])); lamp = {h: np.zeros(n) for h in "AB"}
        pw = {h: sum(z["s"] * z["p"] for z in C["strings"].values() if z["half"] == h and z["where"] == "roof") * PV["w"] / 1000 / roof_kw() for h in "AB"}; pw = dict(A=.5, B=.5) if roof_size else pw; half = cap / 2; o = dict(outside=0., spill=0., cut=0.); days = set(); lam = lamp["A"].sum() + lamp["B"].sum() or 1.; pair = "A"; out_m = np.zeros(13); hr = f.hour.values
        flat = eff * roof * f.flat.values / 1000; gr = eff * ground * PV["w"] / 1000 * f.tilt50.values * use / 1000 * np.ones(n) + (eff * more_sun(s) if more_sun else 0.)
        sun = {h: (flat * pw[h] + gr / 2).tolist() for h in "AB"}; L = {h: load[h].tolist() for h in "AB"}; G = {h: lamp[h].tolist() for h in "AB"}; soc = dict(A=.8 * half, B=.8 * half); link = link_w / 1000
        for i in range(n):
            if link and abs(soc["A"] - soc["B"]) > .1 * half: hi, lo = ("A", "B") if soc["A"] > soc["B"] else ("B", "A"); soc[hi] -= link; soc[lo] += link * .87
            if swing and hr[i] in (6, 14): pair = min("AB", key=soc.get)
            for h in "AB":
                if swing: sun[h][i] = flat[i] * (2 / 3 if h == pair else 1 / 3) + gr[i] / 2
                x = soc[h] / half; off = 0. if keep or x > .45 else .5 if x > .35 else 1.; soc[h] += sun[h][i] * .98 - (L[h][i] - G[h][i] * off) / .98; o["cut"] += G[h][i] * off     # 2% each way inside the battery and its cables; the rest of the losses are in the 78% and the 9%
                if soc[h] > half: o["spill"] += soc[h] - half; soc[h] = half
                if soc[h] < B["soc_floor"] * half: o["outside"] += B["soc_floor"] * half - soc[h]; out_m[mon[i]] += B["soc_floor"] * half - soc[h]; soc[h] = B["soc_floor"] * half; days.add(i // 24)
        yr = n / 8766; tl = load["A"].sum() + load["B"].sum()
        out[s] = dict(outside_by_month=(out_m[1:] / yr).tolist(), sun_by_month=[pv[mon == m].mean() * 24 for m in range(1, 13)], load_by_month=[(load["A"] + load["B"])[mon == m].mean() * 24 for m in range(1, 13)], level={k: sum(v == k for v in level.values()) for k in ("full", "half", "rest", "winter")}, solar_kwh_day=pv.sum() / n * 24, load_kwh_day=tl / n * 24, load_share_b=load["B"].sum() / tl, outside_kwh_year=o["outside"] / yr, outside_days_year=len(days) / yr, lamp_cut_pct=100 * o["cut"] / lam, spill_kwh_day=o["spill"] / n * 24,
            light_pct=100 * (sum(sum(H.PLAN[v]) + 14 * shelves * (.5 if v == "winter" else 1) for v in level.values()) / 12 - o["cut"] / g * H.MOLKWH / n * 24) / sum(H.PLAN["full"]))
    return out


FROST_3DAY = 5.0      # kWh/day in the coldest three Minneapolis days, both halves; climate study, SIMULATED. Only for the people-only step in hot.py
DIESEL_W = 2900 / 72 / .85      # the diesel heater's battery takes 1.4 to 2.9 kWh in 72 h (climate study, SIMULATED); the high end, over 0.85 for its charger, ASSUMED. Its own 0.64 kWh is not counted
EXCHANGER_W = 30 / .93     # fresh-air exchanger on an inverter; off in strict mode with the diesel heater, where the small 24 V fan brings the air (climate study, not reviewed)
IDLE_W = 2 * INV["zero_w"]    # both inverters on. In strict mode with the diesel heater they are off but for about 3 h of cooking and charging a day
# pumps: garden pumps 0.3 and the mushroom box's fan 0.12, half B; the fan is off in strict mode, PROPOSED. controllers_asleep: 21 W to 16 (controls study, ASSUMED). valves_fans: main valves, hot valve, doorway-to-bed fan, garden fans, from water/loads-water-climate.csv
SAVER_W = {"saver": dict(cooking=1.2, hot_water=C["hot_water_kwh"], pumps=0.42, server_and_radio=1.08, lights_devices=0.5, valves_fans=0.8, controllers_asleep=0.0),     # kWh/day at the load, ASSUMED: garden lamps off, short showers
    "strict": dict(cooking=0.5, hot_water=0.0, pumps=0.3, server_and_radio=0.2, lights_devices=0.3, valves_fans=0.15, controllers_asleep=-.125)}             # also: no hot shower, one simple hot meal, internet an hour or two a day, dehumidifier and cooling off, windows and fans instead; how damp or hot it gets is not checked
BOX = dict(foam=60.0, ribs=1.66, own_w=8.0)      # battery box: thicker foam, PROPOSED, against 30 mm in the chassis study; ribs so that the whole loses 2.3 W/K, the battery cooling study's first figure for 60 mm. Its later ones: 2.6 at 30 mm, 1.8 at 60; what fits is 45 at the sides and 30 below, in between, heat of the packs' own electronics (under 25 mA each, maker's manual)
CASES = {"mini-split": dict(hold=10.0), "backup heater": dict(hold=10.0), "backup heater, warm tanks": dict(hold=10.0, tanks=.05, duct_w=8 / .89)}      # PROPOSED: room air warms the tanks, a small fan does it, 5% stays electric; the battery box is always held at 10 C, so charging never has to wait


def frost_w(t_out, hold=5.0, tanks=1.0, box=1.0):
    """W for the battery box and the two tanks, rooms at 18 C. Same sum as the climate study's frozen file, but for the box's own foam thickness and its electronics' heat."""
    import numpy as np, pandas as pd
    H, _ = house(); t = pd.Series(np.asarray(t_out)).rolling(24, min_periods=1).mean().values; g = H.geometry(H.A)["under"]; out = 0.
    for n, (ua, top) in g.items():
        if n == "battery box": out = out + box * np.maximum(0, ua / H.foam(H.A["box_foam"]) * H.foam(BOX["foam"]) * BOX["ribs"] * (hold - t) - top * (18 - hold) - BOX["own_w"])
        else: h = H.A["tank_hold"]; out = out + tanks * np.maximum(0, ua * (h - t) - top * (18 - h))
    return out


def saver(level="saver"):
    """72 hours without sun, every start hour of three years, each battery half by itself. Garden lamps off, plants nearly dry.
    No load can be moved in the modes with the diesel heater: turning a panel over locks the hob. With the mini-split "moved" means panel A on inverter B, cooking stopped.
    In strict mode with the diesel heater a small cooker on a panel A socket replaces the hob, because half B carries more."""
    import numpy as np
    H, _ = house(); k = {a: 1000 / 24 / .93 * v for a, v in SAVER_W[level].items()}; e = ess_half(); on = level == "saver"; half = B["packs"] / 2 * B["pack_kwh"] * 980; out = {}
    base = sum(e.values()) + sum(k.values()) + IDLE_W + EXCHANGER_W; out.update(base_w=base, base_kwh_day=base * .024)
    total = lambda y: (lambda z: z[72:] - z[:-72])(np.concatenate([[0], np.cumsum(y)]))
    def lasts(y, wh):
        z = np.concatenate([[0], np.cumsum(y)]); i = np.arange(len(y) - 240); j = np.searchsorted(z, z[i] + wh) - 1; return float((j - i + (z[i] + wh - z[j]) / np.maximum(z[j + 1] - z[j], 1)).min())
    for s in H.SITES:
        d = H.forcing(s, "winter"); d["lamp"] = 0.; d["vapor_kg"] = d.vapor_kg * .15; r = H.simulate(s, "winter", "G as F plus an exhaust damper", d=d, base_w=base); o = out[s] = {}; one = np.ones(len(r)); jan = r.month.values[:len(r) - 71] == 1; win = np.isin(r.month.values[:len(r) - 71], (11, 12, 1, 2, 3))
        for lab, c in CASES.items():
            diesel = lab != "mini-split"; lean = diesel and not on; idle = IDLE_W * (3 / 24 if lean else 1); both = (r.fan_w.values + frost_w(r.temp_air.values, c["hold"], c.get("tanks", 1.)) + c.get("duct_w", 0.) + diesel * DIESEL_W + k["controllers_asleep"] + k["lights_devices"] + idle) / 2
            a = both + e["A"] + k["server_and_radio"] + k["valves_fans"] + k["hot_water"] + (0 if lean else EXCHANGER_W) + (0 if diesel else r.heat_w.values) + on * r.cool_w.values / 2 + lean * k["cooking"]; b = both + e["B"] + k["pumps"] + on * (r.dry_w.values + r.cool_w.values / 2) + (not lean) * k["cooking"]; A, Bh = total(a * one), total(b * one)
            hold = lambda u, n=1: (A <= half * u * n) & (Bh <= half * u * n); joined = lambda u: A + Bh <= 2 * half * u; pc = lambda x: 100 * float(np.mean(x))
            o[lab] = dict(january_kwh=float((A + Bh)[jan].mean() / 1000), worst_kwh=float((A + Bh).max() / 1000), hold_new=pc(hold(.8)[win]), hold_aged=pc(hold(.64)[win]), hold_8_packs=pc(hold(.8, 8 / B["packs"])[win]), jan_new=pc(hold(.8)[jan]), jan_aged=pc(hold(.64)[jan]), jan_new_cold=pc(hold(.72)[jan]), jan_aged_cold=pc(hold(.576)[jan]), jan_new_if_all_could_be_moved=pc(joined(.8)[jan]), jan_aged_if_even=pc(joined(.64)[jan]), jan_new_4_packs=pc(hold(.8, 4 / B["packs"])[jan]), worst_h_new_4_packs=min(lasts(a * one, half * .8 * 4 / B["packs"]), lasts(b * one, half * .8 * 4 / B["packs"])), worst_h_aged_4_packs=min(lasts(a * one, half * .64 * 4 / B["packs"]), lasts(b * one, half * .64 * 4 / B["packs"])),
                worst_h_new=min(lasts(a * one, half * .8), lasts(b * one, half * .8)), worst_h_aged=min(lasts(a * one, half * .64), lasts(b * one, half * .64)), start_charge_new=100 * (.2 + float(max(A.max(), Bh.max())) / half), start_charge_aged=100 * (.2 + float(max(A.max(), Bh.max())) / half / .8))
    return out


_h = {}
def daily(mode="now"):
    """The one table of daily use without garden and climate, system.yaml `daily`: name to kWh a day at the machine, on half A and on half B from the battery, and heat left in the rooms."""
    out = {}
    for n, x in C["daily"].items():
        v = x.get(mode, x["now"]); k = v["kwh"] if "kwh" in v else v["w"] * .024; e = k / EFF[x["bus"]]; out[n] = dict(kwh=k, A=e * x["a"], B=e * (1 - x["a"]), room=k * x["indoors"])
    return out


def house():
    if not _h:
        sys.path.insert(0, str(ROOT / "sim/moisture")); w = ROOT / "_scratch/weather"
        if not w.exists(): raise SystemExit("Missing _scratch/weather: run reports/gate-0/budget_check.py first")
        import house as H
        G = "G as F plus an exhaust damper"; _h["x"] = (H, {(s, k): H.simulate(s, plan=k, opt=G, winter_base=k == "winter") for s in H.SITES for k in ("winter", "rest", "half", "full")})
    return _h["x"]


def autonomy(packs):
    e = lambda k: sum(v["value"] for v in P[k].values()) * (1 + P["energy_common"]["loss_fraction"]["value"]); kwh = packs * B["pack_kwh"] * (1 - B["soc_floor"]) * .98
    on = [l for l in C["loads"] if l["shed"] == 0 and l["n"] != "Frost heaters"]; ess = sum(l["run"] / EFF[l["bus"]] for l in on); left = (.12 - B["soc_last"]) * .9 * packs / 2 * B["pack_kwh"] * 1000; e2 = ess_half(False)
    return dict(nominal_kwh=packs * B["pack_kwh"], usable_kwh=kwh, days_full=kwh / e("energy_full"), days_winter=kwh / e("energy_winter"), saver_hours_at_8=kwh / 8 * 24, essential_w=ess, essential_a_w=e2["A"], essential_b_w=e2["B"], hours_a_12_to_5pct=left / e2["A"], hours_b_12_to_5pct=left / e2["B"], hours_b_with_95w_frost=left / (e2["B"] + 95))


EFF = {"24 V": C["dcdc"]["eff"], "48 V": 1.0, "120 V": .93}


def ess_half(inverters=True):      # below 12% the inverters are off, and the exchanger with them
    return {h: sum(l["run"] / EFF[l["bus"]] * (.5 if l["half"] == "AB" else l["half"] == h) for l in C["loads"] if l["shed"] == 0 and l["n"] != "Frost heaters" and (inverters or l["bus"] != "120 V")) for h in "AB"}


def cable_kg(rows, ids): return sum(1.4 * 2 * r["m"] * r["mm2"] * 8.96e-3 * (int(r["n"].split("(")[1].split()[0]) if " off)" in r["n"] else 1) for r in rows if r["id"] in ids)      # copper both ways, 40% more for insulation and lugs, ASSUMED
def relay_kg():                    # wiring.yaml's parts, less the two battery cut-offs in minus: those are in the battery's own list
    import importlib.util
    spec = importlib.util.spec_from_file_location("th01_wiring", HERE / "wiring.py"); w = importlib.util.module_from_spec(spec); spec.loader.exec_module(w)
    return sum(v["kg"] for v in w.tally().values()) - 2 * w.C["parts"]["dc"]["kg"]


def weight(rows):
    m = {k: dict(v) for k, v in C["mass_kg"].items()}
    for v in m.values(): v["new"] = {"cables": lambda: cable_kg(rows, ("W04", "W06", "W15")), "solar": lambda: cable_kg(rows, ("W07A", "W07B")) + 1, "relays": relay_kg}[v["new"]]() if isinstance(v["new"], str) else v["new"]
    return dict(lines=m, now=sum(v["now"] for v in m.values()), new=sum(v["new"] for v in m.values()))


def write_weight():
    """Weight table of tables.md and results.json alone, for a change that touches no energy: the weather files are not needed."""
    m = weight(circuits(B["packs"])); t = (HERE / "tables.md").read_text(encoding="utf-8"); a = t.index("## Weight, kg"); b = t.index("\n## ", a)
    rows = ["## Weight, kg", "", "| Line | Budget | This design |", "| --- | --- | --- |"] + [f"| {k} | {v['now']} | {v['new']:.1f} |" for k, v in m["lines"].items()]
    t = t[:a] + "\n".join(rows) + "\n" + t[b:]; t = re.sub(r"- power electronics and wiring: [\d.]+ kg", f"- power electronics and wiring: {m['new']:.1f} kg", t)
    (HERE / "tables.md").write_text(t, encoding="utf-8", newline="\n"); r = json.loads((HERE / "results.json").read_text(encoding="utf-8")); r["mass"] = m
    (HERE / "results.json").write_text(json.dumps(r, indent=1, default=float), encoding="utf-8", newline="\n"); return m


def locker():
    """Does the equipment fit the place offered, and how warm does it get? Outdoor air drawn through, air 1.07 kg/m3 at 48 C."""
    L = C["locker"]; g, t = L["gap"], 2 * L["wall"]; iw, ih, idp = L["inverter"]; w1, w2 = iw + 2 * g + t, 2 * iw + 3 * g + t; h1, h2 = ih + 2 * g + t, ih + 2 * g + L["small"][1] + g + t      # h2: a row of small units under the inverters
    fits = lambda w, h: w <= L["offered"][0] and h <= L["offered"][1]
    flow = {k: L["heat_w"] / (1.07 * 1006 * k) * 1000 for k in (5, 10)}; power = {k: 2200 - (L["outdoor_c"] + k - 40) * 500 / 25 for k in (0, 5, 10, 15)}                                          # S: 2,200 W at 40 C, 1,700 at 65 C
    return dict(one_inverter_mm=(w1, h1), two_inverters_mm=(w2, h1), two_above_each_other_mm=(w1, 2 * ih + 3 * g + t), all_equipment_mm=(w2 + L["fuse_column"], h2, max(idp + 2 * 40 + t, 260)),
        one_fits=fits(w1, h1), two_fit=fits(w2, h1), two_stacked_fit=fits(w1, 2 * ih + 3 * g + t), flow_l_s=flow, inverter_w_at_rise=power)


def added_mass(packs): return (packs - 6) * (B["pack_kg"] + B["box_kg_per_pack"])


if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("--packs", type=int, default=B["packs"]); a.add_argument("--shelves", type=float, default=0.0); a.add_argument("--quick", action="store_true"); a.add_argument("--sweep", action="store_true"); a.add_argument("--weight", action="store_true"); a = a.parse_args()
    if a.weight: print(f"{write_weight()['new']:.1f} kg"); sys.exit(0)
    R = dict(packs=a.packs, added_kg=added_mass(a.packs), battery=autonomy(a.packs), strings=strings(), peaks=peaks(), faults=faults(a.packs), circuits=circuits(a.packs), limits=limits(a.packs), locker=locker(), mass=weight(circuits(a.packs)))
    T = []; row = lambda *x: T.append("| " + " | ".join(str(i) for i in x) + " |"); head = lambda *x: (row(*x), row(*["---"] * len(x)))
    T.append("## Solar strings\n"); head("String", "Controller", "W", "Coldest open voltage, with 5% tolerance", "Limit V", "Hot working V", "Short-circuit A", "Limit A", "Result")
    for n, r in R["strings"].items(): row(n, r["controller"], r["watts"], f"{r['v_cold']:.0f} / {r['v_cold_max']:.0f}", r["v_limit"], f"{r['v_hot']:.0f}", f"{r['isc']:.1f}", r["isc_limit"], "pass" if r["ok"] else "FAIL")
    T.append("\n## Loads together\n"); head("Case", "Running W", "Worst start W", "Share of the 2,200 W hot rating", "Result")
    for n, r in R["peaks"].items(): row(n, r["run_w"], r["start_w"], f"{100 * r['share_of_hot_rating']:.0f}%", ("pass, cold rating" if C["together"][n].get("cold") else "pass") if r["ok"] else "over")
    T.append("\n## Wires\n"); head("No.", "Circuit", "V", "Design A", "Wire", "Wire carries A", "Fuse or breaker A", "Length one way m", "Drop %", "Protection", "Result")
    for r in R["circuits"]: row(r["id"], r["n"], r["v"], f"{r['amps']:.1f}", r["wire"], r["ampacity"], r["fuse"], r["m"], f"{r['drop_pct']:.1f}", r["dev"], "pass" if r["ok"] else "FAIL")
    T.append("\n## Battery short circuit, kA\n"); head("One pack's resistance", "At one pack, from its half", "At one half's bus", "If the halves were joined", "A from each pack: bus short", "converter short", "far end of a lamp cable")
    for n, r in R["faults"].items(): row(n, *(f"{v:.1f}" if k.endswith("ka") else f"{v:.0f}" for k, v in r.items()))
    T.append("\n## Battery\n"); [T.append(f"- {k}: {v:.1f}") for k, v in R["battery"].items()]; T.append(f"- power electronics and wiring: {R['mass']['new']:.1f} kg against {R['mass']['now']} kg budgeted; this size adds {R['added_kg']:.0f} kg of battery")
    T.append("\n## Settings and shared limits\n"); l = R["limits"]; [T.append(f"- {n}: {x['sum_a']} A, {'pass' if x['ok'] else 'FAIL'}") for n, x in l["shore"].items()]; [T.append(f"- charge per pack, {n}: {x:.0f} A") for n, x in l["charge_per_pack"].items()]; [T.append(f"- charge into the floor battery's half {n}: {x:.0f} A of {B['charge_floor']}") for n, x in l["charge_per_half"].items()]; T.append(f"- one battery half lost, one inverter off: {l['one_half_lost']['main_a']:.0f} A, with 25% {l['one_half_lost']['need_a']:.0f} A on a 150 A fuse; both inverters would be {l['one_half_lost']['both_inverters_a']:.0f} A")
    T.append("\n## Locker\n"); [T.append(f"- {k}: {v}") for k, v in R["locker"].items()]
    T.append("\n## Weight, kg\n"); head("Line", "Budget", "This design"); [row(k, v["now"], f"{v['new']:.1f}") for k, v in R["mass"]["lines"].items()]
    if not a.quick:
        R["saver"] = {}
        for lv, name in (("saver", "Energy saver mode"), ("strict", "Strict saver: no hot shower, no drying or cooling machine, little internet")):
            S72 = R["saver"][lv] = saver(lv); T.append(f"\n## 72 hours without sun, from full. {name}\n\nBase load {S72['base_kwh_day']:.1f} kWh/day before the climate machines and frost.\n"); head("City", "Heat from", "Average January kWh in 72 h", "Worst", "November to March, each half alone: new", "aged to 80%", "eight packs", "January: new", "January: aged", "January: new, 10% lost to cold", "January: aged, 10% lost to cold", "Worst hours new", "Worst hours aged")
            for s, o in S72.items():
                if isinstance(o, dict): [row(s, lab, f"{x['january_kwh']:.0f}", f"{x['worst_kwh']:.0f}", *(f"{x[q]:.0f}%" for q in ("hold_new", "hold_aged", "hold_8_packs", "jan_new", "jan_aged", "jan_new_cold", "jan_aged_cold")), f"{x['worst_h_new']:.0f}", f"{x['worst_h_aged']:.0f}") for lab, x in o.items()]
        cases = [(a.packs, a.shelves)] + ([(FLOOR, 0), (5, 0), (8, 0)] if a.sweep else []); R["energy"] = {}
        T.append("\n## Three years of weather\n"); head("Battery / extra shelves", "Added kg, shelves not counted", "City", "Months full, half, rest, winter", "Solar / load kWh/day", "Crop light delivered, % of full growing", "Lamp hours cut", "Outside power kWh/year (days)", "Solar thrown away kWh/day")
        for p, sh in cases:
            E = R["energy"][f"{p:g}/{sh:g}"] = energy(p, 0, sh)
            for s, e in E.items(): row(f"{p * B['pack_kwh']:.1f} kWh / {sh:g} m2", f"{added_mass(p):.0f}" if p != FLOOR else "another battery", s, ", ".join(str(x) for x in e["level"].values()), f"{e['solar_kwh_day']:.1f} / {e['load_kwh_day']:.1f}", f"{e['light_pct']:.0f}%", f"{e['lamp_cut_pct']:.1f}%", f"{e['outside_kwh_year']:.0f} ({e['outside_days_year']:.0f})", f"{e['spill_kwh_day']:.1f}")
        base = (a.packs, 0, a.shelves)
        for name, kw in (("link of 380 W between the halves", dict(link_w=380.)),):
            E = R["energy"][name] = energy(*base, **kw)
            for s, e in E.items(): row(name, "-", s, ", ".join(str(x) for x in e["level"].values()), f"{e['solar_kwh_day']:.1f} / {e['load_kwh_day']:.1f}", f"{e['light_pct']:.0f}%", f"{e['lamp_cut_pct']:.1f}%", f"{e['outside_kwh_year']:.0f} ({e['outside_days_year']:.0f})", f"{e['spill_kwh_day']:.1f}")
    text = "\n".join(T); print(text)
    if a.packs == 6 and a.sweep: (HERE / "tables.md").write_text("<!-- written by size.py --sweep, do not edit -->\n# Result tables\n\n" + text + "\n", encoding="utf-8"); json.dump(R, open(HERE / "results.json", "w"), indent=1, default=float)
    bad = [n for n, r in R["strings"].items() if not r["ok"]] + [r["id"] for r in R["circuits"] if not r["ok"]] + [n for n, x in R["limits"]["shore"].items() if not x["ok"]] + ([] if R["limits"]["charge_ok"] else ["charging current"]) + ([] if R["limits"]["one_half_lost"]["ok"] else ["one half lost"])
    if bad: print("\nFAILED:", ", ".join(bad)); sys.exit(1)
