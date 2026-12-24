# SPDX-License-Identifier: GPL-3.0-or-later
"""DEC-029: one of two climate units lost, in the hottest and the coldest month. python sim/moisture/unit_lost.py
Which unit is left matters, so the house model is patched in memory: the garden unit reaches the rooms only through the open garden doors, and the other way round.
Each unit has its own limit, stops at its lowest temperature, and a quarter of the garden unit's cooling goes into condensing water."""
import math
import pandas as pd
import house as H
G = next(k for k in H.OPT if k.startswith("G")); H.OPT["Bd"] = dict(vent=3, split=0, cold=0, erv=1)
src = open(H.__file__, encoding="utf-8").read(); body = src[src.index("@njit(cache=True)\ndef run("):src.index("\nCOLS = ")].replace("@njit(cache=True)", "@njit")
COOL_W, ROOM_HEAT_W, GARDEN_HEAT_W, STOP_C = 2300.0, 1900.0, 1750.0, -25.0    # 9,000 Btu/h less 12% (ASSUMED) and 1.5% less per degree above 35 C; Gree Livo 2.2 kW at -15 C, 1.9 below ASSUMED; Infinity 6,000 Btu/h at -15 C, held to its stop ASSUMED
BACKUP_W = 3000.0         # diesel heater of DEC-017, 3.5 kW less duct losses ASSUMED, holds 17 C
DRY_SHARE = 0.75          # part of the garden unit's cooling that cools air, ASSUMED

QHEAT = "* qheat * clip(1 - (-20.0 - to) * cold_loss if to < -20 else 1.0, 0.0, 1.0)"; GHEAT = "q = clip(18.5 - tg, 0.0, 1.0) * min(gheat, qheat)"; GCOOL = "gc = clip(tg - gmaxt, 0.0, 1.0) * qmax * 0.6\n                q ="
ROOM_COLD = (QHEAT, f"* (qheat if to >= {STOP_C} else 0.0)"); GARDEN_COLD = (GHEAT, f"q = clip(18.5 - tg, 0.0, 1.0) * ({GARDEN_HEAT_W} if to >= {STOP_C} else 0.0)")
BOTH = (ROOM_COLD, GARDEN_COLD, (GCOOL, GCOOL.replace(" * 0.6", "")), ("s = min(1.0, max(0.0, qmax - qev) / q)", "s = min(1.0, qmax / q)"))
GARDEN_LEFT = (("qcool = clip(tr - 25.0, 0.0, 1.0) * qmax", "qcool = 0.0"), ("rdry = max(0.0, (wr - wrh(tr, rset, p)) * vol * rho * buf / 1800.0)", "rdry = 0.0"),     # no cooling or drying by a room coil
    (GCOOL, "gc = clip(max(tg - gmaxt, min(tr - 24.0, tg - 17.0)), 0.0, 1.0) * qmax\n                q ="), ("if q > 0: qev += q; qg -= q;", f"if q > 0: qev += q; qg -= {DRY_SHARE} * q;"),  # cools the garden, not below 17 C, when the room passes 24 C
    ("if tr < hset:", "if False:"), ("if tg < 18.5:", "if tr < hset or tg < 18.5:"), (GHEAT, f"q = clip(max(18.5 - tg, min(hset - tr, 30.0 - tg)), 0.0, 1.0) * ({GARDEN_HEAT_W} if to >= {STOP_C} else 0.0)"))   # heats the garden, up to 30 C, while the room is under its set temperature
ROOM_LEFT = (ROOM_COLD, (GHEAT, "q = 0.0"))
NONE = GARDEN_LEFT[:2] + (("if tr < hset:", "if False:"), (GHEAT, "q = 0.0"))
WITH_BACKUP = (("            # heating from outdoors\n", f"            qr += clip(17.0 - tr, 0.0, 1.0) * {BACKUP_W}\n"),)


def patched(*swaps):
    b = body
    for x, y in swaps: assert b.count(x) == 1, x; b = b.replace(x, y)
    ns = dict(vars(H)); exec(b, ns); return ns["run"]


door = lambda dt, w=.7, h=2.0: 1000 * .6 * w * h / 3 * math.sqrt(9.81 * h * dt / 295)      # L/s of air each way through an open door by warmth alone
if __name__ == "__main__":
    print("air through one open 0.7 x 2.0 m door, L/s:", {d: round(door(d)) for d in (1, 3, 6)}); rows = []
    base = dict(hp_evap_w=COOL_W, hp_heat_w=ROOM_HEAT_W); warm = base | dict(garden_max_t=99.0); dead = dict(hp_evap_w=1.0, hp_heat_w=0.0, garden_leak_l_s=70.0)
    air = {"doors shut": {}, "doors open": dict(garden_leak_l_s=70.0), "doors open and a fan": dict(garden_leak_l_s=150.0)}
    cases = [("both work", BOTH, G, base)] + [(f"room unit lost, {k}", GARDEN_LEFT, G, base | v) for k, v in air.items()] + [("garden unit lost, doors open", ROOM_LEFT, "Bd", warm | air["doors open"]), ("both lost, doors open", NONE, "Bd", dead)]
    runs = {}
    for site, mo, plans in (("Phoenix", 7, ("full", "rest")), ("Atlanta", 7, ("full", "rest")), ("Minneapolis", 1, ("winter",))):
        for plan in plans:
            for backup in ((False, True) if mo == 1 else (False,)):
                for name, sw, opt, ch in cases:
                    sw = sw + (WITH_BACKUP if backup else ()); H.run = runs.setdefault(sw, None) or runs.update({sw: patched(*sw)}) or runs[sw]
                    r = H.simulate(site, plan, opt, H.A | ch, winter_base=mo == 1); q = r[r.month == mo]
                    rows.append(dict(site=site, month=mo, plan=plan, backup_heater=backup, case=name, room_mean=q.t_room.mean(), room_low=q.t_room.min(), room_high=q.t_max.max(), garden_low=q.t_garden.min(), garden_high=q.t_garden.max(), over28_pct=100 * (q.t_room > 28).mean(), under16_pct=100 * (q.t_room < 16).mean(), damp_over60_pct=100 * (q.rh_room > .6).mean(), garden_over80_pct=100 * (q.rh_garden > .8).mean()))
    T = pd.DataFrame(rows).round(1); T.to_csv(H.HERE / "unit_lost.csv", index=False, lineterminator="\n"); print(T.to_string(index=False))
    j = H.simulate("Minneapolis", "winter", G, winter_base=True); j = j[j.month == 1].temp_air; print("Minneapolis January air: lowest", j.min(), "hours under -20 C %", round(100 * (j < -20).mean(), 1), "under -25 C %", round(100 * (j < -25).mean(), 1))
