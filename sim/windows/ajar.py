# SPDX-License-Identifier: GPL-3.0-or-later
"""A bed window held ajar for air: the leaf's middle latch catches a second striker that folds out of the frame, so push bar and red loop free it as always. Hand sums and the turned leaf of clash.py.
python sim/windows/ajar.py          writes ajar.md
python sim/windows/ajar.py --check  fails when ajar.md is out of date"""
import math, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent)); import windows as W, window_release as L, clash as K
HERE = Path(__file__).resolve().parent; A = W.C["ajar"]; BED = W.PICK["bed, sun"]; HIGH = W.leaf_size(BED)[1] / 1e3; STILL, TURNS = K.scene("bed"); LEAF = TURNS["leaf"]


def shape(deg):
    """Leaf turned by so many degrees: clear gap at the latch side, m, and the free wedge along the top (the same along the bottom), m2. The leaf is 70 mm deep: a wedge opens only where its inner edge has come out past the wall's face; before that there are 6 mm all round."""
    rim = K.X.turned(K.X.rim(LEAF, 2), deg); gap = min(float(K.X.distance(rim, STILL[k]).min()) for k in ("wall, far side", "far side of the frame", "seal strip, far side"))
    x = np.linspace(LEAF[0][0], LEAF[1][0], 400); inner = K.X.turned(np.stack([x, np.full_like(x, -K.T)], 1), deg); free = np.hypot(np.clip(inner[:, 1], 0, None), K.H["sash_gap"]); return gap / 1e3, float(((free[1:] + free[:-1]) / 2 * np.diff(x)).sum()) / 1e6


def degrees(gap): return next(d for d in np.arange(2, 40, .1) if shape(d)[0] * 1e3 >= gap)


DEG = degrees(A["gap"]); GAP, WEDGE = shape(DEG)


def out(): return float(np.hypot(*(K.X.turned([LEAF[1]], DEG)[0] - np.asarray(LEAF[1]))))      # how far the inner latch corner of the leaf moves, mm


def air(dk, wedges=True, gap=None):
    """Air by warmth alone, no wind, L/s in and as much out: tall slot at the side as one opening, wedges above and below as two. Added up, which is ASSUMED."""
    w, a = (GAP, WEDGE) if gap is None else shape(degrees(gap)); g = 9.81 * dk / A["room_k"]; return 1e3 * A["cd"] * (w * HIGH ** 1.5 * math.sqrt(g) / 3 + (a * math.sqrt(g * HIGH) if wedges else 0))


def least_dk(wedges=True): return (A["need_l_s"] / air(1, wedges)) ** 2


def gust(v, factor): return .5 * 1.225 * v ** 2 * factor * W.area(W.HOLE["bed, sun"]) / 2      # N at the latch side


def load(v): return L.R["spring_side_n"] + gust(v, W.C["wind"]["out"]["bed, sun"]) + W.C["guard"]["load_n"] * W.C["guard"]["flap"]["ribs_x"][-1] / K.OPENINGS["bed"][0]      # on the one latch, N: spring, gust, a person on the flap's end rib


def inward(v): return max(0, gust(v, W.C["wind"]["in"]) - L.R["spring_side_n"])      # N that a gust pushes back along the arm


def arm(n):
    """Arm as a flat bar, pulled, and bent because the pin stands beside its root: MPa, times to yield."""
    a = A["arm"]; s = n / a["wide"] / a["thick"] + n * a["beside"] * 6 / (a["thick"] * a["wide"] ** 2); return s, a["yield_mpa"] / s


def kg(): a = A["arm"]; return a["wide"] * a["thick"] * a["long"] * 7.9e-6 + a["kg_pivot"]


def text():
    v = A["gust"]; n = load(v); s, f = arm(n); s2, f2 = arm(L.R["hold_n"])
    rows = [("Leaf turned by / its latch corner moves / clear gap there", f"{DEG:.1f} degrees / {out():.0f} / {GAP * 1e3:.0f} mm"), ("Free area: side / top and bottom wedges", f"{GAP * HIGH * 1e4:.0f} / {2 * WEDGE * 1e4:.0f} cm2"),
        *[(f"Air by warmth alone, {d} K colder outside: all / side slot only", f"{air(d):.0f} / {air(d, False):.0f} L/s, {A['need_l_s']} asked") for d in (20, 10, 5, 2)], (f"Colder outside by at least, for {A['need_l_s']} L/s without wind: all / side slot only", f"{least_dk():.0f} / {least_dk(False):.0f} K"),
        (f"On the one latch, gust of {v} m/s and a person at the worst place", f"{n:,.0f} N, it holds {L.R['hold_n']:,}"), ("The arm under that / under all the latch holds", f"{s:.0f} / {s2:.0f} MPa, {f:.1f} / {f2:.1f} times to yield"), (f"Push back along the arm in a gust of {v} m/s against that side", f"{inward(v):.0f} N"), ("Weight, one window", f"{kg():.1f} kg")]
    return "\n".join(["<!-- made by sim/windows/ajar.py, do not edit -->", "# A bed window held ajar", "", "CALCULATED by hand sums from ASSUMED sizes (`windows.yaml`, ajar). Nothing was built or tried.", "", "| | |", "| --- | --- |", *[f"| {a} | {b} |" for a, b in rows], ""])


if __name__ == "__main__":
    f = HERE / "ajar.md"; s = text()
    if "--check" in sys.argv: sys.exit(0 if f.exists() and f.read_text(encoding="utf-8") == s else "ajar.md is out of date: run python sim/windows/ajar.py")
    f.write_text(s, encoding="utf-8", newline="\n"); print(s)
