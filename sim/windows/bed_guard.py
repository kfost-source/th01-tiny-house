# SPDX-License-Identifier: GPL-3.0-or-later
"""Four bars on the leaf of a bed window: they hold a sleeper if the glass is broken, and swing out with the window. Hand sums and the plan view of clash.py.
python sim/windows/bed_guard.py          writes bed-guard.md
python sim/windows/bed_guard.py --check  fails when bed-guard.md is out of date"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); import windows as W, clash as K, window_release as L
HERE = Path(__file__).resolve().parent; G = W.C["guard"]; PICK = W.PICK["bed, sun"]


def tube(which="tube"):
    """Second moment mm4 and section modulus mm3 against a push out of the room, kg per metre."""
    t = G[which]; b, d, w = t["high"], t["deep"], t["wall"]; m = (b * d ** 3 - (b - 2 * w) * (d - 2 * w) ** 3) / 12; return m, 2 * m / d, (b * d - (b - 2 * w) * (d - 2 * w)) * t["kg_m3"] / 1e6


def span(): return G["ends"][1] - G["ends"][0]


def bar():
    """One bar alone, held at its ends, the person at its middle: stress MPa, times to yield, bend mm; load that starts to bend it for good, N; energy it takes till then, J."""
    m, z, _ = tube(); t = G["tube"]; s = G["load_n"] * span() / 4 / z; bend = G["load_n"] * span() ** 3 / (48 * t["e_gpa"] * 1e3 * m); y = t["yield_mpa"] / s
    return s, y, bend, y * G["load_n"], y ** 2 * G["load_n"] * bend / 2e3


def folds():
    """Load at which one bar folds in its middle, N."""
    t = G["tube"]; b, d, w = t["high"], t["deep"], t["wall"]; return t["yield_mpa"] * (b * d ** 2 - (b - 2 * w) * (d - 2 * w) ** 2) / span()


def thrown(): return G["thrown"]["kg"] * G["thrown"]["m_s"] ** 2 / 2


def kg(): return sum(tube("strong" if i in G["strong_ones"] else "tube")[2] * span() / 1e3 + 2 * G["foot_kg"] for i in range(len(G["heights"]))) + flap()["kg"]


def edges(): return [(h - G["tube"]["high"] / 2, h + G["tube"]["high"] / 2) for h in G["heights"]]


def gaps():
    """Free heights between glass edge, bars and glass edge, bottom to top."""
    low = G["hole_from"] + W.C["frame"]["own frame"]["sight"][2]; e = [low, *(x for q in edges() for x in q), low + W.seen(PICK)[1]]; return [round(b - a) for a, b in zip(e[::2], e[1::2])]


def neighbours():
    """Least height left between any bar and each thing that sits on the leaf."""
    return {n: min(max(a - hi, lo - b) for a, b in edges()) for n, (lo, hi) in G["on_the_leaf"].items()}


def over_bed(): return edges()[-1][1] - G["bed_top"]


def flap():
    """Shut flap with its load in the middle between two ribs, as a beam on two supports: stress, times to yield. Then one rib, and the worse of the two bars with the whole load on the worst rib. The push bar sits on the leaf, the flap on the bars, so the bars' bend counts against the room between them."""
    f = G["flap"]; h, d, w = f["web"], f["deep"], f["wall"]; t = G["strong"]; e = t["e_gpa"] * 1e3; a = [(h * w, w / 2, h * w ** 3 / 12), (2 * w * (d - w), (d + w) / 2, 2 * w * (d - w) ** 3 / 12)]; area = sum(x[0] for x in a); c = sum(x[0] * x[1] for x in a) / area; m = sum(i + q * (y - c) ** 2 for q, y, i in a)
    x = f["ribs_x"]; gap = max(q - p for p, q in zip(x, x[1:])); s = f["load_n"] * gap / 4 * max(c, d - c) / m; bend = f["load_n"] * gap ** 3 / (48 * e * m)
    low, high = G["heights"][1], G["heights"][2]; r = f["rib"]; rib = f["load_n"] * (high - low) / 4 * 6 / (r["thick"] * r["deep"] ** 2); up = sum(G["on_the_leaf"]["push bar"]) / 2; share = max(up - low, high - up) / (high - low) * f["load_n"]
    two, sink = 0, 0
    for q in x: u = q - G["ends"][0]; v = span() - u; two = max(two, share * u * v / span() / tube("strong")[1]); sink = max(sink, share * u ** 2 * v ** 2 / (3 * e * tube("strong")[0] * span()))
    kg = (area * (x[-1] - x[0]) + len(x) * r["thick"] * r["deep"] * (high - low + 2 * r["over"])) * t["kg_m3"] / 1e9; hit = math.sqrt(2 * thrown() * 1e3 * f["load_n"] / sink)
    return dict(flap=(s, t["yield_mpa"] / s), room=r["top"] - K.E["bar"]["deep"], left=r["top"] - K.E["bar"]["deep"] - bend - sink, sink=sink, hit=(hit, r["top"] - K.E["bar"]["deep"] - (bend + sink) * hit / f["load_n"]), rib=(rib, t["yield_mpa"] / rib), bars=(two, t["yield_mpa"] / two), kg=kg, lift=area * (x[-1] - x[0]) * t["kg_m3"] / 1e9 * 9.81 * h / 2 / f["lift_mm"] + f["falls_shut_n"])


