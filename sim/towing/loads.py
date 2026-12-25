# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Mass, centre of gravity, tongue load and yaw inertia of each water and cargo case (CALCULATED from ASSUMED places)."""
import sys
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "params"))
from check_params import load_bumper_pull as load  # noqa: E402
P, I = load(), yaml.safe_load((HERE / "inputs.yaml").read_text(encoding="utf-8"))
G = 9.81


def dry():
    out = []
    for key, parts in I["layout"].items():
        if key not in P["mass_budget"]: continue                  # the frozen first budget has no small_items line
        assert abs(sum(p[0] for p in parts) - 1) < 1e-9, key
        out += [(P["mass_budget"][key]["value"] * s, x, z, ln) for s, x, z, ln in parts]
    assert set(P["mass_budget"]) <= set(I["layout"]), "a budget line has no place"
    return out


def water(fill, shift=0.0):
    return [(w["full"] * fill.get(n, 0), w["x"] + shift, w["z"], w["len"]) for n, w in I["water"].items()]


def cargo(m=None, x=None, ln=None):
    c = I["cargo"]
    return [(P["load_budget"]["cargo"]["value"] if m is None else m, c["x"] if x is None else x, c["z"], c["len"] if ln is None else ln)]


FULL = {n: 1 for n in I["water"]}
assert sum(w["full"] for w in I["water"].values()) == P["water"]["parked_total"]["value"]
TRAVEL = {"fresh": P["load_budget"]["travel_water"]["value"] / I["water"]["fresh"]["full"]}


def cases():
    d, w, c, c0 = dry(), water(TRAVEL), cargo(), P["load_budget"]["cargo"]["value"]
    r, f = I["cargo_rear_x"], I["cargo_front_x"]
    return {
        "A travel water, cargo in place": d + w + c,
        "B empty: no water, no cargo": d,
        "C all tanks full, cargo in place": d + water(FULL) + c,
        "E fresh tank used up, other tanks full": d + water({**FULL, "fresh": 0}) + c,
        "U1 10% of the cargo moved to the rear wall": d + w + cargo(0.9 * c0) + cargo(0.1 * c0, r, 0.6),
        "U2 all cargo at the rear wall": d + w + cargo(c0, r, 0.6),
        "U3 all cargo at the front wall": d + w + cargo(c0, f, 0.6),
        "U4 all cargo at the rear, tanks full": d + water(FULL) + cargo(c0, r, 0.6),
    }


def axle_for(items, frac):
    """Axle place that gives this tongue share. The axles' own mass moves with them."""
    m = sum(i[0] for i in items); ax = sum(i[0] for i in items if i[1] == "axle")
    return sum(i[0] * i[1] for i in items if i[1] != "axle") / (m * (1 - frac) - ax)


def spread(ln, W):
    """Squared radius of yaw inertia: a block of this length, or "box" for mass spread over the shell's panels."""
    if ln != "box": return (ln ** 2 + (W - 0.35) ** 2) / 12
    a, b, h = P["shell"]["body_length"]["value"] / 1e3, W, P["shell"]["wall_height"]["value"] / 1e3
    parts = [(2 * a * h, a * a / 12 + b * b / 4), (2 * b * h, b * b / 12 + a * a / 4), (2 * a * b, (a * a + b * b) / 12)]
    return sum(s * k for s, k in parts) / sum(s for s, _ in parts)


def props(items, axle, W=None):
    W = W or P["shell"]["body_width"]["value"] / 1e3
    it = [(m, axle if x == "axle" else x, z, ln) for m, x, z, ln in items]
    m = sum(i[0] for i in it); x = sum(i[0] * i[1] for i in it) / m; z = sum(i[0] * i[2] for i in it) / m
    iz = sum(i[0] * ((i[1] - x) ** 2 + spread(i[3], W)) for i in it)
    t = m * (1 - x / axle)
    return dict(m=m, x=x, z=z, iz=iz, tongue=t, frac=t / m, axles=m - t)


if __name__ == "__main__":
    ax = axle_for(cases()["A travel water, cargo in place"], I["design_tongue"])
    print(f"axle centre {ax:.2f} m behind the ball")
    for k, v in cases().items():
        p = props(v, ax)
        print(f"{k:45} m {p['m']:6.0f}  x {p['x']:.3f}  z {p['z']:.2f}  Iz {p['iz']:6.0f}  tongue {p['tongue']:5.0f} kg {p['tongue']*2.20462:5.0f} lb {p['frac']:.1%}")
