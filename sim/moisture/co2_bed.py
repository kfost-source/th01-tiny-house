# SPDX-License-Identifier: GPL-3.0-or-later
"""Carbon dioxide in the closed bed space over the truck, two people asleep, eight hours. Two rooms, well mixed. python sim/moisture/co2_bed.py"""
import numpy as np, pandas as pd
OUT, GEN = 420.0, 2 * 0.0036          # ppm; L/s for two adults asleep, 0.0036 each, Persily and de Jonge 2017, table 5 (seen in a search extract)
HOUSE = 24.0                          # m3 of the rest of the gooseneck's rooms, ASSUMED from 8.6 m body; the old body has 29
LEAK = 0.2                            # air changes an hour through gaps, as in the house model, ASSUMED
LINK = {"open": 60.0, "curtain": 15.0, "door with a 100 cm2 gap": 4.0, "tight door": 0.5}      # L/s of air each way between bed space and house, ASSUMED


def night(vol, link, fan_bed, fan_house, start=800.0, hours=8.0, leak=LEAK, dt=20.0, awake_house=0.0):
    """fan_bed and fan_house: fresh air blown into each, L/s. What enters the bed space leaves through the house."""
    b = h = start; t = 0.0; out = []; lb, lh = leak * vol / 3.6, leak * HOUSE / 3.6
    while t < hours * 3600:
        db = GEN * 1e6 + (fan_bed + lb) * (OUT - b) + link * (h - b); dh = awake_house * 1e6 + (fan_house + lh) * (OUT - h) + link * (b - h) + fan_bed * (b - h)
        b += dt * db / (vol * 1000); h += dt * dh / (HOUSE * 1000); t += dt; out.append((t / 3600, b, h))
    return np.array(out)


if __name__ == "__main__":
    rows = []
    for vol in (5.0, 7.0, 10.0):
        for name, link in LINK.items():
            for fan, (fb, fh) in {"15 L/s into the house": (0, 15), "10 L/s into the bed space, 5 into the house": (10, 5), "5 L/s into the bed space, 10 into the house": (5, 10), "fan stopped": (0, 0), "fan stopped, half the leaks": (0, 0)}.items():
                x = night(vol, link, fb, fh, leak=LEAK / 2 if "half" in fan else LEAK); first = lambda c: round(float(x[np.argmax(x[:, 1] > c), 0]), 1) if (x[:, 1] > c).any() else None
                rows.append(dict(bed_space_m3=vol, link=name, fan=fan, ppm_after_1h=x[179, 1], ppm_after_8h=x[-1, 1], hours_to_2500=first(2500), hours_to_5000=first(5000), house_after_8h=x[-1, 2]))
    T = pd.DataFrame(rows).round(1); T.to_csv(__file__.replace(".py", ".csv"), index=False, lineterminator="\n"); print(T.to_string(index=False))
    print("hand check, tight door, no link, 7 m3, leaks only, in the end:", OUT + GEN * 1e6 / (LEAK * 7 / 3.6), "| 10 L/s into the bed space:", OUT + GEN * 1e6 / (10 + LEAK * 7 / 3.6))
