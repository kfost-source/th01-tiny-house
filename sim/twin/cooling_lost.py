# SPDX-License-Identifier: GPL-3.0-or-later
"""Phoenix with both climate units dead, and a hot night from the bedtime charge of the climate study.   python cooling_lost.py   about two minutes on 4 cores; writes cooling_lost.csv and hot_night.csv
The units die at 9, 12, 15, 18 or 22 h, garden lamps off from then on, two people stay at home, battery full before, room unit on the switch between the halves. Started as the working house has it, and with air, walls and garden at 28 C.
Rooms are one zone, so the bed is as hot as the rooms. Sun on the walls and roof is left out, so the times are a little kind.
"opened when it helps": 300 L/s, only while it is cooler outside. "wide open": 100 L/s day and night."""
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd
import stories as S
import fixes as F
T, H, CLI, SHORT = S.T, F.H, S.T.CLI, S.SHORT
WAYS = ["glass really bare, windows shut", "inside blinds only, windows shut", "outside screens, windows shut", "outside screens, opened when it helps", "outside screens, wide open"]


def lost(a):
    kind, day, at, way, start = a; leak = H.P["air"]["leakage"]; was = leak["value"], CLI["screen_pass"], H.A["window_flow_l_s"]
    if "screens" not in way: CLI["screen_pass"] = 1.0
    H.A["window_flow_l_s"] = 300.
    def then(h):
        h.lamp_share = {"a": 0., "b": 0.}; old = h.step; h.vents = False
        if "bare" in way: h.wx["shade"][:] = 1.0      # the working house had its blinds; from now on they are open
        if start: h.t_room, h.t_mass, h.t_g = (max(start, x) for x in (h.t_room, h.t_mass, h.t_g))
        if "wide" in way: leak["value"] += 100 * 3.6 / h.body["vol"]
        def step(dt): h.open_windows = "helps" in way; old(dt)
        h.step = step
    days = (at + 24) / 24
    try: h = S.run(SHORT, "Phoenix", day, days, c=dict(do=[(.01, S.charged), (at, S.lost), (at, then)]), before=.5, fixes=(F.room_changes,), soc=.95); q = S.read(h, days)[2]; q = q[q.t > at + .001]
    finally: leak["value"], CLI["screen_pass"], H.A["window_flow_l_s"] = was
    when = lambda c: round(float(q.t[q.t_room >= c].min() - at), 2) if (q.t_room >= c).any() else ""; night = q.t_room[(q.t % 24 >= 22) | (q.t % 24 < 7)]
    return dict(day=kind, date=day, lost_at=at, way=way, start="28 C" if start else "as it was", start_c=q.t_room.iloc[0], hours_to_30=when(30), hours_to_32=when(32), hours_to_35=when(35), highest_24_h=q.t_room.max(), night_low=night.min(), night_high=night.max(), outdoors_high=q.t_out.max(), outdoors_low=q.t_out.min())


def night(a):
    kind, day, aged, kwh_a, kwh_b = a; cap = 14.3; full = cap * (.8 * .9 if aged else 1.)      # one half; aged and hot is not known, so the cold figure
    for p in T.I["battery_places"].values(): p["kwh"] = cap
    def charge(h):
        for x, k in (("a", kwh_a), ("b", kwh_b)): v = min(1., k / full); h.soc0[x] += v - h.charge_of[x]; h.charge_of[x] = v
    h = S.run(SHORT, "Phoenix", day, 1.5, c=dict(do=[(.01, S.charged), (22, charge)]), fixes=(F.room_changes,), health=full / cap); q = S.read(h, 1.5)[2]; q = q[(q.t > 22.05) & (q.t <= 31)]; dt = q.t.diff().fillna(0)
    return dict(day=kind, date=day, battery="aged" if aged else "new", bedtime_kwh_a=min(kwh_a, full), bedtime_kwh_b=min(kwh_b, full), used_a_kwh=(q.load_a * dt).sum() / 1000, used_b_kwh=(q.load_b * dt).sum() / 1000, at_7h_a_pct=100 * q.soc_a.iloc[-1], at_7h_b_pct=100 * q.soc_b.iloc[-1], room_high=q.t_room.max(), room_at_7h=q.t_room.iloc[-1], outdoors_low=q.t_out.min())


if __name__ == "__main__":
    w = H.weather("Phoenix"); d = w[w.month.isin((6, 7, 8))].groupby("day").temp_air.max().to_frame("high"); d["night"] = [w[(w.day == k + pd.Timedelta(days=1)) & (w.hour < 7)].temp_air.min() for k in d.index]; july = d.high[d.index.month == 7].sort_values()
    days = [(k, str(x)[:10]) for k, x in (("hottest day", d.high.idxmax()), ("warmest night", d.night.idxmax()), ("middle July day", july.index[len(july) // 2]))]
    jobs = [(*k, at, way, start) for k in days for at in ((22,) if "night" in k[0] else (9, 12, 15, 18, 22)) for way in WAYS for start in (0., 28.)]
    with ProcessPoolExecutor(4) as e: a = list(e.map(lost, jobs, chunksize=4)); b = list(e.map(night, [(*k, aged, *c) for k in days for aged in (False, True) for c in ((10.8, 6.8), (99., 99.))]))
    for name, x in (("cooling_lost.csv", a), ("hot_night.csv", b)): x = pd.DataFrame(x).round(2); x.to_csv(S.HERE / name, index=False, lineterminator="\n"); print(x.to_string())
