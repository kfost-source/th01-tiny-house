# SPDX-License-Identifier: GPL-3.0-or-later
"""Pictures of the home server's screens as a resident sees them, with Chrome.  python3 pictures.py URL TOKEN_FILE FOLDER   (called by rig.py --pictures)"""
import sys, time
from pathlib import Path
from playwright.sync_api import sync_playwright
url, tok, out = sys.argv[1], Path(sys.argv[2]).read_text(), Path(sys.argv[3])
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome" if Path("/usr/bin/google-chrome").exists() else None, args=["--no-sandbox"])
    if "--blind" in sys.argv:                                    # rig.py stops and starts the server and says so on standard input; the answer is the seconds until the cover is there, or gone
        c = b.new_context(ignore_https_errors=True, viewport={"width": 1280, "height": 800}); c.add_init_script(f"if (!localStorage.hassTokens) localStorage.hassTokens = {tok!r}"); g = c.new_page(); g.goto(f"{url}/house-screens/now"); g.wait_for_timeout(8000)
        def until(on):
            t = time.time()
            while time.time() - t < 60:
                if g.evaluate("getComputedStyle(document.getElementById('th01-blind') || document.head).display === 'flex'") == on: return round(time.time() - t, 1)
                g.wait_for_timeout(200)
            return "never"
        print(until(False), flush=True)
        for i, on in enumerate((True, False, True, False)):
            sys.stdin.readline(); print(until(on), flush=True)
            if i == 0: g.screenshot(path=out / "wall-covered.jpg", type="jpeg", quality=80)
        b.close(); sys.exit()
    for name, size in {"wall": (1280, 800), "phone": (412, 915)}.items():
        c = b.new_context(ignore_https_errors=True, viewport={"width": size[0], "height": size[1]}); c.add_init_script(f"if (!localStorage.hassTokens) localStorage.hassTokens = {tok!r}"); g = c.new_page()
        for v in sys.argv[4].split(",") if len(sys.argv) > 4 else ("now", "energy", "water", "garden", "air", "alarms", "lists", "server") if name == "wall" else ("now", "energy"):
            g.goto(f"{url}/house-screens/{v}"); g.wait_for_timeout(6000); g.screenshot(path=out / f"{name}-{v}.jpg", type="jpeg", quality=80, full_page=len(sys.argv) > 4)
    b.close()
