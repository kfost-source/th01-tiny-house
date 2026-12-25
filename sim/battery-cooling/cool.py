# SPDX-License-Identifier: GPL-3.0-or-later
"""How warm does the battery box get, and what keeps it cool? One temperature for all six packs, 5 minute steps.
  python sim/battery-cooling/cool.py [folder with the NASA POWER files]     writes results.csv
SIMULATED from ASSUMED inputs in inputs.yaml. Nothing is measured."""
import sys
from pathlib import Path
import numpy as np, pandas as pd, yaml
HERE = Path(__file__).parent; ROOT = HERE.parents[1]
I = yaml.safe_load((HERE / "inputs.yaml").read_text(encoding="utf-8")); DT = 300.0


def weather(city, folder):
    d = pd.read_csv(Path(folder) / f"{city}.csv.gz", index_col=0, parse_dates=True); return d.temp_air.values, d.ghi.values, d.index


def loop_w_k(packs=6):
    l = I["loop"] | (I["four_packs"] if packs == 4 else {}); return 1 / sum(1 / l[k] for k in ("coil_room_w_k", "flow_w_k", "plate_box_w_k", "packs_air_w_k"))


def floor_loop_w_k(packs=6, fans=False, gap=None):
    """Loop with tubes under the floor too. Upper and lower packs apart; counts for the middle of the hotter, upper ones. Heat shared equally."""
    c = I["cold_floor"]; f = 1 if packs == 6 else 2 / 3; h1, h2 = (c["face_w_m2k"], c["wall_w_m2k"]) if fans else (I["still_air_w_m2k"],) * 2
    side = f / 2 / (1 / (h1 * c["end_m2"][0]) + 1 / (h2 * c["end_m2"][1])); h = gap or c["gap_w_m2k"]; m = (h / 138 / .001) ** .5 * c["tube_pitch_m"] / 2; touch = f * c["floor_m2"] * h; up_k = f * c["pack_up_w_k"]
    down = 1 / (1 / (touch * np.tanh(m) / m) + 1 / (2 * up_k)); link = 1 / (1 / touch + 1 / up_k)      # floor sheet as a fin between tubes, then half a pack; between the middles of the packs a gap and two halves
    up, _ = np.linalg.solve([[side + link, -link], [-link, side + down + link]], [.5, .5]); return 1 / (up + 1 / I["loop"]["coil_room_w_k"] + 1 / I["loop"]["flow_w_k"])


def pack_heat(charge_w, load_w, mohm, packs=6):
    """Own use plus current squared times resistance; the packs share the net current."""
    amps = (charge_w - load_w) / I["packs"]["half_v"] / packs; return (I["four_packs"] if packs == 4 else I["packs"])["own_w"] + I["extra_w"] + packs * amps ** 2 * mohm / 1000


