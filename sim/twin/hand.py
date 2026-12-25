# SPDX-License-Identifier: GPL-3.0-or-later
"""Hand sums beside the twin: one line of arithmetic each, from the shared numbers and the weather. Some lean on the run or on the same inputs and so prove little; their text says so. Writes hand.csv. Anything more than 25% apart must be explained in the report.    python sim/twin/hand.py"""
from math import exp
from pathlib import Path
import pandas as pd
import physics as X
H, I = X.H, X.S.I; HERE = Path(__file__).resolve().parent; P = H.P
R = pd.read_csv(HERE / "results.csv").set_index(["group", "case", "trailer"]); got = lambda g, c, k, t="gooseneck-short": float(R.loc[(g, c, t), k])
E = {k: v["value"] for k, v in P["energy_full"].items()}; W = {k: v["value"] for k, v in P["water"].items()}; loss = 1.09; UA = 35.1      # W/K, short gooseneck
def day(site, a, b): d = H.weather(site); return d[(d.day >= a) & (d.day <= b)]
def sun(d, roof=6, ground=0): n = d.day.nunique(); return H.val("power", "solar_efficiency") * .43 * (roof * d.flat.sum() + ground * d.tilt50.sum()) / 1000 / n
AIR = 15 * 1.2 * (1 - .75 / 2) + H.val("air", "leakage") * 29 * 1.2 / 3.6      # W/K of fresh air with heat recovery in one of two fans, and leaks
F = pd.read_csv(HERE / "fixes.csv", low_memory=False); fx = lambda p, c, f, k: float(F[(F.problem == p) & (F.case == c) & (F.fix == f)][k].iloc[0])
rows = []
def line(what, hand, twin, unit, how, zero=0.0): rows.append(dict(what=what, hand=round(hand, 2), twin=round(twin, 2), unit=unit, apart_pct=round(100 * ((twin - zero) / (hand - zero) - 1)), how=how))

