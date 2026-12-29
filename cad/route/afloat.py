# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Finds what hangs in the air. The clash check sees only parts that run into each other; this one sees parts that touch nothing.

TH01_PLAN=<plan file> python cad/route/afloat.py house_detail [--gap 1.0] [--out FILE.csv]

In every state all parts nearer to each other than the gap count as joined. The largest joined group is the house; every other group is an island and is listed with the nearest thing beside it and the air between them.
A joined group proves contact on the drawing only. Whether the joint holds is for the strength sums.
Known islands, each with its reason, stand in afloat.yaml. An entry that fits nothing any more fails too, so that the list stays short.
"""
import argparse, collections, csv, importlib, math, sys, time
from pathlib import Path
import yaml
import spec
KNOWN = spec.HERE / "afloat.yaml"


def say(words): print(time.strftime("%H:%M:%S"), words, file=sys.stderr, flush=True)


def limits(s):
    """Box of a solid or a face, quick and never too small: the exact one costs minutes over a whole house."""
    from build123d.geometry import Bnd_Box, BRepBndLib
    b = Bnd_Box(); BRepBndLib.Add_s(s.wrapped, b, False); return b.GetXMin(), b.GetYMin(), b.GetZMin(), b.GetXMax(), b.GetYMax(), b.GetZMax()


def placed(m, state):
    """[(number, copy, words, solid, box)] of everything that is there in this state."""
    out = []
    for q in m.parts:
        for i, a in enumerate(q.at if state == m.states[0] else q.states.get(state, q.at)):
            if a is None: continue
            s = q.shape.moved(a); out.append([q.number, i, q.description, s, limits(s)])
    return out


def apart(a, b):
    """Air between two boxes, 0 when they meet."""
    return math.sqrt(sum(max(a[k] - b[k + 3], b[k] - a[k + 3], 0) ** 2 for k in range(3)))


REACH = 400                            # farther off than this nothing is named as the nearest thing


def close(L, gap):
    """Pairs whose boxes are nearer than the gap, nearest middles first; found by a sweep along x."""
    order = sorted(range(len(L)), key=lambda i: L[i][4][0]); live, out = [], []
    for i in order:
        a = L[i][4]; live = [j for j in live if L[j][4][3] >= a[0] - gap]; out += [(i, j) for j in live if apart(a, L[j][4]) <= gap]; live.append(i)
    size = lambda b: sum((b[k + 3] - b[k]) ** 2 for k in range(3)); return sorted(out, key=lambda p: size(L[p[0]][4]) + size(L[p[1]][4]))


def faces(q):
    """Every face of a placed part with its box, kept for the next question."""
    if len(q) < 6: q.append([(f, limits(f)) for f in q[3].faces()])
    return q[5]


def near_faces(q, box, lim): return sum(apart(box, b) <= lim for _, b in faces(q))


def gap_between(p, q, enough):
    """Air between two placed parts, measured face by face, nearest boxes first; stops as soon as it is no more than `enough`. Only faces near the other part's box are measured, which makes the whole house possible."""
    best = math.inf; near = lambda own, box: sorted(((apart(b, box), i, f, b) for i, (f, b) in enumerate(faces(own))), key=lambda v: v[:2])
    lim = max(enough, apart(p[4], q[4])) + (0 if enough > 0 else REACH); A, B = near(p, q[4]), near(q, p[4]); pairs = sorted(((apart(a[3], b[3]), a[1], b[1], a[2], b[2]) for a in A if a[0] <= lim for b in B if b[0] <= lim), key=lambda v: v[:3])
    for d, _, _, f, g in pairs:
        if d >= best or (best is math.inf and d > REACH): break
        best = min(best, f.distance_to(g))
        if best <= enough: break
    return best


