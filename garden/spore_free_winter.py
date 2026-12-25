# SPDX-License-Identifier: GPL-3.0-or-later
"""Winter without mushrooms: what else gives food in the darkest months, for how much light, power and work? (SYS-014)

Run:  python garden/spore_free_winter.py      (a few seconds)
Uses solve() of garden/crop_optimizer.py unchanged, in its winter mode, with the mushrooms and their care time taken out. Minneapolis and Seattle, November to February.
CALCULATED from ASSUMED yields."""
import sys
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
LAMP = 2.9                                                                     # umol/J, lamp bars chosen by the electrical study (provisional)
# name, m2 of shelves, m2 of shoots, most m2 of one crop. The winter mode of the brief allows 0.5 of one crop; 1.0 lets lettuce and chard fill the shelves
CASES = [("today's winter mode, mushrooms gone", 1.0, .5, .5), ("shelves half opened", 1.5, .5, 1.0), ("shelves opened to 2.0 m2", 2.0, .5, 1.0), ("all 2.5 m2 of shelves open, 0.5 m2 a crop", 2.5, .5, .5), ("all 2.5 m2 of shelves open", 2.5, .5, 1.0), ("today's winter mode and 0.3 m2 more shoots", 1.0, .8, .5), ("all shelves open and 0.3 m2 more shoots", 2.5, .8, 1.0)]


def run():
    import crop_optimizer as C, spare_weight as W
    W.lamps(LAMP); C.MUSH.update({k: 0 for k in C.MUSH}); R = []; months = {k: v for k, v in C.climate().items() if k[0] in ("Minneapolis", "Seattle") and k[1] in (11, 12, 1, 2)}
    for name, shelves, shoots, cap in CASES:
        for y in ("low", "exp", "high"):
            for (s, m), cl in months.items():
                o = C.WINTER | dict(area=C.WINTER["area"] | dict(shelves=shelves, microgreens=shoots), cap=cap, mushroom_labor=0.0, min_crops=5)
                r = C.solve(cl, y, o, goal="grams", grid=True, winter=True, extra=False)
                R.append(dict(case=name, yields=y, site=s, month=m, grams=r["grams"], mol=r["mol"], lamp_kwh=r["lamp_kwh"], climate_kwh=r["climate_kwh"], care_min=r["care_min"], outside_kwh=max(0.0, r["lamp_kwh"] + r["climate_kwh"] - r["left_kwh"]), mix=", ".join(f"{c} {x['m2']:.1f}" for c, x in r["mix"].items())))
    return pd.DataFrame(R)


if __name__ == "__main__":
    d = run(); q = d.groupby(["case", "yields"], sort=False); t = q[["mol", "lamp_kwh", "climate_kwh", "care_min"]].mean().xs("exp", level="yields"); g = q.grams.mean().unstack("yields").loc[t.index]
    t["outside_mean"], t["outside_worst"] = (getattr(d[d.yields == "exp"].groupby("case", sort=False).outside_kwh, f)() for f in ("mean", "max")); t["kwh"] = t.lamp_kwh + t.climate_kwh; t["more_kwh"] = t.kwh - t.kwh.iloc[0]; t = pd.concat([g[["low", "exp", "high"]].round(0), t.round(2), d[d.yields == "exp"].drop_duplicates("case").set_index("case").mix], axis=1)
    t.to_csv(HERE / "spore_free_winter.csv"); print(t.to_string())
