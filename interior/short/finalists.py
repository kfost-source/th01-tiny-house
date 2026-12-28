# SPDX-License-Identifier: GPL-3.0-or-later
"""The two finalists at the same depth: ways, passing places, views, storage, section, pictures and daylight.
  python interior/short/finalists.py short|bumper check|daylight|pictures [view ...]      one trailer per run, because the bumper-pull has no deck and changes the numbers of interior/check.py"""
import json, os, subprocess, sys
from pathlib import Path

WHO, WHAT, *VIEWS = sys.argv[1:] if len(sys.argv) > 2 else ("short", "check"); sys.argv = sys.argv[:1]
import numpy as np
import plan as P, sketch as S
HERE = Path(__file__).resolve().parent; K, k = P.K, S.k; P.run()


def bumper():
    """The bumper-pull as a plan of its own: rear part of the short gooseneck moved back by k, bed and bath at the front, benches at the rear."""
    c = K.copy.deepcopy(P.c); b = {}
    for n, x in c["boxes"].items():
        if x["box"][0] >= 1172 and x["box"][5] > 0 and n not in ("fridge", "counter over the fridge", "trough, room unit", "shelf over the rear window", "climate units", "sun bench", "far bench", "table"): q = x["box"]; b[n] = x | dict(box=[q[0] + k, q[1] + k, *q[2:]])
    add = lambda n, kind, *q, **m: b.__setitem__(n, dict(kind=kind, box=list(q)) | m)
    add("bed", "living", 40, 2070, 0, 1530, 0, 600, seat=True, store=.3); add("bed wall", "wall", 2100, 2130, 0, 1522, 0, 2440)
    add("bath side wall", "wall", 2130, 3305, 1522, 1552, 0, 2100); add("bath wall", "wall", 3275, 3305, 0, 900, 0, 2100); add("shower", "bath", 2140, 2910, 0, 760, 0, 2050); add("toilet", "bath", 2140, 2740, 911, 1371, 0, 800); add("linen cabinet", "bath", 2920, 3270, 0, 400, 0, 900, store=.75); add("basin", "bath", 2920, 3270, 400, 760, 750, 900)
    add("shelf over the bath", "living", 2130, 3270, 0, 990, 2100, 2440, store=.6); add("climate units", "climate", 2135, 3225, 1000, 1522, 2110, 2440); add("trough, room unit", "climate", 2135, 4135, 1555, 1685, 1955, 2105); add("ceiling heater", "climate", 1000, 1290, 1551, 1841, 2300, 2440)
    add("rear upper shelf, sun", "living", 6785, 7726, 0, 250, 1500, 2250, store=.8); add("rear upper shelf, far", "living", 6800, 7726, 1896, 2146, 1960, 2260, store=.8); add("sun bench", "living", 6785, 7726, 0, 550, 0, 450, seat=True, store=.8); add("far bench", "living", 6800, 7726, 1596, 2146, 0, 450, seat=True, store=.8); add("table", "living", 6860, 7680, 700, 1446, 710, 750, soft=True)
    import bumper as B
    f = dict(sun="south", far="far", rear="rear"); sill = {("sun", 400): 900, ("far", 400): 900, ("sun", 2230): 940, ("sun", 1665 + k): 800, ("sun", 6790): 700, ("far", 6760): 700, ("rear", 480): 900, ("far", 5875): 1000}
    c.update(length=B.L, boxes=b, glass=[[f[s], u, w, sill[s, u], sill[s, u] + h] for s, u, w, h, _ in S.V["bumper-pull"]["glass"]], door=list(S.V["bumper-pull"]["door"]), bath_door=[3275, 3305, 900, 1522], bath_x=[2100, 3305],
        skylight=[c["skylight"][0] + k, c["skylight"][1] + k, *c["skylight"][2:]], vines=[c["vines"][0] + k, c["vines"][1] + k, *c["vines"][2:]], trays=[c["trays"][0] + k, c["trays"][1] + k, *c["trays"][2:]],
        life=dict(sleep=[1100, 1830], bath=[3100, 1210], cook=[2280 + k, 1200], eat=[6740, 1073]), sit={"seat on the bench": [7250, 330, 1180], "pillow": [300, 700, 850]}, pv=[v[:2] for v in B.PV.values()], ball=-2437, axle=B.AXLE)
    K.F0 = 0; K.E["length"] = [B.L, B.L]; return c


