# SPDX-License-Identifier: GPL-3.0-or-later
"""Bed smoke door, hand sums: size, weight, force to shut and to open, bending in heat, leak and its yearly test.
python sim/bed-door/door.py          writes door.md
python sim/bed-door/door.py --check  fails when door.md is out of date"""
import math, sys
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parent; D = yaml.safe_load((HERE / "door.yaml").read_text(encoding="utf-8")); O, F, S = D["opening"], D["leaf"], D["spring"]
W = (O["y"][1] - O["y"][0] + sum(F["lap"])) / 1e3; H = (O["z"][1] - O["z"][0] + F["below"] - F["gap_top"]) / 1e3; ROUND = 2 * (W + H); CLEAR = (O["y"][1] - O["y"][0], O["z"][1] - O["z"][0] - O["strip"])


def leaf_kg(): s = D["skin"]; return W * H * ((s["cold_mm"] + s["hot_mm"]) / 1e3 * s["steel"] + s["wool_mm"] / 1e3 * s["wool"]) + ROUND * s["rim_kg_m"] + s["pane_kg"]


def kg(): k = D["kg"]; return leaf_kg() + ROUND * k["frame_per_m"] + sum(v for n, v in k.items() if n != "frame_per_m")


def seal(n): return n * W * (H + W)      # Nm about the hinge to squeeze the tube along the free edge, top and bottom


def press(pa): return pa * W * H * W / 2      # Nm of an even pressure on the leaf


def tilt(): return leaf_kg() * 9.81 * math.sin(math.radians(D["tilt_deg"])) * W / 2


def spare(n, springs=2, extra=0): return springs * S["shut_nm"] + extra - seal(n) - D["seal"]["loss_nm"] - tilt()      # Nm left over with the tube fully squeezed; below 0 it isn't


def wind(nm): return math.sqrt(nm / (W * H * W / 2) / .5 / 1.225 / D["wind_factor"])      # m/s into an open bed window that pushes with so many Nm


def handle(extra=0): return (S["n"] * S["shut_nm"] + D["seal"]["loss_nm"] + tilt() + extra) / D["handle"] / D["lever"]      # N at the lever, most, as if the tube no longer pushed


def swing(): return (S["n"] * S["open_nm"] + D["seal"]["loss_nm"] + tilt()) / D["handle"]      # N once the leaf is off its seal


def gap(): return math.radians(S["last_deg"]) * W * 1e3      # mm at the free edge where the springs become strong


def holds(cm2): return [s * D["leak"]["asked_cm2"] / cm2 for s in D["leak"]["holds_s"]]      # s behind the shut door; the bed fire study's times go with one over the leak


def hold(): return S["n"] * S["open_nm"] / D["handle"]


def bow(k): return D["hot"]["steel_per_k"] * k * (H * 1e3) ** 2 / 8 / F["thick"]      # mm in the middle, skins glued together


def flow(cm2, pa): return D["leak"]["cd"] * cm2 / 1e4 * math.sqrt(2 * pa / 1.2) * 1e3      # L/s


def published(): l = D["leak"]; return l["mobile_home_l_s_m2"] * W * H / flow(1, l["pa"])      # cm2 a mobile home's door of this size may leak


def drops(share, sure=.95): return math.ceil(math.log(1 - sure) / math.log(1 - share))      # drops in a row without a failure that show at most this share


