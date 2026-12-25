# SPDX-License-Identifier: GPL-3.0-or-later
"""The roof plate with the skylight's opening when the solar panels pull it up at road speed: 2.52 kPa (105 km/h into 20 m/s, wind factor 1.7) and 3.70 (factor 2.5), reports/gate-2/roof-panel-mounts.md on gate2/roof-mounts-test-load. Pull on the whole roof and the skylight at once, which is more than six panels give. Floor plan 5 on frame version 1. SIMULATED.
Hand sum: the strip beside the skylight spans 2.28 m from wall to wall ahead of the opening; q L^2 / 8 = 2.4 N mm a mm at 3.70 kPa, over skins of 0.8 and 1.2 mm 121 apart about 25 MPa in the thinner one.
Run: python sim/deck-shell/roof_pull.py [mesh in mm]"""
import sys
import shell_house as H

if __name__ == "__main__":
    h = float(next((a for a in sys.argv[1:] if a.isdigit()), 100))
    for skin in (18000, 11000):
        H.use("short"); H.use("plan5"); H.use("frame1"); H.SK["E"] = skin; m = H.build(h, slots=True, **H.lean()); own, _ = H.cases(m)[0]["1 g"]
        for kPa in (2.52, 3.70):
            R = {q: v for q, v in H.judge(m, m.solve(own + H.pressure(m, {"roof": kPa * 1e-3}))).items() if q[0].startswith("roof")}; print(f"skin {skin / 1000:.0f} GPa, {kPa} kPa up: " + "; ".join(f"{b} {v[0]:.2f} ({a}, at {v[1]})" for (a, b), v in sorted(R.items(), key=lambda q: q[1][0])[:4]), flush=True)
