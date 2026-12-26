# SPDX-License-Identifier: GPL-3.0-or-later
"""Hours at 40 to 60% humidity in Minneapolis at the light that floor plan 5's plants really get, with the drying duct and without (reports/gate-3/drying-duct.md). Same method as plan5_food.py: a curve over light for each month, read at the light the food plan gives.
python garden/drying_no_duct.py   (about 5 minutes, one process; needs _scratch/weather). SIMULATED from ASSUMED inputs."""
import numpy as np, pandas as pd
import new_drying_climate as N

DAYS, SITE = [31, 28.25, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31], "Minneapolis"
WAY = {"with the duct": N.G.P, "without": N.G.P | dict(rooms=True), "without, garden fan half at night, 24 minutes": N.G.P | dict(rooms=True, hush=(.4, .5))}


def curves():
    """First, because plan5_food.py changes the house model once it runs."""
    out = {w: {m: [] for m in range(1, 13)} for w in WAY}
    for plan, lamps in N.LEVELS[1:]:
        d = N.S.forcing(SITE, plan, lamps=lamps); mol = (d.vapor_kg + d.vapor_room).groupby(d.month).sum() / (d.groupby("month").size() / 24) / N.S.A["vapor_l_mol"]
        for w, c in WAY.items():
            q = N.monthly(N.G.simulate(SITE, d=d, **c))
            for m in out[w]: out[w][m].append((mol[m], q.band[m]))
    return out


if __name__ == "__main__":
    C = curves(); import plan5_food as F
    for case in ("shared drying, on top", "shared drying, 80% lamps in damp places, on top"):
        r = F.one((case, F.A, SITE)); t = pd.DataFrame(F.F.one(("6 panels", 0, F.A, 2.8, F.H.SKY_M2, F.CASES[case]["leaf"], SITE)))
        light = {q.month: float(F.GIVEN[("full", "winter", "part").index(q.mode)][q.month]) for q in t.itertuples()}; print(case, "| food page's own reading:", round(r["in_band"], 1), "%")
        for w in WAY: print("   ", w, round(float(np.average([np.interp(light[m], *zip(*sorted(C[w][m]))) for m in range(1, 13)], weights=DAYS)), 1), "%")