def text():
    n = D["seal"]["n_per_m"]; w = D["magnet"]["w"]; a, b = D["fire_pa"]; j = lambda *v, f=".1f": " / ".join(format(x, f) for x in v)
    rows = [("Leaf, width x height", f"{W * 1e3:.0f} x {H * 1e3:.0f} mm"), ("Doorway left clear", f"{CLEAR[0]} x {CLEAR[1]} mm"), ("Leaf / whole door without the fixed wall", f"{j(leaf_kg(), kg())} kg"), ("Seal, once round", f"{ROUND:.2f} m"),
        (f"To squeeze the tube at {n[0]} / {n[1]} / {n[2]} N per metre", f"{j(*map(seal, n))} Nm"), ("Springs, both, at the shut end", f"{S['n'] * S['shut_nm']:.1f} Nm"), (f"Left over with {n[0]} / {n[1]} / {n[2]} N per metre, house {D['tilt_deg']} degrees out of level", f"{j(*map(spare, n))} Nm"),
        ("The same with one spring broken", f"{j(*(spare(x, 1) for x in n))} Nm"), (f"A fire in the rooms adds, {a} / {b} Pa", f"{j(press(a), press(b))} Nm"), (f"One spring broken, {b} Pa of fire helping", f"{j(*(spare(x, 1, press(b)) for x in n))} Nm"),
        ("Bed fan still at full pushes it open with", f"{press(D['fan_pa']):.1f} Nm"), ("Wind into an open bed window: seal starts to lift / leaf comes off", f"{wind(spare(n[1])):.0f} / {wind(S['n'] * S['shut_nm']):.0f} m/s"), ("Push over the last stretch, at the free edge / 100 mm from the hinge", f"{S['n'] * S['shut_nm'] / W:.0f} / {S['n'] * S['shut_nm'] / .1:.0f} N"),
        ("Springs strong over the last / before that they push at the free edge with", f"{gap():.0f} mm / {S['n'] * S['open_nm'] / W:.0f} N"), (f"Holds smoke, thin / middle / thick: {D['leak']['asked_cm2']} cm2 / {D['leak']['hot_cm2']} cm2", f"{j(*D['leak']['holds_s'], f='.0f')} s / {j(*holds(D['leak']['hot_cm2']), f='.0f')} s"), ("At the lever swung free of the seal", f"{swing():.0f} N"),
        ("At the lever to pry it open, no fire / with that fire", f"{j(handle(), handle(press(a)), handle(press(b)), f='.0f')} N, {D['allowed_n']} allowed"),
        ("Magnet must hold / holds when it touches", f"{hold():.0f} / {D['magnet']['n']} N"), (f"Battery for {D['magnet']['days']} days at {w[0]} / {w[1]} / {w[2]} W", f"{j(*(x * 24 * D['magnet']['days'] for x in w), f='.0f')} Wh"), ("Pull on the cord with both springs dead: until it touches / to squeeze the seal", f"{j((D['seal']['loss_nm'] + tilt()) / D['cord_arm'], (seal(n[1]) + D['seal']['loss_nm'] + tilt()) / D['cord_arm'], f='.0f')} N"),
        (f"Leaf bends in the middle if its skins were glued, {D['hot']['across_k'][0]} / {D['hot']['across_k'][1]} K across", f"{j(*map(bow, D['hot']['across_k']), f='.0f')} mm"), ("What a mobile home's outer door of this size may leak", f"{published():.1f} cm2"),
        (f"{D['leak']['asked_cm2']} cm2 as a round hole / its flow at {D['test']['pa']} Pa", f"{math.sqrt(D['leak']['asked_cm2'] * 100 * 4 / math.pi):.0f} mm / {flow(D['leak']['asked_cm2'], D['test']['pa']):.1f} L/s"), ("Drops in a row without a failure that show at most 5% / 3% / 1%", j(*map(drops, (.05, .03, .01)), f="d"))]
    return "\n".join(["<!-- made by sim/bed-door/door.py, do not edit -->", "# Bed smoke door", "", "CALCULATED by hand sums from mostly ASSUMED numbers (`door.yaml`). Nothing was built or tried.", "", "| | |", "| --- | --- |", *[f"| {x} | {y} |" for x, y in rows], ""])


if __name__ == "__main__":
    f = HERE / "door.md"; s = text()
    if "--check" in sys.argv: sys.exit(0 if f.exists() and f.read_text(encoding="utf-8") == s else "door.md is out of date: run python sim/bed-door/door.py")
    f.write_text(s, encoding="utf-8", newline="\n"); print(s)
