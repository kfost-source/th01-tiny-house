# SPDX-License-Identifier: GPL-3.0-or-later
"""Six virtual tests for trailer and shell rules, IT-45 to IT-50: rolling away, safety chains, rolling over, legs, roof, room to turn.
   python sim/road-and-parking/road_parking.py [--write]     --write renews results.txt

Hand sums and small statics from checks.yaml, which holds the pass limits. No product, road or trailer was tested."""
import math, sys
from functools import lru_cache
from itertools import product
from pathlib import Path
import numpy as np
import yaml
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
D = yaml.safe_load((HERE / "checks.yaml").read_text(encoding="utf-8"))
G, H, LIM = 9.81, D["house"], D["limits"]


# ---------------------------------------------------------------- IT-45
@lru_cache(None)
def chock_holds(ground, tyre, angle):
    """Largest push on the hub of a free wheel, as a share of its load, that chock and wheel take without sliding, rolling or climbing.
    Unknown: chock's press and rub on the tyre, ground's press on the tyre; the ground rubs as much as the chock, or the wheel would turn."""
    s, c = math.sin(math.radians(angle)), math.cos(math.radians(angle))
    r = linprog([-s, -(1 - c), 0], A_ub=[[s - ground * c, -c - ground * s, 0], [-tyre, 1, 0], [0, 1, -ground]], b_ub=[0, 0, 0], A_eq=[[c, s, 1]], b_eq=[1], bounds=[(0, None)] * 3)
    return max(0.0, -r.fun)


def steepest(ground, tyre, need):
    """Steepest chock face, at both axles, that still holds need times the pull."""
    ok = [a for a in range(15, 61) if min(v[4] for v in roll_away(a) if v[1] == ground and v[3] == 2 and v[2] == tyre) >= need]; return max(ok) if ok else None


def roll_away(angle=None):
    d = D["slope"]; angle = angle or d["chock"]["angle"]; a = math.atan(d["grade"]); out = []
    for way, sign in (("nose down", -1), ("nose up", 1)):
        x = H["cg_x"] + sign * H["cg_z"][1] * math.tan(a); wheels = (x - D["legs"]["front"][0]) / (H["axles"] - D["legs"]["front"][0])     # share on the wheels, the rest on the front legs
        for (place, mu), (tw, mt), n in product(d["ground"].items(), zip(("dry chock", "wet chock"), d["tyre_on_chock"]), (1, 2)):
            hold = chock_holds(mu, mt, angle) * wheels * n / 2 * math.cos(a)
            out.append((way, place, tw, n, hold / math.sin(a)))
    return out


def on_legs(ground="wet road"):
    """The same with all legs screwed down hard: what the chocks still hold, if the feet hold nothing."""
    f = supports([(H["mass"], H["cg_x"], 0)])[0]; w = sum(v for k, v in f.items() if k.startswith("wheel")) / sum(f.values())
    return w, chock_holds(D["slope"]["ground"][ground], min(D["slope"]["tyre_on_chock"]), D["slope"]["chock"]["angle"]) * w / D["slope"]["grade"]


# ---------------------------------------------------------------- IT-46
def chain_pull(slack, k, brakes=0.0):
    """Truck slows, house runs on through the slack, then the chains stretch until both have one speed. The truck is dragged along, so the two masses count as one smaller one."""
    m = H["mass"] * D["chains"]["truck"] / (H["mass"] + D["chains"]["truck"]); f = m * (D["chains"]["brake_g"] - brakes) * G
    return f + math.sqrt(f * f + 2 * k * f * slack)


def chains():
    c = D["chains"]; both = 2 * c["strength"]; out = {}
    for b in c["house_brakes_g"]:
        f = chain_pull(0, 1, b) / 2; rows = [(s, k, chain_pull(s, k, b), s + chain_pull(s, k, b) / k) for s, k in product(c["slack"], c["stiffness"])]
        out[b] = dict(steady=f, rows=rows, free={k: max(0, ((both - f) ** 2 - f * f) / (2 * k * f)) for k in c["stiffness"]})      # slack at which both chains reach their strength
    return both, out, min(gaps(y, 0, 0)[0] for y in range(0, c["bend"] + 1, 5)) / 1000


