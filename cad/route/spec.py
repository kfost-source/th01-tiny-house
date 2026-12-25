# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""How a part is described, and the checks it must pass before any CAD program sees it.

A model file in cad/route/models holds  model(p, **options) -> Model,  where p is params/th01.yaml.
Shapes are build123d solids in the part's own axes; `at` holds one Location per copy, in house axes:
origin on the ground below the hitch ball, X to the rear, Y to the right, Z up, millimeters.
"""
import csv, dataclasses, hashlib, json, math, re, sys
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "params"))
from check_params import LABELS, load  # noqa: E402

STRUCTURE = yaml.safe_load((HERE / "structure.yaml").read_text(encoding="utf-8"))
FINISHES = yaml.safe_load((HERE / "finishes.yaml").read_text(encoding="utf-8"))
NUMBER = re.compile(r"^TH01-([A-Z]{3})-([A-Z]{3})-(\d{4})-([A-Z])$")
LEVELS = ("L1", "L2", "L3", "L4")
NOTICE = "TH-01 tiny house, draft. CONCEPT: do not build, live in or tow. No warranty. No Onshape copy exists yet. Bought parts are our own simplified drawings, not the makers' models; product names belong to their makers. License CERN-OHL-S 2.0. Source: https://github.com/kfost-source/th01-tiny-house"      # short form of NOTICE.md, goes into every model
CLASH = 1.0                                # mm3; less is touching faces and rounding
WORST = ("ASSUMED", "CALCULATED", "SIMULATED", "SOURCED", "MEASURED")      # weakest first


@dataclasses.dataclass
class Part:
    number: str
    description: str
    shape: object                      # build123d, exactly one solid
    finish: str
    at: list                           # one Location per copy; None = not there in the drawn state, for something only set up on arrival
    material: str = ""                 # key in params materials; mass = volume x density
    mass: float | None = None          # bought item or envelope: kg typed with its label instead
    mass_label: str = ""
    cg: tuple | None = None            # own axes; only with a typed mass, when the item is not balanced around its middle
    supplier: str = ""
    fidelity: str = "L2"
    maintenance: str = "none"
    points: dict = dataclasses.field(default_factory=dict)    # interface points in own axes; each must sit on a corner or a circle center
    states: dict = dataclasses.field(default_factory=dict)    # {"home": [Location or None per copy]}; None = not there; missing = as in `at`
    moves: dict = dataclasses.field(default_factory=dict)     # {"opening": ("travel", [[Location per copy], ...])}: steps between two states, everything else as in the named state; see swing()


@dataclasses.dataclass
class Model:
    name: str
    parts: list
    states: tuple = ("travel",)        # the first is the one that is drawn and exported
    allow: list = dataclasses.field(default_factory=list)     # planned overlaps: (number, number, how many pairs in the drawn state, least mm3, most mm3, reason)
    whole_house: bool = False          # True turns on the road limits and the full mass budget
    road: dict = dataclasses.field(default_factory=dict)       # whole house: kg per line from the plan, hitch share, ends of the trailer; house_weights.road
    materials: dict = dataclasses.field(default_factory=dict)  # test parts only: materials that params does not have yet


def corner(shape):
    """A real corner of the part for its interface point: the first one by x, y, z."""
    return min(tuple(round(c, 6) for c in v) for e in shape.edges() if e.geom_type.name == "LINE" for v in e.vertices())


def swing(start, point, axis, degrees, steps=12):
    """Places of a hinged part on its way from start: a turn about a line through point (house axes)."""
    from build123d import Axis, Pos, Rotation, Location
    out = []
    for k in range(1, steps + 1): out.append(Location(tuple(point)) * Location((0, 0, 0), tuple(axis), degrees * k / steps) * Location(tuple(-c for c in point)) * start)
    return out


def problems(m, p):
    """Everything wrong with the description, in words. Empty means it may be built."""
    out, seen = [], set(); mats = {**p["materials"], **m.materials}
    if m.whole_house and not {"lines", "hitch", "ends"} <= set(m.road): out.append("a whole house needs its weights, hitch share and ends, or length and weight cannot be checked")
    if m.whole_house and m.materials: out.append("the house may only use materials from params/th01.yaml")
    for q in m.parts:
        n = q.number; g = NUMBER.match(n); bad = lambda t: out.append(f"{n}: {t}")
        if not g: bad("is not TH01-<system>-<assembly>-<4 digits>-<revision>"); continue
        if g[1] not in STRUCTURE or g[2] not in STRUCTURE[g[1]]["assemblies"]: bad("unknown system or assembly, see structure.yaml")
        if n[:-2] in seen: bad("number used twice")
        seen.add(n[:-2])
        if m.whole_house and g[3][0] == "9": bad("9000 numbers are for test parts")
        if not q.description: bad("no description")
        if len(q.shape.solids()) != 1: bad(f"{len(q.shape.solids())} solids; a part is exactly one")
        elif not q.shape.is_valid or q.shape.volume <= 0: bad("broken solid")
        if bool(q.material) == (q.mass is not None): bad("needs either a material or a mass")
        if q.material and q.material not in mats: bad(f"material {q.material} is not in params")
        if q.mass is not None and (q.mass_label not in LABELS or not (math.isfinite(q.mass) and q.mass > 0)): bad("a typed mass needs a positive value and an evidence label")
        if q.cg is not None:
            b = q.shape.bounding_box(); lo, hi = (b.min.X, b.min.Y, b.min.Z), (b.max.X, b.max.Y, b.max.Z)
            if q.material: bad("a center of gravity may only be typed with a typed mass")
            elif len(q.cg) != 3 or not all(a <= c <= z for a, c, z in zip(lo, q.cg, hi)): bad("typed center of gravity is outside the part")
        if q.finish not in FINISHES: bad(f"unknown finish {q.finish}")
        elif q.material and FINISHES[q.finish]["material"] != q.material: bad(f"finish {q.finish} belongs to {FINISHES[q.finish]['material']}, not {q.material}")
        if q.fidelity not in LEVELS: bad(f"unknown fidelity {q.fidelity}")
        if not q.at or not any(x for a in (q.at, *q.states.values()) for x in a): bad("placed nowhere")
        if q.fidelity != "L1" and not q.points: bad("no interface point; only an L1 envelope may go without")
        for s, a in q.states.items():
            if s not in m.states or len(a) != len(q.at): bad(f"state {s} is unknown or does not list every copy")
            if s == m.states[0]: bad(f"state {s} is the drawn one; put it in `at`")
        for s, (base, steps) in q.moves.items():
            if base not in m.states or s in m.states or not steps or any(len(a) != len(q.at) for a in steps): bad(f"move {s}: unknown start state, a name that is also a state, or not every copy listed")
    for a, b, k, lo, hi, why in m.allow:
        if not (k >= 0 and CLASH < lo <= hi): out.append(f"allowed overlap {a} / {b}: needs a number of pairs and a least and most volume above {CLASH:g} mm3")
        if {a, b} - {q.number for q in m.parts}: out.append(f"allowed overlap {a} / {b}: no such part")
        if not why: out.append(f"allowed overlap {a} / {b}: no reason")
    return out


def matrix(loc):
    t = loc.wrapped.Transformation(); return [[t.Value(i, j) for j in range(1, 5)] for i in range(1, 4)]


def turn(m, v): return [sum(m[i][j] * v[j] for j in range(3)) for i in range(3)]


def write_job(m, p, out):
    """Hand the described parts to the CAD programs: exact shapes as BREP, everything else as one JSON file."""
    from build123d import export_brep
    bad = problems(m, p)
    if bad: raise SystemExit("REFUSED\n" + "\n".join(bad))
    out.mkdir(parents=True, exist_ok=True); mats = {**p["materials"], **m.materials}; parts = []
    for q in m.parts:
        f = out / f"{q.number}.brep"; s = q.shape.solids()[0]; export_brep(s, str(f)); c = s.center(); box = lambda x: (lambda b: [b.min.X, b.min.Y, b.min.Z, b.max.X, b.max.Y, b.max.Z])(x.bounding_box(optimal=True)); placed = [s.moved(a) if a else None for a in q.at]; mx = lambda a: matrix(a) if a else None; _, sy, asm, *_ = q.number.split("-")
        d = mats[q.material]["density"] if q.material else None
        at = [mx(a) for a in q.at]; off = [q.cg[i] - (c.X, c.Y, c.Z)[i] for i in range(3)] if q.cg else [0, 0, 0]
        parts.append(dict(number=q.number, brep=f.name, sha=hashlib.sha256(f.read_bytes()).hexdigest(), system=sy, assembly=asm, line=STRUCTURE[sy]["assemblies"][asm]["line"],
                          density=d["value"] if d else None, mass=q.mass, source_volume=s.volume, at=at, cg_offset=[turn(a, off) if a else None for a in at], source=[dict(cg=list(x.center()), box=box(x)) if x else None for x in placed], points={k: list(v) for k, v in q.points.items()},
                          states={k: [mx(x) for x in v] for k, v in q.states.items()}, moves={k: [b, [[mx(x) for x in v] for v in st]] for k, (b, st) in q.moves.items()}, look=FINISHES[q.finish],
                          props=dict(PartNumber=q.number, Revision=q.number[-1], Description=q.description, MaterialID=q.material or "bought", MassLabel=(min((d["label"], "CALCULATED"), key=WORST.index) if d else q.mass_label),
                                     Supplier=q.supplier or "none", Fidelity=q.fidelity, FinishID=q.finish, Maintenance=q.maintenance, TypedCG=" ".join(f"{c:g}" for c in q.cg) if q.cg else "none")))
    job = dict(model=m.name, revision=p["meta"]["revision"], whole_house=m.whole_house, states=list(m.states), allow=[list(a) for a in m.allow], parts=parts,
               structure={s: dict(name=x["name"], assemblies={a: y["name"] for a, y in x["assemblies"].items()}) for s, x in STRUCTURE.items()})
    job["notice"] = NOTICE
    if m.road: job["road"] = m.road
    job["id"] = hashlib.sha256(json.dumps(job, sort_keys=True).encode()).hexdigest()[:16]      # travels inside every output, so an old file is found out
    (out / "job.json").write_text(json.dumps(job, indent=1), encoding="utf-8", newline="\n"); return job


def names(job):
    """(copy name, part, copy index). The first copy carries the bare part number, the next ones #2, #3."""
    return [(q["number"] + (f"#{i + 1}" if i else ""), q, i) for q in job["parts"] for i in range(len(q["at"])) if q["at"][i]]


