# SPDX-License-Identifier: GPL-3.0-or-later
"""What the hand sum expects from the first bed fire cases of FDS, written down BEFORE they are run, so that nobody can fit the judgment to the result.
  python3 sim/fire/fds_forecast.py        writes fds_forecast.txt here. The fires and places are those listed in reports/gate-3/bed-fire.md"""
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE)]
import bed_fire as F  # noqa: E402

H = F.B["houses"]["gooseneck"]; NEVER = 1e9; DT = F.DT; LAG = 10      # s from smoke at the ceiling to the alarm, middle of 5 to 20
CASES = {"1 door shuts 10 s after the alarm": (.00293, True), "2 door stays open": (.00293, False), "4 hard start, door shuts": (.0117, True), "4a hard start, door open": (.0117, False)}
HEIGHTS = (.3, .6, .8)                   # m above the floor of the bed space


def case(growth, shuts, cap=525., soot=.038, drop=0.):
    one = dict(loss=np.full(1, .75), soot=np.full(1, soot), n=1); t = np.arange(0, F.END, DT)[:, None]; Q = np.minimum(growth * t * t, cap); far = np.full(1, NEVER)
    q = F.smoke(H, Q, one, far, far, far, far); alarm = np.argmax((q["k"][:, 0] >= F.E.val(F.E.X, "alarm_extinction")) & (H["ceiling"] - q["z"][:, 0] > .05)) * DT + LAG
    if shuts: q = F.smoke(H, Q, one, np.full(1, alarm), np.full(1, alarm + F.P["door_shuts"]), far, far)
    out = {}
    for up in HEIGHTS:
        z = H["floor"] + up; inside = q["z"][:, 0] - drop < z; bad = {"sight 3 m": q["k"][:, 0] >= 1, "60 C": q["T"][:, 0] >= 60}
        out[up] = {k: (np.argmax(inside & b) * DT - alarm if (inside & b).any() else None) for k, b in bad.items()}
    return alarm, out


def report():
    o = ["Forecast of the hand sum for the first FDS cases. CALCULATED, windows shut the whole time, nobody opens anything. Written by sim/fire/fds_forecast.py.", "Seconds AFTER THE ALARM until sight falls under 3 m / until 60 C; '-' is never within 300 s. In brackets: smoke 0.2 m lower.\n", "  case | alarm, s after ignition | " + " | ".join(f"{u} m above the floor" for u in HEIGHTS)]
    f = lambda v: "-" if v is None else f"{v:.0f}"
    for k, (g, s) in CASES.items():
        a, r = case(g, s); _, l = case(g, s, drop=.2); o.append(f"  {k} | {a:.0f} | " + " | ".join(f"{f(r[u]['sight 3 m'])} / {f(r[u]['60 C'])} ({f(l[u]['sight 3 m'])} / {f(l[u]['60 C'])})" for u in HEIGHTS))
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    text = report(); (HERE / "fds_forecast.txt").write_text(text, encoding="utf-8", newline="\n"); print(text)
