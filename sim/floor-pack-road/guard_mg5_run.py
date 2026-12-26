# SPDX-License-Identifier: GPL-3.0-or-later
"""Runs for version 5 of the guard: a 30 mm stone against the 3 mm top sheet, each case with three meshes, judged by a measure that stays the same for every mesh. CalculiX, plastic, large movements. TO BE RUN on the project's computer; mesh, loads and the averaging are checked on made-up results (2026-12-26).
  python sim/floor-pack-road/guard_mg5_run.py           up to 17 runs, writes rerun/guard_mg5.txt; stops after the slot's edge if 3 mm fails there
  python sim/floor-pack-road/guard_mg5_run.py 4         only if 3 mm fails: the stone with a 4 mm top sheet, nine runs, writes rerun/guard_mg5-4.txt
  python sim/floor-pack-road/guard_mg5_run.py light     only if 3 mm passes: runners of 2 mm, saves 3.3 kg; a stone on a runner, three runs, and three jacks, writes rerun/guard_mg5-light.txt
  python sim/floor-pack-road/guard_mg5_run.py write     only the first input files of the 17, to rerun/guard_mg5/
The coarse runs go first, two at a time; the finer ones follow singly on all cores and start from the loads at the rear that the coarse one found.
A place PASSES when every run of it passes, all three meshes stand the 40 kN asked and the two finest agree within 10%. A place whose two finest differ more is OPEN, whatever they stand.
Strain: the solver's plastic strain, averaged over a square of 2.5 x 2.5 mm in the plane of the sheet, for its upper and lower half apart; limit 12%. The square slides over the sheet in steps of 0.5 mm, the same places for every mesh; at a slot's edge it counts only steel and needs at least half of its area full. The largest single value ("peak") is printed beside it and decides only for the jacks, whose cells are coarse. The load at 8% is printed as a stricter mark."""
import os, re, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import guard_mg3_run as R  # noqa: E402
from guard import HERE, solver  # noqa: E402
from guard_mg import HIGH  # noqa: E402
from guard_mg3 import START, V3  # noqa: E402
from guard_mg5 import LENGTH, LIMIT, V5, V5_4, V5_LIGHT, WATCH  # noqa: E402
from guard_mg_run import BREAK, read  # noqa: E402

assert BREAK == LIMIT
MESH = {"cells 2.4": (2.4, 1, 2), "cells 1.7": (1.7, 2, 4), "cells 1.2": (1.2, 3, 6)}          # widest cell in the plane round the push, mm; least number of cells between two edges, so that the strip of 2 mm between stone and runner gets 1, 2 and 3; layers through the sheet under the stone. None may be wider than LENGTH, else the strain is thinned out over the cell
assert max(q[0] for q in MESH.values()) <= LENGTH
ROUND, AGREE, TOP = 60., .10, 50.          # TOP: kN the stones are pushed on to; the strain is read this far round the push, mm; most difference between the two finest meshes


def places(w):
    """Middle of the stone: at a slot's edge, over a slot, between two slots, on a runner; as in guard_mg3_run.py."""
    y = [463 + (i - (w["n"] - 1) / 2) * w["pitch"] for i in range(w["n"])]; g = (y[2] + y[3]) / 2; sx, _, every = w["slot"]; edge = START + 6 * every + sx
    return {"stone 30 mm at a slot's edge": (edge, g), "stone 30 mm over a slot": (edge - sx / 2, g), "stone 30 mm between two slots": (START + 6 * every + (sx + every) / 2, g), "stone 30 mm on a runner": (352., y[2])}


def group(w, names):
    return {f"{n}, {m}": ((*places(w)[n], 30, TOP, 0, (), False, True), 40, (size, k, 2, lay) if n.endswith("runner") else (size, k, lay, 2), (0., 0., 0., 0.)) for n in names for m, (size, k, lay) in MESH.items()}


JACKS = {"jack right before an inner strip": ((660, 376, 50, 45, 0, (), False, True), 45, False, (0., 0., 0., 0.)), "jack at the free side": ((352, 63, 50, 45, 0, (), False, True), 31, False, (0., 0., 0., 0.))}
P = list(places(V5)); R.MORE.update({"top 3 mm": (V5, group(V5, P) | JACKS), "top 2.5 mm": (V3, group(V3, P[:1])), "top 4 mm": (V5_4, group(V5_4, P[:3])), "runners 2 mm": (V5_LIGHT, group(V5_LIGHT, P[3:]) | JACKS | {"jack at the worst place, sleeve 1 lost": ((390, 159, 50, 45, 0, (1,), False, True), 45, False, (0., 0., 0., 0.))})}); FIRST = ("top 3 mm", "top 2.5 mm")          # 2.5 once more: does the new measure find version 4 too weak as well?


