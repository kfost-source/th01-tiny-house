# SPDX-License-Identifier: GPL-3.0-or-later
"""What keeps the front of the parked house from sliding without ground anchors: pads under the two front legs with ribs on one side and rubber on the other (SAF-17, proposal of reports/gate-4/anchors-or-not.md).
python sim/front-hold/hold.py [--write]     (seconds, plain Python; --write renews results.csv and pad.svg)
CALCULATED by hand formulas, inputs with their source. Nothing is measured. Forces in N, lengths in m unless marked mm. Wind and house come from sim/night-wind/night.py; house not hitched, two people asleep."""
import csv, importlib.util, math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; G = 9.81
spec = importlib.util.spec_from_file_location("night_wind", HERE.parent / "night-wind/night.py"); N = importlib.util.module_from_spec(spec); spec.loader.exec_module(N)
KG = N.KG["people"]; SLOPE = math.radians(N.PARK["slope"])
# friction, low and usual. tyres on wet grass, locked, three grasses 0.17 to 0.24, dry 0.21 to 0.38 (Cenek, saferroadsconference.com); tyres on a wet road about 0.4, dry 0.7 (hyperphysics.gsu.edu); rubber on wet asphalt 0.25 to 0.75, dry 0.5 to 0.8, sliding (engineeringtoolbox.com): SOURCED. Rubber pads taken as tyres, a flat pad on wet grass as a tyre there: ASSUMED
TYRE = {"wet lawn": (0.17, 0.20), "wet asphalt": (0.25, 0.40), "dry asphalt": (0.50, 0.70)}; RUBBER = {"wet asphalt": (0.25, 0.40), "dry asphalt": (0.50, 0.70)}; FLAT = {"wet lawn": (0.17, 0.20)}
RIB = dict(side=0.50, deep=0.05, count=4, phi=30.0, clay=25000.0, soft=15000.0)      # pad, ribs 50 mm deep, lengthwise and crosswise; loose wet sand, degrees; firm and soft clay, Pa, ASSUMED
PLATE = dict(t=12.0, foot=0.25, long=0.45, rib_kg=2.4, rubber=10.0)          # aluminium plate mm, plate under the leg's foot, m, ribs of angle 50 x 50 x 5: kg each metre; rubber mm. ASSUMED
LEG = dict(high=0.60)                                         # from the pad to where the leg enters its tube, ASSUMED
PIN = dict(d=0.025, long=0.60)                                # steel pins of reusable-anchors.md
MIN = dict(pads=3.0, clean=2.0, chocks=2.0, sink=3.0)                   # minutes, one person, ASSUMED: two pads carried and set under the legs, ground looked at, chocks on four wheels; ribs pressed in, checked, levelled again
USD = dict(pads=(150, 300), anchor=30, plate=20, hoist=420, scale=200, rest=(60, 150), driver=(50, 100), tripod=250, block=150)      # hoist and scale SOURCED in strap-bracket.md, rest ASSUMED


def loads(gust, safe=N.SAFE):
    """(push, weight left) at the wheels and at the front legs, N, safe on the wind's force. Front: also three quarters of the push, 15% of the length further forward, for wind at a slant (from memory of ASCE 7, UNREAD)."""
    a, _, x, roof = N.area(); q = N.AIR / 2 * gust ** 2 * safe; mid = (N.LOW["x"][1] + N.NECK["x"][0]) / 2; long = N.LOW["x"][1] - N.NECK["x"][0]
    wind = (N.split(x)[0], max(N.split(x)[1], 0.75 * N.split(x - 0.15 * long)[1]))
    return [(q * w * N.CD * a + KG * G * m * math.sin(SLOPE), KG * G * m - q * l * N.CL * roof) for w, l, m in zip(wind, N.split(mid), N.split(N.WHEEL["x"] * (1 - N.HITCH)))]


def grip_ribs(press, soil):
    """What two pads with ribs hold, N: the turf shears off at the tips of the ribs. Sand by weight; clay by surface, and one pad only, because the leg on the wind's side goes light."""
    return press * math.tan(math.radians(RIB["phi"])) if soil == "sand" else RIB["side"] ** 2 * RIB[soil]


def limit(front, tyre, safe=N.SAFE):
    """Gust at which front or wheels start to slide, m/s; front: function of the weight left, N."""
    lo, hi = 0.0, 60.0
    for _ in range(50):
        g = (lo + hi) / 2; (pw, ww), (pf, wf) = loads(g, safe); lo, hi = (g, hi) if ww > 0 and wf > 0 and pw <= tyre * ww and pf <= front(wf) else (lo, g)
    return round(lo, 1)


