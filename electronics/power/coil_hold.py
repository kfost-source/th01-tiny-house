# SPDX-License-Identifier: GPL-3.0-or-later
"""How much less the small relays can draw while they are held in.   python electronics/power/coil_hold.py
Elesta SIR 4 and SIR 6 sensitive: 0.36 and 0.5 W to pull in, 0.12 and 0.18 W to hold, 18 ms, pull-in at 75% of 24 V, coil at most 120 C, 55 K/W: S, maker's sheets, read by machine. Everything worked out from them is CALCULATED.
What holds a relay is the coil's current; hot copper lets less of it through, so the hold is set for the lowest voltage and the hottest bay."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import wiring as W
RELAYS = {"relay4": dict(pull=.36, hold=.12), "relay6": dict(pull=.5, hold=.18)}; U, LOW, HOT, SPARE = 24., 22., 70., 1.15      # V; the lowest the bar may have; C in the bay; 15% more current than the maker's hold, A
copper = lambda t: 1 + .00393 * (t - 20); OWN = .012                                    # W a chip of the circuit takes for itself, A: 0.5 mA


def ways(p, h):
    r = U * U / p; need = (h / r) ** .5 * SPARE                                         # ohm of the coil at 20 C, A that must flow
    rh = r * copper(HOT + 55 * h * SPARE ** 2); s = max(0., LOW / need - rh); i = U / (r + s); wall = r * copper(HOT + 55 * p)
    c = 2 * .018 * (r + s) / (r * s) if s else 0                                       # F: pulse twice as long as the relay needs, time constant c x (r and s side by side)
    return dict(ohm=r, need_ma=need * 1e3, full=p, resistor=U * i, linear=U * need + OWN, circuit=need ** 2 * r * copper(35) / .85 + OWN, series=s, uf=c * 1e6, dark_ms=3 * c * s * 1e3, pull_hot=.75 * U * copper(HOT + 55 * need ** 2 * rh), pull_hot_was_in=.75 * U * wall / r)


def main():
    M = W.modes(); T = W.tally(); w = {k: ways(v["pull"], v["hold"]) for k, v in RELAYS.items()}
    for k, v in w.items(): print(k, {a: round(b, 3) for a, b in v.items()})
    for m in M:
        n = {k: round(T[k]["w"][m] / RELAYS[k]["pull"]) for k in RELAYS}; now = sum(T[k]["w"][m] for k in RELAYS); a = {x: sum(n[k] * w[k][x] for k in RELAYS) for x in ("resistor", "linear", "circuit")}; al = sum(v["w"][m] for v in T.values())
        print(f"{m}: all {al:.1f} W, small relays {n} {now:.1f} W; resistor {a['resistor']:.1f} (saves {now - a['resistor']:.1f}); plain current source {a["linear"]:.1f}; switching circuit {a['circuit']:.1f} (saves {now - a['circuit']:.1f}); then all {al - now + a['resistor']:.1f} or {al - now + a['circuit']:.1f}")


if __name__ == "__main__": main()
