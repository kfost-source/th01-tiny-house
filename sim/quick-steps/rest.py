# SPDX-License-Identifier: GPL-3.0-or-later
"""What the turning flights still needed (rest.yaml): pedestals, catches, handrail, plates bent sideways, long life, a flight stuck upright, doors. CALCULATED by hand formulas from ASSUMED sizes. Two people on the lowest edge unless said. Factors: metal to yield, 1.5 asked; glass fibre to breaking, 2.5 asked."""
import importlib.util, math
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parent; R = yaml.safe_load((HERE / "rest.yaml").read_text(encoding="utf-8")); sp = importlib.util.spec_from_file_location("turnover_base", HERE / "turnover.py"); E = importlib.util.module_from_spec(sp); sp.loader.exec_module(E); G = 9.81; M = R["metal"]; GLASS = E.P["glass"]["break_mpa"]; LAM = E.T["laminate"]["break_mpa"]
box_w = lambda a, t: (a**4 - (a - 2 * t)**4) / 6 / a
tube_w = lambda d, t: math.pi * (d**4 - (d - 2 * t)**4) / 32 / d
def edge(): return E.T["first"] + 2 * E.T["go"] + E.T["deep"] - 50 - E.PV[0]


def pedestal(d):
    p, f = R["pedestal"], E.forces(d); one, down = f["one_side"] * 1e3, f["pivot_down"] * 1e3; h = E.PV[1]; b, w, t = p["base"]; m = one * (h - t); pull = one * h / p["bolts_apart"]; bolt = lambda n: math.hypot(n / M["m10_area"], math.sqrt(3) * one / 2 / p["bolts_a_side"] / M["m10_area"])
    side = R["rail"]["push"] / 2 * (h + R["sideways"]["free"] * R["sideways"]["pad_help"]) / p["bolts_across"] / p["bolts_a_side"]; both = pull / p["bolts_a_side"] + side      # somebody pushes the rail at the same time
    pin = math.hypot(one, down) * p["pin_span"] / 4 / (math.pi * p["pin_d"]**3 / 32)
    return dict(cheeks=M["alu_yield"] / (m / (p["cheeks"] * p["cheek"][0] * p["cheek"][1]**2 / 6)), bolts=M["steel_yield"] / bolt(both), base=M["alu_yield"] / (both * p["bolts_a_side"] * p["bolt_beside_cheek"] / (w * t**2 / 6)), pin=M["steel_yield"] / pin, bolt_pull_kn=both / 1e3)


def catches(d):
    c = R["catch_down"]; one = 2 * M["plastic_shear"] * math.pi * c["pin"]**2 / 4; hold = one * c["radius"]; s = E.road(d); r = reach(d); road = s["up"] * 1e3 * r / (abs(R["catch_road"][d]) + E.PV[0])
    return dict(one_pin_holds_kn=one / 1e3, child_against_one_pin=hold / (c["child"] * edge()), both_break_at_edge_n=2 * hold / edge() + min(E.springs(d)[6:8]) * 1e3 / edge(), road_one_hook_kn=road / 1e3)


def reach(d):
    """How far, level, the lying flight's middle of weight is from the pivot, mm."""
    kg, t, _ = E.gravity(d); return abs(t[-1][1]) * 1e3 / kg / G


def handrail(d):
    """A push straight at one post, or at a free end past it, goes into that post alone."""
    q = R["rail"]; s = q[d]; (p1, p2), (y1, y2) = s["posts"], s["along"]; free = max(y2 - p2, 0 if s["held_at_start"] else p1 - y1); m = q["push"] * q["over_tread"] * (1 + free / (p2 - p1)); a, t = q["post"]; span = max(free, (p1 - y1) / 4 if s["held_at_start"] else 0, (p2 - p1) / 4)
    kg = (2 * (q["over_tread"] + 60) * (a**2 - (a - 2 * t)**2) + (y2 - y1) * math.pi / 4 * (q["tube"][0]**2 - (q["tube"][0] - 2 * q["tube"][1])**2)) * 1850e-9 + .8
    return dict(one_post_share=m / q["push"] / q["over_tread"], post=GLASS / (m / box_w(a, t)), tube=GLASS / (q["push"] * span / tube_w(*q["tube"])), two_tubes_under_its_foot=GLASS / (m / 2 / tube_w(*q["tubes"])), kg=kg)


def sideways(d):
    """890 N across at the rail's top: the plates bend over their thin side. Alone, and together with two people at the rounded corner; and the plate as a strut."""
    s = R["sideways"]; pl = E.T["plate"]; q = R["rail"]["push"]; bend = q / 2 * s["free"] * s["pad_help"] / (pl["strip"] * pl["t"]**2 / 6); pair = q * edge() / E.between_plates(d) / pl["t"] / pl["strip"]; two = LAM / s["corner"][d]; i = pl["strip"] * pl["t"]**3 / 12
    return dict(alone=LAM / (bend + pair), with_two_people=LAM / (bend + pair + two), strut=math.pi**2 * E.T["laminate"]["E"] * i / (E.PV[1] - E.T[d]["arm_z"])**2 / E.forces(d)["one_side"] / 1e3)


def life(d):
    """One person a step at the plate's rounded corner against what is left of the laminate's strength after many loads, wet and in the sun."""
    q = R["life"]; now = LAM / R["sideways"]["corner"][d] * q["person"] / 4000; return dict(loads=q["steps_a_day"] * 365 * q["years"], corner_mpa=now, lasts_mpa=LAM * q["share_that_lasts"] * q["wet"], factor=LAM * q["share_that_lasts"] * q["wet"] / now)


