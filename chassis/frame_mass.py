# SPDX-License-Identifier: GPL-3.0-or-later
"""What the chassis weighs, part by part, for three ways of building it. CALCULATED from ASSUMED parts and a few listed weights."""
import json
from frame_loads import C, HERE, K, section
P = C["parts"]


def weigh(opt):
    """Kilograms as [low, likely, high] for frame, jacks and coupler, and for the running gear."""
    o = P["options"][opt]; r, l = (section(C["rails"][o[k]])["kg_m"] for k in ("rail", "leg")); q = lambda k: P[k][0] * P[k][1]
    metal = dict(rails=q("rail_m") * r, tongue=q("leg_m") * l, cross=q("cross_m") * o["cross"], outriggers=q("outrigger_m") * o["cross"], battery_beam=q("battery_beam_m") * o["cross"]); m = sum(metal.values()); metal["joints"] = m * o["joints"]
    m = sum(metal.values()); f, g = ([sum(o.get("own", {}).get(n, v)[i] for n, v in P[k].items()) for i in range(3)] for k in ("fixed", "running")); return metal, [0.92 * m + f[0], 1.05 * m + f[1], 1.20 * m + f[2]], g        # likely: 5% for what a concept forgets


if __name__ == "__main__":
    b, r = (K.C["spread"][k]["kg"] for k in ("chassis frame", "running gear")); out = {}
    for n in P["options"]:
        m, f, g = weigh(n); out[n] = dict(parts={k: round(v, 1) for k, v in m.items()}, frame=[round(x) for x in f], running=g, total=[round(x + y) for x, y in zip(f, g)])
        print(f"{n}\n   " + ", ".join(f"{k} {v:.0f}" for k, v in m.items()) + f"\n   frame with coupler and jacks {f[0]:.0f} / {f[1]:.0f} / {f[2]:.0f} kg (budget {b}); running gear {g[0]} / {g[1]} / {g[2]} (budget {r}); chassis likely {f[1] + g[1]:.0f} (budget {b + r})")
    (HERE / "mass.json").write_text(json.dumps(out, indent=1), encoding="utf-8", newline="\n")
