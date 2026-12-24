# SPDX-License-Identifier: GPL-3.0-or-later
"""W the room unit and its fan draw in every hour of June to August, three years, unit on above 27 C.   python electronics/power/cooling_hours.py [folder of the climate model]   writes cooling_hours.csv
Runs the climate thread's own model (three_days.py, unit_lost.py). PROVISIONAL: made with that thread's working version of 2026-12-24, which was not final."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else str(ROOT / "sim/moisture"))
import pandas as pd, three_days as T, house as H, unit_lost as U

if __name__ == "__main__":
    H.run = U.patched(*T.SHUT, ("qcool = clip(tr - 25.0, 0.0, 1.0) * qmax", "qcool = clip(tr - 27.0, 0.0, 1.0) * qmax"), *T.START(27.0, 27.0, .55)); rows = []
    for site in ("Phoenix", "Atlanta"):
        got = {}
        for name, hard in (("screens", False), ("no_shades", True)):
            f = T.forcing(site, "full", hard); f = f[(f.month >= 6) & (f.month <= 8)]
            got[name] = pd.concat([(lambda r: (r.cool_w + r.fan_w).round().astype(int))(H.simulate(site, opt=T.B, a=H.A | T.OFF | T.PEOPLE(hard) | dict(hp_heat_w=0.0, coil_fan_w=50.0, hp_evap_w=U.COOL_W), d=d, base_w=T.STRICT_W)) for _, d in f.groupby("year")]).values
        rows.append(pd.DataFrame(dict(site=site, day=[str(x)[:10] for x in f.day.values], hour=f.hour.astype(int).values, sun_flat=f.flat.round().astype(int).values, sun_ground=f.tilt50.round().astype(int).values, **got)))
    pd.concat(rows).to_csv(Path(__file__).resolve().parent / "cooling_hours.csv", index=False, lineterminator="\n")
