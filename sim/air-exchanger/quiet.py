# SPDX-License-Identifier: GPL-3.0-or-later
"""Sound of the fresh-air exchanger at the pillow, stale air at slower speeds, and the spare fan's way out. CALCULATED; inputs are labelled below.
Run: python3 sim/air-exchanger/quiet.py   (writes quiet.md beside it)"""
import csv, importlib.util, math, pathlib

HERE = pathlib.Path(__file__).parent; ROOT = HERE.parents[1]


def load(name, path):
    s = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


AIR = load("th01_air_gas", ROOT / "sim/air-and-gas/air_gas.py")
BANDS = (63, 125, 250, 500, 1000, 2000, 4000, 8000)
A = (-26.2, -16.1, -8.6, -3.2, 0.0, 1.2, 1.0, -1.1)               # A-weighting, standard values
# Sound power, dB per band, RenewAire EV Premium S at 39 to 40 CFM. S  maker's catalog LIT112, 2024. We run at 32 CFM; nothing is taken off for that.
CASE = (62, 49, 38, 47, 37, 27, 20, 18)                           # the box itself
SUPPLY = (51, 48, 40, 35, 36, 37, 35, 33)                         # into the rooms, behind insulated flexible duct
RETURN = (51, 49, 46, 45, 46, 44, 38, 36)                         # out of the used-air opening, behind the same
SUPPLY_BARE = (69, 67, 68, 68, 69, 66, 62, 58)                    # into the rooms at 38 CFM through a hard duct, no insulated flexible duct
LIMIT = 28.3                                                      # dBA at the pillow for everything but the garden. S  ICD-08
SLOWER = 4.8                                                      # A  dB less at 32 than at 40 CFM, 50 log of the speed; shown apart, never counted in the first figure
# dB taken off per band. S  Lindab SLU data sheet, 125 mm bore: (lined with 50 or 100 mm, nominal length), outer mm, whole length mm, kg
SILENCERS = {"none": ((0,) * 8, 0, 0, 0), "600 long, 50 mm lining": ((1, 5, 10, 22, 39, 37, 26, 16), 229, 748, 4.3), "900 long, 50 mm lining": ((1, 7, 14, 30, 50, 50, 37, 21), 229, 1048, 6.0),
             "600 long, 100 mm lining": ((7, 8, 18, 31, 39, 35, 16, 12), 322, 680, 6.5), "900 long, 100 mm lining": ((9, 10, 23, 42, 50, 50, 30, 17), 322, 980, 9.0),
             # S  Systemair SCD 125, 1.0 m, soft, 25 and 50 mm of wool; outer mm and kg ASSUMED, the sheet gives neither
             "soft, 25 mm wool": ((11.7, 18.9, 32.4, 29.9, 28.8, 34.5, 40.9, 24.5), 180, 1000, 1.0), "soft, 50 mm wool": ((17.7, 26.3, 35.4, 29.2, 33.3, 45.4, 40.5, 26.5), 230, 1000, 1.5),
             # S  DEC Sonodec 25, 127 mm, 1 m; 63 and 8000 Hz are not on the sheet, ASSUMED
             "Sonodec 25, 1 m": ((5, 12, 20, 21, 25, 29, 17, 12), 180, 1000, 0.6)}
BED_M2, BATH_M2, ROOMS_M2 = 4.0, 4.0, 8.0                         # A  sound-absorbing area, low figures; the bed may have 8
DOORWAY_M2, CURTAIN_M2 = 1.5, .57                                 # A  open bath doorway; gap round the bed curtain and what the cloth lets through
WALL = (6, 10, 16, 22, 27, 30, 30, 30); LINED = (8, 14, 22, 28, 33, 36, 36, 36)     # A  dB kept back by the 30 mm bed wall alone, and with 25 mm mineral wool and a second board on the exchanger's side
SHELF_M2, BEDWALL_M2, INSIDE_M2 = 1.8, .54, 2.5                   # floor of the shelf over the bath, its share of the bed wall; A  absorbing area inside


def total(spectrum): return 10 * math.log10(sum(10 ** ((x + a) / 10) for x, a in zip(spectrum, A)))
def less(spectrum, *losses): return [x - sum(l[i] for l in losses) for i, x in enumerate(spectrum)]
def add(*levels): return 10 * math.log10(sum(10 ** (x / 10) for x in levels))
def dB(x): return 10 * math.log10(x)


