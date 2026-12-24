# SPDX-License-Identifier: GPL-3.0-or-later
"""How the cooling is spread over the day: the climate thread's model at 27 C on its real July stretches.   python electronics/power/cooling_shape.py   writes cooling_shape.json
Needs sim/moisture/three_days.py and unit_lost.py from the climate thread's days-without-cooling work. Only the shape is used; the kWh a day come from that thread's own runs."""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "sim/moisture"))
import pandas as pd, three_days as T, house as H, unit_lost as U

SW = T.SHUT + (("qcool = clip(tr - 25.0, 0.0, 1.0) * qmax", "qcool = clip(tr - 27.0, 0.0, 1.0) * qmax"),) + T.START(27.0, 27.0, .55)
DAYS = {"Phoenix, darkest": "2025-07-20", "Phoenix, most need for its sun": "2023-07-16", "Phoenix, most cooling": "2023-07-18", "Atlanta, darkest": "2024-07-19", "Atlanta, most cooling": "2025-07-27"}

if __name__ == "__main__":
    H.run = U.patched(*SW); out = {n: {} for n in DAYS}
    for site in ("Phoenix", "Atlanta"):
        for hard, name in ((False, "screens"), (True, "no shades")):       # the shape with screens is taken from the expected case
            f = T.forcing(site, "full", hard); f = f[(f.month >= 6) & (f.month <= 8)]
            for y, d in f.groupby("year"):
                r = H.simulate(site, opt=T.B, a=H.A | T.OFF | (T.HARD if hard else {}) | dict(hp_heat_w=0.0, coil_fan_w=50.0, hp_evap_w=U.COOL_W), d=d, base_w=T.STRICT_W)
                x = pd.DataFrame(dict(day=[str(v)[:10] for v in d.day.values], hour=d.hour.values, cool=(r.cool_w + r.fan_w).values))
                for n, first in DAYS.items():
                    if n.startswith(site) and first.startswith(str(y)):
                        m = x[x.day.isin([str((pd.Timestamp(first) + pd.Timedelta(days=k)).date()) for k in range(3)])].groupby("hour").cool.mean(); out[n][name] = [round(float(v), 4) for v in m / m.mean()]
    (Path(__file__).resolve().parent / "cooling_shape.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
