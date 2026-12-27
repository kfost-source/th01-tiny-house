# SPDX-License-Identifier: GPL-3.0-or-later
"""Which strengthened corners could go? Floor plan 5 on frame 1, the softer skin of 11 GPa, every road and storm case, glue whole and gone, with patches and firmer foam of one opening left out in turn. SIMULATED.
Run: python sim/deck-shell/patches_out.py [processes] [words of the ways wanted]"""
import sys
from multiprocessing import Pool
import shell_house as H

WAYS = {"as frozen": [], "without the power bay's four": ["power bay"], "without the garden window's four": ["garden window"], "without both": ["power bay", "garden window"], "only door, step and feet left": None}


def one(job):
    name, out, gone = job; H.use("short"); H.use("plan5"); H.use("frame1"); C = H.C; C["skin"]["E"] = 11000
    for n in list(C["patches"]):
        if out is None and n != "door" or out and n in out: C["patches"].pop(n)
    k = H.lean(); kg = H.added_weight(100, **k)["patches_and_foam_kg"]; R, _ = H.study(100, name, parkedtoo=True, say=lambda *a: None, slots=True, fail=H.ALL_GLUE if gone else (), **k)
    rows = sorted(((v[0], a, b, v[1]) for (a, b), v in R.items() if a.startswith(("sun", "far", "rear", "front", "roof", "floor", "wheel")) and b != "glue"))[:9]
    return f"{name}, {'all glue gone' if gone else 'glue whole'}, patches and foam {kg:.1f} kg: " + "; ".join(f"{a} {b} {v:.2f} ({w})" for v, a, b, w in rows)


if __name__ == "__main__":
    words = [a for a in sys.argv[1:] if not a.isdigit()]; jobs = [(n, o, g) for n, o in WAYS.items() if not words or any(w in n for w in words) for g in (True, False)]
    with Pool(int(next((a for a in sys.argv[1:] if a.isdigit()), 3)), maxtasksperchild=1) as p:
        for r in p.imap(one, jobs, chunksize=1): print(r, flush=True)
