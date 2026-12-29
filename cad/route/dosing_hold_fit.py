# SPDX-License-Identifier: GPL-3.0-or-later
"""Is the dosing machine held, and does its holder hit anything?      python cad/route/dosing_hold_fit.py

1. Chain: from the machine's frame to floor and wall every piece must touch the next one. A clash check cannot see a part that hangs in the air; this one can.
2. Overlaps with the machine, garden pipes, the sleeves in its base tubes, side wall 1, the room in front and the plan's blocks.
"""
import sys
from pathlib import Path
import yaml
sys.path.insert(0, str(Path(__file__).resolve().parent))
import spec  # noqa: E402
from build123d import Box, Pos  # noqa: E402
from models import dosing_hold as H, dosing_machine as M, garden_pipes as G  # noqa: E402
TOUCH = .8                                                                # mm: plastic strip of 0.5, skin of the wall 0.8
SKIP = {"dosing machine", "machine mount bars", "can for rejected batches"}      # blocks that stand for these very parts; the can is drawn by garden_pipes


def shared(a, b):
    r = a.intersect(b); r = [] if r is None else r if isinstance(r, (list, tuple)) else [r]; return sum(getattr(q, "volume", 0) for q in r)


def near(a, b, m=0.0): return all(getattr(a.min, k) < getattr(b.max, k) + m and getattr(b.min, k) < getattr(a.max, k) + m for k in "XYZ")
def put(parts): return [(q.number[5:-2], s, s.bounding_box()) for q in parts for a in q.at if a for s in [q.shape.moved(a)]]


def chain(A, start, floor=0.0, wall=0.0):
    """Which pieces hang together with the start pieces, and how many legs and shoes reach floor and wall by their screws."""
    todo = [i for i, q in enumerate(A) if q[0].startswith(start)]; seen = set(todo)
    while todo:
        i = todo.pop()
        for j, q in enumerate(A):
            if j not in seen and near(A[i][2], q[2], TOUCH) and A[i][1].distance_to(q[1]) <= TOUCH: seen.add(j); todo.append(j)
    return seen


def run(p):
    hold, machine, pipes = put(H.model(p).parts), put(M.model(p).parts), put(G.model(p).parts); bad = 0; frame = [q for q in machine if q[0].startswith(("GRW-DOS-3001", "GRW-DOS-3003"))]; pipe = [q for q in pipes if q[0] == "GRW-DOS-3532"]; valve = [q for q in pipes if q[0] in ("GRW-DOS-3551", "GRW-DOS-3553")]
    sleeve = [q for q in hold if q[0] == "GRW-DOS-2165"]; A = frame + valve + [q for q in hold if q[0] != "GRW-DOS-2165"]; shoes = [q for q in hold if q[0] == "GRW-DOS-2122"]; on = sleeve[0][1].distance_to(pipe[0][1]); gap = sleeve[0][1].distance_to(shoes[0][1]); print(f"sleeve on its pipe, {on:.2f} mm; {gap:.2f} mm over the shoe"); bad += on > .1 or gap < 1; seen = chain(A, "GRW-DOS-3001"); loose = sorted({q[0] for i, q in enumerate(A) if i not in seen and q[0] != "GRW-DOS-3003"}); print("chain from the machine's frame:", f"{len(seen)} of {len(A)} pieces hang together; loose: {loose or 'none'}"); bad += len(loose)
    got = [A[i][0] for i in seen]; w, f = got.count("GRW-DOS-2146"), got.count("GRW-DOS-2147"); print(f"screws reached: {w} of 8 into the wall, {f} of 8 into the floor"); bad += (w, f) != (8, 8)
    arms = [q for q in hold if q[0] == "GRW-DOS-2104"]; fr = [q for q in machine if q[0] == "GRW-DOS-3001"]; sits = sum(min(a[1].distance_to(b[1]) for b in fr) < .05 for a in arms); print(f"arms the machine sits on: {sits} of 4"); bad += sits != 4
    for w, B in (("MACHINE", machine), ("PIPES", pipes)):
        for a in hold:
            for b in B:
                if near(a[2], b[2]) and (v := shared(a[1], b[1])) > 1: print(f"{w}  {a[0]} / {b[0]}: {v:.0f} mm3"); bad += 1
    E, Y, z0 = H.ends(); m = H.D["machine"]; sleeves = [(f"sleeve {x}, {y}", s, s.bounding_box()) for x in (50.5, 94.5, 835.5, 879.5) for y in (12.5, 72.5, 487.5, 547.5) for s in [H.rod(14, z0 + 168, z0 + 208, (E[1][0] + 20 - x, Y(y)), "z")]]      # caster screws' sleeves, SOURCED: the machine's model file
    for a in hold:
        for b in sleeves:
            if near(a[2], b[2]) and (v := shared(a[1], b[1])) > .1: print(f"SLEEVE  {a[0]} / {b[0]}: {v:.1f} mm3"); bad += 1
    for q in yaml.safe_load((spec.HERE / "plans" / f"{H.D['plan']}.yaml").read_text(encoding="utf-8"))["blocks"]:
        if q["name"] in SKIP: continue
        for x in q["boxes"]:
            s = Pos(x[0], x[2], x[4]) * Box(x[1] - x[0], x[3] - x[2], x[5] - x[4], align=H.MIN); b = s.bounding_box()
            for a in hold:
                if near(a[2], b) and (v := shared(a[1], s)) > 1: print(f"PLAN  {a[0]} / {q['name']}: {v:.0f} mm3"); bad += 1
    print("RESULT", "PASS" if not bad else "FAIL", bad); return bad


if __name__ == "__main__": raise SystemExit(run(spec.load()) > 0)
