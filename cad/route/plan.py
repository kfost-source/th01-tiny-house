# SPDX-License-Identifier: GPL-3.0-or-later
"""Reads a plan file (cad/route/plans/*.yaml) and says in words what is missing or impossible.

python cad/route/plan.py cad/route/plans/dummy-step.yaml        ends with an error if anything is missing

All lengths in mm. x from the inside of the lower room's front wall to the rear, y from the inside of the sun-side wall to the far side,
z from the finished lower floor up. A floor over the truck (`deck`) has negative x. Format and meaning of every key: cad/route/plans/README.md.
"""
import math, sys
from pathlib import Path
import yaml
import spec
SIDES = {"sun": "xz", "far": "xz", "front": "yz", "rear": "yz", "step": "yz", "roof": "xy", "floor": "xy"}
KINDS = {"window": ("sun", "far", "front", "rear"), "skylight": ("roof",), "door": ("sun", "far", "rear"), "hatch": ("sun", "far", "front", "rear", "step"), "hole": tuple(SIDES)}
KEYS = {
    "top": {"name", "status", "final", "dummy", "coupler_x", "sizes_are", "body", "wheels", "openings", "blocks", "undrawn", "list_kg", "axle"},
    "body": {"length", "width", "height", "floor_above_road", "deck"}, "deck": {"front", "floor"}, "wheels": {"x", "inward", "top"},
    "opening": {"name", "kind", "side", "u", "v", "opens"}, "axle": {"x"}, "undrawn": {"line", "item", "kg", "at"},
    "block": {"name", "number", "kind", "boxes", "kg", "label", "use", "turn", "more_places", "travel", "home", "inside", "look"}}
BLOCKS = ("space", "battery", "parts")


def load(f):
    f = Path(f); f = f if f.exists() else spec.HERE / "plans" / f"{f.name.removesuffix('.yaml')}.yaml"
    return yaml.safe_load(f.read_text(encoding="utf-8"))


def final(plan):
    x = plan.get("final") or {}; return plan.get("status") == "final" and bool(x.get("date")) and str(x.get("decision", "")).startswith("DEC-")


def lines():
    """{assembly code: budget line}"""
    return {f"{s}-{a}": y["line"] for s, x in spec.STRUCTURE.items() for a, y in x["assemblies"].items()}


def region(plan, side):
    """Where that wall, roof or floor is, as rectangles (u0, u1, v0, v1) seen from the room."""
    b = plan["body"]; L, W, H, d = b["length"], b["width"], b["height"], b.get("deck"); a = d["front"] if d else 0
    if side in ("sun", "far"): return [(0, L, 0, H)] + ([(a, 0, d["floor"], H)] if d else [])
    return dict(front=[(0, W, d["floor"] if d else 0, H)], rear=[(0, W, 0, H)], step=[(0, W, 0, d["floor"])] if d else [], roof=[(a, L, 0, W)], floor=[(0, L, 0, W)])[side]


def number(v): return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)
def numbers(v, n): return isinstance(v, list) and len(v) == n and all(number(x) for x in v)
def pairs(v, n): return numbers(v, n) and all(v[i] < v[i + 1] for i in range(0, n, 2))


