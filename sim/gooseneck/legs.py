# SPDX-License-Identifier: GPL-3.0-or-later
"""Parked house on its tyres with legs that only steady it: load on every leg, and what a sinking or lost leg or a flat tyre does. SIMULATED from ASSUMED places and sections.
Run with the toolset loaded:  python sim/gooseneck/legs.py     writes legs.txt; with the word rear behind it: jacks of frame version 1 on sloping ground, writes legs_rear.txt
The legs are set at the height the house has on the road, so the tyres keep their load. Four people (400 kg) stand at the front end or at the rear end, 210 kg of water is on board. Two bounds for the shell: no help, and clamped."""
import numpy as np
import neck_frame as N, compare_trailers as K
from frame3d import add
CASES = {"all legs firm": {}, "one front leg sinks 20 mm": {"sink": ("front", 20)}, "one rear leg sinks 20 mm": {"sink": ("rear", 20)}, "one front leg gone": {"gone": "front"}, "one rear leg gone": {"gone": "rear"}, "one tyre flat": {"flat": True}, "all legs wound 10 mm too far": {"lift": 10}, "anchor test, 10 kN down at one front leg": {"pull": ("front", 10)}, "anchor test, 20 kN down at one front leg": {"pull": ("front", 20)}, "anchor test, 20 kN down at one rear leg": {"pull": ("rear", 20)}, "20 kN down at a front leg that also sits 20 mm low on the other side": {"pull": ("front", 20), "sink": ("front", 20), "other": True}}


def parked(shell, q, side, legs, people, tanks):
    """Legs loads in kN {(place, side): load}, and the share of the weight left on the tyres. side: which side the fault is on."""
    N.Q["cases"]["one g"] = {"up": 1}; f = N.run("one g", share=N.OPT["share"], step=150, shell=shell)[0]; ride = {(n, s): f.u[6 * (i := min(range(len(f.n)), key=lambda i: abs(f.n[i][0] - x) + 9 * abs(f.n[i][1] - s * N.Q["rail"]["y"]) + 9 * abs(f.n[i][2] - N.Q["rail"]["z"]))) + 2] for n, x in legs.items() for s in (-1, 1)}
    f = N.build("one g", share=N.OPT["share"], step=150, shell=shell); at = lambda x, s, z=N.Q["rail"]["z"], y=N.Q["rail"]["y"]: min(range(len(f.n)), key=lambda i: abs(f.n[i][0] - x) + 9 * abs(f.n[i][1] - s * y) + 9 * abs(f.n[i][2] - z))
    [f.k.pop((f.pin, a), None) for a in (0, 1, 2)]; sup = [(("wheel", k), *w) for k, w in enumerate(f.sup)]
    if q.get("slope"):                                              # ground falls to one side, the legs hold the house level: tyres on the low side reach less far up
        for k, (n, h, g, r) in enumerate(sup): d = q["slope"] * f.n[h][1] * side * q.get("falls", 1); add(f.f, (h, 2), r * d); sup[k] = (n, h, g + d, r)
    if q.get("snow"):
        xs = np.arange(-50, 7250, 100)
        for x in xs: [add(f.f, (at(*((x, s, N.Q["neck"]["z"], N.Q["neck"]["y"]) if x < N.Q["neck"]["x"][1] else (max(x, N.Q["rail"]["x"][0]), s))), 2), -1000 * q["snow"] * 2.4 * 7.3 / len(xs) / 2) for s in (-1, 1)]
    for s in (-1, 1):
        h = N.Q["uneven"] / 2 if s > 0 else 1 - N.Q["uneven"] / 2; i = at(*((people, s, N.Q["neck"]["z"], N.Q["neck"]["y"]) if "tongue" not in N.Q and people < 2000 else (people, s))); add(f.f, (i, 2), -400 * 9.81 * h); add(f.f, (at(tanks, s), 2), -210 * 9.81 * h)
        for n, x in legs.items():
            i = at(x, s); f.k[i, 0] = f.k[i, 1] = 1e3
            if q.get("pull", ("",))[0] == n and s == side: add(f.f, (i, 2), -1000 * q["pull"][1])
            if q.get("gone") == n and s == side: continue
            g = ride[n, s] + q.get("lift", 0) - (q["sink"][1] if q.get("sink", ("", 0))[0] == n and s == (-side if q.get("other") else side) else 0); f.k[i, 2] = 1e7; add(f.f, (i, 2), 1e7 * g); sup.append(((n, s), i, g, 1e7))
    if q.get("flat"): w = next(w for w in sup if w[0][0] == "wheel" and f.n[w[1]][1] * side > 0); f.k.pop((w[1], 2)); add(f.f, (w[1], 2), -w[3] * w[2]); sup.remove(w)
    f.solve()
    for _ in range(4):
        up = [w for w in sup if w[3] * (w[2] - f.u[6 * w[1] + 2]) < -1]
        if not up: break
        w = min(up, key=lambda w: w[3] * (w[2] - f.u[6 * w[1] + 2])); f.k.pop((w[1], 2)); add(f.f, (w[1], 2), -w[3] * w[2]); sup.remove(w); f.solve()
    F = {w[0]: w[3] * (w[2] - f.u[6 * w[1] + 2]) / 1000 for w in sup}; t = sum(v for k, v in F.items() if k[0] == "wheel"); return {k: v for k, v in F.items() if k[0] != "wheel"}, t / sum(F.values())