# ---------------------------------------------------------------- IT-47
def about_line(point, force):
    """Turning moment about the line from the hitch ball to the outer tyre's foot. The ball gives no hold against leaning."""
    ball = np.array([0, 0, D["turn"]["ball_z"]]); foot = np.array([H["axles"], -H["wheel_y"], 0.0]); u = (foot - ball) / np.linalg.norm(foot - ball)
    return float(u @ np.cross(np.array(point) - ball, np.array(force)))


def lean(gust=None, speed=None):
    w, b, r = D["wind"], H["body"], H["raised"]; u, v = w["gust"] if gust is None else gust, speed or w["speed"]; q = w["air"] / 2 * (u * u + v * v) * min(1, math.sin(math.atan2(u, v)) / math.sin(math.radians(w["full_at"])))
    parts = [(b["length"] * (b["roof"] - b["floor"]), b["from"] + b["length"] / 2, (b["roof"] + b["floor"]) / 2), (r["length"] * (b["roof"] - r["floor"]), r["from"] + r["length"] / 2, (b["roof"] + r["floor"]) / 2)]
    plan = [(b["length"] * 2 * r["half"], b["from"] + b["length"] / 2), (r["length"] * 2 * r["half"], r["from"] + r["length"] / 2)]
    side = {z: abs(about_line((H["cg_x"], 0, z), (0, 0, -1)) / about_line((H["cg_x"], 0, z), (0, -1, 0))) for z in H["cg_z"]}; loss = w["spring_loss"]
    use = {}
    for (name, m), i in product((("full", H["mass"]), ("lightest", H["light"])), range(3)):
        hold = abs(about_line((H["cg_x"], 0, H["cg_z"][i]), (0, 0, -m * G)))
        push = sum(abs(about_line((x, 0, z), (0, -q * w["side"][i] * a, 0))) for a, x, z in parts) + sum(abs(about_line((x, 0, b["roof"]), (0, 0, q * w["roof"][i] * a))) for a, x in plan)
        use[name, ("mild", "middle", "severe")[i]] = push * w["gust_kick"][i] / (hold * loss[i])
    return dict(q=q, area=sum(p[0] for p in parts), side={z: (g * loss[2], g * loss[0]) for z, g in side.items()}, rigid=side, use=use)


def wind_limit(speed, share=1.0):
    """Highest side gust, m/s, at which the lightest house in the middle case uses no more than this share of its resistance."""
    ok = [g for g in np.arange(0, 30, .5) if lean(g, speed)["use"]["lightest", "middle"] <= share]; return max(ok) if ok else None


def step(gust, speed):
    """Share of the resistance used, middle and severe case, for the worst direction of the gust from square to 60 degrees from ahead. The severe case takes the softer springs of the newest sway model."""
    w = D["wind"]; soft = w["spring_loss"][2] / w["soft"]; ways = [lean(gust * math.cos(a), speed + gust * math.sin(a))["use"] for a in np.radians(np.arange(0, 61, 2))]
    return tuple(f * max(u[n, c] for u in ways for n in ("full", "lightest")) for c, f in (("middle", 1.0), ("severe", soft)))


# ---------------------------------------------------------------- IT-48
def supports(load, gone=None):
    """Stiff house on springs that only push. load: list of (kg, x, y). Returns force on each support and how far, in m, the balance point lies inside the feet (minus: it tips)."""
    l = D["legs"]; s = {f"{n} leg {y}": (l[n][0], l[n][1] * v, l["leg_rate"]) for n in ("front", "rear") for y, v in (("left", 1), ("right", -1))}
    s |= {f"wheel {i}{y}": (H["axles"] + d * H["axle_gap"] / 2, H["wheel_y"] * v, l["wheel_rate"]) for i, d in ((1, -1), (2, 1)) for y, v in (("left", 1), ("right", -1))}
    s.pop(gone, None); P = np.array([(x, y) for x, y, _ in s.values()]); k = np.array([v[2] for v in s.values()])
    m = sum(q[0] for q in load); at = np.array([sum(q[0] * q[i] for q in load) / m for i in (1, 2)]); W = m * G
    inside = min(max((p - at) @ n for p in P) for n in ((math.cos(t), math.sin(t)) for t in np.radians(np.arange(0, 360, .5))))
    if inside <= 0: return None, inside
    B = np.c_[np.ones(len(P)), P[:, 0] - at[0], P[:, 1] - at[1]]; on = np.ones(len(P), bool); u = np.zeros(3)
    for _ in range(200):      # drop what would have to pull, take back what is pressed
        u = np.linalg.lstsq((B[on].T * k[on]) @ B[on], [W, 0, 0], rcond=None)[0]; new = B @ u > 0
        if (new == on).all(): break
        on = new
    f = np.where(on, k * (B @ u), 0); assert abs(f.sum() - W) < 1 and np.all(np.abs(B[:, 1:].T @ f) < 5), "forces do not balance"
    return dict(zip(s, f)), inside


