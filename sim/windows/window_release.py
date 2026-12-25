# SPDX-License-Identifier: GPL-3.0-or-later
"""Bed windows: one red handle that lets all three latches go of the leaf when bar, cable or latch is jammed. Forces, seconds, what stays in the way.
python sim/windows/window_release.py          writes release.md and release.svg
python sim/windows/window_release.py --check  fails when release.md is out of date"""
import sys
from math import pi
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import windows as W, clash as K
R = W.C["release"]; BED = W.PICK["bed, sun"]


def side_load(v):
    """All that pulls at the latch side of a parked bed window, N: seals, gas spring, wind of v m/s that sucks outwards."""
    a, b = W.HOLE["bed, sun"]; return W.C["upright"]["seals_n_m"] * (a + b) / 1e3 + R["spring_side_n"] + .5 * 1.225 * v ** 2 * W.C["wind"]["out"]["bed, sun"] * a * b / 2e6


def pull(v, friction):
    """Hand at the handle, N. Each slide rubs on two faces with the latch's load; the claw grips between the studs, so nothing levers; all three springs, the handle's own and the losses in rod and lever come on top."""
    h = R["handle"]; return (2 * friction * side_load(v) + 3 * R["slide"]["spring_n"] + h["spring_n"]) / h["ratio"] / h["efficiency"]


def push(load):
    """Push at the bar with so much on the latch side, N: the latch study's two guesses drawn on as a straight line, and the lever that frees the latches over 20 mm instead of 10."""
    q = R["push"]; a, b = side_load(0), side_load(R["wind"]); return (q["calm"] + (q["windy"] - q["calm"]) * (load - a) / (b - a)) * q["was"] / q["unlatch"] + q["spring"]


def holds():
    """Stress in MPa and times to yield. The claw grips up to claw_off beside the middle between the two studs, so one takes more than half: neck of that stud, edge of the slot, stud's head on the slide."""
    s, p = R["studs"], R["slide"]; f = R["hold_n"] * (.5 + R["claw_off"] / s["apart"]); y = R["yield_mpa"]; lip = (s["head"] - p["slot"]) / 2
    x = {"neck of the worse stud, pulled": f / (pi * s["neck"] ** 2 / 4), "edge of the slot, bent": f / 2 * (lip / 2 + p["slot"] / 2 - s["neck"] / 2) * 6 / (s["head"] * p["thick"] ** 2), "slide between its guides, bent": f * p["guides"] / 4 * 6 / (p["net_wide"] * p["thick"] ** 2), "stud's head on the slide": f / (2 * lip * s["head"] * pi / 4)}
    return {k: (v, y / v) for k, v in x.items()}


def striker(name):
    """The bracket sticks out from the fixed frame to the claw and bends: its lever in mm, what it bears to yield in N, times the whole latch side of that opening, upper wind case."""
    s, l = R["striker"], K.S; arm = W.ESCAPE.E["stop"]["over"] + l["free"] + s["claw_in"]; bears = s["wide"] * s["thick"] ** 2 / 6 * s["yield_mpa"] / arm; p = W.PICK[name]; high = W.C["wind"]["out_high"].get(name)
    load = W.upright(p)[1] + ((W.wind_pa(p, high) - W.wind_pa(p)) * W.area(W.HOLE[name]) / 2 if high else 0); return arm, bears, bears / load


def shake():
    """Times the springs are stronger than three times gravity along the slide: one slide, and rod with the loop, whose mass counts as often as the lever."""
    g = 9.81 * R["shake_g"]; return R["slide"]["spring_n"] / (R["slide"]["kg"] * g), R["handle"]["spring_n"] / ((R["handle"]["rod_kg"] + R["handle"]["loop_kg"] * R["handle"]["ratio"]) * g)


def parting():
    """The leaf turns about its pins while the studs leave: how far a stud's head goes sideways over its own length in the slide, and the room round it in the hole, mm."""
    x = R["slide"]["thick"] + 4; far = K.OPENINGS["bed"][0] - 80; y = 50 + K.S["deep"]; return x * y / far + x ** 2 / 2 / far, (R["slide"]["hole"] - R["studs"]["head"]) / 2