LEVEL = {"ground level, all legs firm": {}, "one front leg sinks 20": {"sink": ("front", 20)}, "one front leg gone": {"gone": "front"}, "one tire flat": {"flat": True}, "front leg on the low side sinks 20": {"sink": ("front", 20), "falls": -1}, "front leg on the low side gone": {"gone": "front", "falls": -1}}


def rear_jacks():
    """Jacks where frame version 1 has them, rear ones at x 6730, on ground that falls to one side while the legs hold the house level."""
    out = []; say = lambda t: (out.append(t), print(t, flush=True)); K.setup([n for n in K.HOUSE if n[0] == "g"][0]); legs = {"front": 2350, "rear": 6730}
    say("SIMULATED, sections and places ASSUMED. Jacks of frame version 1, rear at x 6730. Largest load on one front and one rear leg, kN, worst of both sides, of the shell helping or not, and of four people of 100 kg at the pin or at the rear end; 210 kg of water. Jacks are wound to touch at the height the house has on the road; on sloping ground they also lift the low side until the house is level")
    for sl in (0, .0175, .03):
        for sn in (0, 1.9):
            say(f"\nground falls {sl:.1%} to one side" + (f", {sn} kPa of snow on the whole roof" if sn else ""))
            for c, q in LEVEL.items():
                if "falls" in q and not sl: continue
                r = [parked(sh, {**q, "slope": sl, "snow": sn}, s, legs, w, 5200) for w in (0, N.Q["rail"]["x"][1] - 500) for sh in (False, True) for s in (-1, 1)]; m = lambda n: max([0] + [v for L, t in r for k, v in L.items() if k[0] == n]); say(f"  {c}: front {m('front'):.1f}, rear {m('rear'):.1f}; tires carry at least {min(t for L, t in r):.0%}")
    (N.S.HERE / "legs_rear.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")


def main():
    out = []; say = lambda t: (out.append(t), print(t, flush=True)); say("SIMULATED, sections and places ASSUMED. Largest load on one front and one rear leg, kN, house on its tyres, worst of both sides and of the shell giving no help or full help against twist")
    for name in list(K.HOUSE)[:2]:
        K.setup(name); b = name[0] == "b"; legs = {"front": 2345 if b else 2350, "rear": N.Q["cross"]["rear"]}; say("\n" + name)
        for c, q in CASES.items():
            r = [parked(sh, q, s, legs, w, 4700 if b else 5200) for w in (2700 if b else 0, N.Q['rail']['x'][1] - 500) for sh in (False, True) for s in (-1, 1)]; m = lambda n: max([0] + [v for L, t in r for k, v in L.items() if k[0] == n]); say(f"  {c}: front {m('front'):.1f}, rear {m('rear'):.1f}; tyres carry at least {min(t for L, t in r):.0%}")
    (N.S.HERE / "legs.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__": import sys; rear_jacks() if "rear" in sys.argv else main()