def islands(L, gap, seen=None):
    """Groups of joined parts, the largest first; each a list of places in L."""
    top = list(range(len(L))); seen = {} if seen is None else seen; key = lambda q: (q[0], tuple(round(v, 2) for v in q[4]))      # what stands the same in both states is measured once

    def joined(i, j):
        k = (key(L[i]), key(L[j]))
        if k not in seen: seen[k] = seen[k[::-1]] = gap_between(L[i], L[j], gap) <= gap
        return seen[k]

    def root(i):
        while top[i] != i: top[i] = top[top[i]]; i = top[i]
        return i
    pairs = close(L, gap); cost = lambda p: near_faces(L[p[0]], L[p[1]][4], gap) * near_faces(L[p[1]], L[p[0]][4], gap); said = time.time()
    for n, (i, j) in enumerate(sorted(pairs, key=lambda p: (cost(p), p))):      # quick questions first: most of the slow ones are answered by then
        if time.time() - said > 30: said = time.time(); say(f"   {n} of {len(pairs)} close pairs")
        a, b = root(i), root(j)
        if a != b and joined(i, j): top[a] = b      # already joined some other way: no need to measure
    G = collections.defaultdict(list)
    for i in range(len(L)): G[root(i)].append(i)
    return sorted(G.values(), key=lambda g: (-len(g), g[0]))


def nearest(L, group, reach=REACH):
    """What stands nearest to an island, and how far off."""
    own = set(group); best = (math.inf, None)
    for lim in (30, reach):
        pairs = sorted((apart(L[i][4], L[j][4]), i, j) for i in group for j in range(len(L)) if j not in own and apart(L[i][4], L[j][4]) <= lim)
        for d, i, j in pairs[:60]:             # the nearest boxes are enough to name a neighbor
            if d >= best[0]: break
            if (v := gap_between(L[i], L[j], 0)) < best[0]: best = (v, j)
        if best[0] <= lim: break
    return best


def find(m, gap=1.0):
    """[(state, numbers of the island, words, air, nearest part)] over all states."""
    out, seen = [], {}
    for state in m.states:
        L = placed(m, state); say(f"{state}: {len(L)} parts placed")
        for g in islands(L, gap, seen)[1:]:
            d, j = nearest(L, g); g = sorted(g, key=lambda i: -L[i][3].volume); out.append((state, [f"{L[i][0]}#{L[i][1] + 1}" for i in g], L[g[0]][2], d, "nothing near" if j is None else f"{L[j][0]} {L[j][2]}", L[g[0]][4]))
    return out


def judge(found, known):
    """(islands without a reason, reasons that fit nothing). An island is known when every part of it is named in one entry, by the start of its number."""
    fits = lambda n, k: any(n[5:].startswith(w) for w in k["parts"]); used, new = set(), []
    for f in found:
        hit = [i for i, k in enumerate(known) if f[0] in k.get("states", ("travel", "home")) and all(fits(n, k) for n in f[1])]
        used.update(hit)
        if not hit: new.append(f)
    return new, [k for i, k in enumerate(known) if i not in used]


def main():
    a = argparse.ArgumentParser(); a.add_argument("model"); a.add_argument("--gap", type=float, default=1.0); a.add_argument("--out"); o = a.parse_args(); m = importlib.import_module(f"models.{o.model}").model(spec.load()); found = find(m, o.gap); known = yaml.safe_load(KNOWN.read_text(encoding="utf-8"))["known"] if KNOWN.exists() else []; new, old = judge(found, known)
    rows = [(s, len(n), n[0], w, "" if math.isinf(d) else round(d, 1), near, " ".join(str(round(v)) for v in box), " ".join(n)) for s, n, w, d, near, box in found]
    if o.out:
        with open(o.out, "w", newline="", encoding="utf-8") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(["state", "parts", "first", "what", "air_mm", "nearest", "box", "all"]); w.writerows(rows)
    for s, n, w, d, near, box in new: print(f"HANGS {s}: {n[0]} {w[:60]}, {len(n)} parts, {'nothing within 400' if math.isinf(d) else f'{d:.1f} mm of air to'} {near[:70]}  at {[round(v) for v in box]}")
    for k in old: print(f"OUT OF DATE in afloat.yaml, hangs no more: {k['parts']}")
    print(f"afloat {'FAIL' if new or old else 'PASS'}   {len(found)} islands at a gap of {o.gap:g} mm, {len(found) - len(new)} with a reason, {len(new)} without, {len(old)} reasons out of date"); return 1 if new or old else 0


if __name__ == "__main__": sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.exit(main())
