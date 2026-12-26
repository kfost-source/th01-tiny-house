# SPDX-License-Identifier: GPL-3.0-or-later
"""The runs that matter for version 3 of the guard: the stone between two runners with fewer slots, and the shoes under the rear strips. CalculiX, plastic, large movements. Run on the project's computer 2026-12-25, 22 cases (rerun/guard_mg3.txt); "open" is still to come, with guard_mg4_run.py.
  python sim/floor-pack-road/guard_mg3_run.py           everything, two runs at a time, writes rerun/guard_mg3.txt
  python sim/floor-pack-road/guard_mg3_run.py 2.5       only that sheet: 2.5 (chosen), 2 (5.7 kg lighter), wider (2.5 with slots 22 instead of 16), v2 (version 2 once more, its tear in small steps) or open (2.5, five cases the first 22 left open)
  python sim/floor-pack-road/guard_mg3_run.py write     only the first input files, to rerun/guard_mg3/
Built on guard_mg_run.py. Front: four sleeves on springs. Rear: four shoes under strips that hang on a crossbar which gives way. The solver's springs stand on fixed ground, so each shoe gets a spring that rises as much as shoe and crossbar together do under the hand grid's load;
after a run the loads of the rear row are worked out anew from how the simulated guard moved (guard_mg3.links), and the run repeated until both agree. A shoe that would pull is let go or taken back, a rear sleeve pushes once its 1 mm is used up, a rear bolt pulls once its disc springs are flat."""
import os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from guard import HERE, solver  # noqa: E402
from guard_mg import BEARER, CHOSEN, PULL, SLEEVES  # noqa: E402
from guard_mg3 import LIGHT, SHOE_K, START, STRIPS, V3, WIDER, bar_share, foot_weld, give, guard_at_rear, links, strip  # noqa: E402
from guard_mg_run import BREAK, OVER, OVER_REAR, deck, hold_at, read  # noqa: E402

GUARD = {"2.5": V3, "2": LIGHT, "wider": WIDER, "v2": CHOSEN, "open": V3}
MORE = {}          # further sheets, name: (guard, cases), filled by guard_mg5_run.py
K = SHOE_K / 1000          # kN/mm
NEAR, TURNS = 1., 8      # kN between the loads at the rear that went in and those that came out; most repeats


def cases(sheet):
    """name: (x, y, side of the push, kN, share of it to the rear, lost sleeves, held across, soft beside the welds), kN it must stand, fine mesh, how much each shoe is short. Stones are pushed on to 60 kN in small steps to find the tear, the jack at the free side to 45 of the 31 it must stand."""
    if sheet in MORE: return MORE[sheet][1]
    w = GUARD[sheet]; y = [463 + (i - (w["n"] - 1) / 2) * w["pitch"] for i in range(w["n"])]; g = (y[2] + y[3]) / 2; sx, _, every = w["slot"]; slot = START + 6 * every + sx / 2; solid = START + 6 * every + (sx + every) / 2; no, fit = (), (0., 0., 0., 0.)
    stone = {"stone 30 mm between two slots": ((solid, g, 30, 60, 0, no, False, True), 40, False, fit)}
    if sheet == "wider": return stone
    if sheet == "v2": return {"stone 30 mm where the first runs had it": ((352, g, 30, 48, 0, no, False, True), 40, False, fit)}
    if sheet == "open":
        edge = slot + sx / 2; return {"stone 30 mm at a slot's edge, fine mesh": ((edge, g, 30, 60, 0, no, False, True), 40, True, fit), "stone 30 mm at a slot's edge, finer still": ((edge, g, 30, 60, 0, no, False, True), 40, 2.3, fit), "stone 30 mm between two slots, finer still": ((solid, g, 30, 60, 0, no, False, True), 40, 2.3, fit),
                "stone 30 mm on a runner, fine mesh": ((352, y[2], 30, 60, 0, no, False, True), 40, True, fit), "jack at the free side": ((352, 63, 50, 45, 0, no, False, True), 31, False, fit)}
    return stone | {"stone 30 mm between two slots, fine mesh": ((solid, g, 30, 60, 0, no, False, True), 40, True, fit), "stone 30 mm at a slot's edge": ((slot + sx / 2, g, 30, 60, 0, no, False, True), 40, False, fit),
            "jack, painted middle": ((352, 463, 80, 45, 0, no, False, True), 45, False, fit), "jack at the worst place, sleeve 1 lost": ((390, y[1], 50, 45, 0, (1,), False, True), 45, False, fit), "jack near the rear end": ((600, y[4], 50, 45, 0, no, False, True), 45, False, fit),
            "jack right before an inner strip": ((660, 376, 50, 45, 0, no, False, True), 45, False, fit), "jack right before an inner strip, its shoe 0.5 mm short": ((660, 376, 50, 45, 0, no, False, True), 45, False, (0., .5, 0., 0.)),
            "jack at the rear corner": ((660, 62, 50, 45, 0, no, False, True), 45, False, fit), "sliding over a curb": ((352, g, 150, 30, .5, no, False, True), 30, False, fit)}


