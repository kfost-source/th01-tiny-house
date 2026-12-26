# SPDX-License-Identifier: GPL-3.0-or-later
"""Runs for version 5 of the guard: a 30 mm stone against the 3 mm top sheet, each case with three meshes, judged by a measure that stays the same for every mesh. CalculiX, plastic, large movements. TO BE RUN on the project's computer; mesh, loads and the averaging are checked on made-up results (2026-12-26).
  python sim/floor-pack-road/guard_mg5_run.py           the 17 runs, the light ones two at a time, the finer ones singly, writes rerun/guard_mg5.txt
  python sim/floor-pack-road/guard_mg5_run.py 4         only if 3 mm fails: the stone with a 4 mm top sheet, nine runs, writes rerun/guard_mg5-4.txt
  python sim/floor-pack-road/guard_mg5_run.py write     only the first input files of the 17, to rerun/guard_mg5/
A place PASSES when all three meshes stand the 40 kN asked and the two finest agree within 10%. A place whose two finest differ more is OPEN, whatever they stand.
Strain: the solver's plastic strain, averaged over a square of 2.5 x 2.5 mm in the plane of the sheet, for its upper and lower half apart; limit 12%. The square slides over the sheet in steps of 0.5 mm, the same places for every mesh; at a slot's edge it counts only steel and needs at least half of its area full. The largest single value ("peak") is printed beside it and decides nothing."""
import re, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import guard_mg3_run as R  # noqa: E402
from guard import HERE, solver  # noqa: E402
from guard_mg import HIGH  # noqa: E402
from guard_mg3 import START, V3  # noqa: E402
from guard_mg5 import LENGTH, LIMIT, V5, V5_4  # noqa: E402
from guard_mg_run import BREAK, read  # noqa: E402

assert BREAK == LIMIT
MESH = {"cells 2.4": (2.4, 2), "cells 1.7": (1.7, 4), "cells 1.2": (1.2, 4)}          # widest cell in the plane round the push, mm, layers through the sheet under the stone. None may be wider than LENGTH, else the strain is thinned out over the cell
assert max(q for q, _ in MESH.values()) <= LENGTH
ROUND, AGREE = 60., .10          # the strain is read this far round the push, mm; most difference between the two finest meshes


def places(w):
    """Middle of the stone: at a slot's edge, over a slot, between two slots, on a runner; as in guard_mg3_run.py."""
    y = [463 + (i - (w["n"] - 1) / 2) * w["pitch"] for i in range(w["n"])]; g = (y[2] + y[3]) / 2; sx, _, every = w["slot"]; edge = START + 6 * every + sx
    return {"stone 30 mm at a slot's edge": (edge, g), "stone 30 mm over a slot": (edge - sx / 2, g), "stone 30 mm between two slots": (START + 6 * every + (sx + every) / 2, g), "stone 30 mm on a runner": (352., y[2])}


def group(w, names):
    return {f"{n}, {m}": ((*places(w)[n], 30, 60, 0, (), False, True), 40, (size, 2, n_) if n.endswith("runner") else (size, n_, 2), (0., 0., 0., 0.)) for n in names for m, (size, n_) in MESH.items()}


JACKS = {"jack right before an inner strip": ((660, 376, 50, 45, 0, (), False, True), 45, False, (0., 0., 0., 0.)), "jack at the free side": ((352, 63, 50, 45, 0, (), False, True), 31, False, (0., 0., 0., 0.))}
P = list(places(V5)); R.MORE.update({"top 3 mm": (V5, group(V5, P) | JACKS), "top 2.5 mm": (V3, group(V3, P[:1])), "top 4 mm": (V5_4, group(V5_4, P[:3]))}); FIRST = ("top 3 mm", "top 2.5 mm")          # 2.5 once more: does the new measure find version 4 too weak as well?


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


