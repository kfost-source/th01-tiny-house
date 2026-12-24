# SPDX-License-Identifier: GPL-3.0-or-later
"""DEC-029: one of two climate units lost, in the hottest and the coldest month. python sim/moisture/unit_lost.py
Which unit is left matters, so the house model is patched in memory: the garden unit reaches the rooms only through the open garden doors, and the other way round."""
import math
import pandas as pd
import house as H
G = next(k for k in H.OPT if k.startswith("G")); H.OPT["Bd"] = dict(vent=3, split=0, cold=0, erv=1)
src = open(H.__file__, encoding="utf-8").read(); body = src[src.index("@njit(cache=True)\ndef run("):src.index("\nCOLS = ")].replace("@njit(cache=True)", "@njit")


def patched(*swaps):
    b = body
    for x, y in swaps: assert b.count(x) == 1, x; b = b.replace(x, y)
    ns = dict(vars(H)); exec(b, ns); return ns["run"]


GARDEN_LEFT = patched(("qcool = clip(tr - 25.0, 0.0, 1.0) * qmax", "qcool = 0.0"), ("rdry = max(0.0, (wr - wrh(tr, rset, p)) * vol * rho * buf / 1800.0)", "rdry = 0.0"),        # no cooling or drying by a room coil
    ("gc = clip(tg - gmaxt, 0.0, 1.0) * qmax * 0.6\n", "gc = clip(max(tg - gmaxt, min(tr - 24.0, tg - 17.0)), 0.0, 1.0) * qmax\n"),                                        # cools the garden, not below 17 C, when the room passes 24 C
    ("if tr < hset:", "if False:"), ("if tg < 18.5:", "if tr < hset or tg < 18.5:"), ("q = clip(18.5 - tg, 0.0, 1.0) * min(gheat, qheat)", "q = clip(max(18.5 - tg, min(hset - tr, 30.0 - tg)), 0.0, 1.0) * qheat"))   # heats the garden, up to 30 C, while the room is under its set temperature
NORMAL = H.run; ONE = dict(hp_evap_w=2300.0, hp_heat_w=1900.0)
door = lambda dt, w=.7, h=2.0: 1000 * .6 * w * h / 3 * math.sqrt(9.81 * h * dt / 295)      # L/s of air each way through an open door by warmth alone
if __name__ == "__main__":
    print("air through one open 0.7 x 2.0 m door, L/s:", {d: round(door(d)) for d in (1, 3, 6)}); rows = []
    # one unit: 2.3 kW of cooling in heat (9,000 Btu/h less 12%, ASSUMED; the model takes off more above 35 C) and 1.9 kW of heating in deep cold (maker, 6,500 Btu/h at -20 C)
    for site, mo in (("Phoenix", 7), ("Atlanta", 7), ("Minneapolis", 1)):
        plan = "winter" if mo == 1 else "rest"
        for name, run, opt, ch in (("both units", NORMAL, G, dict(hp_evap_w=4600.0, hp_heat_w=3800.0)), ("garden unit left, doors shut", GARDEN_LEFT, G, ONE | dict(garden_max_t=27.0)),
              ("garden unit left, doors open", GARDEN_LEFT, G, ONE | dict(garden_leak_l_s=70.0)), ("garden unit left, doors open and a fan", GARDEN_LEFT, G, ONE | dict(garden_leak_l_s=150.0)),
              ("room unit left, doors shut", NORMAL, "Bd", ONE | dict(garden_max_t=99.0, garden_heat_w=0.0)), ("room unit left, doors open", NORMAL, "Bd", ONE | dict(garden_max_t=99.0, garden_heat_w=0.0, garden_leak_l_s=70.0)),
              ("both lost, doors open", GARDEN_LEFT, "Bd", dict(hp_evap_w=1.0, hp_heat_w=0.0, garden_leak_l_s=70.0))):
            H.run = run; r = H.simulate(site, plan, opt, H.A | ch, winter_base=mo == 1); q = r[r.month == mo]
            rows.append(dict(site=site, month=mo, case=name, room_mean=q.t_room.mean(), room_low=q.t_room.min(), room_high=q.t_max.max(), garden_low=q.t_garden.min(), garden_high=q.t_garden.max(), over28_pct=100 * (q.t_room > 28).mean(), under16_pct=100 * (q.t_room < 16).mean(), damp_over60_pct=100 * (q.rh_room > .6).mean()))
    T = pd.DataFrame(rows).round(1); T.to_csv(H.HERE / "unit_lost.csv", index=False, lineterminator="\n"); print(T.to_string(index=False))
