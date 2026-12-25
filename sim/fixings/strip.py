# SPDX-License-Identifier: GPL-3.0-or-later
"""One continuous plate behind the wall's inner skin for things side by side (power bay, kitchen, hob, fridge): bolts every 150 to 400 mm along it. Far from a hole. SIMULATED with CalculiX.
Run: python sim/fixings/strip.py"""
import edge as E

if __name__ == "__main__":
    for w, tp in ((120, 5), (200, 5), (200, 8)):
        for s in (150, 250, 400): E.line("long plate", 350 + w // 2, "xps", 350 + w, s, tp, x0=350, s=s)
