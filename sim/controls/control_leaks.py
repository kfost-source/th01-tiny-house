# SPDX-License-Identifier: GPL-3.0-or-later
"""SYS-009: leaks of many sizes in many places, against the controllers and the hard-wired floor relay. Writes leaks.csv.
A leak is 'seen' when it reaches a floor strip or pan after 0.2 L, 'hidden' when it never does."""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import control_faults as R  # noqa: E402
H, L = R.H, R.L
RATES = (.05, .1, .2, .3, .5, 1.0, 2.0, 5.0)                                       # L/min; SYS-009 asks for 0.5 and more, shut in 60 s
PLACES = {"kitchen": "kitchen", "toilet": "toilet", "bath": "bath", "garden": "garden", "between the meters": "tanks", "the drinking tank itself": "tank"}
TAPS = ("all shut", "tap open elsewhere", "tap open in the same zone")
STATES = {"all works": {}, "water controller lies, all on": {"WTR": {"out": R.ON["WTR"], "say": R.SAY["WTR"][0]}}, "water controller frozen": {"WTR": "frozen"}, "panel dead": {"PNL": "unplugged"}, "meters blind below 0.8 L/min": {f"flow_{k}": ("blind", .8) for k in ("main", *L.ZONES)}}
LIMIT = 3600


def one(job):
    rate, place, taps, seen, state = job; z = PLACES[place]; h = H.House(hour=12).run(60)
    if taps != "all shut": h.tap[z if taps.endswith("zone") else "bath" if z != "bath" else "kitchen"] = True; h.run(20)
    h.faults = {**STATES[state], "hidden_leak": not seen}; h.leak = {z: rate}; t = 0
    while t < LIMIT: 
        h.step(1); t += 1
        rests = z in L.ZONES and not h.out["WTR"].get(f"zone_{z}", True)              # a zone at its draw limit rests alone
        if h.lk == 0 and (h.valve == 0 or z == "tank" or rests): break               # counted until the valve is fully shut
    ok = h.lk == 0 and (h.valve == 0 or rests) and z != "tank"
    lost = h.lost; h.run(15)                                                          # a silent controller is noticed after 10 s
    return dict(rate_l_min=rate, place=place, taps=taps, floor="seen" if seen else "hidden", state=state, stopped=ok, after_s=t if ok else "", leaked_l=round(lost, 1), alarm=bool(h.act["buzzer"]))


def jobs():
    for state in STATES:
        for r in RATES:
            for p in PLACES:
                for t in TAPS:
                    if PLACES[p] not in L.ZONES and t.endswith("zone"): continue
                    for seen in (True, False): yield r, p, t, seen, state


def main():
    with ProcessPoolExecutor(6) as ex: rows = list(ex.map(one, jobs(), chunksize=8))
    R.save("leaks.csv", rows); tank = "the drinking tank itself"
    big = [r for r in rows if r["rate_l_min"] >= .5 and r["place"] != tank]
    print(len(rows), "leaks.", "0.5 L/min and more, not in the tank itself:")
    for state in STATES:
        for taps in TAPS:
            for f in ("seen", "hidden"):
                x = [r for r in big if (r["state"], r["taps"], r["floor"]) == (state, taps, f)]; late = [r for r in x if not r["stopped"] or r["after_s"] > 60]
                print(f"  {state} | {taps} | {f}: {len(x) - len(late)} of {len(x)} shut within 60 s; slowest {max((r['after_s'] or 9999) for r in x)} s, most water {max(r['leaked_l'] for r in x)} L", "" if not late else f"LATE in {sorted({r['place'] for r in late})}")
    print("Smaller leaks, all works, all taps shut:")
    for r in rows:
        if r["state"] == "all works" and r["taps"] == "all shut" and r["rate_l_min"] < .5 and r["place"] in ("kitchen", "between the meters"): print("  ", r)
    print("The tank itself:")
    for r in rows:
        if r["place"] == tank and r["state"] == "all works" and r["taps"] == "all shut": print("  ", r)


if __name__ == "__main__": main()