def swing():
    """Least room against everything that stands still, the bars leave the strikers out, which sit at other heights; way at 100 degrees with the flap fallen shut."""
    old = K.scene; T = K.T; f = G["flap"]; x = f["ribs_x"]; d = f["rib"]["top"] + f["wall"]
    def scene(n): s, t = old(n); t["guard"] = K.box(*G["ends"], -T - G["strong"]["deep"], -T); t["ribs"] = K.box(x[0], x[-1], -T - d, -T); t["raised"] = K.box(x[0], x[-1], -T - f["rib"]["top"] - f["web"], -T); return s, t
    try:
        K.scene = scene; rooms = min((round(K.room("bed", g, k)[0], 1), k) for g in ("guard", "ribs", "raised") for k in scene("bed")[0] if (g, k) != ("guard", "strikers"))
        K.scene = lambda n: (scene(n)[0], {k: v for k, v in scene(n)[1].items() if k != "raised"}); return rooms, K.way("bed", False)
    finally: K.scene = old


def lean_load(x, n=None): p = K.E["pin"]["x"]; claw = K.OPENINGS["bed"][0] - K.H["fixed_side"] - L.striker("bed, sun")[0]; return (n or G["load_n"]) * (x - p) / (claw - p)      # share of the person that the latch side bears, N


def bracket(n):
    """Whole push n on the flap's end rib, wind on top, all on the middle latch's bracket: N, times to yield."""
    f = lean_load(G["flap"]["ribs_x"][-1], n) + L.side_load(L.R["wind"]); return f, L.striker("bed, sun")[1] / f


def leaning(friction, x): return L.pull(L.R["wind"], friction) + 2 * friction * lean_load(x) / L.R["handle"]["ratio"] / L.R["handle"]["efficiency"]      # red loop, N, while a person leans on a bar


def sheet(limit=.5):
    """Clear plastic that only lies in its lip: thickness in mm at which bending draws no more than this share of the lip out on each side, its bend mm, kg for one window. Small-bend formula, so on the safe side."""
    s = G["sheet"]; a, b = sorted(v / 1e3 for v in W.seen(PICK)); t = 3
    while True:
        w = s["alpha"] * G["load_n"] * a ** 2 / (s["e_gpa"] * 1e9 * (t / 1e3) ** 3)
        if 4 / 3 * w ** 2 / a * 1e3 <= limit * s["bite"]: return t, w * 1e3, W.area(W.pane(PICK)) * t / 1e3 * s["kg_m3"]
        t += 1


def strap(sag=.1): return G["load_n"] / 4 / sag * math.sqrt(1 + 4 * sag ** 2)      # pull in a strap that gives way by this share of its length