def legs():
    l = D["legs"]; out = []; names = [None] + [f"{n} leg {y}" for n in ("front", "rear") for y in ("left", "right")]
    for x, y, shift, gone in product((l["people"]["x"], l["people"]["rear_x"]), l["people"]["y"], (-l["side_shift"], l["side_shift"]), names):
        load = [(H["mass"], H["cg_x"], shift), (l["tanks"]["kg"], l["tanks"]["x"], 0), (l["people"]["kg"], x, y)]
        f, inside = supports(load, gone); out.append((y, gone, inside, f))
    return out


def leg_worst(rows, whole):
    """Least rating over load for front and rear legs, with all legs there (whole) or one gone."""
    r = D["legs"]["rating"]; return {n: min(r[n] / max(v for k, v in f.items() if k.startswith(n)) for _, gone, _, f in rows if f and (gone is None) == whole) for n in r}


# ---------------------------------------------------------------- IT-49
def roof():
    r = D["roof"]; a, b = r["skins"]; d = r["core"] + (a + b) / 2; L = r["span"]; EI = r["E"] * a * b * d * d / (a + b); S = r["G"] * d * d / r["core"]; out = {}      # per mm of width
    def judge(M, V, sag, press=0.0):
        x = dict(glue=r["glue"] / (V / d), foam=r["core_tau"] / (V / d), skin=r["skin_pull"] / (M / (d * min(a, b))), sag=L / sag)
        return x | ({"foam crushed": r["core_press"] / press} if press else {})
    q, (long, wide) = r["snow"], r["skylight"]; edge = r["spread"] * r["beside_skylight"]
    def snow(strip=None):
        n = q * long / 2 / strip if strip else 0; P = q * (L - wide) / 2 * long / 2 / strip if strip else 0      # the skylight's own snow over half the span; half of the cut roof's snow in the middle
        return judge(q * L * L / 8 + n * L * L / 16 + P * L / 4, q * L / 2 + n * L * 3 / 8 + P / 2, (q + n / 2) * (5 * L ** 4 / 384 / EI + L * L / 8 / S) + P * L ** 3 / 48 / EI + P * L / 4 / S)
    out["snow"] = snow(); out[f"snow beside the skylight, {edge:.0f} mm strip helping"] = snow(edge); out[f"the same, {r['spread']} mm"] = snow(r["spread"])
    for name, w in (("person in the middle", r["spread"]), ("person beside the skylight", edge)):
        P = r["person"] / w; out[name] = judge(P * (L / 4 - 300 / 8), P, P * L ** 3 / 48 / EI + P * L / 4 / S, r["person"] / 300 ** 2)      # shear: person close to the wall
    return out


# ---------------------------------------------------------------- IT-50
def to_box(p, lo, hi):
    """Distance of points to a box in mm; minus the depth inside."""
    out = np.maximum(np.maximum(lo - p, p - hi), 0); far = np.linalg.norm(out, axis=1); deep = np.minimum(p - lo, hi - p).min(axis=1)
    return 1000 * np.where(far > 0, far, -deep)


