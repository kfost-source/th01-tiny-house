# SPDX-License-Identifier: GPL-3.0-or-later
"""Hand sums for what sits in the shell's openings: latches on the strip in the wall's edge, the skylight's raised frame, the big garden glass on the road. CALCULATED; loads from the windows, latch and roof pages, allowed = half of ASSUMED strengths.
Run: python sim/fixings/frames_by_hand.py"""
from math import hypot
import fixing as F

if __name__ == "__main__":
    # latch: 6.7 kN outward on the strip. Glue load from strip_glue.py: 3.1 N/mm for each kN. Screws from the frame into the strip, M6 through 5 mm of glass fibre, bearing strength 200 MPa ASSUMED, halved
    q = 6.7 * 3.1; one = 6 * 5 * 200 / 2 / 1000; print(f"latch 6.7 kN: strip's glue {q:.0f} N/mm, {q / 5:.1f} MPa on a bare 5 mm edge, {q / 40:.2f} on flanges of 40 mm (mean; allowed 1.0, ASSUMED; it pulls square to the skin, so flanges belong on the outer faces); lever of the claw not counted: one M6 through 5 mm carries {one:.1f} kN, so {6.7 / one:.1f}: five at each latch, with metal nuts behind the strip")
    # skylight 1,824 x 941: load per mm of frame is highest in the middle of the long sides, q b / 2
    a, b = 1824., 941.; fp, fs = F.FOAM["pvc"][2:4]
    for kN in (6.1, 8.9):
        n = 1.5 * kN * 1000 / a / b * b / 2; w = 50.; e = w / 2; peel = n / w + 6 * n * e / w ** 2
        print(f"skylight, {kN} kN up, factor 1.5: {n:.1f} N for each mm of the long side. Frame only glued on top of the roof, flange {w:.0f} mm on one side: {peel:.2f} MPa pull on the foam under the skin, allowed {fp / 2:.2f}. Frame that goes through the roof and is glued to both skins: foam shear {n / 120:.3f} MPa of {fs / 2:.2f}, glue in shear {n / 2 / w:.3f} MPa")
    # garden window, 1,435 x 1,500, 30 kg a m2 ASSUMED
    a, b = 1435., 1500.; kg = 30 * a * b / 1e6 * 1.3
    for kPa in (1.2, 1.8): n = 1.5 * (kPa * 1e-3 * a / 2 + .5 * 9.81 * kg / 2 / (a + b)); print(f"garden window, {kPa} kPa from outside air and 0.5 g sideways, factor 1.5: {n:.1f} N/mm on the hole's edge, foam shear {n / 135:.3f} MPa of {F.FOAM['xps'][3] / 2:.2f} if the frame is held by both skins")
    print(f"  3 g down on two blocks under the glass: {1.5 * 3 * 9.81 * kg / 2000:.1f} kN each")
    for who, w, h, d in (("garden window on the road", 1435, 1500, 2.9), ("rear door in a storm of 45 m/s", 760, 1930, 6.0), ("rear door at 22 m/s", 760, 1930, 6.0 * (22 / 45) ** 2), ("front door on the road", 906, 2050, 2.6)): s = d * hypot(w, h) / w; print(f"  {who}: a diagonal changes by {d:.1f} mm, so the hole leans by at most {s:.1f} mm over its height; a stiff leaf or pane needs {s * w / 2 / (w + h):.1f} mm of play all round")
