# SPDX-License-Identifier: GPL-3.0-or-later
"""First look at house brakes that cannot lock: how hard may the house brake before its lightest wheel locks? CALCULATED by hand sums, friction ASSUMED.
Run with the toolset loaded:  python sim/gooseneck/brakes.py     writes brakes.txt"""
import study as S
G = 9.81; ROAD = {"dry 0.8": .8, "wet 0.5": .5, "snow 0.25": .25}; ZH = S.C["trucks"]["heavy-duty, long bed"]["hitch_z"]; N, O = next((n, o) for n, o in S.C["options"].items() if n.startswith("C "))


def lock(it, share, mu, axle, side):
    """Braking of the pair in g at which the lightest wheel locks when the brakes push equally on all four and just stop the house itself. axle: share of the lighter axle, side: of the lighter side. The hitch gains load in braking."""
    ax = S.axle_for(it, share); p = S.props(it, ax); a = 0.0
    while a < 1.2:                                                 # house balanced about the hitch: braking force at the road, its own weight up at z
        n = (p["m"] * G * p["x"] - p["m"] * G * a * p["z"]) / ax + p["m"] * G * a * 0 ; need = p["m"] * G * a / 4
        if need > mu * n * axle * side: return a
        a += .002
    return a


def main():
    out = []; d = S.design(N, O); say = lambda s: (print(s), out.append(s)); torque = lambda m, a, r=.39: m * G * a / 4 * r
    for lab, it in (("likely", d["items"]), ("limit", d["full"])):
        for case, ax, sd in (("axles and sides even", .5, .5), ("40% on one axle", .4, .5), ("40% on one axle, one side 10% light", .4, .45), ("the same in a 0.3 g bend", .4, .28)):
            say(f"{lab} weight, {case}: first wheel locks at " + ", ".join(f"{lock(it, O['share'], mu, ax, sd):.2f} g on {n}" for n, mu in ROAD.items()))
        m = S.props(it, S.axle_for(it, O["share"]))["m"]; say(f"  brake torque a wheel for 0.6 g: {torque(m, .6):.0f} Nm")
    (S.HERE / "brakes.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__": main()
