# SPDX-License-Identifier: GPL-3.0-or-later
"""Rear guard under the loads of 49 CFR 571.223. HAND SUMS, CALCULATED from ASSUMED sections. The axle clamps have a file of their own since DEC-074: axle_hanger.py.
Run: python sim/gooseneck/guard_and_clamps.py     writes guard_and_clamps.txt"""
from math import pi
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parent; D = yaml.safe_load((HERE / "guard_and_clamps.yaml").read_text(encoding="utf-8")); G = D["guard"]


def bar():
    """Box bent along the road: elastic and plastic section."""
    b, h, t = G["bar"]["high"], G["bar"]["along"], G["bar"]["wall"]; return (b * h ** 3 - (b - 2 * t) * (h - 2 * t) ** 3) / 6 / h, (b * h * h - (b - 2 * t) * (h - 2 * t) ** 2) / 4


def bending(kn):
    """Load spread evenly over the bar: moment in the middle and over an arm, kNm."""
    l, a = G["bar"]["length"] / 1000, G["arms_at"] / 1000; q = kn / l; over = q * (l / 2 - a) ** 2 / 2; return q * (2 * a) ** 2 / 8 - over, over


def crush():
    """Mean force that folds one square tube, kN: 13.06 s t^(5/3) b^(1/3), Wierzbicki and Abramowicz (from memory, to be read again)."""
    q = G["crush"]; return 13.06 * q["flow"] * q["wall"] ** (5 / 3) * (q["side"] - q["wall"]) ** (1 / 3) / 1000


def guard():
    o = []; row = lambda n, s, lim, ask=1.0: o.append((n, s, lim, lim / s, ask)); ze, zp = bar(); a = G["asked"]; fy = G["bar"]["yield"]; mid, over = bending(a["spread_kN"]); f = crush(); both = 2 * f; l = G["arms_at"] / 1000
    row("AS DRAWN, steel of 345: bar's middle under 350 kN, kNm against all of it yielding", mid, 345 * zp / 1e6); row("bar of 700, middle under 350 kN, kNm against first yield", mid, fy * ze / 1e6); row("the same against all of it yielding", mid, fy * zp / 1e6)
    row("bar over an arm, beside a weld", over, G["bar"]["seam"] * fy * ze / 1e6); row("50 kN in the middle", a["point_kN"] * l / 2, fy * ze / 1e6); row("50 kN at 850", a["point_kN"] * (a["point_at"] / 1000 - l), G["bar"]["seam"] * fy * ze / 1e6)
    row("force both tubes hold while they fold, kN, against 350 asked", a["spread_kN"], both); way = min(G["room"], G["crush"]["usable"] * G["crush"]["long"]); row(f"work in {way:.0f} mm, kJ, against 20 asked", a["work_kJ"], both * way / 1000); row("bar's middle with all the tubes hold, against all of it yielding", bending(both)[0], fy * zp / 1e6)
    peak = G["crush"]["peak"]; row("without a first fold pressed in: squash load of a tube, kN, against what the bar holds", 4 * (G["crush"]["side"] - G["crush"]["wall"]) * G["crush"]["wall"] * G["crush"]["yield"] / 1e3, 350 * zp * fy / 1e6 / mid / 2); row("first peak ASKED of a tube, 215 kN, against what the bar holds", peak, 350 * zp * fy / 1e6 / mid / 2)
    c, w, e = G["crush"], (G["crush"]["side"] - G["crush"]["wall"]) / 2, G["end_plates"]["at_rail"]; half = G["plate"]["t"] / 2; row("end plate of 20 bent by a tube's overhanging half, at the arm plate's face, kNm at the peak", (peak / 4 * (w - half) + peak / 4 * (w - half) ** 2 / 2 / w) / 1e3, e[1] * e[2] ** 2 / 4 * 355 / 1e6)
    p = G["plate"]; b = p["lap_bolts"]; z0 = sum(G["crush"]["z"]) / 2; dx, dz = (b["x"][1] - b["x"][0]) / 2, (b["z"][1] - b["z"][0]) / 2; m = peak * (z0 - sum(b["z"]) / 2); j = 4 * (dx * dx + dz * dz); worst = ((peak / 4 + m * dz / j) ** 2 + (m * dx / j) ** 2) ** .5
    row("arm plate 12 x 100, MPa, its steel to be of 355, at the peak", peak * 1000 / p["t"] / p["high"], 355.); row("one of the four bolts M16, sheared through the thread, kN against breaking, at the peak", worst, .6 * 800 * 157 / 1000); row("rail's web, aluminium of 7.4, behind a bolt, MPa against 2.5 times 262, at the peak", worst * 1000 / 16 / p["web"], 2.5 * p["web_breaks"])
    return o


def kg():
    q, t, p = G["crush"], G["crush"]["side"], G["end_plates"]; s = 7.85e-6; new = 2 * (t * t - (t - 2 * q["wall"]) ** 2) * q["long"] * s + 2 * sum(a_ * b_ * c_ for a_, b_, c_ in (p["at_rail"], p["at_bar"])) * s; old = 2 * 142 * 12 * 100 * s
    return {"guard: crush tubes, end plates, less the plates they replace": new - old}


def report():
    line = lambda r: f"  {r[0]}: {r[1]:.1f} of {r[2]:.1f}, {r[3]:.2f} times, {r[4]} asked" + ("" if r[3] >= r[4] else "   FAILS"); o = ["HAND SUMS by guard_and_clamps.py, CALCULATED from ASSUMED sections. Design stage: press test of a crush tube, then the crash simulation come next.", "", f"REAR GUARD. One tube folds at {crush():.0f} kN on average"] + [line(r) for r in guard()]
    o += ["", "KG"] + [f"  {k}: {v:.1f}" for k, v in kg().items()]; return "\n".join(o) + "\n"


if __name__ == "__main__": t = report(); (HERE / "guard_and_clamps.txt").write_text(t, encoding="utf-8", newline="\n"); print(t)