def guard_of(sheet):
    return MORE[sheet][0] if sheet in MORE else GUARD[sheet]


def start(sheet, case):
    """Loads of the rear row from the hand grid, kN: shoes, feet (minus: the bolt pulls); and the grid's stiffness there."""
    (x, y, _, kN, _, lost, _, _), _, _, short = cases(sheet)[case]; S, f = guard_at_rear(guard_of(sheet), x, y, kN, lost); shoes, feet, _, _ = links(S, f, short); return shoes / 1000, feet / 1000, S


def build(sheet, case, shoes, feet):
    """Input for the solver with these loads at the rear: every shoe that pushes on a spring of its own, sleeves and bolts as plain loads."""
    c, _, fine, short = cases(sheet)[case]; w, lost = guard_of(sheet), c[5]; up = give() * 1000 @ (shoes + feet); on = [i for i in range(4) if shoes[i] > .05]
    if not on: raise RuntimeError("no shoe pushes")
    k = [shoes[i] / max(shoes[i] / K + up[i] + short[i], 1e-3) if i in on else 1. for i in range(4)]; pads = [hold_at(i, lost) for i in range(4)] + SLEEVES[4:]
    sup = [(x - 9, x + 9, y - 9, y + 9, K) for x, y in pads[:4]] + [(703., 709., y - 30, y + 30, q) for y, q in zip(STRIPS, k)] + [(x - 9, x + 9, y - 9, y + 9, 1.) for x, y in pads[4:]]
    text, m = deck(w, case, C={case: c}, sup=sup, off=tuple(4 + i for i in range(4) if i not in on) + tuple(range(8, 12)), fine=fine); load = [f"{q},3,{-1000 * feet[i] / len(v):.4f}" for i, v in enumerate(m["hold"][8:]) if abs(feet[i]) > .01 for q in v]
    if load: text = text.replace("*CLOAD\n", "*CLOAD\n" + "\n".join(load) + "\n") if "*CLOAD\n" in text else text.replace("*NODE PRINT", "*CLOAD\n" + "\n".join(load) + "\n*NODE PRINT", 1)
    if c[2] == 30: assert text.count("\n.1,1.,1e-5,.2\n") == 1; text = text.replace("\n.1,1.,1e-5,.2\n", "\n.1,1.,1e-5,.04\n")
    return text, m, sup, up


def anew(z, shoes, feet, up, short, S):
    """From the movement z of the four shoes and the four rear sleeves (mm) in a run: the loads it really had there, then the loads the real links would have with a guard that is loaded as in the run and changes like the grid. kN; crossbar's rise and height of the sleeves over their strips, mm; largest difference, kN."""
    had = np.array([shoes[i] / max(shoes[i] / K + up[i] + short[i], 1e-3) * z[i] if shoes[i] > .05 else 0. for i in range(4)]); s, f, u, rise = links(S, 1000 * np.r_[had, feet] + S @ np.array(z), short); s, f = s / 1000, f / 1000; return s, f, rise, u[4:] - rise, float(max(abs(s - had).max(), abs(f - feet).max()))


def tear(H, kN):
    """kN at which the strain passes the limit, on a straight line between two steps, and the last step below."""
    tm = [0.] + list(H); e = [0.] + [H[t]["strain"] for t in H]; i = next((i for i, v in enumerate(e) if v > BREAK), None); return None if i is None else (kN * (tm[i - 1] + (tm[i] - tm[i - 1]) * (BREAK - e[i - 1]) / (e[i] - e[i - 1])), kN * tm[i - 1])


