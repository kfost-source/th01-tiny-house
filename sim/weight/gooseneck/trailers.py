# SPDX-License-Identifier: GPL-3.0-or-later
"""Likely weight, margin and odds of each trailer with the chassis weights of the trailer comparison. CALCULATED from ASSUMED weights.
Run:  python sim/weight/gooseneck/trailers.py [interior folder]       writes trailers.txt here"""
from scipy.optimize import fsolve
from scipy.stats import triang
from alternatives import BASE_ROWS, BATH, CAP, CASES, D, HERE, odds, rest


def ends(lo, m, hi):
    """Ends of the triangle whose 5th and 95th percentile are lo and hi, as the trailer thread states its ranges."""
    f = lambda q: [triang.ppf(p, (m - q[0]) / (q[1] - q[0]), q[0], q[1] - q[0]) - v for p, v in ((.05, lo), (.95, hi))]; a, b = fsolve(f, [lo - .3 * (m - lo), hi + .3 * (hi - m)]); return [float(a), m, float(b)]


def case(n, extra=0):
    c = D["reviewed"][n]; s = sum(CASES[n].values()) + extra; o = odds(BASE_ROWS, ends(*c), s, reserve="gooseneck" in n); w = rest + s + c[1]
    return f"likely {w:.0f} kg, margin {1 - w / CAP:.1%}; middle {o['p50']:.0f}, {1 - o['p50'] / CAP:.1%}; 10 to 90% {o['p10']:.0f} to {o['p90']:.0f}; 10% rule {o['rule']:.1%}, 7% {o['next']:.1%}, limit {o['limit']:.1%}"


def main():
    out = [f"{n}: chassis {D['reviewed'][n]}, {case(n)}" for n in CASES] + [f"with the bath's way-out window too, {BATH:+.0f} kg: {n}: {case(n, BATH)}" for n in CASES if "shorter" not in n]
    print("\n".join(out)); (HERE / "trailers.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__": main()
