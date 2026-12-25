# SPDX-License-Identifier: GPL-3.0-or-later
"""After a refrigerant leak into the rooms: what does each fan do to the gas at the bed? python sim/moisture/leak_fans.py
Three boxes: a layer 0.3 m deep on the room floor, the air above it, the bed space. 0.49 kg in one minute. The layer mixes upward with a time of 5 or 30 minutes (ASSUMED). A fan that takes room air is taken to take it from the layer, the worst place. CALCULATED."""
import pandas as pd
import house as H
from garden_leak import GAS, KG, LFL
ROOM, FLOOR, BED = 29.0, 13.8, 7.8
LOW = FLOOR * .3


def run(bed_fan=0.0, fresh=0.0, exchanger=0.0, unit=0.0, mix_min=30.0, past=15.0, minutes=60, low_intake=True):
    lo = up = bed = 0.0; top = 0.0; dt = .5; out = {}
    for i in range(int(minutes * 60 / dt)):
        src = KG / 60 if i * dt < 60 else 0.0; k = LOW / (mix_min * 60) + unit / 1000; q = bed_fan / 1000; f = fresh / 1000; x = exchanger / 1000; p = past / 1000; c = lo if low_intake else up
        # fans 1 and 2 blow fresh air into the rooms; the same amount leaves from the upper air, which is the cautious side
        dlo = src + k * (up - lo) + (q * (up - c) if low_intake else 0); dup = k * (lo - up) + (q + p + f) * (bed - up) + q * (up - up) - (f + x) * up; dbed = q * (c - bed) + p * (up - bed) - f * bed
        lo += dt * dlo / LOW; up += dt * dup / (ROOM - LOW); bed += dt * dbed / BED; top = max(top, bed)
        if i * dt in (300, 1200, 3599.5): out[f"rooms_{i * dt / 60:.0f}_min"] = 100 * up / LFL; out[f"floor_{i * dt / 60:.0f}_min"] = 100 * lo / LFL
    return dict(bed_highest=100 * top / LFL, bed_after_1_h=100 * bed / LFL) | out


if __name__ == "__main__":
    rows = []
    for mix in (5.0, 30.0):
        for name, kw in (("all fans off", {}), ("fan 1, 15 L/s", dict(exchanger=15)), ("fan 2, 10 L/s", dict(exchanger=10)), ("fans 1 and 2", dict(exchanger=25)), ("fans 1 and 2, bed fan 30 L/s with its intake at the floor", dict(exchanger=25, bed_fan=30)), ("bed fan alone, intake at the floor", dict(bed_fan=30)), ("bed fan alone, intake high", dict(bed_fan=30, low_intake=False)), ("fans 1 and 2 and the other unit 110 L/s", dict(exchanger=25, unit=110))): rows.append(dict(mixing_min=mix, fans=name) | run(mix_min=mix, **kw))
    T = pd.DataFrame(rows).round(1); T.to_csv(H.HERE / "leak_fans.csv", index=False, lineterminator="\n"); print(T.to_string(index=False))
