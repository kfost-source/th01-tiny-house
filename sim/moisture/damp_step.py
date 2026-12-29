# SPDX-License-Identifier: GPL-3.0-or-later
"""Hours between 40 and 60% humidity in five cities if the exchanger's damp step is 30, 35 or 40 L/s in place of 45. No drying duct, night limits in, both units working, even garden light. python sim/moisture/damp_step.py (30 seconds; needs _scratch/weather). SIMULATED from ASSUMED inputs."""
import multiprocessing

import pandas as pd

import air_dryer as D
import short_house as S

EXTRA = {30: 60, 25: 47, 20: 36, 15: 25}                              # L/s over the 15 that always run, watts more: ASSUMED


def one(site):
    d = S.forcing(site, "full")
    return [S.row(D.simulate(site, d=d, **(D.P | dict(rooms=True, hush=(.4, .5), flow=f, watts=w))), site=site, step=15 + f) for f, w in EXTRA.items()]


if __name__ == "__main__":
    with multiprocessing.get_context("spawn").Pool(4) as p: T = pd.DataFrame(sum(p.map(one, S.H.SITES), []))
    print(T.pivot(index="step", columns="site", values="in_band_pct").round(1).to_string())
