# SPDX-License-Identifier: GPL-3.0-or-later
"""Runs for version 5 of the guard: a 30 mm stone against the 3 mm top sheet, each case with three meshes, judged by a measure that stays the same for every mesh. CalculiX, plastic, large movements. The 15 runs were done on the project's computer 2026-12-26 (rerun/guard_mg5-box.txt); "proof" ran there the same day (rerun/guard_mg5-proof.txt). Its PLACE lines were printed before the rule for the two finest meshes was applied here: read with it, the slot's edge holds just at the edge of that rule.
  python sim/floor-pack-road/guard_mg5_run.py proof     seven runs that settle whether the ties at the box's border change the strain, writes rerun/guard_mg5-proof.txt
  python sim/floor-pack-road/guard_mg5_run.py           15 runs, writes rerun/guard_mg5-box.txt; starts no further place once 3 mm fails at the slot's edge
  python sim/floor-pack-road/guard_mg5_run.py 4         only if 3 mm fails: the stone with a 4 mm top sheet, nine runs, writes rerun/guard_mg5-4.txt
  python sim/floor-pack-road/guard_mg5_run.py light     only if 3 mm passes: runners of 2 mm, saves 3.3 kg; a stone on a runner, three runs, and three jacks, writes rerun/guard_mg5-light.txt
  python sim/floor-pack-road/guard_mg5_run.py write     only the first input files of the 15, to rerun/guard_mg5/, with the size of each
The first turn (rerun/guard_mg5.txt) had its small cells in strips across the whole guard: 77,000 nodes and more, and the solver crashed. Now they fill only a box of about 60 x 54 mm round the stone. At its border the small cells' corners move with the coarse face they lie on (tie() in guard_mg_run.py).
Two places run at a time, each from its coarse to its finest mesh; the finer ones start from the loads at the rear that the coarser one found.
The coarse mesh with a box has to give the same strain as the first turn's mesh in one piece, within 10%; else the place reads OPEN. In two places it differed: the first turn's mesh had a single cell of 14 to 18.5 mm right beside the small ones, the box four or five of about 2, so that comparison mixed ties and cells.
"proof" compares like with like: the very same cells in the box, their lines led on across the whole guard, without a tie (58,700 to 60,000 nodes). Same 10%. The finer boxes also have more layers than the coarse cells around them, so at the two places that read OPEN the middle mesh runs once more with as many layers outside as inside. If all agree, the place takes the result its three meshes gave; else it stays OPEN. The ties of the finest mesh itself stay unproven: too large. The last run takes the middle mesh at the slot's edge with a box of 90 x 80 mm: with the border farther off the strain has to stay within 10% too, else that place stays OPEN.
A model over MOST nodes is refused before the solver starts. A run counts only if the solver ended by itself with the full push on; one that broke off reads NO RESULT, or FAIL if the sheet had already torn below the load asked.
A place PASSES when every run of it passes, all three meshes stand the 40 kN asked and the two finest agree within 10%. If both hold to the end, their strain there has to agree within 10% instead. A place whose two finest differ more is OPEN, whatever they stand.
Strain: the solver's plastic strain, averaged over a square of 2.5 x 2.5 mm in the plane of the sheet, for its upper and lower half apart; limit 12%. The square slides over the sheet in steps of 0.5 mm, the same places for every mesh; at a slot's edge it counts only steel and needs at least half of its area full. The largest single value ("peak") is printed beside it and decides only for the jacks, whose cells are coarse. The load at 8% is printed as a stricter mark."""
import os, re, subprocess, sys, threading, time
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
MESH = {"box 2.4": (2.4, 1, 2, True), "box 1.7": (1.7, 2, 4, True), "box 1.2": (1.2, 3, 6, True)}          # widest cell in the plane round the push, mm; least number of cells between two edges, so that the strip of 2 mm between stone and runner gets 1, 2 and 3; layers through the sheet under the stone. None may be wider than LENGTH, else the strain is thinned out over the cell
PROOF, LAYERS, FAR = {"strips 2.4": (2.4, 1, 2, "strips")}, {"even layers 1.7": (1.7, 2, 4, True, True)}, {"wide box 1.7": (1.7, 2, 4, (45., 40.))}          # to compare with "box 2.4", "box 1.7" and "box 1.7"
MOST = 68000          # nodes the solver on the project's computer still takes: it ran with 68,183 and crashed with 77,377
WHOLE = {("top 3 mm", "stone 30 mm at a slot's edge"): .058, ("top 3 mm", "stone 30 mm over a slot"): .046, ("top 3 mm", "stone 30 mm between two slots"): .044, ("top 3 mm", "stone 30 mm on a runner"): .075}          # mean strain at 50 kN with cells of 2.4 in one piece, no ties (rerun/guard_mg5.txt)
assert max(q[0] for q in MESH.values()) <= LENGTH
ROUND, AGREE, TOP = 60., .10, 50.          # TOP: kN the stones are pushed on to; the strain is read this far round the push, mm; most difference between the two finest meshes


