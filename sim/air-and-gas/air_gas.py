#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Virtual tests IT-55 and IT-56: gas of a failing battery pack under or beside the house, and blocked fresh air at night.

    python sim/air-and-gas/air_gas.py --write     # writes results.txt

Hand sums and two mixed rooms. Inputs and limits: checks.yaml.
"""
import math
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
D = yaml.safe_load((HERE / "checks.yaml").read_text(encoding="utf-8"))
LIM = D["limits"]
HF_PPM = 24.05 / 20.01      # ppm for 1 mg/m3 at 20 C


def word(ok):
    return "PASSES" if ok else "FAILS"


# ---------------------------------------------------------------- IT-55
def source():
    """Of one pack: gas and carbon monoxide, L/s, and hydrogen fluoride, mg/s, low and high; then one cell's burst, L/s."""
    g = D["gas"]; gas = [g["kwh"] * x / g["seconds"] for x in g["litres_per_kwh"]]
    return gas, [a * b for a, b in zip(gas, g["co_share"])], [g["kwh"] * x * 1000 / g["seconds"] for x in g["hf_g_per_kwh"]], g["cell"]["litres"] / g["cell"]["seconds"]


def under_house(litres_s, wind=None):
    """Share of gas in the mixed air under the house: open sides in a wind, or behind a skirt (wind None)."""
    u = D["under"]; flow = u["through"] * wind * u["length"] * u["height"] if wind else D["skirt"]["air_changes"] * u["length"] * u["width"] * u["height"] / 3600
    return litres_s / 1000 / (flow + litres_s / 1000)


def burst_hf():
    """Hydrogen fluoride while one cell blows, mg/s, low and high."""
    c = D["gas"]["cell"]; return [c["kwh"] * x * 1000 / c["seconds"] for x in D["gas"]["hf_g_per_kwh"]]


def from_below(wind):
    """Fans off, but the leaks draw from under the house: carbon monoxide and hydrogen fluoride indoors, ppm, high figures."""
    gas, _, hf, _ = source(); share = under_house(gas[1], wind)
    return indoors(share * D["gas"]["co_share"][1] * 1e6, False), indoors(share * hf[1] / gas[1] * 1000 * HF_PPM, False)


def wake(per_s, wind):
    """The same unit as per_s, for each m3 of air behind the house."""
    return per_s / (D["wake"]["mix"] * wind * D["wake"]["side"])


def indoors(outside, fans):
    """After the time of the rule, mixed, with the air of the wake coming in through fans and leaks or leaks alone."""
    h = D["house"]; flow = h["leaks"] * h["air_m3"] / 3.6 + (h["fans"] if fans else 0)
    return outside * (1 - math.exp(-flow / 1000 * LIM["IT-55"]["minutes"] * 60 / h["air_m3"]))


def way_out(per_s, wind, metres):
    p = D["plume"]
    return per_s / (math.pi * (p["start"] + p["spread"] * metres) ** 2 * wind)


# ---------------------------------------------------------------- IT-56
def night(bed, rooms, link, volume, leak, dt=10.0, window_at=None):
    """Two mixed rooms, two sleepers. ppm in the bed space at the end and at most, hours until the alarm and until 5,000 ppm. window_at: ppm at which somebody opens the bed window."""
    a = D["air"]; b = r = a["start"]; gen = a["sleepers"] * a["each"] * 1e6; lb, lr = leak * volume / 3.6, leak * a["rooms_m3"] / 3.6; t, top, alarm, worst, win = 0.0, b, None, None, 0
    while t < LIM["IT-56"]["hours"] * 3600:
        db = gen + (bed + lb + win) * (a["outdoors"] - b) + link * (r - b); dr = (rooms + lr) * (a["outdoors"] - r) + link * (b - r) + bed * (b - r)
        b += db * dt / volume / 1000; r += dr * dt / a["rooms_m3"] / 1000; t += dt; top = max(top, b)
        alarm = alarm or (t / 3600 if b >= LIM["IT-56"]["alarm_ppm"] else None); worst = worst or (t / 3600 if b >= LIM["IT-56"]["never_ppm"] else None)
        if window_at and b >= window_at:
            win = a["window"]
    return b, top, alarm, worst


def nights():
    a = D["air"]; out = {}
    for case, (bed, rooms) in a["cases"].items():
        for name, link in a["between"].items():
            runs = [night(bed, rooms, link, v, k) for v in a["bed_m3"] for k in a["leaks"]]
            out[case, name] = max(runs, key=lambda x: x[1]), min((x[2] for x in runs if x[2]), default=None)
    return out


