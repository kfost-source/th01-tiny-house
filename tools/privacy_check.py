# SPDX-License-Identifier: GPL-3.0-or-later
"""Stop private details from being published. Fails closed: no Gitleaks, no commit.

--staged checks what is about to be committed; without it, every file Git tracks plus the history.
_private/blocklist.txt (never uploaded) may hold one private word or phrase per line.
"""
import re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIMIT = 50 * 1024 * 1024
git = lambda *a: subprocess.run(["git", *a], cwd=ROOT, capture_output=True, check=True).stdout
staged = "--staged" in sys.argv
bad = []
if not shutil.which("gitleaks"):
    sys.exit("BLOCKED: gitleaks was not found. Load the toolset, then try again.")
run = subprocess.run(["gitleaks", "git", *(["--staged"] if staged else []), "--no-banner", "--redact",
                      "--config", str(ROOT / ".gitleaks.toml"), "."], cwd=ROOT, capture_output=True, text=True)
print((run.stderr or run.stdout).strip())
if run.returncode: bad.append("gitleaks found something")
names = git(*(["diff", "--cached", "--name-only", "-z", "--diff-filter=d"] if staged else ["ls-files", "-z"])).decode().split("\0")
bl = ROOT / "_private" / "blocklist.txt"
words = [w.strip() for w in bl.read_text(encoding="utf-8").splitlines() if w.strip()] if bl.exists() else []
if not bl.exists(): print("note: no _private/blocklist.txt, so only the public rules ran")
for n in filter(None, names):
    if re.match(r"(REVIEW|_private|_scratch)/", n) or "master engineering prompt" in n.lower() or Path(n).name in ("TOOLS.md", "TOOLS.json"):
        bad.append(f"{n}: local-only file"); continue
    data = git("show", f":{n}")
    if len(data) > LIMIT: bad.append(f"{n}: larger than 50 MiB")
    low = (n + "\n").encode().lower() + data.lower()
    bad += [f"{n}: contains a blocked word (line {i + 1} of the blocklist)" for i, w in enumerate(words) if w.lower().encode() in low]
for b in bad: print("BLOCKED", b)
print("privacy check:", "FAIL" if bad else f"pass, {len([n for n in names if n])} files")
sys.exit(bool(bad))