def places(w):
    """Middle of the stone: at a slot's edge, over a slot, between two slots, on a runner; as in guard_mg3_run.py."""
    y = [463 + (i - (w["n"] - 1) / 2) * w["pitch"] for i in range(w["n"])]; g = (y[2] + y[3]) / 2; sx, _, every = w["slot"]; edge = START + 6 * every + sx
    return {"stone 30 mm at a slot's edge": (edge, g), "stone 30 mm over a slot": (edge - sx / 2, g), "stone 30 mm between two slots": (START + 6 * every + (sx + every) / 2, g), "stone 30 mm on a runner": (352., y[2])}


def group(w, names, MESH=MESH):
    return {f"{n}, {m}": ((*places(w)[n], 30, TOP, 0, (), False, True), 40, (size, k, 2, lay, *box) if n.endswith("runner") else (size, k, lay, 2, *box), (0., 0., 0., 0.)) for n in names for m, (size, k, lay, *box) in MESH.items()}


JACKS = {"jack right before an inner strip": ((660, 376, 50, 45, 0, (), False, True), 45, False, (0., 0., 0., 0.)), "jack at the free side": ((352, 63, 50, 45, 0, (), False, True), 31, False, (0., 0., 0., 0.))}
P = list(places(V5)); R.MORE.update({"top 3 mm": (V5, group(V5, P) | JACKS), "top 2.5 mm": (V3, group(V3, P[:1])), "top 4 mm": (V5_4, group(V5_4, P[:3])), "runners 2 mm": (V5_LIGHT, group(V5_LIGHT, P[3:]) | JACKS | {"jack at the worst place, sleeve 1 lost": ((390, 159, 50, 45, 0, (1,), False, True), 45, False, (0., 0., 0., 0.))})}); R.MORE["top 3 mm, proof"] = (V5, group(V5, P, PROOF) | group(V5, [P[0], P[2]], LAYERS) | group(V5, P[:1], FAR)); FIRST = ("top 3 mm", "top 2.5 mm")          # 2.5 once more: does the new measure find version 4 too weak as well?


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
        high = np.minimum(B[:, 5], hi) - np.maximum(B[:, 4], lo); i = np.nonzero(high > 1e-6)[0]          # height of each element within this half
        if not len(i): continue
        X, Y = np.unique(np.round(B[i, 0:2], 4)), np.unique(np.round(B[i, 2:4], 4)); a, b, c_, d = (np.searchsorted(v, np.round(B[i, q], 4) - 1e-6) for v, q in ((X, 0), (X, 1), (Y, 2), (Y, 3)))
        cell = np.array([(q, j, k) for q in range(len(i)) for j in range(a[q], b[q]) for k in range(c_[q], d[q])]); i, high, at = i[cell[:, 0]], high[i][cell[:, 0]], (cell[:, 1], cell[:, 2])          # a coarse element covers several cells of the grid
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
    ends = []; solve = solve or (lambda text: R.solve(text, threads, ends)); shoes, feet, S = R.start(sheet, case); shoes, feet = first or (shoes, feet); c, need, fine, short = R.cases(sheet)[case]
    for turn in range(R.TURNS):
        text, m, sup, up = build(sheet, case, shoes, feet)
        if len(m["at"]) > MOST: raise RuntimeError(f"model of {len(m['at'])} nodes refused, {MOST} at most")
        assert text.count("\n.1,1.,1e-5,.04\n") == (c[2] == 30); out = solve(text.replace("\n.1,1.,1e-5,.04\n", "\n.1,1.,1e-5,.05\n")); H = read(out, m["at"], m["hold"], [s[4] for s in sup]); whole = list(H)[-1] > .999 and not any(ends[-1:]); new = R.anew(R.moved(out, m), shoes, feet, up, short, S); shoes, feet = new[:2]
        if new[4] <= R.NEAR or not whole: break
    peak, tail = max(q["strain"] for q in H.values()), ""
    if fine:
        mean, E = averager(m["near"], R.guard_of(sheet)), strains(out); assert set(E) == set(H); where = {t: mean(E[t]) for t in H}; last = where[list(H)[-1]]
        for t in H: H[t]["strain"] = where[t][0]
        mark = reaches(H, c[3], WATCH); tail = f"; strain is the mean over {LENGTH:g} mm, passes {100 * WATCH:.0f}% at {f'{mark:.1f} kN' if mark else 'more than was pushed'}; hardest at x {last[1] - c[0]:+.1f}, y {last[2] - c[1]:+.1f} from the push, {last[3]}"
    torn = reaches(H, c[3], LIMIT); line = R.verdict(sheet, case, H, *new[:4], new[4] if whole else 0.) + f" after {turn + 1} runs{tail}; peak at the end {100 * peak:.1f}%"
    broke = not whole and (torn is None or torn >= need); line = line.replace(": PASS", ": NO RESULT, the solver broke off", 1) if broke else line; line += f"; {len(m['at'])} nodes, solver's exit code {(ends or [0])[-1] & 0xffffffff:#x}"
    return line, dict(kN=torn or list(H)[-1] * c[3], held=torn is None, whole=whole, good=": PASS" in line, end=list(H.values())[-1]["strain"], rear=(shoes, feet) if whole else None)


