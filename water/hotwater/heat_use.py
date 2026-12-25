# SPDX-License-Identifier: GPL-3.0-or-later
"""Electricity for hot water per day: today, and with each way to save.  python water/hotwater/heat_use.py   writes heat_use.json
Every figure is at the 120 V plug. Two people. Sources and guesses stand beside the numbers."""
import json, sys
from pathlib import Path
HERE = Path(__file__).parent; ROOT = HERE.parent.parent; sys.path[:0] = [str(ROOT / "sim/interfaces"), str(ROOT / "water/plumbing")]
import empties as C, gas_and_heater as G  # noqa: E402
kwh = lambda litres, k: litres * 4186 * k / 3.6e6
TANK, ROOM, MAIN = 65.0, 21.0, 43.0                    # C: heater setting and hot main of DEC-041; room ASSUMED
COLD = {"cold water 18 C": 18.0, "just filled, 8 C": 8.0}
UA_STUDY = 35 / 39                                     # W/K, ASSUMED in the water study: 35 W at 60 C
FITTINGS = .15                                         # W/K through pipes, element and feet, ASSUMED; no jacket helps there
BODY = (.53, .40, .18)                                 # m, Isotemp Slim Square 16 without ports, from its outside size 561 x 400 x 180, SOURCED (fisheriessupply.com)
UA_LOW = .024 * .58 / .038 + FITTINGS                  # 16 L in 38 L of body leave 22 L, taken as foam on 0.58 m2 mean surface: 38 mm. ASSUMED that all of it is foam
SMALL = {"Stiebel SHC 4, 15 L": 390 / 24 / 35, "Stiebel SH 15, 15 L": 400 / 24 / 45, "Clage S15-U, 15 L": 430 / 24 / 45}      # W/K from makers' standing loss: 0.39 kWh at 55 C in 20 C; 0.40 and 0.43 at 65 C, room taken as 20 C
V = C.behind_mixer(C.load())                           # litres in the hot main from mixer to tap
VISITS = {"KIT": 3, "BAS": 2}                          # times a day that a sink finds its pipe cold, ASSUMED


def jacket(ua, mm=75, k=.038, fittings=FITTINGS):
    """The same heater in a further shell of mineral wool: foam may not stand under the stairs (fire study, 2026-12-25). 0.038 W/mK ASSUMED. Mean surface half way out."""
    m = [x + mm / 1000 for x in BODY]; a = 2 * (m[0] * m[1] + m[0] * m[2] + m[1] * m[2]); return 1 / (1 / (ua - fittings) + mm / 1000 / k / a) + fittings, a


def day(ua, cold=18.0, shower_l=24.0, shower_c=40.0, sink_l=12.0, visits=VISITS, recovery=0.0, tank=TANK, extra=0.0):
    pipes = sum(kwh(V[t], MAIN - cold) * n for t, n in visits.items()) + kwh(V["SH-1"], MAIN - cold)      # what stays in the pipe and goes cold; the two showers follow each other
    p = dict(shower=kwh(shower_l, shower_c - cold) * (1 - recovery), sinks=kwh(sink_l, 38 - cold), left_in_pipes=pipes, tank_loss=ua * (tank - ROOM) * .024 + extra); p["total"] = sum(p.values()); return {k: round(v, 2) for k, v in p.items()}


WINDOW = [(h, 1.0, 38.0) for h in (13.5, 14.5, 15.5, 16.75, 17.0, 17.25)]      # saver mode: 6 L of warm sink water a day, all while the hot valve is open

FLUSH = 3.7                                            # L a day through QV-1 and QV-3 into the drains when the hot valve opens: once the content of the hot main to each


def saver(ua, cold=18.0):
    """The project's layered tank, heater free only from 11 to 15 h, showers at 16 h. The germ rule stays: colder than 55 C for 2 h shuts the hot valve until 60 C has held for an hour. Steady state: the first day, which starts with a hot tank, is taken off."""
    a = dict(setting=TANK, ua=ua, cold=cold, allowed=lambda h: 11 <= h % 24 < 15, showers=[(16.0, 12.0, 40.0), (16.25, 12.0, 40.0)], sinks=WINDOW, shut_sinks=True); one, all_ = G.week(750, days=1, **a), G.week(750, days=8, **a); d = lambda k: (all_[k] - one[k]) / 7
    heat = (8 * all_["kwh_day"] - one["kwh_day"]) / 7; pipes = kwh(2 * V["KIT"] + V["SH-1"], MAIN - cold); flush = kwh(FLUSH, MAIN - cold); return dict(daily_flush=round(flush, 2), tank_kwh=round(heat, 2), left_in_pipes=round(pipes, 2), total=round(heat + pipes + flush, 2), hot_valve_shut_h_a_day=round(d("blocked_h"), 1), showers_refused=all_["refused"], showers_cool=all_["cool"])


START_UP = .7                                          # share of the steady recovery that a 2.4 to 3.4 minute shower reaches, ASSUMED: unit and 0.9 L in it warm up first


def main():
    j, area = jacket(UA_STUDY); jl, _ = jacket(UA_LOW); r = dict(ua=dict(study=round(UA_STUDY, 2), low=round(UA_LOW, 2), study_with_jacket=round(j, 2), low_with_jacket=round(jl, 2), others={k: round(v, 2) for k, v in SMALL.items()}), jacket=dict(area_m2=round(area, 2), kg=round(area * .075 * 50 + .5, 1), outside_mm=[round(x * 1000 + 150) for x in BODY]))
    less = dict(sink_l=6.0, visits={"KIT": 2, "BAS": 0})
    r["days"] = {c: {"today, study's tank loss": day(UA_STUDY, t), "today, low tank loss": day(UA_LOW, t), "jacket": day(j, t), "jacket, if the loss is low already": day(jl, t), "jacket, half the warm sink water": day(j, t, **less), "and showers of 10 L at 39 C": day(j, t, shower_l=20, shower_c=39, **less), "and heat back from the shower drain": day(j, t, shower_l=20, shower_c=39, recovery=.33 * START_UP, **less)} for c, t in COLD.items()}
    base = day(UA_STUDY)["total"]; d = lambda **k: round(base - day(UA_STUDY, **k)["total"], 2)
    r["each_alone_saves"] = {"jacket": [round(day(UA_LOW)["total"] - day(jl)["total"], 2), round(base - day(j)["total"], 2)], "drain heat, 33% unit": d(recovery=.33 * START_UP), "drain heat, 47.6% unit": d(recovery=.476 * START_UP), "half the warm sink water": d(**less), "showers of 10 L at 39 C": d(shower_l=20, shower_c=39)}
    need = day(UA_STUDY); r["heat_pump_80_l_kwh"] = round((need["total"] - need["tank_loss"]) / 2.787, 2); bad = jacket(UA_STUDY, k=.045, fittings=.53)[0]; r["jacket_at_worst"] = dict(ua=round(bad, 2), **day(bad)); r["saver"] = {"with jacket": saver(j), "with jacket, 8 C": saver(j, 8.0), "jacket at worst": saver(bad)}
    r["closed_store_48_c_and_jacket"] = round(day(j, tank=48.0)["total"], 2)
    (HERE / "heat_use.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8"); print(json.dumps(r, indent=1)); return r


if __name__ == "__main__": main()