def run(sheet, case, solve=None):
    """The line for the file and the kN at which the mean strain passes the limit (None: beyond the end of the run; 0: no full answer)."""
    solve = solve or R.solve; shoes, feet, S = R.start(sheet, case); c, need, _, short = R.cases(sheet)[case]
    for turn in range(R.TURNS):
        text, m, sup, up = build(sheet, case, shoes, feet); out = solve(text); H = read(out, m["at"], m["hold"], [s[4] for s in sup]); whole = list(H)[-1] > .999; new = R.anew(R.moved(out, m), shoes, feet, up, short, S); shoes, feet = new[:2]
        if new[4] <= R.NEAR or not whole: break
    mean, E = averager(m["near"], R.guard_of(sheet)), strains(out); assert set(E) == set(H); peak = max(q["strain"] for q in H.values()); where = {t: mean(E[t]) for t in H}
    for t in H: H[t]["strain"] = where[t][0]
    torn = R.tear(H, c[3]); last = where[list(H)[-1]]; line = R.verdict(sheet, case, H, *new[:4], new[4] if whole else 0.)
    return line + f" after {turn + 1} runs; strain is the mean over {LENGTH:g} mm, hardest at x {last[1] - c[0]:+.1f}, y {last[2] - c[1]:+.1f} from the push, {last[3]}; peak at the end {100 * peak:.1f}%", torn[0] if torn else None if whole else 0.


def judge(place, need, kN):
    """One line for a place from its three meshes, coarse to fine: kN each."""
    show = ", ".join("no answer" if v == 0. else "over 60" if v is None else f"{v:.1f}" for v in kN); v = [60. if q is None else q for q in kN]; off = abs(v[2] - v[1]) / max(v[1], 1e-9)
    word = "NO RESULT" if 0. in kN else f"FAIL, tears under the {need} asked" if min(v) < need else f"OPEN, the two finest differ by {100 * off:.0f}%, {100 * AGREE:.0f} allowed" if off > AGREE else "PASS"
    return f"PLACE {place}: {word}; mean strain passes {100 * LIMIT:.0f}% at {show} kN from coarse to fine, {need} asked"


if __name__ == "__main__":
    word = sys.argv[1] if len(sys.argv) > 1 else ""
    if word not in ("", "4", "write"): raise SystemExit("use 4, write or nothing")
    jobs = [(s, c) for s in (("top 4 mm",) if word == "4" else FIRST) for c in R.cases(s)]; out = HERE / "rerun"; out.mkdir(exist_ok=True)
    if word == "write":
        (out / "guard_mg5").mkdir(exist_ok=True)
        for i, (s, c) in enumerate(jobs, 1): (out / "guard_mg5" / f"{i:02d}.inp").write_text(build(s, c, *R.start(s, c)[:2])[0], encoding="ascii"); print(f"{i:02d}.inp  {s}, {c}")
        raise SystemExit
    solver(); name = out / f"guard_mg5{'-4' if word else ''}.txt"; name.write_text(""); got = {}
    def tell(r):
        with name.open("a", encoding="utf-8") as f: f.write(r + "\n")
        print(r, flush=True)
    def safe(q):
        try: r, got[q] = run(*q)
        except Exception as e: r, got[q] = f"{q[0]}, {q[1]}: NO RESULT, {str(e)[-300:]!r}", 0.
        tell(r)
    big = [q for q in jobs if isinstance(R.cases(q[0])[q[1]][2], tuple) and R.cases(q[0])[q[1]][2][0] < 2]          # the finer meshes, 75,000 to 110,000 elements, one at a time for the computer's memory
    with ThreadPoolExecutor(2) as ex: list(ex.map(safe, [q for q in jobs if q not in big]))
    for q in big: safe(q)
    for s in dict.fromkeys(q[0] for q in jobs):
        for p in P:
            k = [got[s, f"{p}, {m}"] for m in MESH if (s, f"{p}, {m}") in got]
            if k: tell(judge(f"{s}, {p}", 40, k))
