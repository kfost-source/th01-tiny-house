# SPDX-License-Identifier: GPL-3.0-or-later
"""Where the battery box leaks heat past its foam, what lower ribs save, and what buys 2 C more. Uses cool.py.
  python sim/battery-cooling/leaks.py [folder with the NASA POWER files]     writes leaks.csv and margins.csv. CALCULATED and SIMULATED from ASSUMED inputs."""
import sys
import numpy as np, pandas as pd
import cool as C
FOLDER = sys.argv[1] if len(sys.argv) > 1 else C.ROOT / "data/weather"
FOAM, BOARD, SHEET, RIB, STEP = .034, .25, 138.0, 167.0, .001      # W/mK: foam, fire board (ASSUMED), 5052 and 6061 aluminium; 1 mm grid
RIBS, SPAN, PITCH = 6, .62, 234                                    # chassis/chassis.yaml "tray"; the ribs run along the road, between the front and rear tray sides


def slab(high=0, thick=3, wide=30, foam=30):
    """W/K per metre of rib for one rib pitch: tray 4 mm, foam, fire board 4 mm, inner case 1 mm. Half the pitch, steady, finite differences."""
    k = np.repeat(np.array([SHEET] * 4 + [FOAM] * foam + [BOARD] * 4 + [SHEET])[:, None], PITCH // 2, axis=1); ny, nx = k.shape
    if high:
        for x in range(thick // 2 + 1): part = min(1.0, thick / 2 - x); k[4:4 + high, x] = part * RIB + (1 - part) * FOAM
        k[4:4 + thick, :wide // 2] = RIB
    n = nx * ny; A = np.zeros((n, n)); b = np.zeros(n); at = np.arange(n).reshape(ny, nx)
    for i, j, g in ((at[:-1], at[1:], 2 / (1 / k[:-1] + 1 / k[1:])), (at[:, :-1], at[:, 1:], 2 / (1 / k[:, :-1] + 1 / k[:, 1:]))):
        i, j, g = i.ravel(), j.ravel(), g.ravel(); A[i, j] -= g; A[j, i] -= g; np.add.at(A, (i, i), g); np.add.at(A, (j, j), g)
    out, inn = STEP / (.04 + STEP / 2 / k[0]), STEP / (.13 + STEP / 2 / k[-1]); A[at[0], at[0]] += out; b[at[0]] = out; A[at[-1], at[-1]] += inn      # outside 1 degree, inside 0
    return 2 * float(np.sum(np.linalg.solve(A, b)[at[-1]] * inn))


def rib_stress(high, thick, wide=30, kg=316, g=3):
    """N/mm2 in tray sheet and rib when the full box is thrown up or down at 3 g. Sheet and rib act as one beam, as in chassis/joints.py."""
    parts = ((PITCH * 4, 2, 4), (wide * thick, 4 + thick / 2, thick), (thick * (high - thick), 4 + (high + thick) / 2, high - thick)); a = sum(p[0] for p in parts); z = sum(p[0] * p[1] for p in parts) / a
    i = sum(p[0] * (p[2] ** 2 / 12 + (p[1] - z) ** 2) for p in parts); m = g * 9.81 * kg * SPAN * 1000 / 8 / RIBS; return m * z / i, m * (4 + high - z) / i


def cable(length, copper=67.4e-6, skin=.015, h=7.0, n=4):
    """Bare fin sum: copper takes heat from the air on both sides and carries it through the foam. Four 2/0 cables."""
    ka = 390 * copper; return n / (2 / np.sqrt(h * np.pi * skin * ka) + length / ka)


def rib_leak(high, thick, foam=30):
    return RIBS * SPAN * (slab(high, thick, foam=foam) - slab(foam=foam))


def leak_table():
    rows = []
    for name, high, thick, length, rim in (("as drawn", 30, 3, .03, .1), ("low ribs, long cable path", 25, 4, .25, .1)):
        s, r = rib_stress(high, thick); d = {"ribs": rib_leak(high, thick), "cables": cable(length), "rim, kept 30 mm apart (ASSUMED)": rim, "bolts (ASSUMED)": .05, "vent, flap shut (ASSUMED)": .1}
        rows += [dict(design=name, path=p, w_k=v) for p, v in d.items()] + [dict(design=name, path="SUM", w_k=sum(d.values())), dict(design=name, path=f"stress at 3 g, N/mm2: sheet {s:.0f}, rib {r:.0f}")]
    return pd.DataFrame(rows).round(3)


def box(sides, ends, bottom, ribs, rest):
    """W/K and kg of foam and 4 mm tray over the 30 mm box, with a thickness in mm for the two short sides at the rails, front and rear, and bottom. Mean areas, inner case 0.544 x 1.330 x 0.316 m."""
    x, y, z = .544, 1.330, .316; g, e, b = ((t + 8) / 1000 for t in (sides, ends, bottom)); X, Y, Z = x + 2 * e, y + 2 * g, z + b; ar = ((x * z + X * Z, sides), (y * z + Y * Z, ends), ((x * y + X * Y) / 2, bottom))
    tray = lambda g, e, b: (2 * (x + 2 * e + y + 2 * g) * (z + b) + (x + 2 * e) * (y + 2 * g)) * .004 * 2680
    return sum(a / (.17 + t / 1000 / FOAM) for a, t in ar) + ribs + rest, sum(a * t / 1000 * 40 for a, t in ar) + tray(g, e, b) - tray(.038, .038, .038)


def margins():
    T, S, ix = C.weather("Phoenix", FOLDER); a = ix.get_loc(pd.Timestamp("2023-07-05 07:00", tz="UTC")); sl = slice(a, a + 408); cold = pd.Series(C.weather("Minneapolis", FOLDER)[0]).rolling(72).mean().min(); rows = []
    first, still, stirred, poor = C.loop_w_k(), C.floor_loop_w_k(), C.floor_loop_w_k(fans=True), C.floor_loop_w_k(gap=9); far, near = .25 + cable(.03), .25 + cable(.25); d30, l30, l45, l60 = box(30, 30, 30, rib_leak(30, 3), far), box(30, 30, 30, rib_leak(25, 4), near), box(45, 45, 30, rib_leak(25, 4), near), box(60, 60, 60, rib_leak(25, 4, 60), near)
    for name, (ua, kg), l, fan in (("first loop, 30 mm, as drawn", d30, first, 4), ("only low ribs", l30, first, 4), ("only 60 mm foam", box(60, 60, 60, rib_leak(30, 3, 60), far), first, 4), ("only a radiator twice as big", d30, 1 / (1 / first - 1 / 25 + 1 / 50), 4), ("only cold floor, no fans", d30, still, 0), ("only cold floor, with fans", d30, stirred, 4),
                                   ("cold floor, low ribs, 30 mm", l30, still, 0), ("cold floor, low ribs, 45 mm sides, 30 bottom", l45, still, 0), ("cold floor, low ribs, 60 mm", l60, still, 0), ("cold floor, low ribs, 60 mm, 3 mm of air under the packs", l60, poor, 0)):
        for room in (28, 30):
            k = dict(way="loop", ua=ua, loop_ua=l, fans_w=fan, room=room, stop=(99, 98)); w = C.run(T[sl], S[sl], **k).iloc[240:]; h = C.run(T[sl] + C.I["hot_day_k"], S[sl], add_k=5, mohm=40, **k).iloc[240:]
            rows.append(dict(design=name, box_w_k=ua, foam_and_tray_kg=kg, loop_w_k=l, room_c=room, week_c=w.t.max(), hard_c=h.t.max(), kwh_72h_minneapolis_10=(ua * (10 - cold) - 14 - .27 * 10) * .072))
    return pd.DataFrame(rows).round(2)


if __name__ == "__main__":
    t = leak_table(); m = margins(); t.to_csv(C.HERE / "leaks.csv", index=False, lineterminator="\n"); m.to_csv(C.HERE / "margins.csv", index=False, lineterminator="\n"); print(t.to_string(), "\n", m.to_string())
