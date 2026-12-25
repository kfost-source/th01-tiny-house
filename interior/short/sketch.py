# SPDX-License-Identifier: GPL-3.0-or-later
"""Sketches of the gooseneck shortened by 1.0 m, two variants, and of the bumper-pull. Power equipment and dosing machine are not stacked. Checks overlaps, ways, wall strips and roof places, then draws. All places ASSUMED; no weights, strength or daylight."""
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle as Rc

HERE = Path(__file__).resolve().parent; W, T, L, F0 = 2146, 137, 4676, -2450
C = dict(living="#cbb9a0", garden="#85b470", bath="#b9c6cf", power="#de7861", dose="#b79ad6", stairs="#ad8d6e", table="#e4dacd", wall="#444")
bath = [("shower", "bath", 0, 860, 0, 846), ("toilet", "bath", 0, 600, 997, 1457), ("low\ncabinet,\nbasin", "bath", 875, 1175, 0, 865), ("", "wall", 1180, 1210, 0, 900), ("", "wall", 0, 1170, 1608, 1638), ("stairs", "stairs", 0, 1000, 1638, 2146)]
garden = [("cup-\nboard", "living", 1215, 1560, 0, 849), ("garden", "garden", 1600, 3130, 0, 800), ("dosing machine,\nplant shelf above", "dose", 3206, 4203, 50, 660), ("stand here:\nscreen, stop", "bath", 4208, 4671, 0, 660)]
bay = ("power bay, plant\nshelves and pots\nbelow", "power", 2580, 3765, 1536, 2146); kitchen = ("sink, fridge", "living", 3770, 4646, 1646, 2146); kit = ("worktop, fridge  |  hob  |  sink", "living", 3366, 4666, 1586, 2146); bay2 = (bay[0], "power", 2184, 3366, 1536, 2146); hatch2 = (2246, 3046); hob = ("hob", "living", 1980, 2575, 1586, 2146); hatch = (2640, 3440)
bed = [("bed", "living", -2420, -390, 60, 1590), ("clothes", "living", -360, -40, 0, 950)]
# windows: side, from, to, height of the glass box, is it a way out
out = [("sun", -2050, -1100, 800, 1), ("far", -1800, -850, 800, 1), ("sun", 500, 1160, 1170, 1), ("sun", 1665, 3515, 1500, 0)]
V = {
    "1 - table by the entrance": dict(door=(1040, 1946), hatch=hatch2, fixed=bed + bath + garden + [bay2, kit],
        fold=[("stool", "living", 1250, 1610, 900, 1260), ("table\n500 x 400", "table", 1680, 2180, 880, 1280), ("stool", "living", 1520, 1880, 1330, 1690)], glass=out + [("rear", 700, 1460, 1930, 1)],
        note="Kitchen in one row, hob 1.83 m from the front door and 0.60 m from the glass door, power bay 0.24 m from the front door. Table and stools are loose, hang up at night,\nand may not be used until a gas test has passed. Climate units on the rear wall, over the plant shelf and the sink. Battery under the floor between the axles (DEC-055)."),
    "2 - table over the truck by day": dict(door=(1040, 1946), hatch=hatch2, fixed=bath + garden + [bay2, kit, ("clothes", "living", -360, -40, 0, 950), ("seat, half the bed", "living", -2420, -1670, 60, 1590), ("seat, half the bed", "living", -1130, -390, 60, 1590)],
        fold=[("table\n500 x 1,300", "table", -1650, -1150, 180, 1480)], glass=out + [("rear", 700, 1460, 1930, 1)],
        note="The bed becomes two seats and a table each morning. Two sit 650 mm wide each or more, under a 1.29 m ceiling, with a window on both sides. Food goes up five steps and the bed is made up every night."),
}
k = 2135; mv = lambda q: (q[0], q[1], q[2] + k, q[3] + k, q[4], q[5])
V["bumper-pull"] = dict(F0=0, L=7726, title="Bumper-pull, 8.0 m body", door=(1040 + k, 1800 + k), hatch=(hatch[0] + k, hatch[1] + k),
    fixed=[("bed, storage below", "living", 40, 2070, 0, 1530), ("", "wall", 2100, 2130, 0, 1522), ("", "wall", 2130, 3305, 1522, 1552), ("shower", "bath", 2140, 2910, 0, 760), ("toilet", "bath", 2140, 2740, 911, 1371), ("linen,\nbasin", "bath", 2920, 3270, 0, 760), ("", "wall", 3275, 3305, 0, 900)] + [mv(q) for q in garden + [bay, hob, kitchen]] + [("bench", "living", 6785, 7726, 0, 550), ("bench", "living", 6800, 7726, 1596, 2146), ("table", "table", 6860, 7680, 700, 1446)], fold=[],
    glass=[("sun", 400, 1350, 800, 1), ("far", 400, 1350, 800, 1), ("sun", 2230, 2890, 1160, 1), ("sun", 1665 + k, 3515 + k, 1500, 0), ("rear", 480, 1630, 1000, 0), ("far", 5875, 6460, 860, 0), ("far", 6760, 7426, 1200, 1)],
    note="Everything on one level, fixed table for two at the rear. The bath's own way out is over the shower. Way past the bath 594 mm wide, 6 under our own rule.")


