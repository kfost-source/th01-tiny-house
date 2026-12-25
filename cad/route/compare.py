# SPDX-License-Identifier: GPL-3.0-or-later
"""Weight and middle of a part group from its solids, beside the hand figures of the study it comes from.      python cad/route/compare.py garden_rack

The hand figures and what is not drawn stand in the group's own file, cad/route/<model>.yaml. Densities from params/th01.yaml.
"""
import importlib, sys
import yaml
import spec
from models import places


def rows(name):
    p = spec.load(); m = importlib.import_module(f"models.{name}").model(p); D = yaml.safe_load((spec.HERE / f"{name}.yaml").read_text(encoding="utf-8")); bad = spec.problems(m, p)
    if bad: raise SystemExit("REFUSED\n" + "\n".join(bad))
    B, src = places.blocks(D); reach = {}
    if "openings" in D: src = places.openings(D)[2]
    S = []                                      # number without TH01- and revision, kg, middle; one row per copy
    for q in m.parts:
        kg = q.mass if q.mass is not None else q.shape.volume * 1e-9 * p["materials"][q.material]["density"]["value"]
        for a in q.at:
            if a: c = q.shape.moved(a).center(); S.append((q.number[5:-2], kg, (c.X, c.Y, c.Z)))
            if a:
                b = q.shape.moved(a).bounding_box(); e = (b.min.X, b.max.X, b.min.Y, b.max.Y, b.min.Z, b.max.Z)
                for n, keys in D["parts_of"].items():
                    if any(q.number[5:].startswith(k) for k in keys): o = reach.get(n, e); reach[n] = [(min if i % 2 == 0 else max)(o[i], e[i]) for i in range(6)]
    of = lambda keys: [s for s in S if any(s[0].startswith(k) for k in keys)]; out = [(n, want, sum(s[1] for s in of(keys)), "drawn") for n, want, keys in D["hand"]]; middle = lambda s: [sum(x[1] * x[2][i] for x in s) / sum(x[1] for x in s) for i in range(3)]
    named = [s for _, _, keys in D["hand"] for s in of(keys)]; left = sorted({s[0] for s in S} - {s[0] for s in named})
    if left: raise SystemExit(f"no hand figure names these parts: {left}")
    if len(named) != len(S): raise SystemExit("a part is counted in two hand figures")
    for n, kg, label, keys in D["undrawn"]:
        if not of(keys): raise SystemExit(f"{n}: no such parts {keys}")
    rest = [(n, kg, middle(of(keys))) for n, kg, _, keys in D["undrawn"]]; out += [(n, kg, kg, label) for n, kg, label, _ in D["undrawn"]]; al = S + rest
    return dict(rows=out, drawn=sum(s[1] for s in S), drawn_middle=middle(S), kg=sum(s[1] for s in al), middle=middle(al), hand=D["hand_total"], copies=len(S), fit={n: (e, B[n]) for n, e in reach.items()}, places=src)


if __name__ == "__main__":
    r = rows(sys.argv[1])
    for n, a, b, k in r["rows"]: print(f"{n[:72]:72} hand {a:7.2f}  model {b:7.2f}  {b - a:+6.2f} kg" if k == "drawn" else f"{n[:72]:72} hand {a:7.2f}  NOT DRAWN, {k}")
    print("places:", r["places"])
    for n, (e, b) in r["fit"].items():
        out = [f"{'xyz'[i // 2]} {e[i]:.0f}, reserved {b[i]:.0f}" for i in range(6) if (b[i] - e[i]) * (1 if i % 2 == 0 else -1) > .5]; print(f"space {n!r}: " + ("LOOK, reaches outside: " + "; ".join(out) if out else "fits"))
    f = lambda c: "x {:.0f}, y {:.0f}, z {:.0f}".format(*c)
    print(f"{r['copies']} pieces drawn, {r['drawn']:.1f} kg, middle {f(r['drawn_middle'])} mm\nwith what is not drawn {r['kg']:.1f} kg, middle {f(r['middle'])} mm; hand list {r['hand']:.1f} kg, difference {r['kg'] - r['hand']:+.1f} kg ({r['kg'] / r['hand'] - 1:+.1%})")
