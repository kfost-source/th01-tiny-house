# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Checks the water diagram: no pipe may join drinking water to any other water. Then draws it."""
import sys
from pathlib import Path
import networkx as nx
import yaml
HERE = Path(__file__).parent
ALLOWED = {"drink": {"drink"}, "loop": {"loop"}, "flush": {"flush"}, "grey": {"grey"}, "waste": {"waste"}, "caught": {"caught"}, "feed": {"feed"}, "air": {"air"}}


def load(): return yaml.safe_load((HERE / "system.yaml").read_text(encoding="utf-8"))


def mixed(d):
    """Groups of parts joined by pipe (open-air gaps cut the join) that hold more than one kind of water."""
    g = nx.Graph(); g.add_nodes_from(d["nodes"])
    for l in d["links"]:
        if not (len(l) > 2 and (l[2].get("gap") or l[2].get("breaker") and "drink" not in {d["nodes"][n]["kind"] for n in l[:2]})): g.add_edge(l[0], l[1])
    return [(sorted(c), sorted({d["nodes"][n]["kind"] for n in c})) for c in nx.connected_components(g) if not any({d["nodes"][n]["kind"] for n in c} <= a for a in ALLOWED.values())]


def undrained(d):
    """Pipe sections of drinking water that neither empty by themselves in frost nor through a tap opened by hand, with every valve as it stands without power. A section needs a frost valve and an air inlet. Heights, filters and lamps are not looked at."""
    N = d["nodes"]; g = nx.Graph(); own = {}
    for i, l in enumerate(d["links"]):
        if len(l) > 2 and l[2].get("gap") or N[l[0]]["kind"] != "drink": continue
        ends = [f"{n}#{i}" if N[n].get("cut") else n for n in l[:2]]; g.add_edge(*ends); own.update(zip(ends, l[:2]))
    parts = [sorted({own[n] for n in c}) for c in nx.connected_components(g)]
    has = lambda c, k: any(N[n].get(k) for n in c)
    bad = [c for c in parts if not has(c, "hand") and not (has(c, "drain") and has(c, "air"))]
    for n, v in N.items():
        if v.get("needs_own") and not any(n in l[:2] and any(N[x].get("drain") for x in l[:2]) for l in d["links"]): bad.append([n])
    return bad, [c for c in parts if not has(c, "drain") and has(c, "hand")]


def draw(d):
    import matplotlib; matplotlib.use("Agg"); matplotlib.rcParams["svg.hashsalt"] = "th01"
    import matplotlib.pyplot as plt
    col = dict(drink="#1f6fb4", loop="#1b8a7a", flush="#0f97b8", grey="#6b6b6b", waste="#7a4a1e", caught="#7b52ab", feed="#3f8f2f", air="#999999")
    names = dict(drink="Drinking water", loop="Shower loop", flush="Toilet flush", grey="Grey water", waste="Waste", caught="Caught water, feed", feed="Nutrient water")
    f, ax = plt.subplots(figsize=(23, 10.5)); N = d["nodes"]
    for a, b, *o in d["links"]:
        o = o[0] if o else {}; p = [N[a]["at"], *o.get("via", []), N[b]["at"]]; k = N[a]["kind"]; c = "#c8382e" if o.get("hot") else col[k]
        ax.plot(*zip(*p), color=c, lw=2.2, ls=(0, (1.2, 1.6)) if o.get("gap") else "-", zorder=1, solid_joinstyle="round")
        if o.get("tag"):
            q = max(zip(p, p[1:]), key=lambda s: abs(s[0][0] - s[1][0]) + abs(s[0][1] - s[1][1])); m = ((q[0][0] + q[1][0]) / 2, (q[0][1] + q[1][1]) / 2); horiz = abs(q[0][0] - q[1][0]) > abs(q[0][1] - q[1][1])
            ax.text(m[0] + (0 if horiz else 1), m[1] + (1.1 if horiz else 0), o["tag"], fontsize=8.5, ha="center" if horiz else "left", va="center", color=c, zorder=4, bbox=dict(fc="white", ec="none", pad=.6))
    for n, v in N.items():
        ax.text(*v["at"], v["name"], fontsize=8.6, ha="center", va="center", zorder=3, bbox=dict(boxstyle="round,pad=.45", fc="white", ec=col[v["kind"]], lw=1.8))
    y = 9
    for i, (k, t) in enumerate(names.items()): ax.plot([3 + i * 26, 8 + i * 26], [y, y], color=col[k], lw=3); ax.text(9.5 + i * 26, y, t, va="center", fontsize=9)
    ax.plot([3, 8], [5, 5], color="#c8382e", lw=3); ax.text(9.5, 5, "Hot drinking water", va="center", fontsize=9)
    ax.plot([33, 38], [5, 5], color="#444", lw=2.2, ls=(0, (1.2, 1.6))); ax.text(39.5, 5, "AG: drop through open air, at least 25 mm. No pipe crosses it", va="center", fontsize=9)
    ax.set_title("TH-01 water system, concept. DEC-023. Places and pipe routes are open", fontsize=13, loc="left"); ax.set_xlim(-6, 226); ax.set_ylim(2, 105); ax.axis("off")
    f.savefig(HERE / "diagram.svg", bbox_inches="tight", metadata={"Date": None}); f.savefig(HERE / "diagram.png", dpi=130, bbox_inches="tight", metadata={"Software": None})


if __name__ == "__main__":
    d = load(); bad = mixed(d); draw(d)
    gaps = sum(1 for l in d["links"] if len(l) > 2 and l[2].get("gap")); print("no pipe joins two kinds of water: " + ("FAIL " + str(bad) if bad else f"pass, {len(d['nodes'])} parts, {len(d['links'])} links, {gaps} open-air gaps"))
    wet, hand = undrained(d); print("drinking pipes that must empty by themselves in frost: " + ("FAIL " + str(wet) if wet else "pass") + f". NOT by themselves, a person must open the tap: {hand}")
    sys.exit(bool(bad or wet))
