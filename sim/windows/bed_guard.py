# SPDX-License-Identifier: GPL-3.0-or-later
"""Four bars on the leaf of a bed window: they hold a sleeper if the glass is broken, and swing out with the window. Hand sums and the plan view of clash.py.
python sim/windows/bed_guard.py          writes bed-guard.md
python sim/windows/bed_guard.py --check  fails when bed-guard.md is out of date"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); import windows as W, clash as K, release as L
HERE = Path(__file__).resolve().parent; G = W.C["guard"]; PICK = W.PICK["bed, sun"]


def tube():
    """Second moment mm4 and section modulus mm3 against a push out of the room, kg per metre."""
    t = G["tube"]; b, d, w = t["high"], t["deep"], t["wall"]; m = (b * d ** 3 - (b - 2 * w) * (d - 2 * w) ** 3) / 12; return m, 2 * m / d, (b * d - (b - 2 * w) * (d - 2 * w)) * t["kg_m3"] / 1e6


def span(): return G["ends"][1] - G["ends"][0]


def bar():
    """One bar alone, held at its ends, the person at its middle: stress MPa, times to yield, bend mm; load that starts to bend it for good, N; energy it takes till then, J."""
    m, z, _ = tube(); t = G["tube"]; s = G["load_n"] * span() / 4 / z; bend = G["load_n"] * span() ** 3 / (48 * t["e_gpa"] * 1e3 * m); y = t["yield_mpa"] / s
    return s, y, bend, y * G["load_n"], y ** 2 * G["load_n"] * bend / 2e3


def folds():
    """Load at which one bar folds in its middle, N."""
    t = G["tube"]; b, d, w = t["high"], t["deep"], t["wall"]; return t["yield_mpa"] * (b * d ** 2 - (b - 2 * w) * (d - 2 * w) ** 2) / span()


def thrown(): return G["thrown"]["kg"] * G["thrown"]["m_s"] ** 2 / 2


def kg(): return len(G["heights"]) * (tube()[2] * span() / 1e3 + 2 * G["foot_kg"])


def edges(): return [(h - G["tube"]["high"] / 2, h + G["tube"]["high"] / 2) for h in G["heights"]]


def gaps():
    """Free heights between glass edge, bars and glass edge, bottom to top."""
    low = G["hole_from"] + W.C["frame"]["own frame"]["sight"][2]; e = [low, *(x for q in edges() for x in q), low + W.seen(PICK)[1]]; return [round(b - a) for a, b in zip(e[::2], e[1::2])]


def neighbours():
    """Least height left between any bar and each thing that sits on the leaf."""
    return {n: min(max(a - hi, lo - b) for a, b in edges()) for n, (lo, hi) in G["on_the_leaf"].items()}


def over_bed(): return edges()[-1][1] - G["bed_top"]


def swing():
    """Least room against everything that stands still, strikers left out because they sit at other heights; way at 100 degrees with the prouder ribs, flap folded."""
    old = K.scene; T = K.T; far = K.OPENINGS["bed"][0] - K.E["bar"]["far_end"]; d = K.E["bar"]["deep"] + G["ribs"]
    def scene(n): s, t = old(n); t["guard"] = K.box(*G["ends"], -T - G["tube"]["deep"], -T); t["ribs"] = K.box(far - 12, far, -T - d, -T); t["rib"] = K.box(475, 487, -T - d, -T); return s, t
    try: K.scene = scene; return min((round(K.room("bed", g, k)[0], 1), k) for g in ("guard", "ribs", "rib") for k in scene("bed")[0] if (g, k) != ("guard", "strikers")), K.way("bed", False)
    finally: K.scene = old


def leaning(friction): return L.pull(L.R["wind"], friction) + 2 * friction * G["load_n"] / 2 / L.R["handle"]["ratio"] / L.R["handle"]["efficiency"]      # red loop, N, while a person leans on a bar


def sheet(limit=.5):
    """Clear plastic that only lies in its lip: thickness in mm at which bending draws no more than this share of the lip out on each side, its bend mm, kg for one window. Small-bend formula, so on the safe side."""
    s = G["sheet"]; a, b = sorted(v / 1e3 for v in W.seen(PICK)); t = 3
    while True:
        w = s["alpha"] * G["load_n"] * a ** 2 / (s["e_gpa"] * 1e9 * (t / 1e3) ** 3)
        if 4 / 3 * w ** 2 / a * 1e3 <= limit * s["bite"]: return t, w * 1e3, W.area(W.pane(PICK)) * t / 1e3 * s["kg_m3"]
        t += 1


def strap(sag=.1): return G["load_n"] / 4 / sag * math.sqrt(1 + 4 * sag ** 2)      # pull in a strap that gives way by this share of its length


def text():
    s, f, bend, first, joule = bar(); (room, what), way = swing(); t = G["tube"]; p, w, m = sheet(); near = neighbours(); V = L.R["wind"]; fr = L.R["friction"]
    return "\n".join(["<!-- made by sim/windows/bed_guard.py, do not edit -->", "# Bars on the leaf of a bed window", "", "CALCULATED by hand sums from ASSUMED loads and sizes (`windows.yaml`, guard). Nothing was built or tried.", "", "| | |", "| --- | --- |",
        f"| {len(G['heights'])} aluminium tubes, flat on the leaf | {t['high']} x {t['deep']} x {t['wall']} mm, {span()} long |", f"| Weight, one window / both | {kg():.1f} / {2 * kg():.1f} kg |", f"| One bar alone, {G['load_n']:,} N at its middle | {s:.0f} MPa, {f:.1f} times to yield |", f"| It bends by | {bend:.0f} mm, {G['behind']} free to the glass |",
        f"| {G['thrown']['kg']} kg thrown against it at {G['thrown']['m_s']} m/s | {thrown():.0f} J; one bar takes {joule:.0f} J before it stays bent, at {first / 1e3:.1f} kN; it folds at {folds() / 1e3:.1f} kN |",
        f"| Middle of the bars over the house floor | {', '.join(f'{h:,}' for h in G['heights'])} mm |", f"| Top of the top bar over the mattress | {over_bed():.0f} mm |", f"| Free heights, bottom to top | {', '.join(map(str, gaps()))} mm |", *[f"| Height between the nearest bar and: {n} | {v:.0f} mm |" for n, v in near.items()],
        f"| Nearest standing part while the leaf swings | {room} mm, {what}; {K.E['sag']} mm of sag still come off |", f"| Way out left at 100 degrees, with the prouder ribs | {way:.0f} mm wide, {W.C['limits']['oval'][1]} asked |", f"| Red loop at {L.R['wind']} m/s while a person leans on a bar, slides greased / plain / dirty | {' / '.join(f'{leaning(x):.0f}' for x in fr)} N, {W.C['limits']['force']} allowed; without the person {' / '.join(f'{L.pull(V, x):.0f}' for x in fr)} |",
        f"| Clear plastic sheet that only lies in its lip | {p} mm, bends {w:.0f}, {m:.1f} kg a window |", f"| A strap in place of a bar would pull at each upright with | {strap() / 1e3:.1f} kN if it gives way by a tenth; a bar presses with {G['load_n'] / 2e3:.1f} |", ""])


if __name__ == "__main__":
    f = HERE / "bed-guard.md"; s = text()
    if "--check" in sys.argv: sys.exit(0 if f.exists() and f.read_text(encoding="utf-8") == s else "bed-guard.md is out of date: run python sim/windows/bed_guard.py")
    f.write_text(s, encoding="utf-8", newline="\n"); print(s)
