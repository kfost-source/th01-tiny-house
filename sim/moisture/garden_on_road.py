# SPDX-License-Identifier: GPL-3.0-or-later
"""The closed garden on a summer day on the road, units and lamps off: how hot after 2, 5, 10 hours? python sim/moisture/garden_on_road.py
Two boxes, garden and rooms, both 22 C at the start. Heat stores and losses of house.py (old body), road wind raises the outer loss by 20% (ASSUMED), 60 kg of water and roots in the garden (ASSUMED).
Bare: outside screens are in on the road. Screened: 5% of the sun, only to compare. Sun on the window: mean of four directions, because the road turns. A closed wet garden is damp, so its plants give no cooling (cautious).
Outdoor air: 100 L/s through the garden and out; with a wet pad it loses 70% of the way to the wet bulb. CALCULATED."""
import numpy as np, pandas as pd
import house as H
import second_cooling as C
g = H.geometry(); A = H.A; WATER = 60 * 4186.; WIND = 1.2


def drive(site, d, start, way="closed", screen=1.0, hours=10, cool=False):
    k = H.val("sun", "shgc_south") * A["glass_angle_dirt"] * screen; s4 = (d.south + d.east + d.north + d.west) / 4; gl = H.glass("south"); gg = H.glass("south", True)
    sg = k * (s4 * gg * A["stay_window"] + d.flat * H.SKY_M2 * A["stay_sky"]); sr = k * (s4 * (gl + H.glass("rear") + H.glass("far")) + d.flat * H.SKY_M2) - sg
    to = d.temp_air.values; wb = C.wet_bulb(to, d.relative_humidity.values); ti = {"outdoor air": to, "outdoor air, wet pad": to - .7 * (to - wb)}.get(way); x = np.arange(len(d)); f = lambda q, t: np.interp(t, x, np.asarray(q, float))
    G = R = W = 22.0; out = {}; e = 0.0
    for i in range(hours * 60 + 1):
        t = start + i / 60
        if i in (120, 300, 600): out[f"after_{i // 60}_h"] = G; out[f"roots_{i // 60}_h"] = W
        T = f(to, t); qg = f(sg, t) + 33 * (R - G) + WIND * g["ua_garden"] * (T - G) + 80 * (W - G); qr = f(sr, t) + 33 * (G - R) + (WIND * (g["ua"] - g["ua_garden"]) + 12) * (T - R)
        if ti is not None: qg += 120 * (f(ti, t) - G)
        if cool: need = max(0., qg - (25 - G) * 6e5 / 600) if G >= 24.9 else 0.; e += need / 2.6 / 60; qg -= need; out["cooling_w"] = max(out.get("cooling_w", 0), need)
        G += 60 * qg / A["c_garden"]; W += 60 * 80 * (G - W) / WATER; R += 60 * qr / (A["c_room"] + A["c_mass"])
    if cool: out["kwh_10_h"] = e / 1000 + .06 * hours
    return out | dict(rooms_10_h=R)


if __name__ == "__main__":
    import pvlib
    rows = []
    for site in ("Phoenix", "Atlanta", "Denver"):
        d = H.weather(site); sp = pvlib.solarposition.get_solarposition(d.index + pd.Timedelta("30min"), *H.SITES[site]); d["west"] = pvlib.irradiance.get_total_irradiance(90, 270, sp.apparent_zenith.values, sp.azimuth.values, d.dni.values, d.ghi.values, d.dhi.values, albedo=.2, model="isotropic")["poa_global"] if False else d.east.values[::1] * 0 + d.groupby("day").east.transform(lambda q: q.values[::-1] if len(q) == 24 else q.values).values
        july = d[d.month == 7]; top = july.groupby("day").temp_air.max(); goal = 40 if site == "Phoenix" else top.quantile(.9); day = (top - goal).abs().idxmin(); q = d[d.day == day]
        for name, kw in (("closed, bare glass", {}), ("closed, screened", dict(screen=.05)), ("outdoor air 100 L/s", dict(way="outdoor air")), ("outdoor air and wet pad", dict(way="outdoor air, wet pad")), ("climate unit holds 25", dict(cool=True))):
            for start in (5, 9): rows.append(dict(site=site, day_max=top[day], way=name, start=start) | drive(site, q, start, **kw))
    T = pd.DataFrame(rows).round(1); T.to_csv(H.HERE / "garden_on_road.csv", index=False, lineterminator="\n"); print(T.to_string(index=False))
