# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Outer surfaces of the concept truck as smooth functions, and the solids they enclose. All curves are judged by eye (r1t.yaml, judged)."""
from shapes_t import *
WHEELS, HUB = (0.0, 3449.0), 432.0
TOP = curve([(-1200, 1356), (0, 1356), (500, 1352), (700, 1345), (1100, 1338), (1700, 1328), (2300, 1318), (2900, 1314), (3184, 1316), (3566, 1299), (3853, 1268), (4080, 1229), (4230, 1188), (4400, 1125)])
SIDE = curve([(200, 930), (370, 952), (600, 978), (800, 992), (950, 998), (1100, 990), (1220, 972), (1320, 945), (1420, 905)])
ROOF = curve([(400, 1802), (520, 1812), (753, 1826), (926, 1838), (1270, 1846), (1600, 1846), (1930, 1840), (2218, 1820), (2420, 1785), (2700, 1700), (3300, 1470)])
CABIN = curve([(1200, 925), (1320, 893), (1500, 818), (1700, 727), (1850, 655)])


def y_side(f, z):
    y = float(SIDE(z)); y -= 1.2e-4 * max(f - 3500, 0) ** 2 + 1.0e-4 * max(-f - 650, 0) ** 2
    for w in WHEELS:
        r = math.hypot(f - w, z - HUB); y += 34 * math.exp(-((r - 540) / 150) ** 2) * float(step((z - 330) / 250))
    tuck = float(step((f - 450) / 520) * step((3000 - f) / 480)); return y - 24 * tuck * float(step((800 - z) / 90))


def y_cabin(f, z): return float(CABIN(z)) - 3.0e-5 * max(f - 2000, 0) ** 2 - 4e-5 * max(1000 - f, 0) ** 2
def f_front(y, z): return 4322 - 205 * (y / 1000) ** 2 - 60 * (y / 1000) ** 6 - .00016 * max(z - 1000, 0) ** 2 - 1.2e-4 * max(830 - z, 0) ** 2
def f_rear(y, z): return -1126 + 62 * (y / 1000) ** 2 + 25 * (y / 1000) ** 6 + 4e-4 * max(z - 1150, 0) ** 2 + 1.0e-4 * max(950 - z, 0) ** 2
def z_top(f, y): return float(TOP(f)) - (30 * float(step((f - 2600) / 500)) + 4) * (y / 900) ** 2
def z_roof(f, y): return float(ROOF(f)) - 34 * (y / 650) ** 2
def f_screen(y, z): return 3030 - (z - 1313) * 1.50 - 120 * (y / 850) ** 2
def f_glass_back(y, z): return 548 + (z - 1395) * .10 + 42 * (y / 700) ** 2
L = np.linspace


def kept(name, make):
    """Skins take seconds each, so they are kept in _scratch until one of the two files changes."""
    import hashlib; from pathlib import Path
    h = Path(__file__).resolve().parent; k = hashlib.sha256((h / "skin.py").read_bytes() + (h / "shapes_t.py").read_bytes()).hexdigest()[:10]; d = h.parents[1] / "_scratch/truck/skins"; d.mkdir(parents=True, exist_ok=True); f = d / f"{name}-{k}.brep"
    if not f.exists():
        import os; t = d / f"{name}-{os.getpid()}.tmp"; export_brep(make(), str(t))
        try: os.replace(t, f)
        except PermissionError: t.unlink(missing_ok=True)      # another group wrote the same skin a moment before and is reading it
    return one(import_brep(str(f)))


def lower(o=0, top=0, z0=250, round_=True, nose=None, tail=None):
    """Body below the windows, grown outward by o (top: how far the upper face moves up; nose, tail: the two ends, else like o)."""
    nose, tail = o if nose is None else nose, o if tail is None else tail
    s = push(sheet(lambda f, z: P(f, y_side(f, z) + o, z), L(-1300, 4500, 48), L(200, 1420, 31)), (0, -2600, 0))
    t = push(sheet(lambda f, y: P(f, y, z_top(f, y) + top), L(-1300, 4500, 26), L(-1200, 1200, 9)), (0, 0, -1500))
    a = push(sheet(lambda y, z: P(f_front(y, z) + nose, y, z), L(-1100, 1100, 15), L(200, 1420, 12)), (6200, 0, 0))
    b = push(sheet(lambda y, z: P(f_rear(y, z) - tail, y, z), L(-1100, 1100, 15), L(200, 1420, 12)), (-6200, 0, 0))
    r = common(s, flip(s), t, a, b, box((-1300, 4500), (-1200, 1200), (z0, 1500)))
    if not round_: return r
    up = [e for e in r.edges() if e.length > 700 and e.center().Z > 1050 and abs(e.center().Y) > 500 and e.bounding_box().size.X > 1500]
    r = soft(r, up, 62, 50, 40, 30)
    corner = [e for e in r.edges() if e.bounding_box().size.Z > 500 and abs(e.center().Y) > 600]
    r = soft(r, corner, 95, 75, 55, 35)
    ends = [e for e in r.edges() if e.bounding_box().size.Y > 900 and e.center().Z > 1000]
    return soft(r, ends, 34, 26, 18, 10)


def cabin(o=0, round_=True):
    """Glasshouse, standing in the lower body."""
    s = push(sheet(lambda f, z: P(f, y_cabin(f, z) + o, z), L(300, 3400, 22), L(1200, 1900, 10)), (0, -2200, 0))
    t = push(sheet(lambda f, y: P(f, y, z_roof(f, y) + o), L(400, 3250, 20), L(-1000, 1000, 9)), (0, 0, -900))
    a = push(sheet(lambda y, z: P(f_screen(y, z) + o * 1.2, y, z), L(-1000, 1000, 11), L(1200, 1900, 8)), (3000, 0, 0))
    b = push(sheet(lambda y, z: P(f_glass_back(y, z) - o, y, z), L(-1000, 1000, 11), L(1200, 1900, 8)), (-3200, 0, 0))
    r = common(s, flip(s), t, a, b, box((200, 3400), (-1000, 1000), (1270, 1950)))
    if not round_: return r
    pillars = [e for e in r.edges() if e.bounding_box().size.Z > 300 and abs(e.center().Y) > 400]
    r = soft(r, pillars, 45, 35, 25, 15)
    roof = [e for e in r.edges() if e.center().Z > 1650 and e.length > 500 and e.bounding_box().size.Z < 300]
    return soft(r, roof, 42, 34, 26, 16, 10)


if __name__ == "__main__":
    import time
    t = time.time(); a = lower(); print("lower", round(time.time() - t, 1), a.is_valid, a.bounding_box(), len(a.faces())); t = time.time(); b = cabin(); print("cabin", round(time.time() - t, 1), b.is_valid, b.bounding_box(), len(b.faces()))
    export_stl(a, "../../_scratch/truck/a.stl", tolerance=1, angular_tolerance=.1); export_stl(b, "../../_scratch/truck/b.stl", tolerance=1, angular_tolerance=.1)