def way_left(flap):
    """Clear width when the latches stay behind on the frame, mm."""
    w = K.OPENINGS["bed"][0]; s = K.S; return K.way("bed", flap) + s["striker"] - (s["free"] + s["wide"])


def seconds(): return sum(R["seconds"].values()), R["normal"] + sum(R["seconds"].values())


def bar_way(friction, hand=70):
    """How much further the push bar itself would have to go to draw the slides, mm."""
    return (2 * friction * side_load(R["wind"]) + 3 * R["slide"]["spring_n"]) * R["slide"]["stroke"] / hand


def text():
    o = ["<!-- made by sim/windows/window_release.py, do not edit -->", "# One handle for a jammed bed window: numbers", "", "CALCULATED from `windows.yaml`; sizes, friction and seconds are ASSUMED. Nothing built or tried.", "", "| | |", "| --- | --- |"]; t = lambda a, b: o.append(f"| {a} | {b} |")
    t(f"Load on the latch side, calm / {R['wind']} m/s", f"{side_load(0):.0f} / {side_load(R['wind']):.0f} N")
    for f, n in zip(R["friction"], ("lined", "lined, dirty", "with the liner worn off")): t(f"Pull at the handle, slides {n} ({f:.2f}), calm / {R['wind']} m/s", f"{pull(0, f):.0f} / {pull(R['wind'], f):.0f} N, 89 allowed")
    t("Way of the hand", f"{R['slide']['stroke'] * R['handle']['ratio']} mm")
    for k, (s, n) in holds().items(): t(f"{R['hold_n']:,} N on one latch: {k}", f"{s:.0f} MPa, {n:.1f} times to yield")
    for n in ("bath", "bed, sun", "rear door"): a, b, c = striker(n); t(f"Striker's bracket {R['striker']['wide']} x {R['striker']['thick']} mm, {a} mm out from the frame, {n}: whole latch side on it", f"bears {b:,.0f} N, {c:.1f} times to yield")
    a, b = shake(); t(f"Springs against {R['shake_g']} g: one slide / rod and handle", f"{a:.1f} / {b:.1f} times"); a, b = parting(); t("Sideways while the studs leave / room round them", f"{a:.1f} / {b:.1f} mm"); t("What the springs alone put against a pull at the loop", f"{(3 * R['slide']['spring_n'] + R['handle']['spring_n']) / R['handle']['ratio']:.0f} N: nothing on the road, so a pin blocks the rod"); t("Way left with the latches behind, flap flat / standing out", f"{way_left(False):.0f} / {way_left(True):.0f} mm, 432 asked")
    t("If the push bar drew the slides itself, at 70 N: further way, slides lined and dirty / liner worn off", f"{bar_way(R['friction'][1]):.0f} / {bar_way(R['friction'][2]):.0f} mm; the bar is {W.ESCAPE.E['bar']['deep']} mm deep")
    a, b = seconds(); t("Seconds more than a normal opening", " + ".join(f"{v} {k}" for k, v in R["seconds"].items()) + f" = {a}"); t("Second person on the ground, one window jammed", f"about {b} s, 60 asked"); return "\n".join(o + [""])