def pillow(supply="soft, 25 mm wool", used="soft, 25 mm wool", lined=True, bed_m2=BED_M2, to_bed=0.0, flex=True, branch=True, cap=99.0, skin=None):
    """dBA at the pillow by its ways, maker's sound power at 40 CFM. to_bed: share of the fresh air blown straight to the bed; the rest goes into the rooms.
    flex: the 1.5 m of insulated flexible duct the maker measured with. branch: the rooms' outlet sits behind the silencer too.
    cap: the most a silencer takes off in any band, for sound that finds a way round it. skin: dB the soft duct's own skin keeps in; what gets out joins the box in the shelf."""
    far = dB(DOORWAY_M2 / ROOMS_M2) + dB(CURTAIN_M2 / bed_m2)      # from the bath through its open doorway, the rooms and the curtain
    inside = [x + dB(4 / INSIDE_M2) - 6 for x in CASE]; out = SUPPLY if flex else SUPPLY_BARE; lim = lambda k: [min(cap, x) for x in SILENCERS[k][0]]; quiet = less(out, lim(supply))
    r = dict(rooms=total(quiet if branch else out) + dB(1 - to_bed) + dB(4 / ROOMS_M2) + dB(CURTAIN_M2 / bed_m2), used_air=total(less(RETURN, lim(used))) + dB(4 / BATH_M2) + far,
             box_bed_wall=total(less(inside, LINED if lined else WALL)) + dB(BEDWALL_M2) + dB(4 / bed_m2), box_bath=total(less(inside, WALL)) + dB(SHELF_M2) + dB(4 / BATH_M2) + far)
    if skin is not None:
        leak = [x + dB(4 / INSIDE_M2) - 6 for x in less(SUPPLY_BARE, (skin,) * 8)]; r["duct_skin"] = total(less(leak, LINED if lined else WALL)) + dB(BEDWALL_M2) + dB(4 / bed_m2)
    if to_bed: r["bed_duct"] = total(quiet) + dB(to_bed) + dB(4 / bed_m2)
    r["all"] = add(*r.values()); return r


def stale(bed, rooms, link, leaks=(0.0, 0.1, 0.2)):
    """Highest carbon dioxide at the pillow in 8 hours, ppm, worst bed space and leak."""
    return max(AIR.night(bed, rooms, link, v, k)[1] for v in AIR.D["air"]["bed_m3"] for k in leaks)


def loss_pa(flow, bore_mm, k):
    """Pressure lost in fittings, Pa. k: sum of loss factors."""
    v = flow / 1000 / (math.pi * (bore_mm / 1000) ** 2 / 4); return k * 0.6 * v * v


def through_gaps(flow, changes_at_50, volume=45.0):
    """Overpressure in the house when the spare fan's air has only the gaps, Pa."""
    return 50 * (flow * 3.6 / (changes_at_50 * volume)) ** (1 / 0.65)


def warm(flow, out, to=20.0): return flow * 1.2 * 1.006 * (to - out)      # W


def fog(out, to=-10.0, room=20.0, rh=0.40, out_rh=0.85):
    """Room air mixed into the outdoor air until it is at `to`: share of room air, and moisture against what cold air can hold (over 1: fog and frost in the duct)."""
    w = lambda t, h: h * 611.2 * math.exp(22.46 * t / (272.62 + t) if t < 0 else 17.62 * t / (243.12 + t)) * 0.622 / 101325
    f = (to - out) / (room - out); return f, (f * w(room, rh) + (1 - f) * w(out, out_rh)) / w(to, 1)


def used_air(out, rh=0.40, heat=0.74, moisture=0.58, room=20.0, out_rh=0.85):
    """Used air as it leaves the core, mean: temperature, and moisture against the most it can hold over ice (over 1 and under 0 C: ice may grow). Shares: maker's, at 24 L/s."""
    w = lambda t, h: h * 611.2 * math.exp(22.46 * t / (272.62 + t) if t < 0 else 17.62 * t / (243.12 + t)) * 0.622 / 101325
    t = room - heat * (room - out); return t, (w(room, rh) - moisture * (w(room, rh) - w(out, out_rh))) / w(t, 1)


def parts():
    with open(HERE / "air-parts.csv", newline="", encoding="utf-8") as f: rows = list(csv.DictReader(f))
    for r in rows: r.update({k: float(r[k]) for k in ("low", "kg", "high")})
    return rows


def kg(rows, k="kg"): return sum(r[k] for r in rows)


