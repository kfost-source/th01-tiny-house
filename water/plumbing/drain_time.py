# SPDX-License-Identifier: GPL-3.0-or-later
"""How long does one person need to drain, warm and by day, and in gloves in the cold?  python water/plumbing/drain_time.py   writes drain_time.json"""
import json
from pathlib import Path
import empties as C
HERE = Path(__file__).parent; D = C.load()
GLOVES = 25.0 / (13 + 50 / 60)                     # whole job in work gloves at -1 C against bare hands at 20 C, average of six men, pilot study, SOURCED (pmc.ncbi.nlm.nih.gov/articles/PMC8835575). Deep cold and darkness are not in it
# minutes of hands, all ASSUMED. (what, one knob after the other, linked handles). The heater starts to run out at the end of step 3; the last look waits for it
STEPS = [("two breakers off, everybody 2 m away, headlamp on", .5, .5), ("water bay: tank lever and three drains", .75, .5), ("heater bay: two drains, one lever", .5, .4), ("kitchen: two drains, tap open", .5, .4),
         ("basin: two drains; basin and shower open, clip on the flush, purge levers", 1.35, .75), ("garden's 25 L tank: lever, drain of its feed line, plug of its pump", .65, .5), ("toilet: block the flap, antifreeze", .6, .6)]
FLUSH = 1.0                                        # minutes that cup and pressure tank need to run empty through the clipped flush, ASSUMED; hands go on meanwhile
LOOK, PUMP = 1.0, 1.0
BLOW = 11.0                                        # compressor on, shut off tank and heater, seven outlets twice, hose off
ALL = dict(sewer=10.0, second_grey=2.0, garden_and_rest=7.0, dosing_machine=15.0, rest=4.0)      # the service study's 38 minutes, sim/service/access.yaml, J17


def heater_runs(bore): i = C.empties(D)[1]["heater"]; return C.drain_minutes(D, i["litres"] + i["pushed_out_by_vessel"], i["top_m"], i["bottom_m"], bore=bore)


def job(way, bore, pump, f):
    """Minutes from start to the end of the last look. f: how much slower the hands are; water does not run slower."""
    t = [s[way] * f for s in STEPS]; hands = sum(t) + max(0, FLUSH - t[-2]) + (PUMP * f if pump else 0); return round(max(hands, sum(t[:3]) + heater_runs(bore)) + LOOK * f, 1)


def main():
    r = dict(glove_factor=round(GLOVES, 2), heater_runs_min={b: round(heater_runs(b), 1) for b in (6, 8, 12.07)}, today_with_pan_and_pump=[round(sum(s["act"] for s in D["steps"]), 1), round(sum(s["act"] for s in D["steps"]) * GLOVES, 1)],
             **{f"{n}, heater drain {b} mm{', pump out' if p else ''}": [job(w, b, p, 1), job(w, b, p, GLOVES), job(w, b, p, GLOVES * 4 / 3)] for n, w in (("single knobs", 1), ("linked handles", 2)) for b in (6, 8, 12.07) for p in (False, True)},
             blow_out_on_top=[BLOW, round(BLOW * GLOVES, 1)], all_water_service_study=[sum(ALL.values()), round(sum(ALL.values()) * GLOVES, 1)])
    (HERE / "drain_time.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8"); [print(f"{k:55} {v}") for k, v in r.items()]; return r


if __name__ == "__main__": main()
