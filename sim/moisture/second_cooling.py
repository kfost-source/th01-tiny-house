# SPDX-License-Identifier: GPL-3.0-or-later
"""Every climate unit dead on a hot day: can something small hold the sleeping place at 35 C and a wet bulb of 26 C (SAF-21)? python sim/moisture/second_cooling.py
Hour by hour in three Julys, steady heat balance without the help of stored coolness, two people inside, outside screens shut. CALCULATED from ASSUMED inputs."""
import numpy as np, pandas as pd
import bed_space as B
import garden_screens as S
import house as H
import three_days as D
import unit_lost as U
EFF, RHO = .75, 1.206            # a wet pad's share of the way to the wet bulb, ASSUMED; J/L K
def wet_bulb(t, rh):             # Stull 2011, C and percent
    return t * np.arctan(.151977 * (rh + 8.313659) ** .5) + np.arctan(t + rh) - np.arctan(rh - 1.676331) + .00391838 * rh ** 1.5 * np.arctan(.023101 * rh) - 4.686035
def rh_of(t, w, p): return np.minimum(100., 100 * w / np.array([H.wrh(a, 1.0, b) for a, b in zip(t, p)]))


if __name__ == "__main__":
    rows = []; g = H.geometry()
    # behind the curtain only the cloth itself warms the space: the fan pushes air out through its gaps
    for site in ("Phoenix", "Atlanta"):
        d = S.sun(site, 1.0, S.DENSE, S.DENSE); d = d[d.month == 7]; to, wo, p = (d[k].values for k in ("temp_air", "wo", "pressure")); wb = wet_bulb(to, rh_of(to, wo, p))
        H.run = U.patched(*(D.SHUT + D.START(28.0, 29.0, .5))); a = H.A | D.OFF | D.HARD | dict(hp_heat_w=0.0); rest = H.simulate(site, opt=D.B, a=a, d=d, base_w=20.0).t_room.values      # everything else in the house left alone and shut
        sun_bed = .15 * H.val("sun", "shgc_south") * .8 * B.WIN * d.east.values + .04 * .25 * (.27 * B.ROOF * d.flat.values + .29 * B.L * B.Z * (d.south.values + d.north.values)); sun_all = d.sun_room.values + d.sun_garden.values
        for place, ua, load, walls in (("closed bed space", B.ua(), 150 + 20 + sun_bed + (.8 * B.OPEN + 4 * B.RHO) * rest, .8 * B.OPEN + 4 * B.RHO), ("bed space behind a curtain", B.ua(), 150 + 20 + sun_bed + 4.0 * B.OPEN * rest, 4.0 * B.OPEN), ("whole house", g["ua"] + H.val("air", "leakage") * g["vol"] / 3.6 * RHO, 150 + 40 + sun_all, 0.0)):
            for way, flow, eff in (("fan only", 60, 0.), ("fan and wet pad", 60, EFF), ("fan and wet pad", 100, EFF), ("fan only", 300, 0.), ("fan and wet pad", 300, EFF)):
                if (flow > 100) != (place == "whole house"): continue
                ts = to - eff * (to - wb); dw = eff * (to - wb) * 1006 / 2.45e6; t = (flow * RHO * ts + ua * to + load) / (flow * RHO + ua + walls); w = wo + dw + 0.075 * 2 / 3600 / (flow * 1.2e-3); inside = wet_bulb(t, rh_of(t, w, p)); day = pd.Series(flow * 1.2e-3 * dw * 3600).rolling(24).sum()
                rows.append(dict(site=site, place=place, way=way, l_s=flow, highest_c=t.max(), hours_over_35=(t > 35).mean() * 100, highest_wet_bulb=inside.max(), wet_bulb_over_26_pct=(inside > 26).mean() * 100, both_ok_pct=((t <= 35) & (inside <= 26)).mean() * 100, water_l_day_max=day.max()))
        print(site, "outdoors at most", to.max(), "wet bulb at most", round(wb.max(), 1))
    T = pd.DataFrame(rows).round(1).rename(columns=dict(hours_over_35="over_35_pct")); T.to_csv(H.HERE / "second_cooling.csv", index=False, lineterminator="\n"); print(T.to_string(index=False))
    q = .060; ts, wb = 50 - EFF * (50 - 24), 24; print("Phoenix at 50 C and a wet bulb of 24 C, closed bed space, 60 L/s:", round((60 * RHO * ts + B.ua() * 50 + 150 + 20 + 60 + (.8 * B.OPEN + 4 * B.RHO) * 47) / (60 * RHO + B.ua() + .8 * B.OPEN + 4 * B.RHO), 1))
