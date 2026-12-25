# SPDX-License-Identifier: GPL-3.0-or-later
"""Do latches, flap, hinges, sun screen, gas spring and the ladder's post meet when a window or the rear door opens fully? Plan view from above, as sim/covers/escape.py; heights by hand.
python sim/windows/clash.py          writes clash.md
python sim/windows/clash.py --check  fails when clash.md is out of date"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent)); import windows as W
X = W.ESCAPE; E, H, T, D = X.E, X.H, X.T, X.D; HERE = Path(__file__).resolve().parent
S = W.C["latch_place"]; OPENINGS = {"bath": W.HOLE["bath"], "bed": W.HOLE["bed, sun"], "rear door": W.HOLE["rear door"]}


def box(x0, x1, y0, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def scene(name):
    """What stands still and what turns; x from the hinge's edge of the hole, y outwards, 0 at the wall's outer face."""
    w = OPENINGS[name][0]; still, turns = X.parts(w); strip = w - H["fixed_side"] - E["stop"]["over"]; b = E["bar"]["deep"]; near, far = (S["door_bar_end"],) * 2 if name == "rear door" else (w / 2, E["bar"]["far_end"]); deep = S["deep"] + (W.C["release"]["deeper"] if name == "bed" else 0); edge = strip - S["free"]
    turns["push bar and ribs"] = box(near, w - far, -T - b, -T); turns["flap, lifted"] = box(near, w - far, -T - b - S["flap"], -T); turns["latch with its pull"] = box(edge - S["wide"], edge, -T - deep, -T)
    if name != "rear door": still["ladder's post"] = [(w + S["post"]["beside"] + r + r * np.cos(a), S["post"]["out"] + r * np.sin(a)) for r in [S["post"]["od"] / 2] for a in np.linspace(0, 2 * np.pi, 16, endpoint=False)]
    still["strikers"] = box(strip - S["striker"], w - H["fixed_side"], -T - deep, -T - E["stop"]["thick"]); return still, turns


def room(name, thing, other):
    """Least room in mm between a turning and a standing part from shut to 5 degrees past open, and the angle."""
    still, turns = scene(name); p, q = turns[thing], still[other]; rp, rq = X.rim(p, 4), X.rim(q, 4)
    return min((float(min(X.distance(X.turned(rp, a), q).min(), X.distance(rq, X.turned(p, a)).min())), float(a)) for a in X.ANGLES)


def way(name, flap):
    """Clear width with the leaf open at 100 degrees, flap folded flat or standing out, strikers counted."""
    w = OPENINGS[name][0]; turns = scene(name)[1]; most = max(X.turned(p, E["open_to"])[:, 0].max() for k, p in turns.items() if flap or k != "flap, lifted"); return w - H["fixed_side"] - E["stop"]["over"] - S["striker"] - max(most, H["fixed_side"] + E["stop"]["over"])


def text():
    o = ["<!-- made by sim/windows/clash.py, do not edit -->", "# What moves past what when a window or the rear door opens", "", f"CALCULATED from plan views, shut to {E['open_to'] + 5}°, sizes from `windows.yaml` and `../covers/covers.yaml`. Least room in mm and the angle where it is; {E['sag']} mm of sag and building errors still come off. Not in it: soft seals, screw heads, cables, the ice. The latch holds its striker, so that pair is left out.", ""]; t = lambda *r: o.append("| " + " | ".join(r) + " |")
    t("What turns", "What stands still", *OPENINGS); t(*["---"] * (2 + len(OPENINGS))); scenes = {n: scene(n) for n in OPENINGS}
    groups = {"seal strips": "seal strip", "fixed frame": "of the frame", "wall": "wall,", "strikers": "strikers", "ladder's post": "ladder's post"}
    for thing in scenes["bed"][1]:
        for g, word in groups.items():
            if (thing, g) == ("latch with its pull", "strikers"): continue
            cell = []
            for n in OPENINGS: hits = [room(n, thing, k) for k in scenes[n][0] if word in k]; cell.append(f"{min(hits)[0]:.0f} at {min(hits)[1]:.0f}°" if hits else "none there")
            t(thing, g, *cell)
    o += ["", "## Way left at 100°, strikers counted, mm", ""]; t("", *OPENINGS); t(*["---"] * (1 + len(OPENINGS)))
    for label, flap in (("flap folded flat", False), (f"flap standing out {S['flap']} mm", True)): t(label, *(f"{way(n, flap):.0f}" for n in OPENINGS))
    return "\n".join(o + ["", f"Needed: {W.C['limits']['oval'][1]} mm.", ""])


if __name__ == "__main__":
    f = HERE / "clash.md"; s = text()
    if "--check" in sys.argv: sys.exit(0 if f.read_text(encoding="utf-8") == s else "clash.md is out of date: run python sim/windows/clash.py")
    f.write_text(s, encoding="utf-8", newline="\n"); print(s)
