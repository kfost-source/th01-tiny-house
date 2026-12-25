# SPDX-License-Identifier: GPL-3.0-or-later
"""Hold the two sides of a connection against each other, and print the running list of mismatches.   python interfaces/check.py [--write]

The list, with owner, status and decision, is interfaces/mismatches.yaml. For the mismatches that can be worked out, the designs' own files are read as well:
"still there", "gone", or "cannot tell" when a row of the load list was renamed or split: then correct ROWS below.
It never fails when a design is corrected. A mismatch marked closed that the numbers still show is reported as CHECK BY HAND: the numbers do not see
every kind of fix, such as a second converter or a relay that makes one load wait.
Values that exist only as text in a report are typed below, with their source. --write renews interfaces/status.md.
"""
import collections, csv, json, sys
from pathlib import Path
import yaml
ROOT = Path(__file__).resolve().parent.parent
load = lambda p: yaml.safe_load((ROOT / p).read_text(encoding="utf-8"))
E, W = load("electronics/power/system.yaml"), json.loads((ROOT / "sim/water/results.json").read_text(encoding="utf-8"))
P = load("params/th01.yaml")
D = {(r["case"], r["result"]): float(r["value"]) for r in csv.DictReader(open(ROOT / "sim/interfaces/dosing_cases.csv", encoding="utf-8"))}
L = {l["n"]: l for l in E["loads"]}
ROWS = dict(valve="Two main valves and hot valve", drink="Drinking-water pump", nutrient="Garden pumps", heater="Water heater")   # which row of the electrical load list carries what
FEED_CUT = False              # True once a level switch in the waste tank cuts the garden feed pump, the fix proposed for M-05
TEXT = dict(
    heater_w=1440,            # reports/gate-1/water-system.md, hot water table, SOURCED
    unit_max_w=1100,          # reports/gate-1/climate-units.md, "up to about 1,100 W", SOURCED
    uv_pair_w=28,             # reports/gate-1/water-system.md, two lamps of up to 14 W, SOURCED
    flush_pump_w=157,         # 11.4 L/min at 2.07 bar and 25% efficiency, CALCULATED here; the pump is still to be chosen, ASSUMED
    dosing_supply_w=338,      # dosing machine requirement ELE-04, v3_requirements.csv, SOURCED
    feed_tank_l=25,           # reports/gate-1/water-system.md, DEC-023
    rinse_l_day=1.0,          # sim/moisture/house.py, dosing rinse in the waste sum, ASSUMED
    clean_l=40, clean_days=30,               # dosing machine's cleaning, 10 L soak and four rinses, watered down on the way out; hand sum from its code, CALCULATED
    garden_l_day=20)          # interfaces/ICD-01-dosing-machine.md


def figures():
    """The numbers behind the list. A figure whose row is missing from the load list becomes None."""
    try: return _figures()
    except KeyError as e: print("load list changed, row still to be found:", e, file=sys.stderr); return collections.defaultdict(lambda: None)


def _figures():
    pump = W["network"]["kitchen, pipes x2"]["pump_w"]; inv = E["inverter"]; dc = E["dcdc"]["w"]; f = {}
    room, sock, kit, gard, dry = (L[n]["run"] for n in ("Room mini-split", "Room sockets", "Kitchen sockets and hood", "Garden mini-split", "Dehumidifier"))
    f["half A with the water design's heater, W"] = room + sock + TEXT["heater_w"]
    f["one inverter, with the climate unit at its most, W"] = TEXT["unit_max_w"] + L[ROWS["heater"]]["run"] + sock + kit
    f["reheat with the electrical design's heater, min"] = [round(W["hot"][k]["reheat_min"] * TEXT["heater_w"] / L[ROWS["heater"]]["run"]) for k in ("tank_in_warm_room", "just_filled")]
    f["drinking pump, its lamps and flush pump together, W"] = round(pump + TEXT["uv_pair_w"] + TEXT["flush_pump_w"])
    f["peaks listed on 24 V supply B, W"] = sum(l["peak"] for l in L.values() if l["bus"] == "24 V" and l["half"] == "B")
    f["left on 24 V supply B beside the dosing machine's own request, W"] = dc - TEXT["dosing_supply_w"]
    f["dosing water to the waste tank, L/day"] = round(D["crop kits connected", "to the drain"] / D["crop kits connected", "sent to the garden"] * TEXT["garden_l_day"] + TEXT["clean_l"] / TEXT["clean_days"], 1)
    for size in ("20 L", "29 L"):
        lost = [v for (c, r), v in D.items() if c == size + " delivery" and "power is lost" in r]; f[f"one lost batch for a {size} delivery, to the drain, L"] = [round(min(lost)), round(max(lost))]
    f["room left in the waste tank at its 95% stop, L"] = round(.05 * P["water"]["tank_waste"]["value"], 1)
    f["sent to the garden without level sensors, L/day"] = round(D["no crop kits", "sent to the garden"])
    f["hours for the coils to fill the feed tank"] = round(TEXT["feed_tank_l"] / P["water"]["vapor_recovered"]["value"] * 24)
    f["fan power behind the daily budget, W"] = round(P["energy_full"]["fans"]["value"] / 24 * 1000)
    return f


