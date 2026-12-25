# SPDX-License-Identifier: GPL-3.0-or-later
"""Shore power, both electric heaters (2,250 W) in the rooms and none in the bed space: how warm is the bed? python sim/moisture/bed_far_heater.py
Steady two-room balance from bed_space.py, shell 15% leakier, two sleepers of 70 W, rooms held at 18 C while the heaters can. CALCULATED; air through the openings is ASSUMED."""
import numpy as np, pandas as pd
import bed_space as B
import house as H
AIR = {"door open": (4.0, 100.0), "door open, bed fan on": (4.0, 130.0), "curtain": (4.0, 15.0), "curtain, bed fan on": (4.0, 45.0), "door shut": (.8, 4.0), "door shut, bed fan on": (.8, 34.0)}      # W/m2K through it, L/s each way


def bed(to, name, fresh_bed, fresh_rooms, heat=2250.0, extra=1.15, sleepers=140.0):
    up, air = AIR[name]; g = H.geometry(); k = up * B.OPEN + air * B.RHO; kb = B.ua(extra) + fresh_bed * B.RHO; kh = (g["ua"] - g["ua_wheel_covers"]) * extra + H.val("air", "leakage") * g["vol"] / 3.6 * B.RHO + fresh_rooms * B.RHO
    b, h = np.linalg.solve(np.array([[kb + k, -k], [-k, kh + k]]), np.array([sleepers + kb * to, heat + 60 + kh * to]))
    if h > 18: h = 18.0; b = (sleepers + kb * to + k * h) / (kb + k)
    return b, h


if __name__ == "__main__":
    rows = []
    for name in AIR:
        for where, fb, fh in (("fresh air to the rooms", 0., 10.), ("fresh air straight to the bed", 10., 0.)):
            r = dict(opening=name, fresh=where)
            for to in (-15., -20., -25., -30., -34.): r[f"bed_{to:.0f}"], r[f"rooms_{to:.0f}"] = bed(to, name, fb, fh)
            for limit in (16, 15, 12):
                t = 0.0
                while t > -45 and bed(t, name, fb, fh)[0] >= limit: t -= .5
                r[f"bed_{limit}_down_to"] = t + .5
            rows.append(r)
    T = pd.DataFrame(rows).round(1); T.to_csv(H.HERE / "bed_far_heater.csv", index=False, lineterminator="\n"); print(T.to_string(index=False))
