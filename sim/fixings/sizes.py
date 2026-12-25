# SPDX-License-Identifier: GPL-3.0-or-later
"""Last sizes for version 1 of the shell: ladder plates under pull and load along the wall together, bigger plates for walls, floor and roof. SIMULATED with CalculiX.
Run: python sim/fixings/sizes.py"""
import edge as E
import fixing as F

if __name__ == "__main__":
    for al in (0., .35, 1., -.5):
        E.line("bath", 35, "xps", 100, 200, 5, s=200, web=5., along=al); E.line("bed, upper", 40, "xps", 240, 250, 5, s=250, web=5., along=al)
    for al in (0., .4, -.6): E.line("bed, lower, one plate for both rows", 160, "xps", 240, 250, 5, s=250, web=5., along=al)
    for al in (0., .4, -.6): E.line("bed, lower, plate ends at z 1,170", 160, "xps", 220, 250, 5, s=250, web=5., along=al)
    E.line("bath, rows 0.60 m apart, 0.4 kN down with 1.42 out", 35, "xps", 100, 200, 5, s=200, web=5., along=.28)
    E.line("bed, lower, the same 8 mm", 160, "xps", 240, 250, 8, s=250, web=5., along=.4); E.line("bed, lower, bolts 350 mm apart", 160, "xps", 240, 350, 5, s=350, web=5., along=.4)
    E.line("bath, 160 high", 35, "xps", 160, 200, 5, s=200, web=5., along=.35); E.line("bath, firm foam", 35, "pvc", 100, 200, 5, s=200, web=5., along=.35); E.line("bath, no strip", 35, "xps", 100, 200, 5, s=200, along=.35)
    for w, tp in ((120, 5), (200, 8)): E.line("wall, load along it 30 mm off the skin", 350 + w // 2, "xps", 350 + w, w, tp, x0=350, along=10., arm=30)
    for p, sizes in {"wall, from inside": [(160, 160, 8), (200, 200, 8)], "floor, from above": [(120, 120, 8), (160, 160, 8), (200, 250, 8), (250, 350, 8)], "roof, from inside": [(120, 120, 5), (160, 160, 5)]}.items():
        for s in sizes: v, k, q, hand = F.allowed(p, *s); print(f"{p}, plate {s[0]} x {s[1]} x {s[2]} mm, {q['kg'] * 1000:.0f} g: {v:.1f} kN allowed ({k}); by hand {hand:.1f}", flush=True)