def verdict(sheet, case, H, shoes, feet, rise, air, off):
    less = 5. if sheet == "open" or sheet in MORE else 0.          # the guard now hangs on sleeves 5 mm shorter
    c, need, _, _ = cases(sheet)[case]; kN = c[3]; tm = list(H); last = H[tm[-1]]; torn = tear(H, kN); F = [last[f"P{i}"] for i in range(4)]; bar = bar_share(1000 * (shoes + feet)); step = next(t for t in tm if t * kN > need - .01 or t == tm[-1]); at = H[step]; one = max(strip(1000 * max(f, 0), 1000 * s) for s, f in zip(shoes, feet)); why = [] if tm[-1] * kN > need - .01 else ["load missed"]
    why += [f"torn at {torn[0]:.0f} kN"] if torn and torn[0] < need else []; why += [f"{n}: {at[k]:.1f} of {lim:g} mm" for k, lim, n in (("bearer", BEARER - less, "touches a cradle"), ("rear", OVER_REAR - less, "touches a rear plate"), ("up", OVER - less, "touches a battery")) if at[k] >= lim]
    why += [f"{n} at {v:.2f} of its strength" for n, v in (("a rear strip", one), ("crossbar", bar), ("a rear foot's weld", max(abs(feet)) / foot_weld())) if v > 1]; why += [f"a front bolt pulls {-min(F):.0f} of {PULL:g} kN"] if min(F) < -PULL else []; why += [f"a block would have to pull {-F[i]:.1f} kN" for i in c[5] if F[i] < -.5]; why += [f"loads at the rear unsettled, {off:.1f} kN"] if off > NEAR else []
    return f"{sheet}, {case}, {need} kN: {'FAIL, ' + '; '.join(why) if why else 'PASS'}; reached {tm[-1] * kN:.1f} kN" + (f"; strain passes 12% at {torn[0]:.1f} kN, last step below {torn[1]:.1f}" if torn else f"; strain {100 * last['strain']:.1f}% of 12") + f"; at {step * kN:.1f} kN strain {100 * at['strain']:.1f}%, up {at['up']:.1f} mm, under the cradles {at['bearer']:.1f}; at the end front sleeves " + " ".join(f"{v:.1f}" for v in F) + "; shoes " + " ".join(f"{v:.1f}" for v in shoes) + "; rear feet " + " ".join(f"{v:.1f}" for v in feet) + f" kN; strip {one:.2f}, crossbar {bar:.2f}, rises " + " ".join(f"{v:.1f}" for v in rise) + " mm; rear sleeves over their strips " + " ".join(f"{v:.1f}" for v in air) + f" mm; settled to {off:.2f} kN"


def moved(text, m):
    """Last movement up of the four shoes and the four rear sleeves, mm."""
    body = re.split(r"\n\s*displacements[^\n]*\n", text)[-1]; z = {}
    for l in body.splitlines():
        v = l.split()
        if len(v) == 4 and v[0].isdigit(): z[int(v[0])] = float(v[3])
        elif z and v: break
    return [float(np.mean([z[q] for q in v])) for v in m["hold"][4:]]


def solve(text, threads=1, ends=None):
    """The solver's results. ends: a list that gets its exit code; anything but 0 means that it broke off."""
    with tempfile.TemporaryDirectory() as d: (Path(d) / "g.inp").write_text(text, encoding="ascii"); q = subprocess.run([solver(), "g"], cwd=d, capture_output=True, text=True, env={**os.environ, "OMP_NUM_THREADS": str(threads)}); f = Path(d) / "g.dat"; out = f.read_text() if f.exists() else ""
    if ends is not None: ends.append(q.returncode)
    if "displacements" not in out: raise RuntimeError(f"solver ended with {q.returncode & 0xffffffff:#x} before its first step; " + (q.stdout + q.stderr)[-200:])
    return out


def run(sheet, case, solve=solve):
    shoes, feet, S = start(sheet, case); short = cases(sheet)[case][3]
    for turn in range(TURNS):
        text, m, sup, up = build(sheet, case, shoes, feet); out = solve(text); H = read(out, m["at"], m["hold"], [s[4] for s in sup]); whole = list(H)[-1] > .999; new = anew(moved(out, m), shoes, feet, up, short, S); shoes, feet = new[:2]
        if new[4] <= NEAR or not whole: break          # a stone that tore the sheet has given its answer
    return verdict(sheet, case, H, *new[:4], new[4] if whole else 0.) + f" after {turn + 1} runs"


if __name__ == "__main__":
    word = sys.argv[1] if len(sys.argv) > 1 else ""
    if word not in ("", "write", *GUARD): raise SystemExit("use 2.5, 2, wider, v2, open, write or nothing")
    jobs = [(s, c) for s in GUARD if word in ("", "write", s) for c in cases(s)]; out = HERE / "rerun"; out.mkdir(exist_ok=True)
    if word == "write":
        (out / "guard_mg3").mkdir(exist_ok=True)
        for i, (s, c) in enumerate(jobs, 1): (out / "guard_mg3" / f"{i:02d}.inp").write_text(build(s, c, *start(s, c)[:2])[0], encoding="ascii"); print(f"{i:02d}.inp  {s}, {c}")
        raise SystemExit
    solver(); name = out / f"guard_mg3{'-' + word if word else ''}.txt"; name.write_text("")
    def safe(q):
        try: r = run(*q)
        except Exception as e: r = f"{q[0]}, {q[1]}: NO RESULT, {str(e)[-300:]!r}"
        with name.open("a", encoding="utf-8") as f: f.write(r + "\n")
        print(r, flush=True)
    with ThreadPoolExecutor(2) as ex: list(ex.map(safe, jobs))
