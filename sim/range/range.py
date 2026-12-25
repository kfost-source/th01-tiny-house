# SPDX-License-Identifier: GPL-3.0-or-later
"""How far a truck gets with the house behind it (VT-06): drag, rolling, climbs, wind, cold. CALCULATED, steady speed, no airflow simulation.
Run:  python sim/range/range.py        writes results.txt and results.json here. Needs only PyYAML.
Inputs with their sources: inputs.yaml. Report: reports/gate-2/towing-range.md"""
import json
import math
import random
from functools import cache
from pathlib import Path
import yaml

HERE = Path(__file__).resolve().parent
I = yaml.safe_load((HERE / "inputs.yaml").read_text(encoding="utf-8"))
P = yaml.safe_load((HERE.parents[1] / "params/th01.yaml").read_text(encoding="utf-8"))
G, MILE, GAL = 9.81, 1.609344, 3.785412       # m/s2, km, L
mm = lambda k: P["shell"][k]["value"] / 1000
SPEED = P["limits"]["tow_speed"]["value"]     # km/h
GOOSE, BUMPER = I["trailers"]


def _get(d, keys):
    for k in keys: d = d[k]
    return d


@cache
def val(*keys):
    return _get(I, keys)["value"]


def density(celsius):
    """Air at sea level, kg/m3."""
    return 101325 / (287.05 * (273.15 + celsius))


@cache
def front_area(panels=True, units=True, roof_drop=0.0, boxes=True):
    """Front of the house from the underside of the floor to the roof, m2."""
    top = mm("raised_floor") + mm("raised_headroom") + mm("roof_core") + mm("wall_skin_outside") + mm("wall_skin_inside")
    h = top - val("house", "underside") - roof_drop + (val("house", "roof_panels") if panels else 0)
    return mm("body_width") * h + (val("house", "outdoor_units") if units else 0) + (val("house", "boxes_below") if boxes else 0)


def force(cda, crr, mass, kmh=SPEED, wind=0.0, grade=0.0, rho=None):
    """Pull at the wheels in N: (air, rolling, climb). Wind is a headwind in km/h."""
    v = (kmh + wind) / 3.6
    return 0.5 * (rho or density(val("cases", "temperature"))) * cda * v * abs(v), crr * mass * G, mass * G * grade


def use(truck, newtons, kmh, eff, climate, back=0.70):
    """Energy out of the battery (kWh) or tank (L) for 100 km. A downhill surplus charges a battery; an engine then burns nothing for driving."""
    t, wheel, hours = I["trucks"][truck], newtons * 1e5 / 3.6e6, 100 / kmh       # kWh at the wheels
    if truck == "electric": return (wheel / eff if wheel > 0 else wheel * back) + climate * hours
    return (max(wheel, 0) / eff + climate * hours / (eff / val("drivetrain"))) * 3.6 / t["fuel"]["value"]


def weather(truck, celsius):
    """What the temperature does besides the air: (rolling factor, climate kW, share of the battery or tank that can be used). Straight lines between 20 C, -10 C and 35 C."""
    t, c = I["trucks"][truck], I["cases"]; k = (20 - celsius) / 30; base = t["climate"]["value"]
    if celsius > 20: return 1 + k * (val("cases", "cold_rolling") - 1), base + (t["climate_hot"]["value"] - base) * (celsius - 20) / 15, 1.0
    return 1 + k * (c["cold_rolling"]["value"] - 1), base + k * (t["climate_cold"]["value"] - base), 1 - k * (1 - c["cold_store"]["value"]) if truck == "electric" else 1.0


