# SPDX-License-Identifier: GPL-3.0-or-later
"""Hourly light on vines and trays through each group of glass on its own: garden window, other sun-side glass, skylight, the rest. Any rule for the screens can then be tried without tracing again.
Run with the toolset loaded:  python sim/daylight/crop_by_window.py     (needs the weather files, see daylight.py; same scene and method as layout_daylight.py)"""
import time
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd
import layout_daylight as L
Y, c = L.Y, L.PLANS[0]; OUT = Y.SKYDIR / "crop_by_window"; OUT.mkdir(exist_ok=True)

if __name__ == "__main__":
    t0 = time.time(); q = Y.CASES[c]; a, b = q["vine"][:2]; q["win"] = [("garden", *w[1:]) if w[0] == "south" and min(w[3], b) - max(w[2], a) > .3 else w for w in q["win"]]; print(q["win"], "vines", a, b)
    P, n, m = L.ALL(c); L.POOL = ThreadPoolExecutor(8); G = ("garden", "south", "sky", "other"); F = {g: L.trace(c, g, True, Y.OPT, slice(n, len(P)), "crop") for g in G}; DC = {g: np.vstack([f.result() for f in F[g]]) for g in G}; print("traced in", round(time.time() - t0), "s")
    for site in Y.SITES:
        d = Y.weather(site); S = Y.skies(site, d); o = pd.DataFrame(dict(time=d.index.astype(str)))
        for g in G:
            E = 179 * DC[g] @ S * 3600 / Y.LUX_PER_PPFD / 1e6; o[f"vines_{g}"], o[f"trays_{g}"] = E[:m - n].mean(axis=0), E[m - n:].mean(axis=0)     # mol/m2 in the hour
        o.round(5).to_csv(OUT / f"{site}.csv.gz", index=False); r = o.drop(columns="time").groupby(d.local.dt.month.values).sum(); days = d.local.dt.date.groupby(d.local.dt.month.values).nunique()
        print(site, "July, mol/m2/day", (r.loc[7] / days[7]).round(2).to_dict(), "| January", (r.loc[1] / days[1]).round(2).to_dict())