week = "plain weekday, Atlanta 15 to 17 April"; d = day("Atlanta", "2024-04-15", "2024-04-17")
Y = pd.read_csv(HERE / "year.csv").set_index(["set", "garden", "power", "city"]); line("Full crops, a post for the garden first, Atlanta: electricity a day", sum(E.values()) * loss, float(Y.loc[("year", "full crops", "six roof panels, nothing saved", "Atlanta"), "use_kwh_day"]), "kWh", "all lines of energy_full, 9% losses")
line("Weekday: sun caught a day", sun(d), got("weekday", week, "sun_used_kwh_day") + got("weekday", week, "sun_wasted_kwh_day"), "kWh", "6 panels of 430 W lying flat, weather file")
line("Weekday: water a day", W["shower"] + W["sinks"] + W["drinking"] + W["toilet"] + W["cleaning"] + W["plants_net"], 184 / fx("water", "one filling in Atlanta in April, dirty water emptied", "none", "days_of_water"), "L", "lines of water; run at a post, 5 s steps. Without outside power showers are skipped and it is 43 L")
line("Weekday: carbon dioxide in the rooms", 420 + 2 * 5000 / (15 + 1.9), got("weekday", week, "rooms_co2_ppm"), "ppm", "two people, 5 mL/s each, 15 L/s and leaks; same inputs, so it checks bookkeeping only")
c = day("Minneapolis", "2023-01-28", "2023-02-03").temp_air.mean(); need = (UA + AIR) * (19 - c) - 130 - 150; cop = .40 * 318 / (45 - c + 8); a = need / cop * loss + 46 + 42 + 73 + 20; first = (.95 - .25) * 15000 * .98 / a; rest = (.25 - .05) * 15000 * .98 / 130
line("Coldest week, snow: hours until half A is flat", first + rest, float(str(R.loc[("coldest", "coldest week, snow stays on the panels, people stay", "gooseneck-short"), "broken_control_rules"]).split("cut off after ")[1].split(" h")[0]), "h", f"room unit gives {need:.0f} W at {cop:.2f} W per W until 25%, then 130 W to 5%")
line("3 a.m., everything dead: rooms at 7 a.m.", 18, got("3am", "all seven fails at 3 a.m., Minneapolis, -19 C", "room_at_7_c"), "C", "the room unit's own thermostat keeps 18. Circular: both read the same setting; compared as warmer than outdoors", zero=-19.0)
line("Six at dinner: carbon dioxide", 420 + 6 * 5000 / (30 + 1.9), got("dinner", "six at dinner, 22 C and wet", "rooms_co2_ppm"), "ppm", "six people, both fans at full 30 L/s from 1,000 ppm on")
to = day("Phoenix", "2023-07-15", "2023-07-21").temp_air.mean(); hot = ((UA + AIR) * (to - 27) + 150) * 24 / 1000 + 2.5; cop = .45 * 278 / (to + 11 + 273 - 278)
line("Heat wave: room unit a day", hot / cop, fx("heat", "heat wave, nobody home", "post", "room_unit_kwh_day"), "kWh", f"run at a post; {hot:.0f} kWh of heat a day, 2.5 of it sun past the screens, {cop:.1f} W per W")
q = day("Atlanta", "2024-12-15", "2024-12-15"); to = q.temp_air[(q.hour >= 13) & (q.hour < 18)].mean(); s = pd.read_csv(HERE / "series/move_300_km_one_charging_stop_set-up_in_the_dark_at_6_C_gooseneck-short.csv"); t0 = float(s.t_room.iloc[12]); tau = 3.5e6 / (UA + 3 * H.val("air", "leakage") * 29 * 1.2 / 3.6) / 3600
line("300 km: rooms on arrival", to + (t0 - to) * exp(-4.85 / tau), got("move", "300 km, one charging stop, set-up in the dark at 6 C", "room_on_arrival_c"), "C", f"cools from {t0:.1f} (from the run) towards {to:.1f} with a time constant of {tau:.0f} h; compared as warmer than outdoors", zero=to)
wo = day("Atlanta", "2024-05-09", "2024-05-09"); wo = wo.wo[wo.hour.between(18, 21)].mean(); store = 29 * 1.2 * I["rooms"]["moisture_store"]; ws = H.wrh(24.5, 1.0, 98000.0); too = (got("vt10", "two showers, then dinner, 22 C and rain", "rh_peak_pct") / 100 - .60) * ws * store; dry = .6 + .1 - .11 - (15 * .75 + 1.9) * 1.2e-3 * (wo - .66 * ws) * 3600
line("VT-10, warm rain: minutes until 60%", 60 * too / dry, got("vt10", "two showers, then dinner, 22 C and rain", "minutes_to_60"), "min", f"{too:.2f} kg too much in air and furniture, dried at {dry:.2f} kg/h after people and damp fresh air; peak and coil rate read from the run")
line("VT-12: days on one filling", (190 - 6) / 64.5, got("vt12", "14 days, normal use, tanks never touched", "days_of_water"), "days", "190 L aboard, 6 L cannot be pumped, 64.5 L a day")
line("VT-12: days on 12 L a day", (190 - 12) / (12 + W["plants_net"]), got("vt12", "14 days, 12 L a day for both together, dirty water emptied", "days_of_water"), "days", "keeping the reserve of 12 L, and 2.5 L a day for the garden")
gain = 130 + 250 + 650 * .9 + 700; line("VT-23, clear 15 C day: rooms at midday", 15 + gain / (UA + 80 * 1.2 + AIR), got("vt23", "SYS-016: clear 15 C day at 33 degrees north", "room_high_c"), "C", f"{gain:.0f} W from people, loads, lamps and shaded sun against open windows of 80 L/s, steady: walls and furniture store some of it, so the twin stays cooler; compared as warmer than outdoors", zero=15.0)
pd.DataFrame(rows).to_csv(HERE / "hand.csv", index=False)
if __name__ == "__main__": pd.set_option("display.width", 250, "display.max_colwidth", 110); print(pd.DataFrame(rows).to_string())