def trip(truck, trailer=GOOSE, kmh=SPEED, wind=0.0, hills=0.0, celsius=None, cold=False, cd=None, crr=None, eff=None, mass=None, area=None, back=None, slope=None, side=1.0):
    """One case. hills: metres climbed and lost again per 100 km at the case grade. slope: one steady grade instead."""
    t = I["trucks"][truck]; mid = lambda x, d: d[1] if x is None else x
    cd, crr, eff, back = mid(cd, val("drag_factor", "used")), mid(crr, val("rolling")), mid(eff, t["efficiency"]["value"]), mid(back, val("climb_return"))
    m = mid(mass, I["trailers"][trailer]["mass"]) + t["mass"]["value"] + val("load")
    celsius = val("cases", "cold") if cold else val("cases", "temperature") if celsius is None else celsius
    w = weather(truck, celsius); crr *= w[0]; climate = w[1]; store = t["store"]["value"] * w[2]
    cda = cd * side * (front_area() if area is None else area)
    s = lambda g: use(truck, sum(force(cda, crr, m, kmh, wind, g, density(celsius))), kmh, eff, climate, back)
    g = val("cases", "grade"); up = hills / g / 1e5                              # share of the way that climbs; the same goes down
    per100 = s(slope) if slope is not None else up * s(g) + up * s(-g) + (1 - 2 * up) * s(0)
    air, roll, _ = force(cda, crr, m, kmh, wind, 0, density(celsius))
    return dict(per100=per100, range_km=store * (1 - val("reserve")) / per100 * 100, cda=cda, mass=m, air=air, roll=roll, wheel_kWh_100km=(air + roll) / 36)


def spread(truck, trailer=GOOSE, n=20000, seed=1, day=False, **case):
    """10, 50 and 90% range in km with the unknowns drawn from triangles."""
    r = random.Random(seed); d = lambda q: r.triangular(q[0], q[2], q[1]); o = []; e = I["ordinary_day"]
    for _ in range(n):
        k = dict(cd=d(val("drag_factor", "used")), crr=d(val("rolling")), eff=d(I["trucks"][truck]["efficiency"]["value"]), mass=d(I["trailers"][trailer]["mass"]), back=d(val("climb_return")))
        if day: k.update(wind=d(e["headwind"]["value"]), celsius=d(e["temperature"]["value"]), hills=d(e["hills"]["value"]), side=d(val("side_wind")))
        o.append(trip(truck, trailer, **{**k, **case})["range_km"])
    o.sort(); return [o[int(n * p)] for p in (.1, .5, .9)]


def run_test(t, cd, eff=None):
    """Energy use the model gives for one published test, in the unit of that test."""
    v = t["speed_mph"] * MILE; T = I["trucks"][t["truck"]]; w = weather(t["truck"], t["temperature"]); share, g = t.get("hills", [0, 0])
    q = lambda s: use(t["truck"], sum(force(cd * t["front"], val("rolling")[1] * w[0], t["truck_kg"] + t["trailer_kg"], v, grade=s, rho=t["density"])), v, eff or T["efficiency"]["value"][1], w[1])
    return 100 / MILE / (share * (q(g) + q(-g)) + (1 - 2 * share) * q(0)) * (1 if t["unit"] == "mi/kWh" else GAL)


def published(cd):
    """Predicted against measured, for one drag factor. More than 0 means the model uses too much energy."""
    return {n: dict(predicted=(q := run_test(t, cd)), measured=t["got"], unit=t["unit"], too_much=t["got"] / q - 1, use=t["use"]) for n, t in I["published"].items()}


def solve(f, lo, hi):
    """Where a falling or rising f crosses zero."""
    up = f(hi) > f(lo)
    for _ in range(50):
        m = (lo + hi) / 2; lo, hi = (lo, m) if (f(m) > 0) == up else (m, hi)
    return (lo + hi) / 2


def fitted():
    """Drag factor each electric test asks for, and the average of the three campers."""
    o = {n: solve(lambda c: run_test(t, c) - t["got"], 0, 2) for n, t in I["published"].items() if t["truck"] == "electric"}
    f = [o[n] for n in o if I["published"][n]["use"] == "fit"]; return o, sum(f) / len(f)


def engines(cd):
    """Fuel-to-wheels share each diesel and petrol test asks for, at one drag factor. It also swallows hills, stops and a wrong drag factor."""
    return {n: solve(lambda e: run_test(t, cd, e) - t["got"], .05, .9) for n, t in I["published"].items() if t["truck"] != "electric"}


