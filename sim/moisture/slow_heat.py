# SPDX-License-Identifier: GPL-3.0-or-later
"""What slows the heating after cooling is lost, for the least weight? The hard case of three_days.py, house at 28 C. python sim/moisture/slow_heat.py"""
import numpy as np, pandas as pd
import house as H
import three_days as D
import unit_lost as U
from house import A, glass, val, SKY_M2
G0 = H.geometry(); ROOF, GLASS = G0["roof"], G0["glass"]
BASE = dict(south=1.0, sky=1.0, side=1.0, skin=.6, u_roof=A["u_roof"], u_wall=A["u_wall"], mass=0.0, kg=0.0)
# shares are of the sun that passes the bare glass. Outside screen: total 0.05 behind the maker's reference glass, 0.10 to 0.15 kept here for edges and gaps
OPTIONS = {
    "nothing closed": {},
    "inside blinds closed, south and roof": dict(south=.55, sky=.55), "inside blinds closed, all glass": dict(south=.55, sky=.55, side=.55, kg=1),
    "outside screens, south and roof": dict(south=.15, sky=.15, kg=6), "outside screens, all glass": dict(south=.15, sky=.15, side=.15, kg=8), "outside screen, skylight only": dict(sky=.15, kg=2),
    "white roof": dict(skin_roof=.25), "white roof and walls": dict(skin=.25),
    "25 mm more roof foam": dict(u_roof=1 / (1 / A["u_roof"] + .025 / .034), kg=round(ROOF * .025 * 40, 1)), "25 mm more roof and wall foam": dict(u_roof=1 / (1 / A["u_roof"] + .025 / .034), u_wall=1 / (1 / A["u_wall"] + .025 / .034), kg=round((ROOF + G0["wall"]) * .025 * 40, 1)),
    "20 kg of wax that melts near 27 C": dict(mass=20 * 180e3 / 6, kg=24),          # 180 kJ/kg spread over 6 K, ASSUMED
    "outside screens, all glass, white roof and walls": dict(south=.15, sky=.15, side=.15, skin=.25, kg=8),
    "the same and 25 mm more roof foam": dict(south=.15, sky=.15, side=.15, skin=.25, u_roof=1 / (1 / A["u_roof"] + .025 / .034), kg=round(8 + ROOF * .025 * 40, 1))}


def forcing(site, o):
    v = H.forcing(site, "full").vapor_kg.values * .4; d = H.forcing(site, "full", A | dict(shade_pass=1.0)); d["vapor_kg"] = v; k = val("sun", "shgc_south") * A["glass_angle_dirt"]
    s, sky = d.south * k * glass("south") * o["south"], d.flat * k * SKY_M2 * o["sky"]; d["sun_garden"] = s * glass("south", True) / glass("south") * A["stay_window"] + sky * A["stay_sky"]
    d["sun_room"] = s + sky - d.sun_garden + o["side"] * k * (d.east * glass("rear") + d.north * glass("far")) + .04 * (o.get("skin_roof", o["skin"]) * o["u_roof"] * ROOF * d.flat + o["skin"] * o["u_wall"] * (13.0 * d.south + 6.0 * d.east + 18.0 * d.north))
    d["lamp"] = 0.0; d["vapor_kg"] = d.vapor_kg * np.where(d.flat > 20, .5, .25); d["src"] = D.SRC[0] + np.where(d.hour == 18, D.SRC[1], 0.0) + 2.5 / 24; return d


def passed(x, c, t0):
    if not (x > c).any(): return 99.0
    i = int(np.argmax(x > c)); lo = x[i - 1] if i else t0; return i + max(0.0, (c - lo) / max(x[i] - lo, 1e-6))


if __name__ == "__main__":
    print("glass m2", GLASS, "of it skylight", SKY_M2, "roof m2", ROOF); rows = []; shut = U.patched(*(D.SHUT + D.START(28.0, 29.0, .55))); hold = U.patched(*(D.SUMMER["shut, room unit cools only above 28 C"][0] + D.START(28.0, 29.0, .55)))
    for site in ("Phoenix", "Atlanta"):
        for name, ch in OPTIONS.items():
            o = BASE | ch; full = forcing(site, o); full = full[full.month == 7].reset_index(); a = A | D.OFF | D.HARD | dict(hp_heat_w=0.0, u_roof=o["u_roof"], u_wall=o["u_wall"], c_mass=A["c_mass"] + o["mass"]); H.run = shut; t = {}
            for hour in (6, 12): t[hour] = [H.simulate(site, opt=D.B, a=a, d=full.iloc[i:i + 48], base_w=D.STRICT_W).t_max.values for i in full.index[full.hour == hour] if i + 48 <= len(full) and full.year[i] == full.year[i + 47]]
            H.run = hold; c = []
            for y, q in full.groupby("year"): r = H.simulate(site, opt=D.B, a=a | dict(coil_fan_w=50.0, hp_evap_w=U.COOL_W), d=q, base_w=D.STRICT_W); c.append(((r.cool_w + r.fan_w).sum() / 1000 / (len(r) / 24), r.t_max.max()))
            rows.append(dict(site=site, option=name, extra_kg=o["kg"]) | {f"noon_{k}_h_to_{c_}C": f([passed(x, c_, 28.0) for x in t[12]]) for c_ in (30, 32, 35) for k, f in (("shortest", min), ("middle", np.median))} | dict(six_shortest_h_to_32C=min(passed(x, 32, 28.0) for x in t[6]), peak_48h_worst=max(x.max() for x in t[12]), cooling_kwh_day=np.mean([q[0] for q in c]), held_peak=max(q[1] for q in c)))
    T = pd.DataFrame(rows).round(2); T.to_csv(H.HERE / "slow_heat.csv", index=False, lineterminator="\n"); print(T.to_string(index=False))