def judge(place, need, got):
    """One line for a place from its three meshes, coarse to fine: what run() gave for each, None without a result."""
    show = ", ".join("no answer" if q is None else f"over {q['kN']:.0f}" if q["held"] else f"{q['kN']:.1f}" for q in got)
    ended = lambda q: q is not None and (not q["held"] and q["kN"] < need or q.get("whole", True) and q["kN"] > need - .01)      # a run that broke off has said nothing, unless the sheet had torn before the load asked
    if any(ended(q) and (not q["good"] or q["kN"] < need) for q in got): word = "FAIL, at least one of its runs fails"
    elif not all(map(ended, got)): word = "NO RESULT"
    elif got[1]["held"] and got[2]["held"] and "end" in got[2] and abs(got[1]["end"] - got[2]["end"]) > AGREE * got[1]["end"]: word = f"OPEN, both hold to the end, but their strain there differs by {100 * abs(got[1]['end'] - got[2]['end']) / got[1]['end']:.0f}%, {100 * AGREE:.0f} allowed"
    elif got[1]["held"] != got[2]["held"]: word = "OPEN, only one of the two finest held to the end"
    else:
        a, b = got[1]["kN"], got[2]["kN"]; off = abs(a - b) / a
        word = f"OPEN, the two finest differ by {100 * off:.0f}%, {100 * AGREE:.0f} allowed" if off > AGREE else f"OPEN, it still falls with each finer mesh, one more like this gives {2 * b - a:.1f}" if 2 * b - a < need else "PASS"
    return f"PLACE {place}: {word}; mean strain passes {100 * LIMIT:.0f}% at {show} kN from coarse to fine, {need} asked"


def same(sheet, place, got):
    """Line that holds the coarse mesh with a box against the one in one piece, and whether they agree."""
    if (sheet, place) not in WHOLE: return f"CHECK {sheet}, {place}: nothing to compare with", True
    if not got or not got["whole"]: return f"CHECK {sheet}, {place}: no full run to compare", False
    a, b = WHOLE[sheet, place], got["end"]; good = abs(b - a) <= AGREE * a; return f"CHECK {sheet}, {place}: mean strain at {TOP:.0f} kN {100 * b:.1f}% with the box, {100 * a:.1f}% in one piece: {'agree' if good else 'DIFFER, the ties are in doubt'}", good



def settled(place, text):
    """The rule for the two finest meshes, from the strains printed in `text` to one decimal: "" if they agree within AGREE whatever was rounded away, else the word for the place."""
    a, b = (float(re.search(r"strain ([\d.]+)% of 12;", next(l for l in text.splitlines() if l.startswith(f"top 3 mm, {place}, {m}, ")))[1]) for m in list(MESH)[1:]); off = lambda a, b: abs(b - a) / a; ends = [off(a + p, b + q) for p in (-.05, .05) for q in (-.05, .05)]; lo, hi = min(ends), max(ends); most = f"{100 * AGREE:.0f} allowed"
    if hi <= AGREE: return ""
    if lo > AGREE: return f"OPEN, the strain of the two finest differs by {100 * off(a, b):.1f}%, {most}"
    return f"HOLDS, JUST AT THE EDGE OF THE MESH RULE: the strain of the two finest differs by {100 * off(a, b):.1f}%, with rounding {100 * lo:.1f} to {100 * hi:.1f}, {most}"