def write():
    L = ["# Quiet air at the pillow, slower speeds, spare fan, parts", "", "Written by `quiet.py`. CALCULATED; sound power and silencers SOURCED, rooms and walls ASSUMED. Nothing measured.", "", "## Sound of the exchanger at the pillow, dBA", "",
         "All fresh air into the rooms (SAF-14), the same silencer on the used air, 1.5 m of insulated flexible duct before each. Maker's sound at 40 CFM; we run at 32, perhaps 5 dB less, not counted. The bed fan is not in it.", "",
         "| Silencer, two of them | kg for two | through the rooms | used air | box through the bed wall | box through the bath | **all** | all, softer bed space (8 m2) |", "| --- " * 8 + "|"]
    for k, (_, _, _, w) in SILENCERS.items():
        a = pillow(k, k); L.append(f"| {k} | {2 * w:g} | " + " | ".join(f"{a[x]:.0f}" for x in ("rooms", "used_air", "box_bed_wall", "box_bath")) + f" | **{a['all']:.0f}** | {pillow(k, k, bed_m2=8)['all']:.0f} |")
    c = "soft, 25 mm wool"
    L += ["", f"Soft silencers, without the second board on the bed wall: {pillow(lined=False)['all']:.0f}. Without the 1.5 m of flexible duct on the fresh air: {pillow(flex=False)['all']:.0f}. "
          f"With 10 of 15 L/s blown straight to the bed: {pillow(to_bed=2 / 3)['all']:.0f}; the same with the rooms' branch taken off before the silencer: {pillow(to_bed=2 / 3, branch=False)['all']:.0f}. Allowed for everything but the garden: {LIMIT}. "
          f""
          f"**The careful figure:** no silencer counted for more than 15 dB in any band and the duct's skin keeping back 15 dB: {pillow(cap=15, skin=15)['all']:.0f}; 10 and 15 dB: {pillow(cap=10, skin=15)['all']:.0f}.", f"Pressure lost by 15 L/s in 125 mm, loss factor 8: {loss_pa(15, 125, 8):.0f} Pa.", "",
          "## Carbon dioxide after a night, ppm", "", "Worst of two bed sizes and leaks of 0 to 0.2 an hour; 1,500 allowed.", "", "All fresh air into the rooms, a bed fan carries room air to the bed. Curtain lets 15 L/s through by itself, a door with 100 cm2 only 4 (climate's figures).", "",
          "| Fresh air L/s | bed fan L/s | curtain | door |", "| --- " * 4 + "|"]
    for f, b in ((15, 0), (15, 10), (15, 20), (15, 30), (12, 20), (12, 30), (10, 30)): L.append(f"| {f} | {b} | {stale(0, f, b + 15):,.0f} | {stale(0, f, b + 4):,.0f} |")
    L += ["", "Fresh air blown straight to the bed, against today's wording of SAF-14:", "", "| To the bed / rooms, L/s | curtain | door |", "| --- " * 3 + "|"]
    for x in ((10, 5), (8, 4), (6, 3), (5, 2.5)): L.append(f"| {x[0]:g} / {x[1]:g} | {stale(*x, 15):,.0f} | {stale(*x, 4):,.0f} |")
    L += ["", "## Spare fan alone, blowing into the rooms", "", "1,800 ppm allowed. No leak at all in the house. Bed fan 20 L/s.", "", "| Spare fan | bed fan runs, curtain | bed fan runs, door | bed fan dead too, curtain | bed fan dead too, door | heat to 20 C at 0 / -10 / -15 C outdoors |", "| --- " * 6 + "|"]
    for f in (7.5, 10): L.append(f"| {f:g} L/s | " + " | ".join(f"{stale(0, f, x, (0,)):,.0f}" for x in (35, 24, 15, 4)) + " | " + " / ".join(f"{warm(f, t):.0f}" for t in (0, -10, -15)) + " W |")
    L += ["", "Overpressure when 10 L/s must leave through gaps, by tightness (air changes an hour at 50 Pa): " + ", ".join(f"{c}: {through_gaps(10, c):.0f} Pa" for c in (1, 3, 5)) + f". Through a 125 mm damper: {loss_pa(10, 125, 8):.0f} Pa.", "",
          "## Room air mixed into the cold air instead of a preheater, up to -10 C", "", "| Outdoors, C | share of room air | moisture against the most the mixture can hold |", "| --- " * 3 + "|"]
    for t in (-15, -20, -25): f, m = fog(t); L.append(f"| {t} | {f:.0%} | {m:.0%} |")
    L += ["", "Rooms at 20 C and 40% humidity. Over 100%: fog, then frost in the duct.", "", "## Used air leaving the core, mean, no preheater", "", "Maker's 74% heat and 58% moisture, at 24 L/s; in brackets if moisture came back as well as heat. Over 100% below 0 C: ice may grow. A mean; cold corners are worse.", "", "| Outdoors, C | leaves at, C | rooms 40% | rooms 50% |", "| --- " * 4 + "|"]
    for t in (-5, -7, -10, -15, -20): L.append(f"| {t} | {used_air(t)[0]:.1f} | " + " | ".join(f"{used_air(t, h)[1]:.0%} ({used_air(t, h, moisture=.74)[1]:.0%})" for h in (.4, .5)) + " |")
    P = parts(); air = [r for r in P if r["group"] != "not moved air"]; L += ["", "## Parts for moved air, kg", "", "| Group | low | likely | high |", "| --- " * 4 + "|"]
    for g in dict.fromkeys(r["group"] for r in P): R = [r for r in P if r["group"] == g and r["keep"] == "yes"]; L.append(f"| {g} | {kg(R, 'low'):.1f} | {kg(R):.1f} | {kg(R, 'high'):.1f} |")
    K = [r for r in P if r["keep"] == "yes"]; C = [r for r in K if r["weight_line"] == "ducts, fans, air exchanger, mounts"]; A_ = [r for r in C if r in air]
    L += ["", f"In the weight list's line \"ducts, fans, air exchanger, mounts\": {kg(C):.0f} kg ({kg(C, 'low'):.0f} to {kg(C, 'high'):.0f}), {kg(A_):.0f} of it moved air. All moved air in the house, every line: {kg([r for r in K if r in air]):.0f} kg.", f"Left out: " + "; ".join(f"{r['part']} {r['kg']:g}" for r in P if r["keep"] != "yes") + "."]
    return "\n".join(L) + "\n"


if __name__ == "__main__": (HERE / "quiet.md").write_text(write()); print(write())
