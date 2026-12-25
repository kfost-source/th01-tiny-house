# SPDX-License-Identifier: GPL-3.0-or-later
"""The solid glass fibre strip in the edge of an opening: how hard is its glue to the skins loaded when an escape ladder pulls beside it, and what does the wall's edge take when a door latch pulls on the strip itself? SIMULATED with CalculiX (edge.py).
The glue's load is in N for each mm of strip; divided by the width that is glued it gives MPa. A strip only stood between the skins is glued on its own 5 mm; one with flanges on 40.
Run: python sim/fixings/strip_glue.py"""
import edge as E
import fixing as F

if __name__ == "__main__":
    for who, d, w, s, al, kn in (("bath, 1.42 kN out with 0.4 down", 35, 100, 200, .28, 1.42), ("bed, upper bolt, 1.4 kN", 40, 240, 250, .35, 1.4), ("bed, lower bolt, 2.4 kN", 160, 240, 250, -.6, 2.4)):
        q = E.run(d, w, s, 5, s=s, web=5., along=al)["strip"] * kn; print(f"{who}: strip's glue {q:.1f} N/mm; {q / 5:.2f} MPa on 5 mm, {q / 40:.2f} on flanges of 40 mm", flush=True)
    # the small plate far from the edge is only there because the model needs one
    for t, long in ((5., 120), (5., 300), (8., 300), (8., 600)):
        r = E.run(110, 120, 20, 5, x0=100, web=t, on_strip=long); f = F.FOAM["xps"]; a = {"foam": .5 / r["both"], "skin": 75 / r["skin"] if r["skin"] else 99}; k = min(a, key=a.get)
        print(f"latch on a strip {t:g} mm thick, spread over {long} mm: {a[k]:.1f} kN allowed at half strength ({k}), twice that at the end; glue {r['strip']:.1f} N/mm for each kN; moves {r['move']:.2f} mm per kN", flush=True)
