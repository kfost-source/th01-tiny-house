# SPDX-License-Identifier: GPL-3.0-or-later
"""Do the food counts of plan5_food.py (343 / 205 / 32 g a day, 316 inside the limit) still stand after what changed up to shared numbers revision 29?   python garden/still_true.py   (about 15 minutes, one process; --food: keeps the climate table)
Changes tried, one by one and together, on top of "shared drying":
  drying  as chosen in reports/gate-3/drying-duct.md: no duct, garden fan half and at most 24 minutes of drying an hour at night, exchanger's fast step 110 W more (that page's careful figure) instead of 60
  house   94 W day and night that the food study leaves out: climate machines on standby 33 W, relays 73 W instead of 12 (params/th01.yaml, power; the 12 are assumed to sit in the model's lump for automation). Their warmth in the rooms is left out
  sun     3% less on vines and trays: the fan box covers 3% of the skylight's hole. Upper bound, because the box hangs in front of the closed garden and the window's part is untouched
  lamps   2.7 umol of light per joule instead of 2.8 (28 V strips, garden-open-points.md)
"inside": all power out of the limit of 12 or 4 kWh a day beyond the sun. "on top": the drying's and the house's extra comes from the hookup besides. CALCULATED from ASSUMED yields, climate SIMULATED."""
from pathlib import Path
import sys
import pandas as pd
HERE = Path(__file__).parent; TABLE = HERE / "still_true_climate.csv"; HOUSE_W = 33 + 73 - 12


def climate():
    """First and alone, because plan5_food.py changes the house model once it runs."""
    import new_drying_climate as N
    way = N.G.P | dict(rooms=True, hush=(.4, .5), watts=110); rows = []
    for site in N.S.H.SITES:
        for plan, lamps in (("none", 1.0), ("shelves", .8), ("full", .3), ("full", .6), ("full", 1.0), ("full", 1.25)):
            d = N.S.forcing(site, plan, lamps=lamps); days = d.groupby("month").size() / 24; mol = (d.vapor_kg + d.vapor_room).groupby(d.month).sum() / days / N.S.A["vapor_l_mol"]; lamp = (d.lamp + d.lamp_room).groupby(d.month).sum() / days / 1000 * N.S.H.MOLKWH
            a, b = N.monthly(N.S.simulate(site, 30, "both", True, d)), N.monthly(N.G.simulate(site, d=d, **way))
            rows += [dict(site=site, month=m, way="final", plants=plan, lamps=lamps, mol=mol[m], lamp_mol=lamp[m], more_kwh=b.house[m] - a.house[m], in_band=b.band[m], share_silent=1.0) for m in range(1, 13)]
        print(site, flush=True)
    pd.DataFrame(rows).round(3).to_csv(TABLE, index=False, lineterminator="\n")


def food():
    import plan5_food as P
    read, light, damp, lamp0 = pd.read_csv, P.light, P.damp, P.W.LAMPS["expected"]; now = {}
    def table(f, *a, **k): return pd.concat([read(f, *a, **k), read(TABLE)]) if Path(f).name == "new_drying_climate.csv" else read(f, *a, **k)
    def sun(name, site): v, r = light(name, site); return v * now["sun"], r * now["sun"]
    def with_house(g, site):
        damp(g, site); w = now["house"]; inner, books = P.W.climate, P.F.dispatch
        if not w: return
        def cl(a): k, o = inner(a); return k, {m: q | dict(pv=q["pv"] - (0 if g.get("top") else w * .024)) for m, q in o.items()}
        P.W.climate, P.F.dispatch = cl, lambda r, *b, **k: books(r.assign(total_w=r.total_w + w * (1 + P.D.LF)), *b, **k)
    P.pd.read_csv, P.light, P.damp = table, sun, with_house
    TRY = {"as counted on 25 December": {}, "drying": dict(way="final"), "house": dict(house=HOUSE_W), "sun": dict(sun=.97), "lamps": dict(lamps=2.7), "all four": dict(way="final", house=HOUSE_W, sun=.97, lamps=2.7)}; rows = []
    for name, t in TRY.items():
        now.update(house=t.get("house", 0), sun=t.get("sun", 1.0)); P.W.LAMPS["expected"] = t.get("lamps", lamp0)
        for reading, g in (("inside", P.DUO), ("on top", P.DUO | P.TOP)):
            P.CASES["now"] = g | dict(way=t.get("way", "pick"))
            for power in (P.A, P.B) + ((P.C_,) if reading == "inside" else ()):
                for site in P.D.SITES: r = P.one(("now", power, site)); rows.append(dict(change=name, reading=reading, outside_power=power, site=site, **{k: round(float(r[k]), 1) for k in ("grams", "outside_kwh_year", "outside_kwh_day_worst", "lamps_kwh", "in_band") if k in r}))
        print(name, flush=True)
    T = pd.DataFrame(rows); T.to_csv(HERE / "still_true.csv", index=False, lineterminator="\n")
    for c in ("grams", "outside_kwh_year", "outside_kwh_day_worst", "in_band"): p = T.pivot_table(index=["outside_power", "reading", "change"], columns="site", values=c, sort=False); p["mean"] = p.mean(axis=1); print(c); print(p.round(1).to_string())


if __name__ == "__main__":
    if "--food" not in sys.argv: import subprocess; subprocess.run([sys.executable, __file__, "--climate"], check=True) if "--climate" not in sys.argv else climate()
    if "--climate" not in sys.argv: food()