def parts_list(job):
    """The released list of parts: what must be in every model. Kept in Git, so a part cannot disappear unnoticed."""
    return [[q["number"], q["props"]["Description"], str(len(q["at"])), f"{q['mass'] if q['mass'] is not None else q['source_volume'] * 1e-9 * q['density']:.4f}", q["props"]["MassLabel"], q["props"]["MaterialID"], q["props"]["TypedCG"], q["props"]["Fidelity"], q["props"]["Supplier"], q["line"]] for q in sorted(job["parts"], key=lambda q: q["number"])]


HEAD = ["number", "description", "copies", "kg each", "mass label", "material", "typed cg", "fidelity", "supplier", "budget line"]


def list_differences(job, f):
    if not f.exists(): return [f"no released parts list {f.name}; look at the parts, then run once with --accept-list"]
    with open(f, encoding="utf-8", newline="") as h: old = {r[0]: r for r in list(csv.reader(h))[1:]}
    new = {r[0]: r for r in parts_list(job)}
    return [f"{n}: " + ("not in the model any more" if n not in new else "not in the released list" if n not in old else "changed " + ", ".join(f"{h} {a} -> {b}" for h, a, b in zip(HEAD, old[n], new[n]) if a != b)) for n in sorted(set(old) | set(new)) if old.get(n) != new.get(n)]


def save_list(job, f):
    f.parent.mkdir(parents=True, exist_ok=True)
    with open(f, "w", encoding="utf-8", newline="") as h: w = csv.writer(h, lineterminator="\n"); w.writerow(HEAD); w.writerows(parts_list(job))
