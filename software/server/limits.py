# SPDX-License-Identifier: GPL-3.0-or-later
"""The limits for sleeping and towing as the server uses them. They stand only in the owner's handbook; read_handbook.py reads them there when the set for the server is
built (make.py --out) and writes them as limits.json. This file only checks that they are whole and believable. None: no rules, and then the answer is no."""
import json, math
from pathlib import Path
HERE = Path(__file__).resolve().parent
# what each limit may be at all; outside of it a misprint is more likely than a new rule
FIT = {"battery_c": (0, 20), "both_c": (-30, 5), "room_c": (-25, 10), "bed_c": (10, 20), "gust": (15, 45), "gust_leave": (30, 60), "gust_go": (10, 35), "corner": (3, 20), "total_lb": (8000, 12500), "hitch_pct": (10, 25), "hitch_lb": (1500, 3500), "top": (30, 55), "sign": (5, 20), "bend": (20, 50), "wet": (15, 50), "wet_bend": (10, 45)}


def fits(g):
    """The set is whole and believable."""
    good = lambda x, lo, hi: type(x) in (int, float) and math.isfinite(x) and lo <= x <= hi
    bad = [k for k, (lo, hi) in FIT.items() if not good(g.get(k), lo, hi)] + [f"wind {s}" for s in g["wind"] if not all(good(s.get(k), 5, 60) for k in ("upto", "speed", "bend"))] + [f"tank {k}" for k in ("waste", "grey", "fresh") if not good(g["tanks_l"].get(k), 10, 500) or not good(g["left_l"].get(k), 0, 20)] + [f"open {o}" for o in g["open"] if len(o) != 3 or o[0] not in ("sleep", "cold", "tow")]
    if bad or not g["wind"] or not g["both_c"] < g["room_c"] < g["battery_c"] or g["gust"] >= g["gust_leave"] or g["wind"][-1]["upto"] != g["gust_go"]: raise ValueError(f"limits not believable: {bad or 'their order'}")
    return g


def load():
    """What make.py wrote beside this file, or in the repository the handbook itself."""
    try:
        f = HERE / "limits.json"
        if f.exists(): return fits(json.loads(f.read_text(encoding="utf-8")))
        import read_handbook; return read_handbook.built()
    except (ImportError, OSError, ValueError, IndexError, KeyError, TypeError, AttributeError): return None
