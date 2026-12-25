# SPDX-License-Identifier: GPL-3.0-or-later
"""How many kg of the 270 kg of belongings may stand at the front or rear wall (0.4 m from it) instead of in their places, before the hitch leaves 18.8% to 1,225 kg on the scale? For four battery places and axle places, at 4,950, 5,373 and 5,670 kg. CALCULATED from the parts list.
Run with the toolset loaded:  python sim/towing/packing.py     writes results/packing.{txt,json}"""
import numpy as np
import brake_turn as K, layout_final as A, tipping as T
from loads import props
LOW, MOST = .188, 1225; PLACES = {"battery behind the wheels, as listed now": None, **{k: k for k in T.PLACES}}


def main():
    out, res = [], {}; say = lambda s: (print(s), out.append(s)); A.use("short"); C = sum(r[2] for r in A.B if r[0] == "cargo"); say(f"Belongings {C:.0f} kg, spread as planned; how many of them may stand at one end wall. Scale at least {LOW:.1%}, at most {MOST} kg")
    for b, n in PLACES.items():
        for a in (5.38, 5.48, 5.55, 5.67):
            r = {}
            for kg in (4950, 5373, 5670):
                p, f, q = (props(T.items(kg, n, **k), a)["tongue"] for k in ({}, dict(cargo_front=1), dict(cargo_rear=1))); r[kg] = (p, C * (MOST - p) / (f - p), C * (p - LOW * kg) / (p - q))
            res[f"{b}|{a}"] = r; say(f"{b}, axles {a:.2f} m: " + "; ".join(f"{kg} kg: hitch {p:.0f} kg = {p / kg:.1%}, front wall {'NONE' if f < 0 else format(min(f, C), '.0f') + ' kg'}, rear wall {'NONE' if q < 0 else format(min(q, C), '.0f') + ' kg'}" for kg, (p, f, q) in r.items()))
    say(f"Axle places at which {C / 2:.0f} kg may stand at either end wall, at all three weights")
    for b, n in PLACES.items():
        ok = [a for a in np.arange(5.20, 5.801, .01) if all(props(T.items(kg, n, cargo_front=.5), a)["tongue"] <= MOST and props(T.items(kg, n, cargo_rear=.5), a)["tongue"] >= LOW * kg for kg in (4950, 5373, 5670))]; res[f"{b}|window"] = [float(ok[0]), float(ok[-1])] if ok else None; say(f"{b}: " + (f"{ok[0]:.2f} to {ok[-1]:.2f} m" if ok else "none"))
    K.save("packing", out, res)


if __name__ == "__main__": main()