def proof(place, got, text):
    """Lines for one place of "proof". got: {mesh: what run() gave}; each is held against the box mesh of the same cells in `text`, the file of the 15 runs. The last line says what the place reads now: PASS needs every comparison to agree and the two finest box meshes to agree with each other."""
    row = lambda start: next(l for l in text.splitlines() if l.startswith(start)); out, fine = [], []
    for mesh, r in got.items():
        box = {"strips 2.4": "box 2.4", "wide box 1.7": "box 1.7", "even layers 1.7": "box 1.7"}[mesh]; a = float(re.search(r"strain ([\d.]+)% of 12;", row(f"top 3 mm, {place}, {box}, "))[1]) / 100
        if not r or not r["whole"]: out.append(f"PROOF {place}, {mesh}: no full run to compare"); fine.append(False); continue
        b = r["end"]; fine.append(abs(a - b) <= AGREE * b); out.append(f"PROOF {place}: mean strain at {TOP:.0f} kN {100 * a:.1f}% with {box}, {100 * b:.1f}% with {mesh}: {'agree' if fine[-1] else 'DIFFER'}")
    word, rest = row(f"PLACE top 3 mm, {place}: ").split(": ", 1)[1].split("; ", 1); doubt = "OPEN, the box differs from the mesh in one piece"
    if any(r and (r["whole"] and not r["good"] or not r.get("held", True) and r["kN"] < 40) for r in got.values()): word = "FAIL, a run of the proof fails"
    elif word in ("PASS", doubt): word = (settled(place, text) or "PASS") if all(fine) else "OPEN, the proof of the box is incomplete or differs"          # any other word came from the three meshes themselves and stays
    return out + [f"PLACE top 3 mm, {place}: {word}; {rest}"]


def ready():
    """Stops with a plain word if the solver cannot even start, as when a folder of its libraries is missing from the path."""
    q = subprocess.run([solver(), "-v"], capture_output=True, text=True)
    if "version" not in (q.stdout + q.stderr).lower(): raise SystemExit(f"CalculiX does not start, exit code {q.returncode & 0xffffffff:#x}: put the folder with its libraries on the path too (in the toolset py\\Library\\mingw-w64\\bin)")


if __name__ == "__main__":
    word = sys.argv[1] if len(sys.argv) > 1 else ""
    if word not in ("", "4", "light", "proof", "write"): raise SystemExit("use proof, 4, light, write or nothing")
    sheets = {"4": ("top 4 mm",), "light": ("runners 2 mm",), "proof": ("top 3 mm, proof",)}.get(word, FIRST); jobs = [(s, c) for s in sheets for c in R.cases(s) if word == "light" or not c.startswith("jack")]; out = HERE / "rerun"; out.mkdir(exist_ok=True)          # the jacks on the 3 mm sheet passed in the first turn
    if word == "write":
        (out / "guard_mg5").mkdir(exist_ok=True)
        for i, (s, c) in enumerate(jobs, 1): text, m, _, _ = build(s, c, *R.start(s, c)[:2]); (out / "guard_mg5" / f"{i:02d}.inp").write_text(text, encoding="ascii"); print(f"{i:02d}.inp  {s}, {c}: {len(m['at'])} nodes" + (" TOO MANY" if len(m["at"]) > MOST else ""))
        raise SystemExit
    ready(); before = (out / "guard_mg5-box.txt").read_text(encoding="utf-8") if word == "proof" else ""; name = out / f"guard_mg5-{word or 'box'}.txt"; name.write_text(""); got = {}; stop = []; one = threading.Lock(); each = max(1, (os.cpu_count() or 2) // 2)
    def tell(r):
        with one, name.open("a", encoding="utf-8") as f: f.write(r + "\n")
        print(r, flush=True)
    def safe(q, **how):
        began = time.time()
        try: r, got[q] = run(*q, **how)
        except Exception as e: r, got[q] = f"{q[0]}, {q[1]}: NO RESULT, {str(e)[-300:]!r}", None
        tell(r + f"; {(time.time() - began) / 60:.0f} minutes")
    def place(job):
        s, p, cs = job
        if stop: return tell(f"LEFT OUT {s}, {p}, since {stop[0]} failed")
        rear = None
        for c in cs: safe((s, c), first=rear, threads=each); rear = (got[s, c] or {}).get("rear") or rear
        if word == "proof":
            for l in proof(p, {c.rsplit(", ", 1)[1]: got[s, c] for c in cs}, before): tell(l)
        elif len(cs) == len(MESH):
            r = judge(f"{s}, {p}", 40, [got[s, c] for c in cs]); line, good = same(s, p, got[s, cs[0]]); tell(line); r = r if good else r.replace(": PASS", ": OPEN, the box differs from the mesh in one piece"); tell(r)
            if (s, p) == (sheets[0], P[0]) and ": FAIL" in r: stop.append(f"{s}, {p}")
    todo = [(s, p, [f"{p}, {m}" for m in MESH]) for s in sheets for p in P if (s, f"{p}, {list(MESH)[0]}") in jobs] + [(s, c, [c]) for s, c in jobs if c.startswith("jack")]
    if word == "proof": todo = [(s, p, [c for s_, c in jobs if c.rsplit(", ", 1)[0] == p]) for s in sheets for p in (P[0], P[2], P[1], P[3])]          # the two open places first
    with ThreadPoolExecutor(2) as ex: list(ex.map(place, todo))