def problems(plan):
    """Everything missing or impossible. Clashes between parts are found later, by the CAD programs."""
    out = []; bad = out.append; need = lambda d, k, ok, what, where="": (ok(d.get(k)) or bad(f"{where or 'plan'}: {k} missing or wrong, needs {what}")) and None
    extra = lambda d, kind, where: [bad(f"{where}: unknown key {k}") for k in set(d) - KEYS[kind]]
    if not isinstance(plan, dict): return ["not a plan file"]
    extra(plan, "top", "plan"); need(plan, "name", lambda v: isinstance(v, str) and v, "a short name"); need(plan, "status", lambda v: v in ("trial", "final"), "trial or final"); need(plan, "coupler_x", number, "x of the hitch pin or ball")
    need(plan, "sizes_are", lambda v: v == "finished hole", "'finished hole': the opening in the wall after its edge is closed, not the glass"); need(plan, "list_kg", lambda v: isinstance(v, dict) and v and all(number(x) for x in v.values()), "kg per budget line of the plan's own weight list")
    if plan.get("status") == "final" and not final(plan): bad("plan: a final plan needs final: {date, decision: DEC-...}")
    b = plan.get("body")
    if not isinstance(b, dict): return out + ["plan: body missing"]
    extra(b, "body", "body"); n = len(out)
    for k in ("length", "width", "height", "floor_above_road"): need(b, k, lambda v: number(v) and v > 0, "a length in mm", "body")
    if "deck" not in b: bad("body: deck missing, write null for a house without a floor over the truck")
    elif b["deck"]: extra(b["deck"], "deck", "deck"); need(b["deck"], "front", lambda v: number(v) and v < 0, "a negative x", "deck"); need(b["deck"], "floor", lambda v: number(v) and v > 0, "a height above the lower floor", "deck")
    if len(out) > n: return out
    w = plan.get("wheels")
    if not isinstance(w, dict) or not pairs(w.get("x"), 2) or not all(number(w.get(k)) and w[k] > 0 for k in ("inward", "top")): bad("wheels: needs x: [from, to], inward and top of the finished covers in the room")
    else: extra(w, "wheels", "wheels"); (0 < w["x"][0] and w["x"][1] < b["length"]) or bad("wheels: covers reach outside the lower room")
    seen = set()
    for o in plan["openings"] if isinstance(plan.get("openings"), list) else [bad("plan: openings missing")] and []:
        t = f"opening {o.get('name', '?')}"; extra(o, "opening", t)
        if not o.get("name") or t in seen: bad(f"{t}: needs a name of its own")
        seen.add(t)
        if o.get("kind") not in KINDS: bad(f"{t}: kind must be one of {', '.join(KINDS)}"); continue
        if o.get("side") not in KINDS[o["kind"]]: bad(f"{t}: a {o['kind']} cannot be in side {o.get('side')}"); continue
        if not pairs(o.get("u"), 2) or not pairs(o.get("v"), 2): bad(f"{t}: needs u and v, each [from, to]"); continue
        (u0, u1), (v0, v1) = o["u"], o["v"]; e = 0 if o["kind"] == "door" else 3
        if not any(r[0] < u0 and u1 < r[1] and (r[2] + e <= v0) and v1 < r[3] for r in region(plan, o["side"])): bad(f"{t}: does not lie inside its wall, roof or floor")
        if o["kind"] == "door" and v0 != 0: bad(f"{t}: starts {v0} above the floor; a door starts at 0")
        if o["kind"] in ("door", "hatch", "window") and not o.get("opens"): bad(f"{t}: opens missing (out, in, up, slide, fixed)")
    A = lines(); names, nums = set(), set(); L = spec.load()["mass_budget"]
    for q in plan["blocks"] if isinstance(plan.get("blocks"), list) else [bad("plan: blocks missing")] and []:
        t = f"block {q.get('name', '?')}"; extra(q, "block", t)
        if not q.get("name") or q["name"] in names: bad(f"{t}: needs a name of its own")
        names.add(q.get("name"))
        if q.get("kind") not in BLOCKS: bad(f"{t}: kind must be one of {', '.join(BLOCKS)}"); continue
        if not isinstance(q.get("boxes"), list) or not q["boxes"] or not all(pairs(x, 6) for x in q["boxes"]): bad(f"{t}: needs boxes, each [x0, x1, y0, y1, z0, z1]")
        g = spec.NUMBER.match(str(q.get("number", "")))
        if q["kind"] != "parts":
            if not g or f"{g[1]}-{g[2]}" not in A: bad(f"{t}: needs a part number TH01-<system>-<assembly>-<4 digits>-<revision>")
            elif q["number"][:-2] in nums: bad(f"{t}: number used twice")
            nums.add(str(q.get("number"))[:-2])
        elif not q.get("use") or len(q.get("boxes") or []) != 1: bad(f"{t}: needs use, the numbers of the loose parts in it, and exactly one box")
        if not isinstance(q.get("kg"), dict) or not q["kg"] or not all(number(x) and x >= 0 for x in q["kg"].values()): bad(f"{t}: needs kg per budget line")
        else:
            [bad(f"{t}: unknown budget line {k}") for k in set(q["kg"]) - set(L)]
            if q["kind"] == "space" and g and not q["kg"].get(A.get(f"{g[1]}-{g[2]}"), 0) > 0: bad(f"{t}: its number counts against {A.get(f'{g[1]}-{g[2]}')}, so it needs kg there")
        if q["kind"] == "space" and q.get("label") not in spec.LABELS: bad(f"{t}: needs label, where its weight comes from")
        if q.get("travel") is False and not numbers(q.get("home"), 3): bad(f"{t}: not there on the road, so it needs home: [x, y, z], how far its home place is from boxes")
        if "home" in q and q["home"] is not False and not numbers(q["home"], 3): bad(f"{t}: home must be false or [x, y, z]")
        if q.get("turn", 0) not in (0, 90, 180, 270): bad(f"{t}: turn must be 0, 90, 180 or 270")
        if q.get("more_places") and not all(numbers(x, 3) for x in q["more_places"]): bad(f"{t}: more_places needs [x, y, z] shifts")
    for q in plan.get("blocks") or []:
        for i in q.get("inside", []): i in names or bad(f"block {q.get('name')}: inside {i}, which is not in the plan")
    for q in plan["undrawn"] if isinstance(plan.get("undrawn"), list) else [bad("plan: undrawn missing: every weight that has no part, with its place")] and []:
        extra(q, "undrawn", f"undrawn {q.get('item', '?')}")
        if q.get("line") not in L or not q.get("item") or not number(q.get("kg")) or not numbers(q.get("at"), 3): bad(f"undrawn {q.get('item', '?')}: needs line, item, kg and at: [x, y, z]")
    a = plan.get("axle")
    if not isinstance(a, dict) or not number(a.get("x")): bad("axle: needs x, the middle between the axles")
    return out


if __name__ == "__main__":
    bad = problems(load(sys.argv[1])); print("\n".join(bad) or "nothing missing"); sys.exit(bool(bad))
