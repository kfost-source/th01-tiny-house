# SPDX-License-Identifier: GPL-3.0-or-later
"""The limits for sleeping and towing as the server uses them. They stand only in the owner's handbook; read_handbook.py reads them there when the set for the server is
built (make.py --out) and writes them as limits.json. This file only checks that they are whole and believable. None: no rules, and then the answer is no."""
import json, math
from pathlib import Path
HERE = Path(__file__).resolve().parent
# what each limit may be at all; outside of it a misprint is more likely than a new rule
FIT = {"battery_c": (0, 20), "both_c": (-30, 5), "room_c": (-25, 10), "bed_c": (10, 20), "high_c": (25, 45), "low_c": (-30, 5), "battery_pct": (50, 99), "gust_out": (30, 60), "gust_go": (10, 35), "corner": (3, 20), "total_lb": (8000, 12500), "hitch_pct": (10, 25), "hitch_lb": (1500, 3500), "top": (30, 55), "sign": (5, 20), "bend": (20, 50), "wet": (15, 50), "wet_bend": (10, 45)}


def fits(g):
    """The set is whole and believable."""
    good = lambda x, lo, hi: type(x) in (int, float) and math.isfinite(x) and lo <= x <= hi
    s, go = g["sleep_gust"], g["leave_gust"]      # mph. sleep_gust: what a forecast may say, [ground wet or unknown, firm and dry], 0: nobody sleeps. leave_gust: measured at the house
    bad = [k for k, (lo, hi) in FIT.items() if not good(g.get(k), lo, hi)] + [f"wind {s}" for s in g["wind"] if not all(good(s.get(k), 5, 60) for k in ("upto", "speed", "bend")) or not good(s.get("corner"), 3, 20) or not good(s.get("sign"), 0, 30)] + [f"tank {k}" for k in ("waste", "grey", "fresh") if not good(g["tanks_l"].get(k), 10, 500) or not good(g["left_l"].get(k), 0, 20)] + [f"sleep_gust {k}" for k in ("straps", "none") if len(s[k]) != 2 or not all(x == 0 or good(x, 5, 45) for x in s[k]) or s[k][0] > s[k][1]] + [f"leave_gust {k}" for k in ("straps", "none") if not good(go[k], 10, 60)] + [f"bedtime {b}" for b in g["bedtime"] if len(b) != 2 or not good(b[0], 5, 35) or not good(b[1], 10, 100)] + [f"open {o}" for o in g["open"] if len(o) != 3 or o[0] not in ("sleep", "cold", "tow")]
    if bad or not g["wind"] or not g["bedtime"] or g["bedtime"][0][0] > g["battery_c"] or g["bedtime"] != sorted(g["bedtime"], key=lambda b: b[0]) or not g["low_c"] <= g["both_c"] < g["room_c"] < g["battery_c"] or any(a > b for a, b in zip(s["none"], s["straps"])) or any(s[k][1] >= go[k] for k in s) or not go["none"] <= go["straps"] <= g["gust_out"] or g["wind"][-1]["upto"] != g["gust_go"]: raise ValueError(f"limits not believable: {bad or 'their order'}")
    return g


def load():
    """What make.py wrote beside this file, or in the repository the handbook itself."""
    try:
        f = HERE / "limits.json"
        if f.exists(): return fits(json.loads(f.read_text(encoding="utf-8")))
        import read_handbook; return read_handbook.built()
    except (ImportError, OSError, ValueError, IndexError, KeyError, TypeError, AttributeError): return None