def cases():
    """{ground and pad: (limit with usual friction and 1.5, limit with low friction and 1.5, slides without any reserve at low friction)}, m/s."""
    out = {}
    for name, ground, pick in [("flat pad, wet lawn", "wet lawn", lambda i: lambda w: FLAT["wet lawn"][i] * w), ("ribs, wet lawn, sand", "wet lawn", lambda i: lambda w: grip_ribs(w, "sand")), ("ribs, wet lawn, firm clay", "wet lawn", lambda i: lambda w: grip_ribs(w, "clay")), ("ribs, wet lawn, soft clay", "wet lawn", lambda i: lambda w: grip_ribs(w, "soft")), ("rubber, wet asphalt", "wet asphalt", lambda i: lambda w: RUBBER["wet asphalt"][i] * w), ("rubber, dry asphalt", "dry asphalt", lambda i: lambda w: RUBBER["dry asphalt"][i] * w)]:
        out[name] = (limit(pick(1), TYRE[ground][1]), limit(pick(0), TYRE[ground][0]), limit(pick(0), TYRE[ground][0], 1.0))
    return out


def forecast(gust): return math.floor(min(gust, N.worst(KG)) - N.margin())      # highest forecast gust, m/s; tipping counts too


def pad():
    """One pad: weight, kg; soil under it standing and with the whole front on one leg at a gust of 18 m/s, kPa; bending of the plate alone then, N/mm2; bending of the leg, N m, if it takes the whole push."""
    p, s = PLATE, RIB["side"]; kg = s * s * p["t"] * 2.7 + 2 * RIB["count"] * p["long"] * p["rib_kg"] + s * s * p["rubber"] * 1.2; own = KG * G * N.split(N.WHEEL["x"] * (1 - N.HITCH))[1]; push, _ = loads(18.0)[1]
    soil = own / s ** 2; arm = (s - p["foot"]) / 2 * 1000; return dict(kg=round(kg, 1), standing_kpa=round(own / 2 / s ** 2 / 1000), one_leg_kpa=round(soil / 1000), plate_mpa=round(soil * 1e-6 * arm ** 2 / 2 * 6 / p["t"] ** 2 * s / p["foot"]), leg_nm=round(push * LEG["high"], -2))


def pin_sand(): return round(0.5 * 18000 * PIN["d"] * PIN["long"] ** 2 * 3.0, -1)      # one short pin in sand, N (Broms)


def trial():
    """Price of trying one anchor, $: pulled level against a second one with hoist and scale; and the whole stand with its tripod."""
    u = USD; small = [2 * (u["anchor"] + u["plate"]) + u["hoist"] + u["scale"] + r + d for r, d in zip(u["rest"], u["driver"])]; return small, [round(x + u["tripod"] + u["block"]) for x in small]


def rows():
    r = [(f"gust {g:.0f} m/s, 1.5", f"{w}: push / weight left, N; friction asked", f"{p:.0f} / {v:.0f}; {p / v:.2f}") for g in (18, 22) for w, (p, v) in zip(("wheels", "front legs"), loads(g))]
    r += [(k, "holds to, usual / low friction with 1.5 / low without, m/s", "{} / {} / {}".format(*v)) for k, v in cases().items()] + [(k, "forecast gust, usual / low, m/s", f"{forecast(v[0])} / {forecast(v[1])}") for k, v in cases().items()]
    return r + [("tipping", "m/s", round(N.worst(KG), 1))] + [("one pad", k, v) for k, v in pad().items()] + [("one pin in sand", "N", pin_sand()), ("minutes", "pads, look, chocks, sink", sum(MIN.values()))] + [("trial, $", k, "{} to {}".format(*v)) for k, v in zip(("one line, level", "with tripod"), trial())]


def svg():
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 240" font-family="sans-serif" font-size="13"><rect width="800" height="240" fill="#fff"/>']; rect = lambda x, y, w, h, c: o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="#222" stroke-width=".7"/>'); text = lambda x, y, s: o.append(f'<text x="{x}" y="{y}">{s}</text>')
    for x0, lawn in ((60, True), (460, False)):
        rect(x0 - 40, 150, 340, 55, "#a5d6a7" if lawn else "#9e9e9e"); y = 138 if lawn else 130; rect(x0, y, 250, 6 + 6, "#90a4ae")
        for i in range(4): rect(x0 + 15 + 70 * i, 150 if lawn else 105, 4, 25, "#c62828")
        if lawn: rect(x0, 131, 250, 7, "#333")
        else: rect(x0, 142, 250, 8, "#333")
        rect(x0 + 110, 30, 30, y - 30 - (7 if lawn else 0), "#1565c0"); text(x0 + 150, 50, "front leg"); text(x0 - 40, 225, "Lawn or gravel: ribs down, 5 cm deep" if lawn else "Asphalt: rubber down")
    o.append("</svg>"); return "\n".join(o) + "\n"


if __name__ == "__main__":
    for x in rows(): print(*x, sep=" | ")
    if "--write" in sys.argv:
        with open(HERE / "results.csv", "w", newline="", encoding="utf-8") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(("part", "number", "value")); w.writerows(rows())
        (HERE / "pad.svg").write_text(svg(), encoding="utf-8", newline="\n")