def check(v):
    b = v["fixed"]; bad = [f"{p[0]!r} overlaps {q[0]!r}" for i, p in enumerate(b) for q in b[i + 1:] + (v["fold"] if i == len(b) else []) if p[2] < q[3] and q[2] < p[3] and p[4] < q[5] and q[4] < p[5]]
    bad += [f"{p[0]!r} overlaps {q[0]!r}" for p in v["fold"] for q in b if p[2] < q[3] and q[2] < p[3] and p[4] < q[5] and q[4] < p[5]]
    for s in ("sun", "far"):
        g = sorted([(z[1], z[2]) for z in v["glass"] if z[0] == s] + ([v["door"], v["hatch"]] if s == "far" else [])); gaps = [n[0] - p[1] for p, n in zip(g, g[1:])]
        if min(gaps) < 300: bad.append(f"wall strip {min(gaps)} on {s} side")
        if v.get("F0", F0) and min(abs(e) for p in g for e in p) < 500: bad.append(f"opening too near the step, {s}")
        if v.get("L", L) - g[-1][1] < 300: bad.append(f"opening too near the rear corner, {s}")
    clear = {f"{z[0]} {z[1]}": round((z[2] - z[1] - 140) * (z[3] - 140) / 1e6, 3) for z in v["glass"] if z[4]}; bad += [f"way out {k} only {a} m2" for k, a in clear.items() if a < .53]
    bad += [f"way out {z[0]} {z[1]} narrower than 508" for z in v["glass"] if z[4] and z[2] - z[1] - 140 < 508]
    return dict(misses=bad, clear_m2=clear)