@lru_cache(None)
def gaps(yaw, pitch, roll):
    """Least gap to the cab and to the truck's bed. Tilt of the house against the truck, about the ball."""
    t, r, b = D["turn"], H["raised"], H["body"]; y = np.linspace(-r["half"], r["half"], 25); z0 = t["ball_z"]
    under = np.array([(x, v, r["floor"] - z0) for x in np.linspace(r["from"], b["from"], 26) for v in y]); nose = np.array([(r["from"], v, z - z0) for v in y for z in np.linspace(r["floor"], b["roof"], 12)])
    flank = np.array([(x, v, z - z0) for v in (y[0], y[-1]) for x in np.linspace(r["from"], b["from"], 26) for z in np.linspace(r["floor"], b["roof"], 12)]); front = np.array([(b["from"], v, z - z0) for v in y for z in np.linspace(b["floor"], r["floor"], 12)])
    a, p, q = np.radians([yaw, pitch, roll]); c, s = np.cos, np.sin
    R = np.array([[c(a), -s(a), 0], [s(a), c(a), 0], [0, 0, 1]]) @ np.array([[c(p), 0, s(p)], [0, 1, 0], [-s(p), 0, c(p)]]) @ np.array([[1, 0, 0], [0, c(q), -s(q)], [0, s(q), c(q)]])
    pts = np.vstack([under, nose, flank, front]) @ R.T + [0, 0, z0]
    cab = to_box(pts, np.array([-t["cab"] - 3, -t["cab_half"], 0]), np.array([-t["cab"], t["cab_half"], t["cab_top"]])); bed = to_box(pts, np.array([-t["cab"], -t["bed_half"], 0]), np.array([t["bed_rear"], t["bed_half"], t["bed_top"]]))
    return float(cab.min()), float(bed.min())


def turning():
    e, out = LIM["IT-50"], {}; yaws = range(0, e["yaw"] + 1, 5)      # the other side is the mirror image, both ways of rolling are run
    t = e["tilt"]
    for name, tilts in {"level": [(0, 0)], "up or down only": [(t, 0), (-t, 0)], "rolled only": [(0, t), (0, -t)], "both together": list(product((t, -t), (t, -t)))}.items():
        g = [(gaps(y, *k), y, k) for y in yaws for k in tilts]
        out[name] = [min((v[0][i], v[1], v[2]) for v in g) for i in (0, 1)]
    free = {}
    for name, f in {"up or down": lambda k: [(k, 0), (-k, 0)], "rolled": lambda k: [(0, k), (0, -k)], "both": lambda k: list(product((k, -k), (k, -k)))}.items():
        free[name] = max((k for k in np.arange(0, t + .1, .5) if all(min(gaps(y, *q)) >= e["gap_mm"] for y in yaws for q in f(k))), default=None)
    return out, free