def picture():
    import matplotlib; matplotlib.use("Agg"); matplotlib.rcParams.update({"svg.hashsalt": "th01", "font.size": 10, "svg.fonttype": "none", "font.family": "DejaVu Sans"})
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle as B
    fig = plt.figure(figsize=(15, 7.4)); a = fig.add_axes([.02, .1, .34, .74]); b = fig.add_axes([.37, .1, .27, .74]); c = fig.add_axes([.67, .1, .32, .74]); red, steel, dark = "#c0504d", "#aab4bd", "#333"
    def note(x, at, to, s): x.annotate(s, at, to, va="center", arrowprops=dict(arrowstyle="-", color="#888", lw=.8))
    w, h = W.HOLE["bed, sun"]; a.add_patch(B((0, 0), w, h, fc="#7d9a7d", ec=dark)); a.add_patch(B((36, 36), w - 72, h - 72, fc="#a9bda9", ec=dark)); a.add_patch(B((70, 70), w - 140, h - 140, fc="#cfe6f1", ec="#246")); x = w - 44 - K.S["free"] - K.S["wide"]
    a.plot([x - 18, x - 18], [120, h - 130], color=red, lw=3)
    for y in (100, h / 2 - 20, h - 150): a.add_patch(B((x, y), 40, 40, fc=dark)); a.add_patch(B((x - 22, y + 10), 22, 20, fc=red, ec=dark))
    a.add_patch(B((w / 2, h / 2 - 45), w / 2 - 100 - 40, 90, fc="#f4c542", ec=dark)); a.add_patch(B((x - 110, 95), 80, 60, fc="none", ec=red, lw=2, hatch="//")); a.plot([x - 100, x - 18], [125] * 2, color=red, lw=7, solid_capstyle="round")
    note(a, (x - 100, 125), (90, h - 130), "one red loop to pull, under its\nown cover, glows in the dark"); note(a, (x - 18, 250), (110, 230), "rod: only pushes, so if it\nbreaks, nothing opens"); note(a, (w / 2 + 40, h / 2), (110, h / 2 + 60), "push bar, the\nusual way"); a.set_xlim(-20, w + 20); a.set_ylim(-20, h + 20); a.set_title("Window from the room", loc="left", weight="bold")
    def latch(ax, off, title):
        ax.add_patch(B((-60, 0), 90, 34, fc="#efe6c8", ec=dark)); ax.add_patch(B((-60, 0), 90, 4, fc="#7d9a7d", ec=dark)); ax.add_patch(B((48, 0), 40, 34, fc="#7d9a7d", ec=dark)); base = -5
        ax.add_patch(B((-45, base), 66, 5, fc=steel, ec=dark)); ax.add_patch(B((-45 - (12 if off else 0), base - 4.5), 62, 4, fc=red, ec=dark)); d = -46 if off else 0
        for s in (-24, 2): ax.add_patch(B((s - 4, base - 12 + d), 8, 12, fc=steel, ec=dark)); ax.add_patch(B((s - 7, base + d), 14, 4, fc=steel, ec=dark))
        ax.add_patch(B((-38, base - 16 + d), 52, 4, fc=steel, ec=dark)); ax.add_patch(B((-38, base - 44 + d), 52, 28, fc=dark)); ax.add_patch(B((-18, base - 34 + d), 80, 8, fc="#d9a441", ec=dark)); ax.add_patch(B((58, base - 34 + d), 10, 36 - d, fc="#d9a441", ec=dark)); ax.set_xlim(-75, 95); ax.set_ylim(-112, 48); ax.set_title(title, loc="left", weight="bold")
        return base, d
    latch(b, False, "Latch held on the leaf"); note(b, (-30, -8), (-70, -68), "red slide with keyhole slots:\nholds two headed studs"); note(b, (-20, -30), (-70, -100), "latch, 6.7 kN"); note(b, (62, -20), (30, -92), "striker on the fixed\nframe; its grip lies\nbetween the studs"); b.text(-55, 38, "outdoors"); b.text(-20, 15, "leaf")
    latch(c, True, "Slide drawn 15 mm: leaf goes, latch stays"); c.annotate("", (-15, 46), (-15, 24), arrowprops=dict(arrowstyle="->", color=red, lw=2)); note(c, (-15, -75), (-70, -104), "stuck latch stays on its striker"); 
    for x in (a, b, c): x.set_aspect("equal"); x.axis("off")
    fig.suptitle("TH-01: one handle frees a jammed bed window", x=.02, ha="left", fontsize=16, weight="bold"); fig.text(.02, .03, "Concept, nothing built or tried. Sketch of the principle, sizes ASSUMED. Not for making parts.", color="#b3261e"); fig.savefig(HERE / "release.svg", metadata={"Date": None})
    for f in sys.argv[1:]: fig.savefig(f, dpi=100)


if __name__ == "__main__":
    f = HERE / "release.md"; s = text()
    if "--check" in sys.argv: sys.exit(0 if f.read_text(encoding="utf-8") == s else "release.md is out of date: run python sim/windows/window_release.py")
    f.write_text(s, encoding="utf-8", newline="\n"); picture(); print(s)
