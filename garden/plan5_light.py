# SPDX-License-Identifier: GPL-3.0-or-later
"""Sun on vines and trays of floor plan 5, by city and month, nothing covered. Scene and method of interior/daylight.py. SIMULATED (Radiance).
Run with the toolset loaded and PANELS=6:  python garden/plan5_light.py      (4 minutes; needs interior/ of the plan branch and the weather files)
The stored figures were made by the same lines from a copy inside interior/short; this file has not been run from its place here."""
import json, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
sys.argv = [sys.argv[0]]
HERE = Path(__file__).resolve().parent; PLANS = HERE.parent / "interior"; assert (PLANS / "short/plan.py").exists(), "needs interior/ of gate2/interior-short fffbbb7e"
sys.path[:0] = [str(PLANS), str(PLANS / "short")]
import plan as P
P.run(); K = P.K; c = P.c
sys.path.insert(0, str(PLANS))
import daylight as D
Y = D.Y


def sky(*q): b = K.copy.deepcopy(c); b["skylight"] = list(q); return b


a = c["skylight"]; print("skylight", a, "vines", c["vines"], "trays", c["trays"], "glass", c["glass"], flush=True)
wide = sky(a[0], a[1], a[2], a[3] - 35)
for g in wide["glass"]:
    if g[0] == "south" and g[1] == 1665: g[2] = 3515
CASES = {"1 plan 5, skylight 1.65, door edge in": sky(a[0], a[1], a[2], a[3] - 35), "2 plan 5, skylight 1.65, sun edge in": sky(a[0], a[1], a[2] + 35, a[3]), "3 plan 5, skylight 1.72": c, "4 plan 5, skylight 1.65, window 2.78": wide}
K.C["concepts"] = CASES
if __name__ == "__main__":
    t0 = time.time(); pool = ThreadPoolExecutor(6); DC = {}; Z = {}; rows = []
    for n in CASES:
        p, z = D.build(n); s = np.isin(z, ("vines", "trays")); Z[n] = z[s]
        J = {g: D.trace(pool, n[0], g, p[s], D.OPT) for g in D.G}
        for g in D.G: DC[n, g] = np.vstack([f.result() for f in J[g]])
        if n[0] == "1":
            u = np.r_[.2, np.ones(2305)] / np.pi; k = np.arange(0, s.sum(), 5); f = sum(np.vstack([x.result() for x in D.trace(pool, n[0], g, p[s][k], D.FINE)]) for g in D.G) @ u; o = sum(DC[n, g][k] for g in D.G) @ u; print(f"three times the rays: mean {f.mean() / o.mean() - 1:+.2%}, worst {abs(f / o - 1).max():.1%}", flush=True)
        print(n, round(time.time() - t0), "s", flush=True)
    for site in Y.SITES:
        d = Y.weather(site); S = Y.skies(site, d); mon = d.local.dt.month.values
        for n in CASES:
            for g in D.G:
                e = 179 * DC[n, g] @ S
                for m in range(1, 13):
                    q = mon == m; dk = len(set(d.local.dt.date[q])); mol = e[:, q].sum(1) * 3600 / Y.LUX_PER_PPFD / 1e6 / dk
                    rows.append(dict(case=n[2:], site=site, month=m, glass=g, vines_mol=mol[Z[n] == "vines"].mean(), trays_mol=mol[Z[n] == "trays"].mean()))
        print(site, round(time.time() - t0), "s", flush=True)
    R = pd.DataFrame(rows).round(3); R.to_csv(Path(__file__).parent / "plan5_light.csv", index=False, lineterminator="\n")
    T = R.groupby(["case", "site", "month"], sort=False)[["vines_mol", "trays_mol"]].sum().reset_index(); print(T.pivot_table(index="case", columns="site", values=["vines_mol", "trays_mol"], sort=False).round(2).to_string()); print(R.groupby(["case", "glass"], sort=False)[["vines_mol", "trays_mol"]].mean().mul(1).round(2).to_string())
