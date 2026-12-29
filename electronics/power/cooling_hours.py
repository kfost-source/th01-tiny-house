# SPDX-License-Identifier: GPL-3.0-or-later
"""W the room unit and its fan draw in every hour of April to October, three years, rooms at 27 C.   python electronics/power/cooling_hours.py [folder with the frozen files]   writes cooling_hours.csv
Takes the climate study's frozen files frozen_cooling_*.csv (SIMULATED there, commit 7552f8e, not reviewed) and adds the sun on the tilted ground panels from the same weather. Its column sun_ground is history since DEC-093: hot.py counts the roof alone."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "sim/moisture"))
import pandas as pd, house as H

if __name__ == "__main__":
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "sim/moisture"; rows = []
    for site in ("Phoenix", "Atlanta"):
        q = pd.read_csv(src / f"frozen_cooling_{site.lower()}.csv"); w = H.weather(site); w = w[w.month.between(4, 10)]
        assert len(q) == len(w) and (abs(q.sun_w_m2.values - w.flat.values) < 1).all() and (q.hour.values == w.hour.values).all(), "not the same hours"
        rows.append(pd.DataFrame(dict(site=site, day=q.day.str[:10], hour=q.hour, sun_flat=q.sun_w_m2.astype(int), sun_ground=w.tilt50.round().astype(int).values, screens=q.cool_screens_hard_w.astype(int), no_shades=q.cool_no_shades_hard_w.astype(int))))
    pd.concat(rows).to_csv(Path(__file__).resolve().parent / "cooling_hours.csv", index=False, lineterminator="\n")