def near(m, x, y):
    """Boxes of the elements round the push: {number: (x, y, z from and to)}."""
    out = {}
    for n, e in enumerate(m["elements"], 1):
        a, b = m["at"][e[0]], m["at"][e[6]]
        if abs(a[0] + b[0] - 2 * x) < 2 * ROUND and abs(a[1] + b[1] - 2 * y) < 2 * ROUND: out[n] = (a[0], b[0], a[1], b[1], a[2], b[2])
    return out


def averager(boxes, w, length=LENGTH, step=.5):
    """Function: mean strain of every element (dict) to the largest mean over a square of `length`, and where: x, y, sheet."""
    t, c = w["t"], w.get("top", w["t"]); n = np.array(list(boxes)); B = np.array([boxes[q] for q in n]); parts = []
    for name, lo, hi in (("runner's foot, lower half", 0, t / 2), ("runner's foot, upper half", t / 2, t), ("top sheet, lower half", HIGH - c, HIGH - c / 2), ("top sheet, upper half", HIGH - c / 2, HIGH)):
        i = np.nonzero((B[:, 4] > lo - 1e-6) & (B[:, 5] < hi + 1e-6))[0]
        if not len(i): continue
        X, Y = np.unique(np.round(B[i, 0:2], 4)), np.unique(np.round(B[i, 2:4], 4)); at = np.searchsorted(X, np.round(B[i, 0], 4) - 1e-6), np.searchsorted(Y, np.round(B[i, 2], 4) - 1e-6); high = B[i, 5] - B[i, 4]
        gx, gy = (step * np.arange(np.ceil((v[0] + length / 2) / step), np.floor((v[-1] - length / 2) / step) + 1) for v in (X, Y)); over = lambda g, v: np.clip(np.minimum(v[1:], g[:, None] + length / 2) - np.maximum(v[:-1], g[:, None] - length / 2), 0, None)
        ox, oy = over(gx, X), over(gy, Y); steel = np.zeros((len(X) - 1, len(Y) - 1)); np.add.at(steel, at, high); S = ox @ steel @ oy.T; parts.append((name, i, at, high, gx, gy, ox, oy, S, S > .5 * length ** 2 * (hi - lo)))
    def mean(strain):
        v = np.array([strain[q] for q in n]); best = (-1., 0., 0., "")
        for name, i, at, high, gx, gy, ox, oy, S, ok in parts:
            V = np.zeros((ox.shape[1], oy.shape[1])); np.add.at(V, at, high * v[i]); A = np.where(ok, ox @ V @ oy.T / np.where(ok, S, 1.), -1.); j, k = np.unravel_index(A.argmax(), A.shape); best = max(best, (float(A[j, k]), float(gx[j]), float(gy[k]), name))
        return best
    return mean


def strains(text):
    """{time: {element: mean of its points}} of the solver's plastic strain."""
    out = {}
    for tm, body in re.findall(r"\n\s*equivalent plastic strain[^\n]*time\s+([\dE+.\-]+)\s*\n(.*?)(?=\n\s*(?:displacements|equivalent|total force|stresses)|\Z)", text, re.S):
        r = np.array([l.split() for l in body.splitlines() if re.match(r"\s*\d+\s+\d+\s+[-\d]", l)], float); e, at = np.unique(r[:, 0].astype(int), return_inverse=True); out[float(tm)] = dict(zip(e.tolist(), (np.bincount(at, r[:, 2]) / np.bincount(at)).tolist()))
    return out


def build(sheet, case, shoes, feet):
    """As guard_mg3_run.build, with the strain printed only round the push."""
    text, m, sup, up = R.build(sheet, case, shoes, feet); c = R.cases(sheet)[case][0]; m["near"] = near(m, *c[:2]); assert text.count("\n*BOUNDARY\n") == 1 and text.count("*EL PRINT,ELSET=E,") == 1
    return text.replace("\n*BOUNDARY\n", "\n*ELSET,ELSET=NEAR\n" + "\n".join(f"{q}," for q in m["near"]) + "\n*BOUNDARY\n").replace("*EL PRINT,ELSET=E,", "*EL PRINT,ELSET=NEAR,"), m, sup, up


def reaches(H, kN, limit):
    """kN at which the strain passes the limit, on a straight line between two steps; None: beyond the last step."""
    tm, e = [0.] + list(H), [0.] + [H[t]["strain"] for t in H]; i = next((i for i, v in enumerate(e) if v > limit), None); return None if i is None else kN * (tm[i - 1] + (tm[i] - tm[i - 1]) * (limit - e[i - 1]) / (e[i] - e[i - 1]))