def text():
    s, f, bend, first, joule = bar(); (room, what), way = swing(); t = G["tube"]; p, w, m = sheet(); near = neighbours(); q = flap(); V = L.R["wind"]; fr = L.R["friction"]
    return "\n".join(["<!-- made by sim/windows/bed_guard.py, do not edit -->", "# Bars on the leaf of a bed window", "", "CALCULATED by hand sums from ASSUMED loads and sizes (`windows.yaml`, guard). Nothing was built or tried.", "", "| | |", "| --- | --- |",
        f"| {len(G['heights'])} aluminium tubes, flat on the leaf, {span()} mm long | first and last {t['high']} x {t['deep']} x {t['wall']} mm, the two that carry the flap {G['strong']['high']} x {G['strong']['deep']} x {G['strong']['wall']} |", f"| Weight with flap and ribs, one window / both | {kg():.1f} / {2 * kg():.1f} kg |", f"| One of the lighter bars alone, {G['load_n']:,} N at its middle | {s:.0f} MPa, {f:.1f} times to yield |", f"| It bends by | {bend:.0f} mm, {G['behind']} free to the glass |",
        f"| {G['thrown']['kg']} kg thrown against it at {G['thrown']['m_s']} m/s | {thrown():.0f} J; one bar takes {joule:.0f} J before it stays bent, at {first / 1e3:.1f} kN; it folds at {folds() / 1e3:.1f} kN |",
        f"| Flap over the push bar, {G['flap']['load_n']:,} N between two ribs | {q['flap'][0]:.0f} MPa, {q['flap'][1]:.1f} times to yield |", f"| Room from flap to push bar: at rest / with that load / with the thrown body at {q['hit'][0] / 1e3:.1f} kN, if nothing stays bent | {q['room']} / {q['left']:.0f} / {q['hit'][1]:.0f} mm |", f"| The same load on one rib / on the two bars that carry it | {q['rib'][0]:.0f} / {q['bars'][0]:.0f} MPa, {q['rib'][1]:.1f} / {q['bars'][1]:.1f} times to yield |",
        f"| Bracket of the middle latch with the flap's load on its end rib / with the thrown body | {bracket(G['flap']['load_n'])[1]:.1f} / {bracket(q['hit'][0])[1]:.1f} times to yield |",
        f"| Hand that lifts the free flap, at its lower edge | about {q['lift']:.0f} N, hinge clean; with a body on it, it cannot be lifted |",
        f"| Middle of the bars over the house floor | {', '.join(f'{h:,}' for h in G['heights'])} mm |", f"| Top of the top bar over the mattress | {over_bed():.0f} mm |", f"| Free heights, bottom to top | {', '.join(map(str, gaps()))} mm |", *[f"| Height between the nearest bar and: {n} | {v:.0f} mm |" for n, v in near.items()],
        f"| Nearest standing part while the leaf swings | {room} mm, {what}; {K.E['sag']} mm of sag still come off |", f"| Way out left at 100 degrees, with the flap shut again | {way:.0f} mm wide, {W.C['limits']['oval'][1]} asked |", f"| Red loop at {L.R['wind']} m/s while a person leans in the middle of a bar / at the glass edge by the latches, slides lined, lined and dirty, liner worn off | {', '.join(f'{leaning(x, 475):.0f}' for x in fr)} / {', '.join(f'{leaning(x, G["worst_x"]):.0f}' for x in fr)} N, {W.C['limits']['force']} allowed; without the person {' / '.join(f'{L.pull(V, x):.0f}' for x in fr)} |",
        f"| Push bar at {V} m/s, nobody leaning / a person at the glass edge | {L.push(L.side_load(V)):.0f} / {L.push(L.side_load(V) + lean_load(G['worst_x'])):.0f} N, {W.C['limits']['force']} allowed; rough |",
        f"| Clear plastic sheet that only lies in its lip | {p} mm, bends {w:.0f}, {m:.1f} kg a window |", f"| A strap in place of a bar would pull at each upright with | {strap() / 1e3:.1f} kN if it gives way by a tenth; a bar presses with {G['load_n'] / 2e3:.1f} |", ""])


if __name__ == "__main__":
    f = HERE / "bed-guard.md"; s = text()
    if "--check" in sys.argv: sys.exit(0 if f.exists() and f.read_text(encoding="utf-8") == s else "bed-guard.md is out of date: run python sim/windows/bed_guard.py")
    f.write_text(s, encoding="utf-8", newline="\n"); print(s)