def report():
    L = LIM["IT-55"]; gas, co, hf, burst = source(); low = L["lel_share"] * D["gas"]["lel"]
    say = ["Virtual tests IT-55 and IT-56. HAND SUMS and two mixed rooms, CALCULATED from ASSUMED and SOURCED inputs in checks.yaml. Nothing measured, no product chosen.",
           f"IT-55 one battery pack fails under or beside the house: {gas[0]:.2f} to {gas[1]:.2f} L/s of gas for an hour, one cell {burst:.0f} L/s for {D['gas']['cell']['seconds']} s, hydrogen fluoride {hf[0]:.0f} to {hf[1]:.0f} mg/s"]
    for name, w in [(f"open under the house, wind {w} m/s", w) for w in D["wind"]] + [("behind a skirt", None)]:
        a, b = under_house(gas[1], w), D["gas"]["cell"]["litres"] / 1000 / (D["under"]["length"] * D["under"]["width"] * D["under"]["height"])
        say.append(f"  {name}: {a:.2%} gas while it goes on, {b:.2%} more by one cell at once if mixed, {low:.2%} allowed  {word(a + b <= low)}; two cells at once {word(a + 2 * b <= low)}")
    for w in D["wind"]:
        c, h = [wake(x * 1000, w) for x in co], [wake(x, w) * HF_PPM for x in hf]
        for fans in (True, False):
            cc, hh = [indoors(x, fans) for x in c], [indoors(x, fans) for x in h]
            say.append(f"  indoors after {L['minutes']} minutes, wind {w} m/s, fans {'running' if fans else 'off, windows shut'}: carbon monoxide {cc[0]:.1f} to {cc[1]:.1f} ppm {word(cc[1] <= L['co_ppm'])}, hydrogen fluoride {hh[0]:.2f} to {hh[1]:.1f} ppm {word(hh[1] <= L['hf_ppm'])}")
    for name, w in [(f"wind {w} m/s", w) for w in D["wind"]] + [("skirt", None)]:
        c, h = from_below(w); say.append(f"  indoors after {L['minutes']} minutes, fans off, but air leaks in through the floor, {name}: carbon monoxide up to {c:.0f} ppm {word(c <= L['co_ppm'])}, hydrogen fluoride up to {h:.1f} ppm {word(h <= L['hf_ppm'])}")
    for m in D["ways_out"]:
        h = [way_out(hf[i], w, m) * HF_PPM for i, w in ((0, D["wind"][-1]), (1, D["wind"][0]))]; c = way_out(burst * D["gas"]["co_share"][1] * 1000, D["wind"][0], m)
        say.append(f"  straight downwind of the box, {m} m: hydrogen fluoride {h[0]:.1f} to {h[1]:.0f} ppm {word(h[1] <= L['escape_hf_ppm'])}, carbon monoxide while one cell blows {c:.0f} ppm {word(c <= L['escape_co_ppm'])}")
        b = [way_out(x, w, m) * HF_PPM for x, w in zip(burst_hf(), (D["wind"][-1], D["wind"][0]))]; say.append(f"    while one cell blows: hydrogen fluoride {b[0]:.0f} to {b[1]:.0f} ppm  {word(b[1] <= L['escape_hf_ppm'])}")
    far = next(m for m in range(1, 200) if way_out(burst_hf()[1], D["wind"][0], m) * HF_PPM <= L["escape_hf_ppm"]); say.append(f"  downwind of a bursting cell it is under {L['escape_hf_ppm']} ppm only from about {far} m, nearly calm, high figure")
    L = LIM["IT-56"]; say.append("IT-56 two people asleep for 8 hours, carbon dioxide in the bed space, worst of its two sizes and two leaks")
    for (case, name), ((end, top, _, five), alarm) in nights().items():
        lim = L["normal_ppm"] if case == "both ducts free" else L["one_blocked_ppm"]
        say.append(f"  {case}, {name}: {end:.0f} ppm, {lim} allowed  {word(top <= lim)}; alarm at {L['alarm_ppm']} ppm " + (f"after {alarm:.1f} h at the earliest" if alarm else "never sounds") + (f"; {L['never_ppm']} ppm after {five:.1f} h" if five else ""))
    v, k = D["air"]["bed_m3"][0], D["air"]["leaks"][0]; end = night(0, 0, 15.0, v, k, window_at=L["alarm_ppm"])
    say.append(f"  everything blocked, bed window opened at the alarm: at most {end[1]:.0f} ppm, {end[0]:.0f} at the end  {word(end[0] <= L['normal_ppm'])}")
    return "\n".join(say) + "\n"


if __name__ == "__main__":
    text = report()
    if "--write" in sys.argv:
        (HERE / "results.txt").write_text(text, encoding="utf-8", newline="\n")
    print(text, end="")