def nose():
    """Rounded front corners and roof edge: range, floor lost inside, bed cut, height lost at the ceiling, and the gooseneck's gap to the cab in a turn when rounded into the body or added as a cap. Lengths in mm."""
    N = I["nose"]; T, H = N["wall"]["value"], N["roof"]["value"]; a, cab = N["pin"]["value"]; half = P["shell"]["body_width"]["value"] / 2
    base = val("drag_factor", "used")[1]; ref = trip("electric")["range_km"]; out = []
    for r, s in zip(N["radius"]["value"], N["share"]["value"]):
        i = max(0, r - T); cut = lambda q: max(0, math.hypot(max(0, i - q[0]), max(0, i - q[1])) - i)
        cd = base - s * (base - N["factor"]["value"]); reach = lambda front: math.hypot(front - r, half - r) + r
        out.append(dict(radius=r, factor=cd, gain=100 * (trip("electric", cd=cd)["range_km"] / ref - 1), floor_m2=2 * (1 - math.pi / 4) * i ** 2 / 1e6, bed_gooseneck=cut(N["bed_corner"]["gooseneck"]), bed_bumper=cut(N["bed_corner"]["bumper-pull"]), ceiling=max(0, r - H), gap_rounded_in=cab - reach(a), gap_with_cap=cab - reach(a + r)))
    return out


def check():
    """Battery to wheels in AAA's 2023 test of an electric pickup, highway cycle. Speeds: cycle average 48.3 mph, and v2 per mile about 2,633 mph2 (spread of 10 mph ASSUMED)."""
    lbf = 44.33 + 0.4930 * 50.4 + 0.037641 * 2633
    return lbf * 4.44822 * MILE * 1000 / 3.6e6 / 0.384


def savings():
    """Range gained by one change at a time, electric truck, calm and flat, percent."""
    b = trip("electric")["range_km"]; cd = val("drag_factor", "used")[1]; a = front_area; m = I["trailers"][GOOSE]["mass"][1]
    g = lambda **k: 100 * (trip("electric", **k)["range_km"] / b - 1)
    return {"80 km/h (50 mph) instead of 88": g(kmh=80), "72 km/h (45 mph) instead of 88": g(kmh=72),
            "if a rounded nose brought the drag factor from 0.60 to 0.45": g(cd=.45), "roof 0.40 m lower (bumper-pull only)": g(area=a(roof_drop=.40)),
            "no roof panels in the airflow": g(area=a(panels=False)),             "boxes and outdoor units not hanging below the floor": g(area=a(units=False, boxes=False)),
            "house 500 kg lighter": g(mass=m - 500), "tyres that roll 15% easier": g(crr=val("rolling")[1] * .85),
            "drag 10% lower, if the gooseneck's short gap gave that (not known)": g(cd=cd * .9)}