def run(sheet, case, solve=None, first=None, threads=1):
    """The line for the file and what a place needs: kN at the limit or the last kN, whether it held to there, whether the line passes, loads at the rear. first: loads at the rear to start from."""
    solve = solve or (lambda text: R.solve(text, threads)); shoes, feet, S = R.start(sheet, case); shoes, feet = first or (shoes, feet); c, need, fine, short = R.cases(sheet)[case]
    for turn in range(R.TURNS):
        text, m, sup, up = build(sheet, case, shoes, feet); assert text.count("\n.1,1.,1e-5,.04\n") == (c[2] == 30); out = solve(text.replace("\n.1,1.,1e-5,.04\n", "\n.1,1.,1e-5,.05\n")); H = read(out, m["at"], m["hold"], [s[4] for s in sup]); whole = list(H)[-1] > .999; new = R.anew(R.moved(out, m), shoes, feet, up, short, S); shoes, feet = new[:2]
        if new[4] <= R.NEAR or not whole: break
    peak, tail = max(q["strain"] for q in H.values()), ""
    if fine:
        mean, E = averager(m["near"], R.guard_of(sheet)), strains(out); assert set(E) == set(H); where = {t: mean(E[t]) for t in H}; last = where[list(H)[-1]]
        for t in H: H[t]["strain"] = where[t][0]
        mark = reaches(H, c[3], WATCH); tail = f"; strain is the mean over {LENGTH:g} mm, passes {100 * WATCH:.0f}% at {f'{mark:.1f} kN' if mark else 'more than was pushed'}; hardest at x {last[1] - c[0]:+.1f}, y {last[2] - c[1]:+.1f} from the push, {last[3]}"
    torn = reaches(H, c[3], LIMIT); line = R.verdict(sheet, case, H, *new[:4], new[4] if whole else 0.) + f" after {turn + 1} runs{tail}; peak at the end {100 * peak:.1f}%"
    return line, dict(kN=torn or list(H)[-1] * c[3], held=torn is None, whole=whole, good=": PASS" in line, rear=(shoes, feet) if whole else None)


def judge(place, need, got):
    """One line for a place from its three meshes, coarse to fine: what run() gave for each, None without a result."""
    show = ", ".join("no answer" if q is None else f"over {q['kN']:.0f}" if q["held"] else f"{q['kN']:.1f}" for q in got)
    ended = lambda q: q is not None and not (q["held"] and (q["kN"] < need - .01 or not q.get("whole", True)))      # a run that broke off untorn has said nothing
    if any(ended(q) and (not q["good"] or q["kN"] < need) for q in got): word = "FAIL, at least one of its runs fails"
    elif not all(map(ended, got)): word = "NO RESULT"
    elif got[1]["held"] != got[2]["held"]: word = "OPEN, only one of the two finest held to the end"
    else:
        a, b = got[1]["kN"], got[2]["kN"]; off = abs(a - b) / a
        word = f"OPEN, the two finest differ by {100 * off:.0f}%, {100 * AGREE:.0f} allowed" if off > AGREE else f"OPEN, it still falls with each finer mesh, one more like this gives {2 * b - a:.1f}" if 2 * b - a < need else "PASS"
    return f"PLACE {place}: {word}; mean strain passes {100 * LIMIT:.0f}% at {show} kN from coarse to fine, {need} asked"


if __name__ == "__main__":
    word = sys.argv[1] if len(sys.argv) > 1 else ""
    if word not in ("", "4", "light", "write"): raise SystemExit("use 4, light, write or nothing")
    sheets = {"4": ("top 4 mm",), "light": ("runners 2 mm",)}.get(word, FIRST); jobs = [(s, c) for s in sheets for c in R.cases(s)]; out = HERE / "rerun"; out.mkdir(exist_ok=True)
    if word == "write":
        (out / "guard_mg5").mkdir(exist_ok=True)
        for i, (s, c) in enumerate(jobs, 1): (out / "guard_mg5" / f"{i:02d}.inp").write_text(build(s, c, *R.start(s, c)[:2])[0], encoding="ascii"); print(f"{i:02d}.inp  {s}, {c}")
        raise SystemExit
    solver(); name = out / f"guard_mg5{'-' + word if word else ''}.txt"; name.write_text(""); got = {}
    def tell(r):
        with name.open("a", encoding="utf-8") as f: f.write(r + "\n")
        print(r, flush=True)
    def safe(q, **how):
        try: r, got[q] = run(*q, **how)
        except Exception as e: r, got[q] = f"{q[0]}, {q[1]}: NO RESULT, {str(e)[-300:]!r}", None
        tell(r)
    fine = [(s, p) for s in sheets for p in P if (s, f"{p}, {list(MESH)[0]}") in jobs]; small = [q for q in jobs if not q[1].endswith(tuple(list(MESH)[1:]))]
    with ThreadPoolExecutor(2) as ex: list(ex.map(safe, small))
    for s, p in fine:
        names = [(s, f"{p}, {m}") for m in MESH]
        for a, b in zip(names, names[1:]): safe(b, first=(got[a] or {}).get("rear"), threads=os.cpu_count() or 1)
        r = judge(f"{s}, {p}", 40, [got[q] for q in names]); tell(r)
        if (s, p) == fine[0] and "FAIL" in r: tell(f"STOPPED: {s} fails at the first place, the other places are left out"); break
