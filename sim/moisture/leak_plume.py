# SPDX-License-Identifier: GPL-3.0-or-later
"""Refrigerant falling from a trough or slot: strongest gas at a distance below, in still air, as share of the burnable limit. python sim/moisture/leak_plume.py
Line plume turned upside down: flow per metre = 0.34 B^(1/3) z on both sides together, half of that along a wall; centre 1.4 times the mean (textbook numbers from memory, ASSUMED). R-454B 2.56 kg/m3, limit 0.297 kg/m3 (Ohio code table). CALCULATED, no test."""
import pandas as pd
import house as H
GAS, AIR, LFL = 2.56, 1.19, .297


def share(z, wide, minutes, kg=.49, wall=False, start=1.0):
    """start: strength of the gas where it leaves, 1 = pure, otherwise share of pure gas"""
    q = kg / minutes / 60 / GAS / wide; b = 9.81 * (GAS - AIR) / AIR * q; flow = q / start + .34 * b ** (1 / 3) * z * (.5 if wall else 1.0)
    return min(1.4 * q / flow, start) * GAS / LFL


if __name__ == "__main__":
    T = pd.DataFrame([dict(below_m=z, over_m=w, minutes=m, pct_free=100 * share(z, w, m), pct_along_wall=100 * share(z, w, m, wall=True)) for w in (.1, .3, 1.0, 3.0) for m in (4., 1.) for z in (.3, 1.0, 1.9)]).round({"pct_free": 0, "pct_along_wall": 0})
    T.to_csv(H.HERE / "leak_plume.csv", index=False, lineterminator="\n"); print(T.to_string(index=False))
    print("garden gas at 30% of the limit leaving the slot, 0.5 m lower: at most 30%; spread through the house:", round(.49 / 33.2 / LFL, 3))
