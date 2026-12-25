# SPDX-License-Identifier: GPL-3.0-or-later
"""Peroxide for tank and pipes after a frost drain: how much, how much gas, how much is left, and how long it takes.  python water/plumbing/disinfect.py   writes disinfect.json"""
import json
from pathlib import Path
import empties as C
HERE = Path(__file__).parent; D = C.load()
TANK = float(D["water_tanks"]["drinking"]["litres"]); STRENGTH = 30.0                       # L; g of peroxide per L of 3% solution (3% by weight, density taken as 1)
DOSE = 300.0                                        # mg/L at the start, so that 150 are still there after 24 h if half is used up. Half is ASSUMED; the test strip decides
HOSE = 15.0                                         # L/min from a campsite tap, ASSUMED
DAY1 = {"acid locked away, rinse water ready": 2, "two hand valves shut, filter out, bowl back": 4, "gloves and goggles, pour, start the hose": 3, "RINSE ALL, each tap, toilet, strips": 8, "water breaker off": 1}      # minutes of hands, all ASSUMED
DAY2 = {"breaker on, strips": 2, "drain, 20 L in to rinse, drain again": 7, "new filter, start the hose": 3, "RINSE ALL, each tap, toilet, strips": 8, "vent and start the heater, garden valve, acid back": 5, "sample": 2}


def pipes_l():
    s = C.empties(D)[1]; return {k: round(s[k]["litres"] + (s[k]["pushed_out_by_vessel"] if k == "pump" else 0), 2) for k in ("suction", "pump", "cold", "coil", "hot")}


def main():
    p = pipes_l(); left = C.load()["held_after_drain_l"]; rinse = 20.0; once = DOSE * left / (left + rinse); r = dict(pipes_kept_full_l=p, pipes_kept_full_kg=round(sum(p.values()), 1),
        peroxide_3_percent_l=round(TANK * DOSE / 1000 / STRENGTH, 2), oxygen_l_per_l=round(DOSE / 1000 / 34 / 2 * 24, 3), oxygen_in_the_heater_l=round(DOSE / 1000 / 34 / 2 * 24 * 15, 1),
        left_mg_l=dict(without_rinse=round(DOSE * left / (left + TANK), 1), with_one_rinse_of_20_l=round(once * left / (left + TANK), 2)), water_l=dict(dosed=TANK, rinse=rinse, fresh=TANK, flushed=round(2 * 2 * sum(p.values()))),
        hands_min=dict(day_1=sum(DAY1.values()), day_2=sum(DAY2.values())), hose_runs_min_each=round(TANK / HOSE), tested_product_mg_l={f"{v} L": round(500 * STRENGTH / v) for v in (20, 25, 50, 100)})
    (HERE / "disinfect.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8"); print(json.dumps(r, indent=1)); return r


if __name__ == "__main__": main()