def run(t_out, sun, way="none", add_k=None, ua=None, mohm=None, stop=None, room=None, t0=None, heat=None, loop_ua=None, dead_from=None, load=850.0, winter=False, packs=6, fans_w=None):
    """t_out, sun: hourly. Charge: what 5.6 kW of panels give at 78%, as long as the packs still need the day's load."""
    b = I["box"] | (I["four_packs"] if packs == 4 else {}); add_k = I["under_house_k"] if add_k is None else add_k; ua = b["ua_out_w_k"] if ua is None else ua; mohm = mohm or I["packs"]["mohm"]; opens, closes = stop or (I["stop"]["opens_c"], I["stop"]["closes_c"])
    room = I["loop"]["room_c"] if room is None else room; room = np.broadcast_to(np.asarray(room, float), (len(t_out),)); C = (heat or b["heat_kj_k"]) * 1e3; ul = loop_ua or loop_w_k(packs); T = float(np.mean(t_out[:24]) + add_k) if t0 is None else t0
    n = int(3600 / DT); on = False; blocked = False; soc = .8; E = 5.12 * packs * 3.6e6; fans_w = I["loop"]["inside_fans_w"] if fans_w is None else fans_w; loop_p = I["loop"]["power_w"] - I["loop"]["inside_fans_w"] + fans_w; melt = 0.0; W = I["wax"]; wkg = W["kg"]; out = []; q_cool = 0.0
    for h in range(len(t_out)):
        to = t_out[h] + add_k; pv = min(4500.0, sun[h] * 6.02 * .78); acc = np.zeros(4)
        alive = dead_from is None or h < dead_from
        for _ in range(n):
            if T >= opens: blocked = True
            elif T <= closes: blocked = False
            ch = 0.0 if blocked else min(pv, load + max(0.0, (1 - soc) * E / DT)); soc = min(1.0, max(.1, soc + (ch - load) * DT / E)); q = pack_heat(ch, load if soc > .1 else 0.0, mohm, packs); p = cool = 0.0
            if way == "loop" and alive:
                on = T > I["loop"]["off_c"] if on else T >= I["loop"]["on_c"]; on = on and T > room[h] + 1
                if on: cool = ul * (T - room[h]) - fans_w; p = loop_p
            elif way == "night" and alive:
                a = I["night_air"]
                if T > to + a["margin_k"] and T > 25: cool = 1.15 * a["l_s"] * a["effect"] * (T - to) - fans_w; p = a["power_w"]
            elif way == "cooler" and alive:
                a = I["small_cooler"]; on = T > a["off_c"] if on else T >= a["on_c"]; p = a["fan_w"] if T > 30 else 0; cool = -p
                if on: cool = a["w_at_35"] * (1 - a["loss_per_k"] * max(0.0, to - T)); p = a["power_w"]
            elif way == "peltier" and alive:
                a = I["peltier"]; on = T > a["off_c"] if on else T >= a["on_c"]
                if on: cool = max(0.0, a["w_at_0"] - a["loss_per_k"] * (to - T)); p = a["power_w"]
            elif way == "wax":
                f = W["w_k"] * (T - W["melts_c"]) * DT; m = min(max(melt + f, 0.0), wkg * W["kj_kg"] * 1e3); cool = (m - melt) / DT; melt = m
            if winter:                                                                                      # box held at 10 C: by the loop from warm rooms, the rest by the electric warmer
                w = I["winter"]
                if way == "loop" and T < w["loop_below_c"] and to < 10: cool = -ul * (w["room_c"] - T) - fans_w; p = loop_p
                if T < w["hold_c"]: cool -= w["warmer_w"]; p += w["warmer_w"]
            T += (q + ua * (to - T) + b["ua_floor_w_k"] * (room[h] - T) - cool) * DT / C; acc += (T, cool, p, blocked)
        out.append((*(acc / n), soc, to))
    return pd.DataFrame(out, columns=["t", "cool_w", "power_w", "blocked", "soc", "to"])


def say(r):
    return dict(peak_c=r.t.max(), over_40_h=int((r.t > 40).sum()), over_45_h=int((r.t > 45).sum()), blocked_h=round(r.blocked.sum(), 1), removed_w_mean=r.cool_w.mean(), removed_w_peak_day=r.cool_w.rolling(24).mean().max(), power_w_mean=r.power_w.mean(), kwh_day_most=r.power_w.rolling(24).sum().max() / 1000)


WAYS = {"nothing": "none", "night air in a jacket": "night", "20 kg of wax": "wax", "loop to the rooms": "loop", "small compressor cooler": "cooler", "Peltier cooler": "peltier"}


def one(job):
    group, name, city, a, b, plus, trim, k = job; t, s, ix = weather(city, FOLDER); r = run(t[a:b] + plus, s[a:b], **k)
    if group.startswith("winter"): m = ix[a:b].month == 1; return dict(group=group, case=name, peak_c=r.t.max(), lowest_c=r.t.min(), kwh_year=r.power_w.sum() / 3000, kwh_day_january=r.power_w[m].sum() / 93000)
    if group.startswith("hours until"): x = r.blocked.values[trim:]; return dict(group=group, case=name, hours=int(np.argmax(x > 0 if k.get("dead_from") else x < .5)))
    return dict(group=group, case=name, **say(r.iloc[trim:]))


