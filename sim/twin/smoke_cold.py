# SPDX-License-Identifier: GPL-3.0-or-later
"""Minneapolis, nobody home, plugged in at 1,500 W, no diesel heater: a false smoke alarm stops both climate units and all fans at 20 h until a person comes. How long until the rooms are under 5 C, and in how many nights of a year?
    python smoke_cold.py [-18]   writes smoke_cold.csv, every day of three years with a low under that in the next 24 to 28 h. "nothing happens" is the same house without an alarm: the units stop by themselves under -25 C."""
import sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd
import stories as S
H, SHORT = S.T.X.H, S.SHORT


def no_diesel(h): h.fuel = h.cans = 0.0
def alarm(h): h.no_units = h.no_dryer = True; h.faults.update(heatpump="dead", fan1="dead", fan2="dead")
def dark(h): alarm(h); h.lamp_share = {"a": 0., "b": 0.}
CASES = {"alarm, garden lamps stay on": ("full", alarm), "alarm, no garden": ("winter", dark), "nothing happens": ("full", None)}


def one(a):
    day, case = a; plan, act = CASES[case]
    fixes = (no_diesel,) + (() if plan == "full" else (lambda h: setattr(h, "thirst", 0.), lambda h: h.lamp_share.update(a=0., b=0.)))
    h = S.run(SHORT, "Minneapolis", f"{day:%Y-%m-%d} 20:00", 2, c=dict(people=0, do=[(0, act)] if act else []), before=2, t_room=12.0 if plan == "winter" else 18.0, dt=60, knob="AWAY", people=0, shore_w=1500., plan=plan, fixes=fixes)
    q = S.read(h, 2)[2]; first = lambda c: round(float(q.t[q.t_room < c].min()), 1) if (q.t_room < c).any() else np.nan
    return dict(case=case, day=f"{day:%Y-%m-%d}", month=day.month, start_c=round(q.t_room.iloc[0], 1), hours_to_5=first(5), hours_to_0=first(0), rooms_after_12_h=round(float(q.t_room[q.t <= 12].iloc[-1]), 1), lowest=round(q.t_room.min(), 1), outdoors_low_12_h=round(q.t_out[q.t <= 12].min(), 1), outdoors_low=round(q.t_out.min(), 1))


if __name__ == "__main__":
    lowest = float(sys.argv[1]) if len(sys.argv) > 1 else -18.; low = H.weather("Minneapolis").groupby("day").temp_air.min(); cold = np.minimum(low, low.shift(-1)); pick = [d for d in low.index[3:-4] if cold[d] < lowest]
    with ProcessPoolExecutor(4) as e: r = pd.DataFrame(e.map(one, [(d, c) for c in CASES for d in pick], chunksize=4))
    r.to_csv(S.HERE / "smoke_cold.csv", index=False, lineterminator="\n"); print(len(pick), "days in three years"); print(r.sort_values("outdoors_low").groupby("case", sort=False).head(3).to_string())
    for c, g in r.groupby("case", sort=False): print(c, "| nights in three years under 5 C within 9, 12, 24 h:", *((g.hours_to_5 <= k).sum() for k in (9, 12, 24)), "| under 0 C within 24 h:", (g.hours_to_0 <= 24).sum(), "| warmest low that did it", g[g.hours_to_5 <= 24].outdoors_low.max(), "| shortest", g.hours_to_5.min(), "| by year", *(g[g.hours_to_5 <= 24].day.str[:4].value_counts().sort_index().items()))
