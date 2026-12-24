# SPDX-License-Identifier: GPL-3.0-or-later
"""Hold the two sides of a connection against each other.   python interfaces/check.py

Reads each design's own files and prints one line for each mismatch in interfaces/mismatches.md that can be worked out: OPEN or CLOSED.
It never fails when a design is corrected; the line then turns to CLOSED. Values that exist only as text in a report are typed below, with their source.
"""
import csv, json
from pathlib import Path
import yaml
ROOT = Path(__file__).resolve().parent.parent
load = lambda p: yaml.safe_load((ROOT / p).read_text(encoding="utf-8"))
E, W = load("electronics/power/system.yaml"), json.loads((ROOT / "sim/water/results.json").read_text(encoding="utf-8"))
P = load("params/th01.yaml")
D = {(r["case"], r["result"]): float(r["value"]) for r in csv.DictReader(open(ROOT / "sim/interfaces/dosing_cases.csv", encoding="utf-8"))}
L = {l["n"]: l for l in E["loads"]}
TEXT = dict(
    heater_w=1440,            # reports/gate-1/water-system.md, hot water table, SOURCED
    unit_max_w=1100,          # reports/gate-1/climate-units.md, "up to about 1,100 W", SOURCED
    uv_pair_w=28,             # reports/gate-1/water-system.md, two lamps of up to 14 W, SOURCED
    flush_pump_w=157,         # 11.4 L/min at 2.07 bar and 25% efficiency, CALCULATED here; the pump is not chosen, ASSUMED
    dosing_supply_w=338,      # dosing machine requirement ELE-04, v3_requirements.csv, SOURCED
    waste_tank_l=100, feed_tank_l=25,        # reports/gate-1/water-system.md, DEC-023
    rinse_l_day=1.0,          # sim/moisture/house.py, dosing rinse in the waste sum, ASSUMED
    clean_l=40, clean_days=30,               # dosing machine's cleaning, 10 L soak and four rinses, watered down on the way out; hand sum from its code, CALCULATED
    garden_l_day=20)          # interfaces/ICD-01-dosing-machine.md


def figures():
    pump = W["network"]["kitchen, pipes x2"]["pump_w"]; inv = E["inverter"]; dc = E["dcdc"]["w"]; f = {}
    room, sock, kit, gard, dry = (L[n]["run"] for n in ("Room mini-split", "Room sockets", "Kitchen sockets and hood", "Garden mini-split", "Dehumidifier"))
    f["half A with the water design's heater, W"] = room + sock + TEXT["heater_w"]
    f["one inverter, with the climate unit at its most, W"] = TEXT["unit_max_w"] + L["Water heater"]["run"] + sock + kit
    f["reheat with the electrical design's heater, min"] = [round(W["hot"][k]["reheat_min"] * TEXT["heater_w"] / L["Water heater"]["run"]) for k in ("tank_in_warm_room", "just_filled")]
    f["drinking pump, its lamps and flush pump together, W"] = round(pump + TEXT["uv_pair_w"] + TEXT["flush_pump_w"])
    f["peaks listed on 24 V supply B, W"] = sum(L[n]["peak"] for n in ("Dosing machine", "Garden and water pumps", "Refrigerator"))
    f["left on 24 V supply B beside the dosing machine's own request, W"] = dc - TEXT["dosing_supply_w"]
    f["dosing water to the waste tank, L/day"] = round(D["crop kits connected", "to the drain"] / D["crop kits connected", "sent to the garden"] * TEXT["garden_l_day"] + TEXT["clean_l"] / TEXT["clean_days"], 1)
    for size in ("20 L", "29 L"):
        lost = [v for (c, r), v in D.items() if c == size + " delivery" and "power is lost" in r]; f[f"one lost batch for a {size} delivery, to the drain, L"] = [round(min(lost)), round(max(lost))]
    f["room left in the waste tank at its 95% stop, L"] = round(.05 * TEXT["waste_tank_l"], 1)
    f["sent to the garden without level sensors, L/day"] = round(D["no crop kits", "sent to the garden"])
    f["hours for the coils to fill the feed tank"] = round(TEXT["feed_tank_l"] / P["water"]["vapor_recovered"]["value"] * 24)
    f["fan power behind the daily budget, W"] = round(P["energy_full"]["fans"]["value"] / 24 * 1000)
    return f


def status(f):
    inv = E["inverter"]; valve = L["Essential: water shutoff valve"]["half"]; pumps = L["Garden and water pumps"] if "Garden and water pumps" in L else None
    s = {}
    s["M-04", "no level sensors: garden overfilled"] = f["sent to the garden without level sensors, L/day"] > TEXT["garden_l_day"] * 1.2
    s["M-05", "a lost batch does not fit above the 95% stop"] = f["one lost batch for a 20 L delivery, to the drain, L"][1] > f["room left in the waste tank at its 95% stop, L"]
    s["M-06", "drinking pump and main valve on different halves"] = bool(pumps) and pumps["half"] != valve
    s["M-07", "drinking pump and nutrient pumps shed early"] = bool(pumps) and pumps["shed"] in (1, 2, 3)
    s["M-08", "24 V supply B smaller than its listed peaks"] = f["peaks listed on 24 V supply B, W"] > E["dcdc"]["w"]
    s["M-09", "water heater power differs"] = L["Water heater"]["run"] != TEXT["heater_w"]
    s["M-14", "one inverter over its limit with the climate unit at its most"] = f["one inverter, with the climate unit at its most, W"] > inv["w40"]
    s["M-12", "dosing water in the waste sum too small"] = f["dosing water to the waste tank, L/day"] > TEXT["rinse_l_day"]
    return s


if __name__ == "__main__":
    f = figures()
    for k, v in f.items(): print(f"{k}: {v}")
    for (n, t), o in status(f).items(): print(f"{n} {'OPEN  ' if o else 'CLOSED'} {t}")
