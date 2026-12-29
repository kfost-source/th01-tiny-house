# SPDX-License-Identifier: GPL-3.0-or-later
"""Runs one case with FDS at low priority on few cores.      python sim/fire-model/run.py "kitchen open" [cores]      or with --check: FDS only reads the file and stops at time zero"""
import os, subprocess, sys
import fire_input as make
if __name__ == "__main__":
    check = "--check" in sys.argv; a = [x for x in sys.argv[1:] if x != "--check"]; n = a[0]; d = make.OUT / ("check" if check else "") / make.slug(n); d.mkdir(parents=True, exist_ok=True); (d / f"{make.slug(n)}.fds").write_text(make.text(n, 0 if check else None), encoding="ascii", newline="\n")
    low = dict(creationflags=subprocess.BELOW_NORMAL_PRIORITY_CLASS) if os.name == "nt" else dict(preexec_fn=lambda: os.nice(10))
    with open(d / "log.txt", "w", encoding="utf-8") as h: r = subprocess.run("fds " + f"{make.slug(n)}.fds", cwd=d, shell=True, env={**os.environ, "OMP_NUM_THREADS": a[1] if len(a) > 1 else "1" if check else "2"}, stdout=h, stderr=subprocess.STDOUT, **low)
    t = (d / "log.txt").read_text(encoding="utf-8", errors="replace"); ok = ("Set-up only" if check else "STOP: FDS completed successfully") in t; print(t[-1500:] if not ok else f"{n}: " + ("read, stopped at time zero" if check else "finished")); sys.exit(not ok)      # FDS can end with code 0 after an error
