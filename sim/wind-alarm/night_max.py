# SPDX-License-Identifier: GPL-3.0-or-later
"""How far does the strongest gust of a night pass the strongest one forecast, when each hour's forecast misses by a known error?
python sim/wind-alarm/night_max.py     (some seconds, numpy). SIMULATED; normal errors, 13 hours, no thunderstorm. m/s"""
import numpy as np
NIGHTS, HOURS, PEAK = 100000, 13, 8.0


def miss(error, link, swing, seed=1):
    """Pass of the night's peak over the forecast peak that 2.3% of nights exceed. link: how alike the errors of two neighbouring hours are; swing: how much calmer the first and last hour are than the middle."""
    rng = np.random.default_rng(seed); e = np.zeros((NIGHTS, HOURS)); e[:, 0] = rng.normal(size=NIGHTS)
    for i in range(1, HOURS): e[:, i] = link * e[:, i - 1] + (1 - link ** 2) ** .5 * rng.normal(size=NIGHTS)
    told = PEAK - swing * np.abs(np.linspace(-1, 1, HOURS)); return float(np.quantile(np.maximum(told + error * e, 0).max(1) - told.max(), 0.9772))


if __name__ == "__main__":
    for error in (1.6, 2.2, 3.4):
        r = [miss(error, l, s) for l in (.6, .85, 1.) for s in (0., 4.)]; print(f"error of one hour {error}: margin for 2.3% of nights {min(r):.1f} to {max(r):.1f}")