FOLDER = sys.argv[1] if len(sys.argv) > 1 and __name__ == "__main__" else ROOT / "data/weather"
if __name__ == "__main__":
    from multiprocessing import Pool
    ix = weather("Phoenix", FOLDER)[2]; a = ix.get_loc(pd.Timestamp("2023-07-05 07:00", tz="UTC")); b = a + 24 * 17; hot = I["hot_day_k"]; hard = dict(add_k=5, mohm=40); old = (I["stop_old"]["opens_c"], I["stop_old"]["closes_c"]); jobs = []
    def add(group, name, plus=0, trim=240, span=(a, b), city="Phoenix", **k): jobs.append((group, name, city, *span, plus, trim, k))      # ten days run before 15 July, so that the start does not count
    for n, w in WAYS.items(): add("week, air as in the weather file", n, way=w, add_k=0); add("week, air 3 K warmer", n, way=w); add("hard: 50 C, air 5 K warmer, double resistance", n, hot, way=w, **hard)
    add("week, air 3 K warmer", "nothing, old stop 40/35", stop=old); add("hard: 50 C, air 5 K warmer, double resistance", "loop, old stop 40/35", hot, way="loop", stop=old, **hard)
    for n in ("nothing", "loop to the rooms", "small compressor cooler"): add("four packs, week, air 3 K warmer", n, way=WAYS[n], packs=4); add("four packs, hard", n, hot, way=WAYS[n], packs=4, **hard)
    for k_ in (0, 3): add("stop at 44, again at 42, no cooling", f"air +{k_} K", add_k=k_, stop=(44, 42))
    for u in (6.8, 3.4, 1.7): add("foam, no cooling, never stopped", f"{u} W/K", ua=u, stop=(99, 98)); add("foam, loop, hard", f"{u} W/K", hot, ua=u, way="loop", **hard)
    for u in (2, 2.5, 3, 3.5, 4, 5): add("loop conductance, hard", f"{u} W/K", hot, way="loop", loop_ua=u, **hard)
    for r_ in (26, 28, 30, 32, 35): add("room temperature, loop, week, air 3 K warmer", f"{r_} C", way="loop", room=r_); add("room temperature, loop, hard", f"{r_} C", hot, way="loop", room=r_, **hard)
    l = I["loop"]; h = I["still_air_w_m2k"]; still = 1 / (1 / l["coil_room_w_k"] + 1 / l["flow_w_k"] + 1 / (h * .87) + 1 / (h * .82)); add("both inside fans dead", f"week, {still:.1f} W/K", way="loop", loop_ua=still, fans_w=0); add("both inside fans dead", f"hard, {still:.1f} W/K", hot, way="loop", loop_ua=still, fans_w=0, **hard)
    half = 1 / (1 / l["coil_room_w_k"] + 1 / l["flow_w_k"] + 2 / l["plate_box_w_k"] + 2 / l["packs_air_w_k"]); add("one inside fan dead, its half not cooled", f"week, {half:.1f} W/K", way="loop", loop_ua=half, fans_w=2); add("one inside fan dead, its half not cooled", f"hard, {half:.1f} W/K", hot, way="loop", loop_ua=half, fans_w=2, **hard)
    for d in (240, 246, 252, 258): add("hours until charging stops when the loop dies", f"week, at {d - 240} h", trim=d, way="loop", dead_from=d); add("hours until charging stops when the loop dies", f"hard, at {d - 240} h", hot, trim=d, way="loop", dead_from=d, **hard)
    for d in (240, 252): add("hours until charging again, box at 47 C, loop started", f"week, at {d - 240} h", trim=0, span=(a + d, b), way="loop", t0=47.0); add("hours until charging again, box at 47 C, loop started", f"hard, at {d - 240} h", hot, trim=0, span=(a + d, b), way="loop", t0=47.0, **hard)
    for n, st in (("40/35", old), ("44/42", (44, 42))): add("as the twin: starts at 37.6 C, air as in the file, rooms 27", f"nothing, stop {n}", trim=0, span=(a + 240, b), add_k=0, t0=37.6, room=27, heat=300, stop=st)
    for c in ("Phoenix", "Atlanta", "Denver", "Minneapolis", "Seattle"):
        for n in ("nothing", "loop to the rooms", "night air in a jacket"): add("three years, 2023 to 2025, air 3 K warmer", f"{c}, {n}", trim=0, span=(0, None), city=c, way=WAYS[n])
    add("three years, 2023 to 2025, air as in the file", "Phoenix, nothing", trim=0, span=(0, None), add_k=0); add("three years, 2023 to 2025, air 3 K warmer", "Phoenix, nothing, old stop 40/35", trim=0, span=(0, None), stop=old)
    for c in ("Minneapolis", "Denver", "Seattle"):
        for w in ("none", "loop"): add("winter, box held at 10 C, three years", f"{c}, {'warmer alone' if w == 'none' else 'loop and warmer'}", trim=0, span=(0, None), city=c, way=w, winter=True, add_k=0, t0=10.0)
    with Pool() as pool: rows = pool.map(one, jobs, chunksize=1)
    r = pd.DataFrame(rows).round(2); r.to_csv(HERE / "results.csv", index=False, lineterminator="\n"); print(r.fillna("").to_string())
