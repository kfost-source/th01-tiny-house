# SPDX-License-Identifier: GPL-3.0-or-later
"""How far a truck gets with the house behind it (VT-06): drag, rolling, climbs, wind, cold. CALCULATED, steady speed, no airflow simulation.
Run:  python sim/range/range.py        writes results.txt and results.json here. Needs only PyYAML.
Inputs with their sources: inputs.yaml. Report: reports/gate-2/towing-range.md"""
import json
import random
from pathlib import Path
import yaml

HERE = Path(__file__).resolve().parent
I = yaml.safe_load((HERE / "inputs.yaml").read_text(encoding="utf-8"))
P = yaml.safe_load((HERE.parents[1] / "params/th01.yaml").read_text(encoding="utf-8"))
G, MILE, GAL = 9.81, 1.609344, 3.785412       # m/s2, km, L
val = lambda *k: _get(I, k)["value"]
mm = lambda k: P["shell"][k]["value"] / 1000
SPEED = P["limits"]["tow_speed"]["value"]     # km/h
GOOSE, BUMPER = I["trailers"]


def _get(d, keys):
    for k in keys: d = d[k]
    return d


def density(celsius):
    """Air at sea level, kg/m3."""
    return 101325 / (287.05 * (273.15 + celsius))


def front_area(panels=True, units=True, roof_drop=0.0):
    """Front of the house from the underside of the floor to the roof, m2."""
    top = mm("raised_floor") + mm("raised_headroom") + mm("roof_core") + mm("wall_skin_outside") + mm("wall_skin_inside")
    h = top - val("house", "underside") - roof_drop + (val("house", "roof_panels") if panels else 0)
    return mm("body_width") * h + (val("house", "outdoor_units") if units else 0)


def force(cda, crr, mass, kmh=SPEED, wind=0.0, grade=0.0, rho=None):
    """Pull at the wheels in N: (air, rolling, climb). Wind is a headwind in km/h."""
    v = (kmh + wind) / 3.6
    return 0.5 * (rho or density(val("cases", "temperature"))) * cda * v * abs(v), crr * mass * G, mass * G * grade


def use(truck, newtons, kmh, eff, climate, back=0.70):
    """Energy out of the battery (kWh) or tank (L) for 100 km. A downhill surplus charges a battery; an engine then burns nothing for driving."""
    t, wheel, hours = I["trucks"][truck], newtons * 1e5 / 3.6e6, 100 / kmh       # kWh at the wheels
    if truck == "electric": return (wheel / eff if wheel > 0 else wheel * back) + climate * hours
    return (max(wheel, 0) / eff + climate * hours / (eff / val("drivetrain"))) * 3.6 / t["fuel"]["value"]


def trip(truck, trailer=GOOSE, kmh=SPEED, wind=0.0, hills=0.0, celsius=None, cold=False, cd=None, crr=None, eff=None, mass=None, area=None, back=None, slope=None):
    """One case. hills: metres climbed and lost again per 100 km at the case grade. slope: one steady grade instead."""
    t = I["trucks"][truck]; mid = lambda x, d: d[1] if x is None else x
    cd, crr, eff, back = mid(cd, val("drag_factor", "used")), mid(crr, val("rolling")), mid(eff, t["efficiency"]["value"]), mid(back, val("climb_return"))
    m = mid(mass, I["trailers"][trailer]["mass"]) + t["mass"]["value"] + val("load"); store = t["store"]["value"]; climate = t["climate"]["value"]
    celsius = val("cases", "temperature") if celsius is None else celsius
    if cold:
        celsius = val("cases", "cold"); crr *= val("cases", "cold_rolling"); climate = t["climate_cold"]["value"]
        if truck == "electric": store *= val("cases", "cold_store")
    cda = cd * (front_area() if area is None else area)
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
        if day: k.update(wind=d(e["headwind"]["value"]), celsius=d(e["temperature"]["value"]), hills=d(e["hills"]["value"]))
        o.append(trip(truck, trailer, **{**k, **case})["range_km"])
    o.sort(); return [o[int(n * p)] for p in (.1, .5, .9)]


def published(cd_round):
    """Predicted against measured, for one drag factor. More than 0 means the model uses too much energy."""
    out = {}
    for n, t in I["published"].items():
        v = t["speed_mph"] * MILE; T = I["trucks"][t["truck"]]
        f = sum(force(cd_round * t["front"], val("rolling")[1], t["truck_kg"] + t["trailer_kg"], v, rho=t["density"]))
        q = use(t["truck"], f, v, T["efficiency"]["value"][1], T["climate"]["value"]); q = 100 / MILE / q * (1 if t["unit"] == "mi/kWh" else GAL)
        out[n] = dict(predicted=q, measured=t["got"], unit=t["unit"], too_much=t["got"] / q - 1, use=t["use"])
    return out


def fitted():
    """Drag factor each electric test asks for, and their average."""
    o = {}
    for n, t in I["published"].items():
        if t["use"] != "fit": continue
        lo, hi = 0.0, 2.0
        for _ in range(50):
            m = (lo + hi) / 2; lo, hi = (m, hi) if published(m)[n]["predicted"] > t["got"] else (lo, m)
        o[n] = m
    return o, sum(o.values()) / len(o)


def check():
    """Battery to wheels in AAA's 2023 test of an electric pickup, highway cycle. Speeds: cycle average 48.3 mph, and v2 per mile about 2,633 mph2 (spread of 10 mph ASSUMED)."""
    lbf = 44.33 + 0.4930 * 50.4 + 0.037641 * 2633
    return lbf * 4.44822 * MILE * 1000 / 3.6e6 / 0.384


def savings():
    """Range gained by one change at a time, electric truck, calm and flat, percent."""
    b = trip("electric")["range_km"]; cd = val("drag_factor", "used")[1]; a = front_area; m = I["trailers"][GOOSE]["mass"][1]
    g = lambda **k: 100 * (trip("electric", **k)["range_km"] / b - 1)
    return {"80 km/h (50 mph) instead of 88": g(kmh=80), "72 km/h (45 mph) instead of 88": g(kmh=72),
            "nose and corners as good as the tested campers (factor 0.60 to 0.45)": g(cd=.45), "roof 0.40 m lower (bumper-pull only)": g(area=a(roof_drop=.40)),
            "no roof panels in the airflow": g(area=a(panels=False)), "outdoor units not hanging below the floor": g(area=a(units=False)),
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
    for name, cd in (("first guess", val("drag_factor", "first_guess")[1]), ("average of the three electric tests", mean)):
        R["published"][name] = q = published(cd); p(f" drag factor {cd:.2f}, {name}")
        for n, x in q.items(): p(f"  {n:24} {x['predicted']:5.2f} {x['measured']:5.2f} {x['unit']:6} {x['too_much']:+.0%}  ({x['use']})")
    p(f"  each electric test asks for: " + ", ".join(f"{n} {c:.2f}" for n, c in f.items()))
    p(f"\nbattery to wheels in AAA's test: {check():.2f}")
    p("\nwhat saves the most, electric truck, calm and flat"); R["savings"] = savings()
    for n, x in sorted(R["savings"].items(), key=lambda q: -q[1]): p(f"  {x:+5.1f}%  {n}")
    p("\nmore draws: " + ", ".join(f"{n} gives {spread('electric', n=n)[0]:.0f} to {spread('electric', n=n)[2]:.0f} km" for n in (5000, 20000, 80000)))
    print("\n".join(L)); (HERE / "results.txt").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n"); (HERE / "results.json").write_text(json.dumps(R, indent=1) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__": main()