def main():
    L = []; R = {"front_m2": front_area(), "drag_area_m2": [c * front_area() for c in val("drag_factor", "used")], "cases": {}}
    p = lambda s="": L.append(s); C = I["cases"]
    p(f"front of the house {front_area():.2f} m2; drag area of truck and house {R['drag_area_m2'][0]:.1f} / {R['drag_area_m2'][1]:.1f} / {R['drag_area_m2'][2]:.1f} m2 (low, expected, high)")
    for tr in I["trucks"]:
        b = trip(tr); p(f"{tr}: {b['mass']:.0f} kg in all; air {b['air']:.0f} N, rolling {b['roll']:.0f} N, {b['wheel_kWh_100km']:.1f} kWh per 100 km at the wheels, air {b['air'] / (b['air'] + b['roll']):.0%}")
    cases = {"calm, flat": {}, "headwind 20 km/h": dict(wind=C["headwind"]["value"]), "hilly, 1,000 m up and down per 100 km": dict(hills=C["hills"]["value"]), "cold, -10 C": dict(cold=True), "cold and headwind": dict(cold=True, wind=C["headwind"]["value"]), "ordinary day": dict(day=True)}
    for name, k in cases.items():
        p(f"\n{name}")
        for tr in I["trucks"]:
            for h in (GOOSE, BUMPER):
                u = "kWh" if tr == "electric" else "L"; q = {"day": 1} if "day" in k else k
                e = {a: I["ordinary_day"][a]["value"][1] for a in ("headwind", "temperature", "hills")}
                c = trip(tr, h, wind=e["headwind"], celsius=e["temperature"], hills=e["hills"]) if "day" in k else trip(tr, h, **k); s = spread(tr, h, **k)
                R["cases"][f"{name} | {tr} | {h}"] = dict(per100=c["per100"], range_km=c["range_km"], p10=s[0], p50=s[1], p90=s[2])
                p(f"  {tr:8} {h:40} {c['per100']:6.1f} {u}/100 km  {c['range_km']:5.0f} km ({c['range_km'] / MILE:.0f} mi) with the expected inputs; drawn at random: middle {s[1]:.0f}, 10 to 90% {s[0]:.0f} to {s[2]:.0f} km ({s[0] / MILE:.0f} to {s[2] / MILE:.0f} mi)")
    p("\n10 km climb at 6%, 600 m up")
    R["climb"] = {}
    for tr in I["trucks"]:
        up, flat, down = (trip(tr, slope=s)["per100"] / 10 for s in (.06, 0, -.06)); b = trip(tr); kw = (b["air"] + b["roll"] + b["mass"] * G * .06) * SPEED / 3600
        R["climb"][tr] = dict(up=up, flat=flat, down=down, kW=kw); p(f"  {tr:8} up {up:.1f}, flat {flat:.1f}, down {down:.1f} {'kWh' if tr == 'electric' else 'L'}; {kw:.0f} kW at the wheels to hold {SPEED} km/h; the climb costs {(up - flat) / flat * 10:.0f} km of flat range, up and down together {(up + down - 2 * flat) / flat * 10:.0f} km")
    p("\npublished tests: predicted, measured, energy too high (+) or too low (-)")
    f, mean = fitted(); R["fit"] = {**f, "mean": mean}; R["published"] = {}
    for name, cd in (("first guess", val("drag_factor", "first_guess")[1]), ("average of the three campers", mean), ("used for the house", val("drag_factor", "used")[1])):
        R["published"][name] = q = published(cd); p(f" drag factor {cd:.2f}, {name}")
        for n, x in q.items(): p(f"  {n:24} {x['predicted']:5.2f} {x['measured']:5.2f} {x['unit']:6} {x['too_much']:+.0%}  ({x['use']})")
    p("  drag factor each electric test asks for: " + ", ".join(f"{n} {c:.2f}" for n, c in f.items()))
    R["engines"] = {f"{c:.2f}": engines(c) for c in (mean, .5, .6)}
    for c, e in R["engines"].items(): p(f"  fuel to wheels each test asks for at factor {c}: " + ", ".join(f"{n} {x:.2f}" for n, x in e.items()))
    c = trip("electric"); p("\nother batteries, calm / ordinary middle / 10 to 90%: " + "; ".join(f"{b} kWh {c['range_km'] * b / 170:.0f} / {' '.join(f'{x * b / 170:.0f}' for x in (lambda s: (s[1], s[0], s[2]))(spread('electric', day=True)))} km" for b in (131, 205)))
    p("\nrounded nose: radius mm, factor, range, floor lost m2, bed corner cut gooseneck / bumper mm, ceiling edge mm, gap to the cab in a turn rounded in / with cap mm"); R["nose"] = nose()
    for q in R["nose"]: p(f"  {q['radius']:4} {q['factor']:.3f} {q['gain']:+5.1f}%  {q['floor_m2']:.3f}  {q['bed_gooseneck']:.0f} / {q['bed_bumper']:.0f}  {q['ceiling']}  {q['gap_rounded_in']:.0f} / {q['gap_with_cap']:.0f}")
    p(f"\nbattery to wheels in AAA's test: {check():.2f}")
    p("\nwhat saves the most, electric truck, calm and flat"); R["savings"] = savings()
    for n, x in sorted(R["savings"].items(), key=lambda q: -q[1]): p(f"  {x:+5.1f}%  {n}")
    p("\nmore draws: " + ", ".join(f"{n} gives {spread('electric', n=n)[0]:.0f} to {spread('electric', n=n)[2]:.0f} km" for n in (5000, 20000, 80000)))
    print("\n".join(L)); (HERE / "results.txt").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n"); (HERE / "results.json").write_text(json.dumps(R, indent=1) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__": main()