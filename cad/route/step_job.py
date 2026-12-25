# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Read the exported STEP file with a second program (build123d's own reader) and measure it. This shows what any other CAD program can find in the file."""
import json, re, sys
from pathlib import Path


def leaves(n, out, over=""):
    kids = list(getattr(n, "children", []) or [])
    if kids: [leaves(k, out, n.label) for k in kids]
    else: out.append((n, over))
    return out


def run(step, out):
    from build123d import GeomType, import_step
    text = Path(step).read_text(encoding="utf-8", errors="replace"); schema = re.search(r"FILE_SCHEMA\s*\(\((.*?)\)\)", text, re.S)[1].strip("' \r\n"); parts = []
    r = lambda v: [round(v.X, 6), round(v.Y, 6), round(v.Z, 6)]; uniq = lambda q: [list(t) for t in sorted(set(map(tuple, q)))]
    root = import_step(str(step)); mark = re.search(r"TH01 job ([0-9a-f]{16})", " ".join([root.label, *(c.label for c in root.children)]))
    for s, over in leaves(root, []):
        b = s.bounding_box(optimal=True); c = s.center() if len(s.solids()) != 1 else s.solids()[0].center(); E = s.edges(); shut = [e.is_closed for e in E]
        parts.append(dict(name=s.label, assembly=[over], volume=s.volume, cg=r(c), box=[*r(b.min), *r(b.max)], solids=len(s.solids()), closed=bool(s.is_valid and all(x.is_manifold for x in s.solids())),
                          corners=uniq(r(v) for e, k in zip(E, shut) if not k for v in e.vertices()), centers=uniq(r(e.arc_center) for e in E if e.geom_type == GeomType.CIRCLE)))
    Path(out).write_text(json.dumps(dict(tool="STEP read by build123d", schema=schema, job=mark[1] if mark else None, parts=parts), indent=1))


if __name__ == "__main__": run(*sys.argv[1:3])