def roof(front, rear, sky):
    """Panels of 2,054 x 1,093, 10 mm apart, 11 mm to the edge, 30 mm round the skylight: with and without one laid crosswise at an end. Room left, mm along the house."""
    a, z, n = front - T + 11, rear + T - 11, 2054; o = {}; row = lambda u, w: max(0, (w - u + 10) // (n + 10))
    for how, u, w in (("all lengthwise", a, z), ("one crosswise at the front", a + 1103, z), ("one crosswise at the rear", a, z - 1103)):
        f, p, q = row(u, w), row(u, sky[0] - 30), row(sky[1] + 30, w); used = lambda m: m * (n + 10)
        o[how] = dict(panels=f + p + q + (how[0] == "o"), left_far_row=w - u - used(f), left_ahead_of_skylight=sky[0] - 30 - u - used(p), left_behind_it=w - sky[1] - 30 - used(q))
    return o


def draw(name, v):
    F0, L = v.get("F0", -2450), v.get("L", 4676)
    f, a = plt.subplots(figsize=(15, 6.2)); a.add_patch(Rc((F0 - T, -T), L - F0 + 2 * T, W + 2 * T, fc="#666")); a.add_patch(Rc((F0, 0), L - F0, W, fc="white")); 
    if F0: a.add_patch(Rc((F0, 0), -F0, W, fc="#eef3f6")); a.plot([0, 0], [0, 1638], color="#333", lw=4)
    for q in v["fixed"] + v["fold"]:
        n, c, x0, x1, y0, y1 = q; fold = q in v["fold"]; a.add_patch(Rc((x0, y0), x1 - x0, y1 - y0, fc=C[c], ec="#333", ls="--" if fold else "-")); a.text((x0 + x1) / 2, (y0 + y1) / 2, n, ha="center", va="center", fontsize=8.5, rotation=90 if x1 - x0 < 800 and y1 - y0 > 1.6 * (x1 - x0) and "\n" not in n else 0)
    for s, u, w, h, way in v["glass"]:
        q = dict(sun=(u, -T, w - u, T), far=(u, W, w - u, T), rear=(L, u, T, w - u))[s]; a.add_patch(Rc(q[:2], q[2], q[3], fc="#bfe8ff", ec="#c0392b" if way else "#1f7ab8", lw=2.4 if way else 1))
        if way: x, y = q[0] + q[2] / 2, q[1] + q[3] / 2; p = dict(sun=(x, -T - 80), far=(x, W + T + 50), rear=(L + T + 50, y))[s]; a.text(*p, "way out", color="#c0392b", fontsize=9, ha="left" if s == "rear" else "center", va="center")
    for (u, w), t in ((v["door"], "front door"), (v["hatch"], "power hatch, outside only")): d = t[0] == "f"; a.add_patch(Rc((u, W), w - u, T, fc="white" if d else "#de7861", ec="#c0392b" if d else "#333", lw=2.4 if d else 1)); a.text((u + w) / 2, W + T + 50, t, ha="center", va="center", fontsize=9, color="#c0392b" if d else "#333")
    B = "title" in v      # under-floor boxes opened from the side; the bed door that shuts itself
    for x0, x1, y, t in ((3400, 4400, -T - 215, "low power box"), (1900, 2440, W + T + 90, "chemicals")) if B else ((100, 1100, -T - 215, "low power box"), (100, 640, W + T + 90, "chemicals")): a.add_patch(Rc((x0, y), x1 - x0, 120, fc="none", ec="#555", ls=":")); a.text((x0 + x1) / 2, y + 60, t + ", below", fontsize=7, ha="center", va="center", color="#555")
    x0 = 5920
    if B: a.add_patch(Rc((x0, 370), 620, 1406, fc="none", ec="#de7861", ls="-.", lw=1.6, zorder=6)); a.text(x0 + 310, 1330 if B else 1400, "battery,\nunder the floor", fontsize=7.5, ha="center", va="center", color="#b4482d", zorder=7)
    if B: a.plot([2130, 2720], [W - 20, W - 20], color="#c0392b", lw=3); a.plot([2115, 2115], [1522, W], color="#c0392b", lw=1, ls="--"); a.text(2425, W - 90, "bed door, open", fontsize=7, ha="center", color="#c0392b")
    else: a.plot([-20, -20], [1078, 1638], color="#c0392b", lw=3); a.plot([-20, -20], [1638, W], color="#c0392b", lw=1, ls="--"); a.text(-60, 1360, "bed door, open", fontsize=7, rotation=90, ha="right", va="center", color="#c0392b")
    if B: a.text(L + 620, -430, "diesel cans: on a stand,\n3 m or more from every way out", fontsize=8, ha="right", va="center", color="#8a4b00")
    if B: x = 7300; a.annotate("heater exhaust", (x, -T), (x, -T - 230), ha="center", fontsize=8.5, color="#555", arrowprops=dict(arrowstyle="<-", color="#555"))
    for q in ([(-T - 370, y, 270, 720) for y in (150, 1220)] if "title" in v else [(-T - 370, 743, 270, 720), (L + T + 100, 1500, 270, 720)]): a.add_patch(Rc(q[:2], q[2], q[3], fc="#ddd", ec="#333", ls=":")); a.text(q[0] + 135, q[1] + 360, "outdoor\nunit", rotation=90, ha="center", va="center", fontsize=7.5)
    a.set_title(v.get("title", f"Gooseneck 1.0 m shorter, variant {name}"), loc="left", fontweight="bold"); a.text(F0 - T, -560, v["note"] + "\nTruck at the left, sun side at the bottom. Dashed: folds away. Sketch only: strength and daylight not worked out.", fontsize=9, va="top")
    a.set_xlim(F0 - 560, L + 650); a.set_ylim(-1000, W + 560); a.set_aspect("equal"); a.axis("off"); f.savefig(HERE / (f"{name}.png" if "title" in v else f"variant {name}.png"), dpi=120, facecolor="white", bbox_inches="tight"); plt.close(f)


if __name__ == "__main__":
    k_ = k
    for k, v in V.items(): print(k, check(v)); draw(k, v)
    print("roof, gooseneck", roof(F0, L, (1675, 3545))); print("roof, bumper-pull", roof(0, 7726, (1675 + k_, 3545 + k_)))
