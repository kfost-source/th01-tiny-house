# SPDX-License-Identifier: GPL-3.0-or-later
"""Can the floor's thick inside skin be thinner if the top of its core is a firmer foam? CalculiX, same foot test as sim/wall-core/panel_fe.py:
1000 N on 50 x 50 mm, underside held flat, limits with a factor of 1.5 on foam crushing. Load the toolset, then:  python sim/weight/floor_fe.py
SIMULATED from the SOURCED foam values and ASSUMED skins of the wall study. Writes floor_fe.json here."""
import json, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "wall-core"))
import panel_fe as F, wall_core as wc  # noqa: E402

XPS, PVC = wc.design(wc.FOAMS[wc.X]), wc.design(wc.FOAMS[wc.V]); base = F.write; TOTAL, OUT = 135.0, 1.2
CASES = {"today: 4.2 mm skin, all XPS": (4.2, 0), "2.0 mm skin, all XPS": (2.0, 0), "2.0 mm skin, 20 mm PVC on top": (2.0, 20), "2.6 mm skin, 20 mm PVC on top": (2.6, 20),
         "2.0 mm skin, 30 mm PVC on top": (2.0, 30), "2.6 mm skin, 30 mm PVC on top": (2.6, 30), "3.0 mm skin, 20 mm PVC on top": (3.0, 20)}
META = {}


def write(path, xs, ys, z, foam, **k):
    """The wall study's model with the core cut into two foams at the height foam["cut"]."""
    P, els = base(path, xs, ys, z, foam, **k); cut = foam.get("cut"); mid = (z[1:] + z[:-1]) / 2
    META[path.parent.name] = [bool(cut and mid[q] > cut) for q, *_ in els if 0 < q < len(z) - 2]
    if cut:
        t = path.read_text(); E, G = PVC["Ec"] / 1e6, PVC["G"] / 1e6; ids = {True: [], False: []}
        for e, (q, *_) in enumerate(els, 1):
            if 0 < q < len(z) - 2: ids[bool(mid[q] > cut)].append(e)
        sets = "\n".join(f"*ELSET,ELSET={n}\n" + "\n".join(f"{e}," for e in ids[b]) for n, b in (("FIRM", True), ("SOFT", False)))
        mat = f"*MATERIAL,NAME=FOAM2\n*ELASTIC,TYPE=ENGINEERING CONSTANTS\n{E},{E},{E},0.3,0.3,0.3,{G},{G}\n{G}"
        old = "*SOLID SECTION,ELSET=CORE,MATERIAL=FOAM"; assert t.count(old) == 1
        path.write_text(t.replace(old, f"{sets}\n{mat}\n*SOLID SECTION,ELSET=SOFT,MATERIAL=FOAM\n*SOLID SECTION,ELSET=FIRM,MATERIAL=FOAM2"))
    return P, els


F.write = write


def run(name, ti, top, h, n):
    f = lambda a, b, m: a + (b - a) * (1 - np.geomspace(1, .03, m + 1))[1:]
    low = TOTAL - top
    z = [0, OUT, *(OUT + low * np.array([.4, .7, .88, .96, 1]))] if n == 1 else [0, OUT, *(OUT + low * (1 - np.geomspace(1, .02, 8)[1:])), OUT + low]
    if top: z += list(OUT + low + top * np.linspace(0, 1, 4 * n + 1)[1:])
    z = np.array([*z, OUT + TOTAL + ti]); foam = dict(XPS, cut=OUT + low if top else None)
    key = f"floor_{ti}_{top:.0f}_{n}"; r = F.solve(key, xs=F.near(h), ys=F.near(h), z=z, foam=foam, patch=(25, 25, wc.FOOT / 2500), support="under")
    m = np.repeat(META[key], 8); c = r["S"]["CORE"]; push = lambda s: float(-c[s, 2].min()) if s.any() else 0.0; sh = lambda s: float(np.hypot(c[s, 4], c[s, 5]).max()) if s.any() else 0.0
    return dict(xps_push=push(~m), pvc_push=push(m), xps_shear=sh(~m), pvc_shear=sh(m), skin=float(abs(r["S"]["TOP"][:, :2]).max()), dent=max(-u[2] for u in r["U"].values()))


if __name__ == "__main__":
    with ThreadPoolExecutor(4) as ex: J = {(k, n): ex.submit(run, k, ti, top, h, n) for k, (ti, top) in CASES.items() for h, n in ((12.5, 1), (8.4, 2))}
    out = {}; area = wc.AREA["floor"]; rho = wc.SKINS["glass-epoxy"]["rho"]
    for k, (ti, top) in CASES.items():
        a, b = (J[k, n].result() for n in (1, 2))
        use = max(b["xps_push"] / (XPS["sc"] / 1e6), b["pvc_push"] / (PVC["sc"] / 1e6)) * 1.5
        kg = (rho * (ti - 4.2) / 1e3 + (top / 1e3 * (48 - 33) + (wc.MID_GLUE if top else 0))) * area
        # floor strip between cross members, 3 g on 1.5 kPa, conservative: shear stiffness of XPS for the whole core
        strip = {s: {q: round(v, 2) for q, v in wc.panel(wc.FOAMS[wc.X], wc.SKINS["glass-epoxy"], TOTAL / 1e3, OUT / 1e3, ti / 1e3, wc.FLOOR_LIVE, wc.FLOOR_SHOCK, s, 240).items()} for s in (1.2, 1.7)}
        out[k] = dict(coarse=a, fine=b, foam_use=use, passes=use <= 1, kg_change=kg, strip=strip)
        print(f"{k:32} foam use {use:.2f} {'pass' if use <= 1 else 'FAIL'}  XPS {b['xps_push']:.3f} PVC {b['pvc_push']:.3f} MPa (coarse {a['xps_push']:.3f} {a['pvc_push']:.3f})  skin {b['skin']:.0f} MPa  dent {b['dent']:.2f} mm  {kg:+.0f} kg  strip 1.7 m worst {max(v for q, v in strip[1.7].items() if q.endswith('use')):.2f}")
    (HERE / "floor_fe.json").write_text(json.dumps(out, indent=1), encoding="utf-8", newline="\n")
