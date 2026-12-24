# SPDX-License-Identifier: GPL-3.0-or-later
"""Likely weight, margin and odds of the three trailers with the reviewed chassis weights. CALCULATED from ASSUMED weights.
Run:  python sim/weight/gooseneck/trailers.py [interior folder]       writes trailers.txt here"""
from scipy.optimize import fsolve
from scipy.stats import triang
from alternatives import BASE_ROWS, CAP, CASES, D, HERE, odds, rest


def ends(lo, m, hi):
    """Ends of the triangle whose 5th and 95th percentile are lo and hi, as the trailer thread states its ranges."""
    f = lambda q: [triang.ppf(p, (m - q[0]) / (q[1] - q[0]), q[0], q[1] - q[0]) - v for p, v in ((.05, lo), (.95, hi))]; a, b = fsolve(f, [lo - .3 * (m - lo), hi + .3 * (hi - m)]); return [float(a), m, float(b)]


def main():
    out = []
    for n, (ch, _) in CASES.items():
        c = D["reviewed"][n]; s = sum(ch.values())
        for x in (0, D["stronger_axle"]):
            k = [v + x for v in c]; o = odds(BASE_ROWS, ends(*k), s, reserve="gooseneck" in n or "the same" in n); w = rest + s + k[1]
            out.append(f"{n}{f', and {x} kg more' if x else ''}: chassis {k}, likely {w:.0f} kg, margin {1 - w / CAP:.1%}; 10 to 90% {o['p10']:.0f} to {o['p90']:.0f}, middle {o['p50']:.0f}; 10% rule {o['rule']:.1%}, 7% {o['next']:.1%}, limit {o['limit']:.1%}")
    print("\n".join(out)); (HERE / "trailers.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__": main()