# ---------------------------------------------------------------- report
def report():
    say, word = [], lambda ok: "PASSES" if ok else "FAILS"
    r = roll_away(); need = LIM["IT-45"]["factor"]
    say.append(f"IT-45 rolling away, 10% slope, 5,670 kg unhitched, {need} times the pull needed, legs not counted. Worst of nose up and down, dry and wet chock")
    for place, n in product(D["slope"]["ground"], (1, 2)):
        v = min(x[4] for x in r if x[1] == place and x[3] == n); say.append(f"  {place}, chocks at {'one axle' if n == 1 else 'both axles'}: {v:.2f}  {word(v >= need)}{'' if v >= 1 else ', it slides'}")
    w, h = on_legs(); say.append(f"  all legs screwed down hard on a wet road: only {w:.0%} of the weight is left on the wheels and the chocks hold {h:.2f} times the pull  {word(h >= need)}. The figures above need the wheels to keep their load")
    say.append("  steepest chock face that holds, both axles: " + "; ".join(f"{g}, {t} {steepest(g, t, need) or 'none'}" for g in D["slope"]["ground"] for t in ("dry chock", "wet chock")) + f" degrees; run with {D['slope']['chock']['angle']}")
    both, c, cab = chains(); say.append(f"IT-46 chains, truck stops at 0.8 g; two chains of the label's strength break together at {both/1000:.0f} kN; {cab*1000:.0f} mm to the cab with up to {D['chains']['bend']} degrees between truck and house")
    for b, v in c.items():
        say.append(f"  house brakes {'dead' if not b else f'working at {b} g'}: steady pull {v['steady']/1000:.0f} kN")
        for s in D["chains"]["slack"]: r_ = [x for x in v["rows"] if x[0] == s]; say.append(f"    {s*1000:.0f} mm slack: {min(x[2] for x in r_)/1000:.0f} to {max(x[2] for x in r_)/1000:.0f} kN, hitch end runs {min(x[3] for x in r_)*1000:.0f} to {max(x[3] for x in r_)*1000:.0f} mm; load {word(all(x[2] <= both for x in r_))}, cab {word(all(x[3] < cab for x in r_))}, tailgate, if the truck pulls away instead, {word(all(x[3] < D['chains']['to_tailgate'] for x in r_))}")
        say.append("    slack at which both chains just hold: " + ", ".join(f"{q*1000:.0f} mm at {k/1e6:.0f} kN/mm" for k, q in v["free"].items()))
    l = lean(); say.append("IT-47 rolling over. Steady side pull that lifts a wheel, on springs: " + ", ".join(f"{a:.2f} to {b:.2f} g with the balance point at {z:.2f} m {word(a >= LIM['IT-47']['side_g'])}" for z, (a, b) in l["side"].items()) + ". The sway study's 3D model: 0.57 g in one turn, about 0.52 in its newest, unmerged state; 0.49 g with 3% of the wheel's load left in a swerve")
    say.append(f"  20 m/s gust at 88 km/h, {l['area']:.1f} m2 of side. Share of the resistance used, 1.00 lifts a wheel: " + "; ".join(f"{n}, {k} {v:.2f} {word(v < 1)}" for (n, k), v in l["use"].items()))
    say.append("  highest gust without a lifted wheel, lightest house, middle case: " + ", ".join(f"{wind_limit(v / 3.6) or 0:.1f} m/s at {v} km/h ({wind_limit(v / 3.6, 2 / 3) or 0:.1f} with 1.5 in reserve)" for v in (88, 72, 56)))
    say.append("  the handbook's steps on a straight road, worse of full and light house, worst direction of the gust, middle and severe case: " + "; ".join(f"{u} m/s at {v} km/h {m:.2f} and {s:.2f} {word(s < 1)}" for u, v in D["wind"]["steps"] for m, s in [step(u, v / 3.6)]))
    g = legs(); say.append("IT-48 legs, full tanks and four people over the hitch end or at the rear wall")
    say.append(f"  least distance of the balance point inside its feet: all legs {min(x[2] for x in g if not x[1])*1000:.0f} mm; " + ", ".join(f"without {n} {min(x[2] for x in g if x[1] == n)*1000:.0f}" for n in sorted({x[1] for x in g if x[1]})) + f"  {word(min(x[2] for x in g) > 0)}")
    l = D["legs"]; w, one = leg_worst(g, True), leg_worst(g, False); need = LIM["IT-48"]["jack_factor"]; more = l["rear_planned"] / l["rating"]["rear"]; low = l["rating"]["front"] / l["low_leg"]
    say.append(f"  rating over load, all legs: front legs {w['front']:.2f} {word(w['front'] >= need)}; rear jacks as drawn {w['rear']:.2f} {word(w['rear'] >= need)}; rear legs of 40 kN, already in the weight list, {w['rear'] * more:.2f} {word(w['rear'] * more >= need)}")
    say.append(f"  front legs with one of them 20 mm low, load from the trailer study: {low:.2f}  {word(low >= need)}")
    say.append(f"  with one leg gone: front {one['front']:.2f}, rear as drawn {one['rear']:.2f}, planned {one['rear'] * more:.2f} (the rule asks 2.0 only with all legs)")
    say.append("IT-49 roof, reserve in glue, foam and skin, 2.0 wanted; sag as a part of the span, 180 wanted")
    for n, v in roof().items(): say.append(f"  {n}: " + ", ".join(f"{k} {'1/' if k == 'sag' else ''}{x:.0f}" if x >= 10 else f"{k} {x:.1f}" for k, x in v.items()) + f"  {word(min(x for k, x in v.items() if k != 'sag') >= LIM['IT-49']['factor'] and v['sag'] >= LIM['IT-49']['sag'])}")
    t, free = turning(); say.append("IT-50 room to turn, mm, least over all angles to 90 degrees; 75 wanted; minus: they meet")
    for n, (cab, bed) in t.items(): say.append(f"  {n}, 6 degrees: cab {cab[0]:.0f} (at {abs(cab[1]):.0f} degrees), bed {bed[0]:.0f} (at {abs(bed[1]):.0f})  {word(min(cab[0], bed[0]) >= LIM['IT-50']['gap_mm'])}".replace("level, 6 degrees", "level"))
    say.append("  75 mm stay free up to " + ", ".join(f"{v:.1f} degrees {k}" if v is not None else f"no tilt {k}" for k, v in free.items()))
    return "Virtual tests IT-45 to IT-50. HAND SUMS and small statics, CALCULATED from ASSUMED and SOURCED inputs in checks.yaml. Nothing measured, no product chosen.\n" + "\n".join(say) + "\n"


if __name__ == "__main__":
    print(report(), end="")
    if "--write" in sys.argv: (HERE / "results.txt").write_text(report(), encoding="utf-8")