c = bumper() if WHO == "bumper" else P.c | dict(pv=list(K.C["roof"]["centres"].values()), axle=K.E["axle"]["planned"]); NAME = {"bumper": "Bumper-pull, 8.0 m body", "short": "Gooseneck 1.0 m shorter"}[WHO]; K.C["concepts"] = {NAME: c}


def check():
    b, n, G = c["boxes"], c["length"], K.G; room = K.free(c, "room"); d = (sum(c["door"]) // 2, K.W - 350); i = -K.F0 // G
    dist = K.nd.distance_transform_edt(np.pad(room, 1))[1:-1, 1:-1][i:] * G; lane = np.array([max((len(z) for z in "".join("#" if o else " " for o in row).split()), default=0) * G for row in room[i:]]); u = np.arange(len(lane)) * G; on = (u > c["door"][0]) & (u < (3590 if WHO == "short" else 6780))
    names = list(b); hit = [(p, q) for a, p in enumerate(names) for q in names[a + 1:] if not {"inside", "outside"} & (set(b[p]) | set(b[q])) and all(b[p]["box"][2 * j] < b[q]["box"][2 * j + 1] and b[q]["box"][2 * j] < b[p]["box"][2 * j + 1] for j in range(3))]
    g = lambda f: round(sum((z[2] - z[1]) * (z[4] - z[3]) for z in c["glass"] if f(z[0])) / 1e6, 2)
    r = dict(overlaps=hit, ways_mm={q: K.widest(room, d, p) for q, p in c["life"].items() if p[0] >= 0 and not (WHO == "short" and q == "sleep")}, machine_can_leave=K.machine_out(c), passing_760=dict(metres=round(float((lane[on] >= 760).sum()) * G / 1000, 1), of=round(float(on.sum()) * G / 1000, 1), narrowest=int(lane[on].min())),
        storage_m3=round(sum(x["store"] * np.prod([(x["box"][2 * j + 1] - x["box"][2 * j]) / 1000 for j in range(3)]) for x in b.values() if "store" in x), 2), glass_m2=dict(sun=g(lambda f: f == "south"), other=g(lambda f: f != "south")), seen_from={q: K.seen(c, p) for q, p in c["sit"].items()}, floor_m2=round((n - K.F0) * K.W / 1e6, 1), axle=c["axle"])
    print(NAME); [print(" ", q, v) for q, v in r.items()]; return r


def section():
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.patches import Rectangle as Rc, Ellipse
    f, a = plt.subplots(figsize=(15, 6.2)); T, H, n, r0 = 137, K.H, c["length"], -837; R = lambda x0, x1, z0, z1, **m: a.add_patch(Rc((x0, z0), x1 - x0, z1 - z0, **m)); w = dict(fc="#666")
    R(-T, n + T, H, H + 122, **w); R(-T, 0, -140, H, **w); R(n, n + T, -140, H, **w); R(0, n, -140, 0, **w); R(0, n, 0, H, fc="#fbfaf6"); s = c["skylight"]; R(s[0], s[1], H, H + 122, fc="#bfe8ff", ec="#d08c00")
    for g in c["glass"]:
        if g[0] == "far": R(g[1], g[2], g[3], g[4], fc="#d8f0ff", ec="#1f7ab8")
        if g[0] == "rear": R(n, n + T, g[3], g[4], fc="#bfe8ff", ec="#1f7ab8")
    d = c["door"]; R(d[0], d[1], 0, 2000, fc="#efe6d6", ec="#333", ls="--"); a.text(sum(d) / 2, 1150, "door", ha="center", fontsize=9)
    for q, x in c["boxes"].items():
        b = x["box"]
        if b[2] < 600 and b[3] < 1000 or x["kind"] == "bath" or "bath" in q: continue
        R(b[0], b[1], b[4], b[5], fc=K.COL[x["kind"]], ec="#333", lw=.8, alpha=.9)
        if b[1] - b[0] > 420 and b[5] - b[4] > 120: a.text((b[0] + b[1]) / 2, (b[4] + b[5]) / 2, q.replace("far bench", "bench"), ha="center", va="center", fontsize=8.5)
    for x0, x1, z0, z1, t, col in ((5920, 6540, -532, -140, "battery", "power"), (2170, 2790, -345, -140, "waste tank", "water"), (1100, 2000, -290, -140, "greywater", "water"), (7000, 7650, -390, -150, "heater", "climate")): R(x0, x1, z0, z1, fc=K.COL[col], ec="#333"); a.text((x0 + x1) / 2, (z0 + z1) / 2, t, ha="center", va="center", fontsize=8.5)
    for t in (-450, 450): a.add_patch(Ellipse((c["axle"] + t, r0 + 388), 776, 776, fc="#222", zorder=1.5))
    R(0, n, -445, -140, fc="none", ec="#777"); a.plot([c["ball"], 100], [-360, -300], color="#777", lw=9, solid_capstyle="butt"); a.plot([c["ball"]] * 2, [r0, -330], color="#777", lw=1, ls=":"); a.text(c["ball"], -250, "ball, tongue 0.5 m longer", ha="left", fontsize=8.5); a.axhline(r0, color="#444", lw=1.5)
    def person(x, z, h, sit=False):
        o = dict(fc="#3b4a54", alpha=.8, zorder=9); top = z + h; a.add_patch(Ellipse((x, top - 115), 165, 230, **o)); R(x - 130, x + 130, z + (0 if sit else .47 * h), top - 260, **o); sit or R(x - 95, x + 95, z, z + .47 * h, **o); a.text(x, top + 25, f"{h} mm" + (" seated" if sit else ""), ha="center", fontsize=8, zorder=10)
    person(3780, 0, 1870); person(5550, 0, 1525); person(300, 600, 977, True); person(7550, 460, 977, True); a.annotate("", (1700, 0), (1700, H), arrowprops=dict(arrowstyle="<->", color="#a33")); a.text(1730, 1500, "2,440", color="#a33", fontsize=8.5)
    a.set_xlim(-2700, n + 300); a.set_ylim(r0 - 60, H + 260); a.set_aspect("equal"); a.axis("off"); a.set_title(NAME + ": cut along the house, looking at the door side", loc="left", fontweight="bold"); f.savefig(HERE / "side view bumper-pull.png", dpi=120, facecolor="white", bbox_inches="tight")


def pictures():
    if WHO == "bumper": section(); q = dict(lamps=[[1990 + k, 2570 + k, 2110, 1540], [100, 2000, 20, 1800], [6800, 7700, 30, 2000]], Z=860, views={"bumper_table": dict(eye=[1250 + k, 1330, 1600], to=[4700 + k, 1000, 930], lens=18, exposure=.8), "bumper_outside": dict(eye=[-4300, -6900, 1500], to=[3300, 900, 700], lens=27, exposure=-.4), "bumper_bed": dict(eye=[2090, 1840, 1550], to=[250, 700, 900], lens=17, exposure=1.6)})
    else: import pictures as Q; return
    t = Path(os.environ["TEMP"]) / "th01_bumper.json"; t.write_text(json.dumps(c | dict(W=K.W, H=K.H, F0=0, floor=837, units=[[-507, -237, y, y + 720, 40, 535] for y in (150, 1220)]) | q)); VIEWS and subprocess.run([os.environ["TOOL_BLENDER"], "-b", "--factory-startup", "-P", str(HERE.parent / "render.py"), "--", str(t), str(HERE), *VIEWS], check=True)


if __name__ == "__main__":
    if WHAT == "daylight":
        import daylight as D
        if WHO == "bumper": D.F0 = 0; D.X0 = 0; D.ZD = 0
        if WHO == "short":       # skylight that fits beside six panels, and the one the owner asked for (its place among the panels is not solved); the same plan without the new paints; the plan the owner compared
            big = K.copy.deepcopy(c); s = big["skylight"]; s[3] = round(s[2] + 2e6 / (s[1] - s[0])); old = json.loads((HERE / "daylight short" / "compared plan 83a4a1b.json").read_text())
            pale = dict(wall=.78, ceiling=.85, floor=.48) | {q: .82 for q, x in c["boxes"].items() if x["kind"] not in ("wall", "bath")} | {"table": .35, "stairs": .35, "stacked shelves": .2, "low shelves": .2, "garden glass front": .82, "side wall 1": .82, "fire board behind the hob": .80, "bay panel 2": .80, "worktop, one piece": .62, "hood": .62}      # warm whites of interior/scheme/surfaces.yaml (gate2/plan-2-check ff4472a0), ASSUMED
            K.C["concepts"] = {"1 plan 5, 1.65 m2 skylight": c | dict(paint=pale), "2 plan 5, 2.00 m2 skylight": big | dict(paint=pale), "3 plan 5, 1.65 m2, without the new paints": c, "4 plan compared at first, 83a4a1b": old}
        o = HERE / ("daylight " + WHO); o.mkdir(exist_ok=True); D.main(o)
    else: dict(check=check, pictures=pictures)[WHAT]()
