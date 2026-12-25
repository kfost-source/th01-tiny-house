# SPDX-License-Identifier: GPL-3.0-or-later
"""A battery half drops out in full sun: how high does its 48 V bus go?   python electronics/power/dropout.py
Hand sums on ASSUMED parts. Nothing built, no product chosen."""
from math import sqrt
V0, LIMIT, WANT = 57., 66., 63.      # bus when it happens; inverter's limit; what we want at most
ROOF, TRUCK, SHORE, WET = 42., 18., 35., 1300 * .93 / V0      # A into one half: two roof pairs with the largest allowed panels, truck charger, shore charger, four wet-ground converters (off on a post)
CASES = {"roof": ROOF, "roof, wet-ground converters, truck": ROOF + WET + TRUCK, "roof, post, truck": ROOF + SHORE + TRUCK}


def bare(amps, ms, mf):
    """Constant power into the inverter's own capacitors only."""
    return sqrt(V0 ** 2 + 2 * amps * V0 * ms / mf)


def store(amps, ms, cells=26, farad=650., mohm=.8, extra=5., v0=V0):
    """A row of supercapacitors on the bus: C and resistance of the row, peak, kg, minutes to fill with 5 A, energy left, short-circuit A."""
    c, r = farad / cells, (cells * mohm + extra) / 1000
    return dict(F=c, mohm=1000 * r, peak=v0 + amps * r + amps * ms / 1000 / c, kg=cells * .16 + 1.5, minutes=c * V0 / 5 / 60, kj=c * V0 ** 2 / 2000, short=V0 / r, cell_v=V0 / cells)


if __name__ == "__main__":
    print("| Into the half when its battery leaves | A | No protection, 20 ms, 5 mF | same, 20 mF | Supercapacitors, stop after 50 ms | stop after 500 ms |\n| --- | --- | --- | --- | --- | --- |")
    for n, a in CASES.items(): print(f"| {n} | {a:.0f} | {bare(a, 20, 5):.0f} V | {bare(a, 20, 20):.0f} V | {store(a, 50)['peak']:.1f} V | {store(a, 500)['peak']:.1f} V |")
    s = store(90, 50); print("\n" + ", ".join(f"{k} {v:.4g}" for k, v in s.items()))
    print("smaller cells, 350 F, 3.2 mohm:", {k: round(v, 1) for k, v in store(90, 50, farad=350, mohm=3.2).items()})
    print("aged row (0.8 of its capacity, twice the resistance), full battery at 60 V, stop after 50 / 500 ms:", [round(store(max(CASES.values()), ms, farad=520, mohm=1.6, v0=60.)["peak"], 1) for ms in (50, 500)])
    for n, voc, isc in (("today", 49.8, 10.74), ("highest allowed", 58., 12.)): print(n, "pair in the coldest hour", round(2 * voc * 1.05 * (1 + .0028 * 59), 1), "V")
