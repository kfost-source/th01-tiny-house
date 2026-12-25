# SPDX-License-Identifier: GPL-3.0-or-later
"""How far the centre of mass of the two finalists may lie from the listed place, with the axles left where they are, before a hitch limit or the 5% sway limit breaks. 88 km/h, 5,670 kg. Hitch CALCULATED, sway SIMULATED.
Run with the toolset loaded:  python sim/towing/weight_error.py     writes results/weight_error.{txt,json}"""
import json
import numpy as np
import compare_cases as C, layout_final as A, run_all as R
CASES = (("gooseneck 1 m shorter", (5.50,), 1276, 1276), ("gooseneck, battery behind the wheels", (5.67,), 1276, 1276), ("bumper-pull, tongue 0.5 m longer", (7.50,), 907, 907), ("bumper-pull, battery behind the wheels", (7.74, 7.93), 907, 907))      # hitch limits: as planned, and with all belongings at the front wall
BACK = [round(x, 2) for x in np.arange(0, .41, .05)]


def moved(t, a, d):
    """The centre of mass d further back, because that much weight stands at the rear wall instead of the middle of the lower floor: it adds yaw inertia too."""
    b, c = A.REAR - .4, A.MID; k = t["m"] * d / (b - c); s = 1 - (t["x"] + d) / a; return {**t, "x": t["x"] + d, "iz": t["iz"] + k * ((b - t["x"]) ** 2 - (c - t["x"]) ** 2) - t["m"] * d * d, "tongue": t["m"] * s, "frac": s, "axles": t["m"] * (1 - s)}


def main():
    out, js, res, info = [], [], {}, []; say = lambda s: (print(s), out.append(s))
    for n, axles, plan, most in CASES:
        d = C.C["trailers"][n]; ov, zh = C.setup(d)
        for a in axles:
            p, f = C.state(d, a), C.state(d, a, "front"); fw = [(t["tongue"] - lim) / (t["m"] / a) for t, lim in ((p, plan), (f, most))]          # negative: metres forward left
            info.append((n, a, p, f, fw)); C.setup(d)
            for w in ("rear", "low"):
                t = C.state(d, a, w); C.setup(d)
                for x in BACK: js += [{**j, "zh": zh} for j in A.jobs(f"{n}|{a}|{w}|{x}", moved(t, a, x), a, over=ov)]
    o = R.chrono(js); say("Centre of mass off from the list, axles left in place. Forward: until the hitch passes its limit. Back: until more than 5% of the swing is left, all belongings at the rear wall / hitch share two points lower")
    for n, a, p, f, fw in info:
        r = {}
        for w in ("rear", "low"):
            v = [max(A.show(o, f"{n}|{a}|{w}|{x}")["88"]) for x in BACK]; i = next((i for i, q in enumerate(v) if not q <= .05), None); r[w] = dict(left=v, back=BACK[-1] if i is None else BACK[i - 1] + (.05 - v[i - 1]) / (v[i] - v[i - 1]) * .05 if i and v[i] == v[i] and np.isfinite(v[i]) else BACK[max(i - 1, 0)], more=i is None)
        for w in ("rear", "low"): r[w]["share_there"] = C.state(C.C["trailers"][n], a, w)["frac"] - r[w]["back"] / a
        res[f"{n}|{a}"] = dict(planned_kg=p["tongue"], front_kg=f["tongue"], forward_planned=-fw[0], forward_front=-fw[1], **r); t = lambda q: ("over " if q["more"] else "") + f"{q['back'] * 100:.0f} cm"
        say(f"{n:40} axles {a:.2f} m, hitch {p['tongue']:.0f} kg planned, {f['tongue']:.0f} front-loaded: forward {-fw[0] * 100:.0f} cm as planned, {-fw[1] * 100:.0f} cm with all belongings at the front; back {t(r['rear'])} / {t(r['low'])}, hitch share then {r['rear']['share_there']:.1%} / {r['low']['share_there']:.1%}")
    (R.OUT / "weight_error.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n"); (R.OUT / "weight_error.json").write_text(json.dumps(res, indent=1), encoding="utf-8", newline="\n"); A.use("short")


if __name__ == "__main__": main()
