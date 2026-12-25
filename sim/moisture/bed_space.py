# SPDX-License-Identifier: GPL-3.0-or-later
"""The bed space over the truck on its own, gooseneck with bed over the truck: share of the cooling in a Phoenix heat, what 500 W does at -30 C, and its air with a small supply fan. Hourly heat balance, two rooms. python sim/moisture/bed_space.py"""
import numpy as np, pandas as pd
import co2_bed as C
import garden_screens as S
import house as H
import three_days as D
import unit_lost as U
L, W, Z = 2.65, 2.146, 1.377        # m: raised part from the shared numbers, inside width of the old body
FLOOR, ROOF, OPEN = 5.4, 5.4, W * Z  # m2; OPEN: opening to the rooms
WIN = 0.9                            # m2 of glass: one window and the way out, ASSUMED
WALL = 2 * L * Z + W * Z - WIN; UW = H.val("sun", "u_window")
def ua(extra=1.0): return (FLOOR * .29 + ROOF * .27 + WALL * .29) * extra + WIN * UW
RHO = 1.2 * 1006 / 1000              # W per L/s and K
LINK = {"insulated door or panel": (.8, 4.0), "curtain": (4.0, 15.0)}      # W/m2K through it, L/s of air past it each way; ASSUMED


def cooling():
    """Mean and peak sensible load of the bed space at 27 C while the rest of the house is left to heat up, against the whole house at 27 C."""
    d = S.sun("Phoenix", 1.0, S.DENSE, S.DENSE); d = d[(d.day >= "2023-07-17") & (d.day < "2023-07-20")]; a = H.A | D.OFF | D.HARD | dict(hp_heat_w=0.0); rows = []
    hold = ("qcool = clip(tr - 25.0, 0.0, 1.0) * qmax", "qcool = clip(tr - 26.5, 0.0, 1.0) * qmax"); H.run = U.patched(*(D.SHUT + (hold,) + D.START(27.0, 27.5, .55))); whole = H.simulate("Phoenix", opt=D.B, a=a | dict(coil_fan_w=50.0, hp_evap_w=U.COOL_W), d=d, base_w=D.STRICT_W)
    H.run = U.patched(*(D.SHUT + D.START(32.0, 33.0, .45))); rest = H.simulate("Phoenix", opt=D.B, a=a, d=d, base_w=D.STRICT_W).t_room.values; to = d.temp_air.values
    sun = .15 * H.val("sun", "shgc_south") * .8 * WIN * d.east.values + .25 * .04 * (.27 * ROOF * d.flat.values + .29 * (L * Z) * (d.south.values + d.north.values) + .29 * W * Z * d.east.values)     # screened window, light colour
    cop = (whole.evap_w.sum() / whole.cool_w.sum())
    for name, (up, air) in LINK.items():
        for fresh, rec in ((10.0, .75), (10.0, 0.0)):
            sensible = ua() * (to - 27) + (up * OPEN + air * RHO) * (rest - 27) + fresh * RHO * (1 - rec) * (to - 27) + sun + 150 + 10; q = np.clip(sensible, 0, None) * 1.15      # 15% for damp air, ASSUMED
            rows.append(dict(closure=name, fresh_l_s=fresh, recovery=rec, load_mean_w=q.mean(), load_peak_w=q.max(), whole_mean_w=whole.evap_w.mean(), whole_peak_w=whole.evap_w.max(), share_of_cooling_pct=100 * q.mean() / whole.evap_w.mean(), electric_mean_w=q.mean() / cop + 50, whole_electric_mean_w=(whole.cool_w + whole.fan_w).mean(), rest_of_house_mean_c=rest.mean(), rest_high_c=rest.max()))
    return pd.DataFrame(rows)


def cold(to=-30.0, heat=500.0, people=140.0, fresh=10.0, rec=0.0, link="insulated door or panel", extra=1.0):
    """Steady temperatures of the bed space and of the unheated rest of the house."""
    up, air = LINK[link]; g = H.geometry(); k = up * OPEN + air * RHO; kb = ua(extra) + fresh * RHO * (1 - rec); kh = (g["ua"] - g["ua_wheel_covers"]) * extra + H.val("air", "leakage") * g["vol"] / 3.6 * RHO + 5 * RHO * (1 - rec)
    A_ = np.array([[kb + k, -k], [-k, kh + k]]); b = np.array([heat + people + kb * to, 60.0 + kh * to]); return np.linalg.solve(A_, b), kb, k


if __name__ == "__main__":
    print("bed space W/K without air:", round(ua(), 1), "volume", round(L * W * Z, 1)); T = cooling().round(1); T.to_csv(H.HERE / "bed_space_cooling.csv", index=False, lineterminator="\n"); print(T.T.to_string()); rows = []
    for link in LINK:
        for rec in (.75, 0.0):
            for heat in (0, 250, 500, 750, 1000):
                for extra in (1.0, 1.15): (b, h), kb, k = cold(heat=heat, rec=rec, link=link, extra=extra); rows.append(dict(closure=link, recovery=rec, heat_w=heat, shell=extra, bed_c=b, rest_c=h))
    T = pd.DataFrame(rows).round(1); T.to_csv(H.HERE / "bed_space_cold.csv", index=False, lineterminator="\n"); print(T.pivot_table(index=["closure", "recovery", "shell"], columns="heat_w", values="bed_c").to_string()); print("rest of house:", T.pivot_table(index=["closure", "recovery"], columns="heat_w", values="rest_c").round(1).to_string())
    for name, link, fb, fh in (("ventilator off, supply fan 10 L/s to the rooms, transfer fan 30 L/s, curtain", 45, 0, 10), ("the same, 15 L/s of fresh air", 45, 0, 15), ("supply fan failed, transfer fan on", 45, 0, 0), ("transfer fan failed, curtain", 15, 0, 10), ("10 L/s blown straight in, insulated door", 4, 10, 0), ("hand vent 5 L/s, insulated door", 4, 5, 0)):
        x = C.night(7.4, link, fb, fh); print(name, "| ppm in the bed space after 8 h", round(x[-1, 1]), "rooms", round(x[-1, 2]), "| 2,500 after h", round(float(x[np.argmax(x[:, 1] > 2500), 0]), 1) if (x[:, 1] > 2500).any() else None)
    m = H.weather("Minneapolis").temp_air; print("Minneapolis hours a year under -30 C:", (m < -30).sum() / 3, "longest run", max((m < -30).astype(int).groupby((m >= -30).cumsum()).sum()), "| hand vent, two openings of 100 cm2, 1.2 m apart, L/s at 45, 20 and 10 K:", [round(600 * .01 * (9.81 * 1.2 * t / 280) ** .5, 1) for t in (45, 20, 10)])
