# SPDX-License-Identifier: GPL-3.0-or-later
"""Fire from below against the house floor beside the rails: over the fire floor, ahead of and behind it, and at the wheel boxes. One line of layers, no heat sideways; how much foam stays under 75 C and when the inner skin gets there.
  python3 sim/floor-pack/floor_spots.py      writes floor_spots.txt. CALCULATED from partly ASSUMED inputs. Foam over 100 C counts as melted away: its place then passes heat 200 times as well (ASSUMED, about radiation across a hollow of 60 mm at 700 C); burning foam is left out."""
from pathlib import Path
import numpy as np
from rail_heat import D, SB, WOOL, MICRO
HERE = Path(__file__).resolve().parent; SHEET = D["fire_covers_smallest"]["sheet"]; BELOW, ABOVE = SHEET["below"]["t"] / 1e3, SHEET["above"]["t"] / 1e3      # the sheet's own steel
WAYS = {"middle, over the fire floor (40 board)": (40, MICRO, 135), "between the rails ahead of or behind the fire floor, bare": (0, None, 135), "the same, wool 13 in steel": (13, WOOL, 135), "the same, wool 25 in steel": (25, WOOL, 135), "wheel box, bare": (0, None, 40), "wheel box, wool 13 in steel": (13, WOOL, 40), "wheel box, wool 25 in steel": (25, WOOL, 40)}      # cover mm, its table, foam mm (sim/deck-shell/house.yaml, floor 145 thick with skins)
TIMES = (2.5, 7.5, 12.5, 30)


RHO_C = {"wool": 128 * 1050, "board": 280 * 950}


def run(fire, mm, k, foam, start=35., bare=0., hollow=200, thin=5.):
    """Minutes: underside skin 75, inner skin 75; and mm of foam under 75 C at TIMES. bare: share of the cover open; hollow: how many times better melted foam's place passes heat."""
    n = round(foam / thin); m = round(mm / 5) if mm % 5 == 0 else 3; wool = RHO_C["wool" if k is WOOL else "board"]
    d = np.array([BELOW if k is WOOL else .00095] * bool(mm) + [mm / 1e3 / max(m, 1)] * m + [ABOVE if k is WOOL else .0005] * bool(mm) + [.0012] + [thin / 1e3] * n + [.003 if foam > 100 else .0008]); u = len(d) - n - 2      # u: the floor's underside skin
    c = d * np.array([7900 * 500.] * bool(mm) + [wool] * m + [7900 * 500.] * bool(mm) + [1900 * 1200.] + [33 * 1400.] * n + [1900 * 1200.]); lam0 = np.array([20.] * bool(mm) + [0.] * m + [20.] * bool(mm) + [.3] + [.034] * n + [.3])
    T = np.full(len(d), start); gone = np.zeros(len(d), bool); dt = .025 if mm else .05; skin = inner = None; left = {}; q = lambda s: 25 * (fire - s) + .8 * SB * ((fire + 273) ** 4 - (s + 273) ** 4)
    for i in range(int(1800 / dt)):
        gone[u + 1:-1] |= T[u + 1:-1] > 100; lam = lam0 * np.where(gone, hollow, 1)
        if mm: lam[1:m + 1] = np.interp(T[1:m + 1], *k)
        r = d / lam / 2; g = (T[:-1] - T[1:]) / (r[:-1] + r[1:]); Q = np.zeros(len(d)); Q[:-1] -= g; Q[1:] += g; Q[0] += q(T[0])
        if mm and bare: Q[u] += bare * q(T[u])
        Q[-1] -= 8 * (T[-1] - start); T += Q * dt / c; t_ = (i + 1) * dt / 60
        if skin is None and T[u] > 75: skin = t_
        if inner is None and T[-1] > 75: inner = t_
        for t in TIMES:
            if t not in left and t_ >= t - 1e-6: left[t] = thin * int((T[u + 1:-1] < 75).sum())
    return skin, inner, left


def kilos():
    """Both wheel boxes from below: 1.8 long, 252 inward, side from the floor's underside (z 700) to 172 over the floor (z 1,009), two ends; the lid's strip under the wall left out, about 2 kg more; floor ahead of the fire floor from the hangers' heat zone's end, x 2,150 to 2,584, rail to rail."""
    per = (.025 * 128 + (BELOW + ABOVE) * 7900) * 1.2; return {"two wheel boxes": 2 * (1.8 * (.252 + .309) + 2 * .252 * .309) * per, "floor ahead of the fire floor": .434 * 1.442 * per, "floor behind it to x 3,990": .258 * 1.442 * per}


def report():
    """bare share: heat spread evenly over the skin, kinder than one open slot."""
    say = lambda v: "over 30" if v is None else f"{v:.1f}"; o = ["Fire below against the floor beside the rails. CALCULATED, inputs partly ASSUMED, no test; steady fire from the first second; start 35 C", "place | underside 75 C, min | inner skin 75 C, min | mm of foam under 75 C after " + ", ".join(map(str, TIMES)) + " min"]
    for fire in (800, 1000):
        for bare in (0, .03):
            o += ["", f"{fire} C" + (", 3 of 100 of the cover open" if bare else "")]
            for n, (mm, k, foam) in WAYS.items():
                if bare and not mm: continue
                a, b, l = run(fire, mm, k, foam, bare=bare); o.append(f"  {n} | {say(a)} | {say(b)} | " + ", ".join(f"{l[t]:.0f}" for t in TIMES) + f" of {foam}")
    o += ["", "Hot day, start at 50 C, whole covers, inner skin 75 C, 800 / 1,000 C: " + ", ".join(f"{n} {say(run(800, *WAYS[n], start=50.)[1])} / {say(run(1000, *WAYS[n], start=50.)[1])}" for n in ("the same, wool 25 in steel", "wheel box, wool 25 in steel"))]
    o += ["", "Weight, kg, ESTIMATED, wool 25 in stainless 0.4 below and 0.1 above, 20 of 100 for laps and fasteners: " + ", ".join(f"{k} {v:.0f}" for k, v in kilos().items())]
    return "\n".join(o) + "\n"


if __name__ == "__main__": (HERE / "floor_spots.txt").write_text(report(), encoding="utf-8", newline="\n"); print(report())