def stuck(d):
    """Springs unhooked: where the flight balances, the hardest push at its foot, how hard it lands outside, and the pull at a strap, also while somebody pushes the flight against a jammed spring."""
    kg, t, arm = E.gravity(d); r = R["release"]; z = next(a + (b - a) * m / (m - n) for (a, m), (b, n) in zip(t, t[1:]) if m > 0 >= n); out = [(a, m) for a, m in t if a <= z] + [(z, 0)]; joule = sum((m + n) / 2 * math.radians(b - a) for (a, m), (b, n) in zip(out, out[1:])); sp = E.springs(d)
    pull = sp[0] * 1.1 * (1 + E.T["spring"]["rise"]); push = max(abs(m) for _, m in t) / arm; jam = push * arm / (.6 * sp[2] / 1e3)
    return dict(balance_deg=z, push_n=push, lands_with_j=joule, spring_n=pull, strap_n=pull * r["friction"] / r["lever"], strap_while_pushed_n=(pull + jam) * r["friction"] / r["lever"])


def one_side_off(d):
    """The first strap frees one spring, the other one with its damper stays on: hand at the foot, and work left for the damper."""
    _, t, arm = E.gravity(d); c = E.T["spring"]; f, eye, r, a0, (lo, hi), *_ = E.springs(d); dx, dz = eye[0] - E.PV[0], eye[1] - E.PV[1]; net = []
    for a, m in t: x, z = r * math.cos(math.radians(a0 + a)), r * math.sin(math.radians(a0 + a)); k = math.hypot(x - dx, z - dz); net.append(m - f * (z * (x - dx) - x * (z - dz)) / k / 1e3 * (1 + c["rise"] * (k - lo) / (hi - lo)))
    return dict(hand_n=max(map(abs, net)) / arm, work_j=E.let_go(t, net))


def post(d):
    """Flat post when one spring is jammed at 90 degrees and somebody pushes as hard as the flight ever asks: moment at the post's foot; the base carries it between two bolts. Nearer to 115 degrees, where the spring points at the pivot, a push would bend the post: straps first."""
    q = R["pedestal"]; st = stuck(d); sp = E.springs(d); r, a = sp[2], math.radians(sp[3] + 90); x, z = r * math.cos(a), r * math.sin(a); dx, dz = sp[1][0] - E.PV[0], sp[1][1] - E.PV[1]; k = math.hypot(x - dx, z - dz); lever = abs(z * (x - dx) - x * (z - dz)) / k / 1e3
    f = st["spring_n"] + st["push_n"] * E.gravity(d)[2] / lever; m = f * abs(x - dx) / k * sp[1][1]; b, h = q["post"]; w, t = q["base"][1:]
    return dict(jam_kn=f / 1e3, foot_nm=m / 1e3, post=M["alu_yield"] / (m / (b * h**2 / 6)), base=M["alu_yield"] / (m / 2 / (w * t**2 / 6)))


def dropped(d):
    """Both sides unhooked, flight falls free: edge load if beam and plates take the whole blow like springs, as a multiple of two people. Rough and on the safe side."""
    j = stuck(d)["lands_with_j"]; k = 4000 / E.forces(d)["sink"]; f = math.sqrt(2 * j * 1e3 * k); return dict(times_two_people=f / 4000, plate_corner_then=R["sideways"]["corner"][d] * 4000 / f)


def door(d):
    """Stay: a bar from an eye beyond the hinge to a slide on the leaf's foot. Where the slide locks, the pull in the bar, and the room between push bar and flight at the leaf's worst angle."""
    q = R["doors"]; s = q[d]; a = math.radians(q["angle"]); e, b = q["eye"], q["bar"]; slide = (2 * e * -math.cos(a) + math.sqrt((2 * e * math.cos(a))**2 + 4 * (b**2 - e**2))) / 2; far = abs(e * slide * math.sin(a)) / b
    room = s["flight"] - s["push_bar"]; at = lambda x: room + math.sin(math.radians(x - 90)) * s["leaf"]; wind = .5 * 1.25 * q["gust"]**2 * q["drag"] * s["leaf"] * q["height"] * 1e-6 * s["leaf"] / 2 / far
    lost = at(q["angle"]) - at(q["angle"] - q["tolerance"]) + (q["play"] + wind / q["give"]) / far * s["leaf"] + q["twist"] + q["hinge_wear"]
    return dict(slide_locks_at=slide, slide_when_shut=b - e, bar_kn=1.5 * s["push"] * s["leaf"] / far / 1e3, bar_in_gust_kn=wind / 1e3, room_at_the_hinge=room - q["hinge_wear"], room_at_the_edge=at(q["angle"]), lost_by_gust_play_wear=lost, left=at(q["angle"]) - lost, touches_at=90 - math.degrees(math.asin(room / s["leaf"])))


def report():
    n = lambda e: ", ".join(f"{k} {v:,.2f}" if v < 100 else f"{k} {v:,.0f}" for k, v in e.items()); L = []
    for d in ("front", "rear"): L += [d.upper()] + [f"  {f.__name__}: {n(f(d))}" for f in (pedestal, catches, handrail, sideways, life, stuck, one_side_off, post, dropped, door)]
    return "\n".join(L) + "\n"


if __name__ == "__main__": s = report(); (HERE / "rest.txt").write_text(s, encoding="utf-8", newline="\n"); print(s)