def status(f):
    """True = still there, False = gone, None = cannot tell."""
    row = lambda role: L[ROWS[role]]; kits = lambda: next((v for (c, r), v in D.items() if c == "TH-01 sensors" and r == "sent to the garden"), f["sent to the garden without level sensors, L/day"])
    lost = lambda: D["20 L delivery", "to the drain when the feed pump is off as well"] if FEED_CUT else f["one lost batch for a 20 L delivery, to the drain, L"][1]
    tests = {"M-04": lambda: kits() > TEXT["garden_l_day"] * 1.2,                        # add a case "TH-01 sensors" to dosing_cases.cpp once they are designed
             "M-05": lambda: lost() > f["room left in the waste tank at its 95% stop, L"],
             "M-06": lambda: row("drink")["half"] not in (row("valve")["half"], "AB"),
             "M-07": lambda: any(row(x)["shed"] in (1, 2, 3) for x in ("drink", "nutrient")),
             "M-08": lambda: f["peaks listed on 24 V supply B, W"] > E["dcdc"]["w"],
             "M-09": lambda: row("heater")["run"] != TEXT["heater_w"],
             "M-12": lambda: f["dosing water to the waste tank, L/day"] > TEXT["rinse_l_day"],
             "M-14": lambda: f["one inverter, with the climate unit at its most, W"] > E["inverter"]["w40"]}
    out = {}
    for n, t in tests.items():
        try: out[n] = t()
        except (KeyError, TypeError): out[n] = None
    return out


def table():
    """One row for each mismatch: number, title, owner, status, what the files show, decision, proof."""
    found = status(figures()); rows = []
    for n, m in load("interfaces/mismatches.yaml").items():
        files = {True: "still there", False: "gone", None: "cannot tell"}[found[n]] if n in found else "not calculable"
        if m["status"] == "closed" and found.get(n): files = "CHECK BY HAND: numbers still show it"
        rows.append((n, m["title"] + (" (safety)" if m["safety"] else ""), ", ".join(m["owner"]), m["status"], files, m["decision"] or "", ", ".join(m["proof"]), ", ".join(m.get("fmea", [])) or "no row"))
    return sorted(rows, key=lambda r: ("(safety)" not in r[1], r[0]))


if __name__ == "__main__":
    for k, v in figures().items(): print(f"{k}: {v}")
    R = table(); count = {s: sum(r[3] == s for r in R) for s in ("open", "answered", "decided", "closed")}
    print(); [print(f"{r[0]} {r[3]:8}{r[4]:34}{r[1]}  [{r[2]}]" + (f"  {r[5]}" if r[5] else "")) for r in R]; print(count)
    if "--write" in sys.argv:
        head = "| No. | Mismatch | Owner | Status | In the design files | Decision | Proof | Failure analysis |\n| --- | --- | --- | --- | --- | --- | --- | --- |\n"
        text = f"# Status of the mismatches\n\nMade by `python interfaces/check.py --write` from `mismatches.yaml`; do not edit. {count['open']} open, {count['answered']} answered, {count['decided']} decided, {count['closed']} closed. Rows FM-... are in [safety/fmea.csv](../safety/fmea.csv), explained in [the failure analysis](../reports/gate-3/failure-analysis.md). *Answered*: the owner has an answer on paper, still to be pushed and verified. *Decided*: chosen, but the design files do not show it yet.\n\n" + head
        (ROOT / "interfaces/status.md").write_text(text + "".join("| " + " | ".join(r) + " |\n" for r in R), encoding="utf-8")
