# SPDX-License-Identifier: GPL-3.0-or-later
"""Do the license lines in programs match the table in LICENSES/README.md (DEC-051)? With --fix, wrong lines are corrected.

Programs are GPL. Programs that draw parts, and every helper of ours that they load, are under either license, never under the hardware license alone.
"""
import ast, re, subprocess, sys
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOFT, EITHER = "GPL-3.0-or-later", "CERN-OHL-S-2.0 OR GPL-3.0-or-later"
# Programs that draw parts, plans one builds from, or carry the parts from one CAD program to the next. Their helpers are found by themselves.
DRAWS = ("cad/route/models/", "cad/route/build.py", "cad/route/freecad_job.py", "cad/route/step_job.py", "cad/route/blender_job.py", "cad/route/onshape.py", "cad/truck/build_truck.py", "cad/truck/light.py",
         "chassis/chassis_model.py", "chassis/draw.py", "climate/sleeves/sleeves.py", "electronics/power/one_line.py", "interior/check.py", "interior/render.py",
         "layout/model.py", "layout/check_layout.py", "sim/gooseneck/draw.py", "sim/roof/roof_plan.py", "sim/shell-joints/step.py", "water/check_system.py")
CODE = (".py", ".cpp", ".h", ".c", ".ino")
WAITS = {"cad/route/freecad_job.py"}   # the CAD work changes this line itself
TAG = re.compile(r"SPDX-License-Identifier:[ \t]*([^\r\n]*?)[ \t]*(?:-->|\*/)?[ \t]*$", re.M)


@lru_cache
def programs():
    """Programs in the repository, new ones that are not yet added included."""
    r = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"], cwd=ROOT, capture_output=True, text=True, check=True)
    return tuple(sorted({n for n in r.stdout.split("\0") if n.endswith(CODE) and (ROOT / n).is_file()}))


def loads(name):
    """Our own files that a Python program loads. Same folder first, then folders whose name stands in the program."""
    if not name.endswith(".py"): return set()
    text = (ROOT / name).read_text(encoding="utf-8"); mods = set(); out = set()
    for x in ast.walk(ast.parse(text)):
        if isinstance(x, ast.Import): mods |= {a.name.split(".")[0] for a in x.names}
        elif isinstance(x, ast.ImportFrom) and x.module: mods.add(x.module.split(".")[0])
    here = Path(name).parent
    for m in mods:
        same = [p for p in programs() if Path(p) == here / f"{m}.py"]
        out |= set(same or [p for p in programs() if Path(p).name == f"{m}.py" and Path(p).parent.name in text])
    return out


@lru_cache
def drawing():
    todo, done = [p for p in programs() if p.startswith(DRAWS)], set()
    while todo:
        p = todo.pop()
        if p not in done: done.add(p); todo += loads(p)
    return frozenset(done)


def wanted(name): return EITHER if name in drawing() else SOFT


def line_of(text): return TAG.search("\n".join(text.splitlines()[:40]))


def wrong():
    """(file, license found or None, license wanted) for each program whose line does not match."""
    out = []
    for n in programs():
        m = line_of((ROOT / n).read_text(encoding="utf-8"))
        if n not in WAITS and (m and m[1]) != wanted(n): out.append((n, m and m[1], wanted(n)))
    return out


def fixed(text, want, mark="#"):
    m = line_of(text)
    if m: return text[:m.start(1)] + want + text[m.end(1):]
    first = re.match(r"(?:#!.*\n)?(?:#.*coding[:=].*\n)?", text)[0]
    return f"{first}{mark} SPDX-License-Identifier: {want}\n{text[len(first):]}"


if __name__ == "__main__":
    bad = wrong()
    for n, has, want in bad:
        print(f"{n}: {has or 'no line'}, wanted {want}")
        if "--fix" in sys.argv:
            (ROOT / n).write_text(fixed((ROOT / n).read_text(encoding="utf-8"), want, "#" if n.endswith(".py") else "//"), encoding="utf-8", newline="\n")
    left = wrong()
    print("license lines:", f"{len(left)} wrong; run python tools/license_check.py --fix" if left else f"all match, {len(bad)} corrected")
    sys.exit(bool(left))
