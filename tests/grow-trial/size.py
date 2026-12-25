# SPDX-License-Identifier: GPL-3.0-or-later
"""Grow trial: what each bed should give, its power, water and price.   Run: python tests/grow-trial/size.py
Expected harvests use garden/crops.csv as it is, so the trial tests exactly the numbers that the food plan rests on. CALCULATED from ASSUMED yields."""
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent; G = HERE.parent.parent / "garden"
C = pd.read_csv(G / "crops.csv").set_index("crop"); S = pd.read_csv(G / "crop_calendar.csv").set_index("crop")
WEEKS = 18; LAND, VAPOR, RATE = .90, .17, .1817                                # share of light on the leaves, L per mol (garden model), USD per kWh: EIA average September 2026, preliminary, quoted by globaloilshock.com
# stage, crop, m2, mol/m2/day, lamp umol/J
BEDS = [(1, "lettuce", .25, 14, 2.5), (1, "chard", .15, 14, 2.5), (1, "basil", .10, 14, 2.5), (1, "pea_shoot", .26, 11, 2.5), (1, "radish_microgreen", .13, 11, 2.5), (2, "cucumber", .35, 20, 2.7), (2, "tomato", .15, 20, 2.7), (2, "potato", .25, 25, 2.5)]


def earned(c, stop):
    """Bed days whose harvest has been picked by day `stop`. A plant earns every day but hands over only from its first picking on, so a trial that stops early must not be judged by the full-cycle average."""
    z = S.loc[c]; t = stop - int(z.nursery_days); first, win = int(z.first_harvest_days), int(z.harvest_days); cyc = first + win
    if c == "lettuce": return 26 / 3 * max(0, (t - first) // 9 + 1)            # a third of the tub is planted every 9 days and taken whole after 26
    if z.loop == "water": return t // cyc * cyc                                # trays are cut whole
    if c == "potato": return cyc if t >= cyc else 0
    full, rest = divmod(max(t, 0), cyc); return full * cyc + max(0, rest - first) / win * cyc


def beds():
    R = []
    for st, c, a, dli, eff in BEDS:
        z = S.loc[c]; first = int(z.first_harvest_days)
        mol = a * dli; g = {y: mol * C.loc[c, f"yield_{y}"] for y in ("low", "exp", "high")}
        R.append(dict(stage=st, crop=c, m2=a, mol_m2_day=dli, ppfd=round(dli / z.photoperiod_h / .0036), hours=z.photoperiod_h, first_pick_day=int(z.nursery_days) + first, **{f"g_day_{k}": round(v, 1) for k, v in g.items()}, **{f"week{w}_kg_{k}": round(v * earned(c, 7 * w) / 1000, 2) for w in ((9, WEEKS) if st == 1 else (WEEKS,)) for k, v in g.items()}, lamp_kwh_day=round(mol / LAND / eff / 3.6, 2), water_l_day=round(mol * VAPOR, 2)))
    return pd.DataFrame(R)


def money():
    q = pd.read_csv(HERE / "shopping.csv"); q["usd"] = q.qty * q.unit_usd; return q.groupby("stage").usd.sum()



def small():
    """Smallest useful trial: lettuce, chard and one pea tray under one lamp for 9 weeks."""
    beds_ = (("lettuce", .25, 14), ("chard", .15, 14), ("pea_shoot", .13, 11)); q = pd.read_csv(HERE / "shopping-small.csv"); goods = (q.qty * q.unit_usd).sum(); mol = sum(a * d for _, a, d in beds_)
    kwh = (mol / LAND / 2.5 / 3.6 + .1) * 63; v = pd.read_csv(G / "year/vt21_mean.csv").set_index("crop").exp; share = v[[c for c, *_ in beds_]].sum() / v.drop("oyster_mushroom").sum()
    return dict(m2=sum(a for _, a, _ in beds_), lamp_umol_s=mol / LAND / 16 / .0036, kwh=kwh, power_usd=kwh * RATE, goods_usd=goods, usd=goods * 1.12, share_of_plant_harvest=share, water_l_day=mol * VAPOR, kg={c: [round(a * d * C.loc[c, f"yield_{y}"] * earned(c, 63) / 1000, 2) for y in ("low", "exp", "high")] for c, a, d in beds_})


if __name__ == "__main__":
    B = beds(); B.to_csv(HERE / "expected.csv", index=False); print(B.to_string(index=False)); m = money(); print(m.round(0).to_string())
    for st in (1, 2):
        q = B[B.stage <= st]; fans = .25 * st; kwh = q.lamp_kwh_day.sum() + fans; wk = 9 if st == 1 else WEEKS; usd = sum(m.get(str(k), m.get(k, 0)) for k in range(1, st + 1))
        print(f"up to stage {st}: {q.m2.sum():.2f} m2, {kwh:.1f} kWh/day with {fans} for pumps and fans, {wk} weeks {kwh * 7 * wk:.0f} kWh = {kwh * 7 * wk * RATE:.0f} USD, {q.water_l_day.sum():.1f} L/day into the air, goods {usd:.0f} USD, with 12% for tax and shipping {usd * 1.12:.0f}")
    print("small trial:", small())
