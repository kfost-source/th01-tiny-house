# SPDX-License-Identifier: GPL-3.0-or-later
"""What the drying of reports/gate-3/garden-dryer.md (climate units and fresh-air exchanger together, start at 53% all year) uses more than a dryer, by city, month and amount of plants, and how far the garden lamps must go down if nights stay silent.
python garden/new_drying_climate.py   (about 8 minutes, one process; needs _scratch/weather)
House and control are the climate study's own: sim/moisture/air_dryer.py, case "pick, as chosen"; "silent" is its "no drying at night" (22 to 6 h no climate unit dries). Compared with short_house.py's dryer.
"lamps" is the share of the climate study's full lamp light; 1.25 and 1.5 are more than it ever asked for. "more_kwh_sheet" is the same if the climate units catch only 1.3 L a kWh, the maker's figure at full load. "more_kwh" is the whole house's difference before the 9% electrical loss. SIMULATED from ASSUMED inputs."""
from pathlib import Path
import sys
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sim/moisture"))
import air_dryer as G
import short_house as S
LEVELS = (("none", 1.0), ("shelves", .8), ("full", .3), ("full", .6), ("full", .8), ("full", 1.0), ("full", 1.25), ("full", 1.5)); STEPS = (.3, .4, .5, .6, .7, .8, .9, 1.0); LEAST, WORTH = .8, 3.0      # silent nights: lamps go down to 80% at most, and only where the year's hours in the band rise by 3 points or more for each full month of lamp light given up; no setting reaches 95% in Atlanta or Minneapolis
WAYS = {"pick": G.P, "silent": G.P | G.NIGHT}; LOSS = 1 + S.H.val("energy_common", "loss_fraction")


def monthly(r):
    r = r.iloc[48:]; k = r.month
    return pd.DataFrame(dict(house=r.total_w.groupby(k).mean() * .024 / LOSS, band=100 * r.rh_room.between(.4, .6).groupby(k).mean(), damp=100 * (r.rh_room > .6).groupby(k).mean(), coldest=r.t_room.groupby(k).min(), slack=(r.cond_room.groupby(k).mean() * 24 / 1.3 - (r.dry_w + r.cool_w).groupby(k).mean() * .024).clip(lower=0), hours=k.groupby(k).size()))


def year(m): return float((m.band * m.hours).sum() / m.hours.sum())


def main():
    rows, tail = [], []
    for site in S.H.SITES:
        quiet = {}
        for plan, lamps in LEVELS:
            d = S.forcing(site, plan, lamps=lamps); days = d.groupby("month").size() / 24; mol = (d.vapor_kg + d.vapor_room).groupby(d.month).sum() / days / S.A["vapor_l_mol"]; lamp = (d.lamp + d.lamp_room).groupby(d.month).sum() / days / 1000 * S.H.MOLKWH
            base = monthly(S.simulate(site, 30, "both", True, d))
            for way, c in WAYS.items():
                q = monthly(G.simulate(site, d=d, **c))
                if way == "silent" and plan == "full": quiet[lamps] = q
                rows += [dict(site=site, month=m, way=way, plants=plan, lamps=lamps, mol=mol[m], lamp_mol=lamp[m], more_kwh=q.house[m] - base.house[m], more_kwh_sheet=q.house[m] - base.house[m] + q.slack[m], in_band=q.band[m], over60=q.damp[m], coldest_room_c=q.coldest[m], in_band_dryer=base.band[m]) for m in range(1, 13)]
        for l in STEPS:
            if l not in quiet: quiet[l] = monthly(G.simulate(site, d=S.forcing(site, "full", lamps=l), **WAYS["silent"]))
        share = {m: 1.0 for m in range(1, 13)}; band = lambda: sum(quiet[share[m]].band[m] * quiet[1.0].hours[m] for m in share) / quiet[1.0].hours.sum()
        while True:                                            # lamps go down where a step dries the house most
            gain = {(m, l): (quiet[l].band[m] - quiet[share[m]].band[m]) * quiet[1.0].hours[m] / quiet[1.0].hours.sum() / (share[m] - l) for m in share for l in STEPS if LEAST - 1e-9 < l < share[m] - 1e-9}; best = max(gain, key=gain.get, default=None)
            if best is None or gain[best] < WORTH or site not in ("Minneapolis", "Atlanta"): break
            share[best[0]] = best[1]
        most = sum(max(q.band[m] for l, q in quiet.items() if l <= 1.0) * quiet[1.0].hours[m] for m in share) / quiet[1.0].hours.sum()
        f = S.H.weather(site, S.A).month.map(share).values; check = monthly(G.simulate(site, d=S.forcing(site, "full", lamps=f), **WAYS["silent"])); flat = {l: round(year(q), 1) for l, q in sorted(quiet.items())}
        for r in rows:
            if r["site"] == site: r["share_silent"] = share[r["month"]]
        tail.append(dict(site=site, band_all_full=flat[1.0], added_up=round(band(), 1), run_together=round(year(check), 1), best_any_lamps=round(most, 1), mean_share=round(np.mean(list(share.values())), 2), shares=list(share.values()), same_all_year=flat)); print(tail[-1], flush=True)
    T = pd.DataFrame(rows).round(3); T.to_csv(Path(__file__).parent / "new_drying_climate.csv", index=False, lineterminator="\n")
    print(T.groupby(["way", "plants", "lamps", "site"], sort=False)[["mol", "lamp_mol", "more_kwh", "more_kwh_sheet", "in_band", "over60", "in_band_dryer"]].mean().join(T.groupby(["way", "plants", "lamps", "site"], sort=False).coldest_room_c.min()).round(2).to_string())


if __name__ == "__main__": main()
