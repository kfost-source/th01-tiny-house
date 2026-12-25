# SPDX-License-Identifier: GPL-3.0-or-later
"""Ways out with their screens on them: does the sash turn free, how wide is the way, how hard is the push. Also glass against stones.
python sim/covers/escape.py          writes escape.md
python sim/covers/escape.py --check  fails when escape.md is out of date"""
import sys
import numpy as np
import covers as K

C, H, E = K.C, K.H, K.C["escape"]; T, D = H["wall"], K.depth(); OUT = {k: w for k, w in K.W.items() if w["escape"]}
# plan view from above: x along the wall from the hinge's side of the hole, y outwards, 0 at the wall's outer face


def rim(poly, step):
    """Points along the edges of a polygon."""
    p = np.array(poly, float); out = []
    for a, b in zip(p, np.roll(p, -1, 0)): n = max(2, int(np.hypot(*(b - a)) / step)); out.append(a + (b - a) * np.linspace(0, 1, n, endpoint=False)[:, None])
    return np.concatenate(out)


def distance(pts, poly):
    """Signed distance of points to a convex polygon given anticlockwise: negative inside."""
    p = np.array(poly, float); q = np.roll(p, -1, 0); best = np.full(len(pts), np.inf); inside = np.ones(len(pts), bool)
    for a, b in zip(p, q):
        e = b - a; d = pts - a; s = np.clip(d @ e / (e @ e), 0, 1); best = np.minimum(best, np.hypot(*(d - s[:, None] * e).T)); inside &= e[0] * d[:, 1] - e[1] * d[:, 0] > 0
    return np.where(inside, -best, best)


def parts(wide, taper=None):
    """What stands still and what turns. All that turns is screwed to the sash and stays within its outline seen from the room."""
    f, g, n = H["fixed_side"], H["sash_gap"], E["taper"] if taper is None else taper; s, p, b, o = f + g, E["pin"], E["bar"], E["stop"]; e = wide - f - g; m = D + H["head_notch"]
    still = {"hinge side of the frame": [(0, -T), (f, -T), (f, -D), (0, -D)], "far side of the frame": [(wide - f, -T), (wide, -T), (wide, -D), (wide - f + n, -D)],
             "wall, hinge side": [(-300, -T), (0, -T), (0, 0), (-300, 0)], "wall, far side": [(wide, -T), (wide + 300, -T), (wide + 300, 0), (wide, 0)],
             "seal strip, hinge side": [(f, -T - o["thick"]), (f + o["over"], -T - o["thick"]), (f + o["over"], -T - 1), (f, -T - 1)], "seal strip, far side": [(wide - f - o["over"], -T - o["thick"]), (wide - f, -T - o["thick"]), (wide - f, -T - 1), (wide - f - o["over"], -T - 1)]}
    turns = {"sash": [(s, -T), (e, -T), (e + n, -D), (s, -D)], "roll in its notch": [(s, -m), (e, -m), (e, -D), (s, -D)], "screen, roll and rails": [(s, -D), (e, -D), (e, 0), (s, 0)],
             "hinge arm": [(p["x"], -D + 4), (s, -D + 4), (s, 0), (p["x"], 0)], "push bar and ribs": [(wide / 2, -T - b["deep"]), (wide - b["far_end"], -T - b["deep"]), (wide - b["far_end"], -T), (wide / 2, -T)]}
    return still, turns


def turned(p, deg): a = np.radians(deg); c = (E["pin"]["x"], E["pin"]["y"]); q = np.asarray(p, float) - c; return np.stack([q[:, 0] * np.cos(a) - q[:, 1] * np.sin(a) + c[0], q[:, 0] * np.sin(a) + q[:, 1] * np.cos(a) + c[1]], 1)


ANGLES = np.concatenate([np.arange(0, 20, .1), np.arange(20, E["open_to"] + 5.5, 1)])      # the tight spots lie under 20 degrees; 5 degrees more than the spring's end


def sweep(wide, taper=None, only=""):
    """Least room between anything that turns and anything that stands still: (mm, degrees, what). only: look at the still parts with this word in the name."""
    still, turns = parts(wide, taper); still = {k: q for k, q in still.items() if only in k}; worst = (np.inf, 0, ""); fixed = {k: rim(p, 4) for k, p in still.items()}
    for deg in ANGLES:
        for name, p in turns.items():
            moved = turned(p, deg)
            for other, q in still.items():
                d = min(distance(turned(rim(p, 4), deg), q).min(), distance(fixed[other], moved).min())
                if d < worst[0]: worst = (float(d), float(deg), f"{name} / {other}")
    return worst


def clear(w, deg=None):
    """Way left beside the open sash, mm: bar, seal strip and what stands before the window counted."""
    f = H["fixed_side"] + E["stop"]["over"]; pts = np.concatenate([turned(p, E["open_to"] if deg is None else deg) for p in parts(w["wide"])[1].values()]); return w["wide"] - f - max(float(pts[:, 0].max()), w.get("blocked", 0)), w["high"] - 2 * f


def opens_enough_at(w): return next(d for d in np.arange(30, 120, .5) if clear(w, d)[0] >= (610 if w["high"] < 700 else 432))


def sash_kg(w):
    a, b = (w["wide"] - 140) / 1e3, (w["high"] - 140) / 1e3; return a * b * C["glass"]["kg_m2"] + 2 * (a + b + .14) * E["frame_kg_m"] + K.screen_kg(w)


def size(w): c = 2 * (H["fixed_side"] + H["sash_gap"]); return (w["wide"] - c) / 1e3, (w["high"] - c) / 1e3


def load_nm(w, wind=0.0, drag="shut"):
    """What holds the sash shut, N m about the pin. Drag and tilt; wind square to the wall on this side."""
    a, b = size(w); return E["drag_nm"][drag] + sash_kg(w) * 9.81 * np.sin(np.radians(E["tilt_deg"])) * a / 2 + .5 * 1.225 * wind ** 2 * E["wind_cp"] * a * b * a / 2


def spring_nm(w, deg=0.0, cold=False):
    """Opening moment of the gas spring, N m."""
    x = E["spring"]; p = turned([x["sash"]], deg)[0]; d = p - x["frame"]; d = d / np.hypot(*d); q = p - (E["pin"]["x"], E["pin"]["y"])
    return (x["rear_n"] if w["side"] == "rear" else x["n"]) * (x["cold"] if cold else 1) * (q[0] * d[1] - q[1] * d[0]) / 1e3


def spring_length(deg): return float(np.hypot(*(turned([E["spring"]["sash"]], deg)[0] - E["spring"]["frame"])))


def spring_room(wide):
    """Least room between the gas spring's tube and the sash it pushes, mm, from shut to open."""
    x = E["spring"]; sash = parts(wide)[1]["sash"]; out = []
    for deg in ANGLES[ANGLES <= E["open_to"]]: q = turned([x["sash"]], deg)[0]; line = np.array(x["frame"]) + (q - x["frame"]) * np.linspace(0, .97, 300)[:, None]; out.append(distance(line, turned(sash, deg)).min())
    return float(min(out)) - x["thick"] / 2


def push(w, wind=0.0, at="middle", spring=True): return max(0.0, load_nm(w, wind) - (spring_nm(w, cold=True) if spring else 0)) / size(w)[0] / E["hand_at"][at]


def wind_limit(w, at="middle", spring=True):
    """Gust on this side against which 89 N at that place still start the sash moving."""
    have = E["allowed_n"] * E["hand_at"][at] * size(w)[0] + (spring_nm(w, cold=True) if spring else 0) - load_nm(w); return float(np.sqrt(max(0, have) / (load_nm(w, 1) - load_nm(w))))


def self_limit(w):
    """Gust up to which the cold spring alone swings the sash to its end. The wind's push falls with the cosine of the angle, ASSUMED."""
    out = []
    for d in np.arange(0, E["open_to"] + 1, 1.0):
        have = spring_nm(w, d, True) - load_nm(w, drag="shut" if d < 5 else "moving"); k = (load_nm(w, 1) - load_nm(w)) * max(np.cos(np.radians(d)), 0)
        if have < 0: return 0.0
        if k > 1e-6: out.append(np.sqrt(have / k))
    return float(min(out))


def ice(w):
    """Force the bar's cam gives at the far edge, N, with the hand at the bar, and the ice it breaks, N per mm of seam. Seam: whole far edge, head and sill at half their lever, nothing at the hinge."""
    b = E["breaker"]; force = E["allowed_n"] * E["bar"]["stroke"] / b["lift"] * b["share"]; seam = sum(size(w)) * 1e3; return force, force / seam


def reel(w):
    """Flat tape wound on itself: full size in mm, turns, force at the crank, seconds."""
    r = E["reel"]; run = w["high"] - 2 * H["frame_side"] + 40; d = float(np.sqrt(r["core"] ** 2 + 4 * r["tape_mm"] * run / np.pi)); n = (d - r["core"]) / 2 / r["tape_mm"]; return d, n, r["pull_n"] * d / 2 / r["crank_arm"], n / r["turns_s"]


def stones():
    s = C["stones"]; vol = lambda d: np.pi / 6 * (d / 1e3) ** 3; return {k: (.5 * vol(d) * s["steel"] * s["speed"] ** 2, d * (s["steel"] / s["stone"]) ** (1 / 3)) for k, d in s["ball_mm"].items()}


def road_kg(o): return o["kg_m2"] * sum(K.area(w) for w in K.W.values() if o["glass"] == "all" or w["side"] != "roof")


def text():
    o = ["<!-- made by sim/covers/escape.py, do not edit -->", "# Ways out with their screens, and glass against stones: numbers", "", "CALCULATED from `covers.yaml`; labels of the inputs stand there. Nothing built or tried.", "", "## Does the sash turn free, screen and all?", "", f"Seen from above: sash, hinge arm, screen package with its roll, push bar with ribs, against frame, seal strips and wall, from shut to {E['open_to'] + 5}°, in steps of 0.1° up to 20° and 1° after. Taper {E['taper']} mm. The screen package counts as a full block, so it does not matter whether the screen is up, down or stuck half way. Not in the model: latch bolts, soft seals, gas spring, ladder and handles outside.", ""]
    t = lambda *r: o.append("| " + " | ".join(map(str, r)) + " |"); need = "432 x 610"
    t("Way out", "Least room at the far side, mm", "after sag and errors, mm", "without the taper, mm", f"Way at {E['open_to']}°, mm", "at 90°", f"wide enough from"); t(*["---"] * 7)
    for k, w in OUT.items(): a, b = sweep(w["wide"], only="far side of"), sweep(w["wide"], 0, "far side of"); c = clear(w); t(k, f"{a[0]:.1f}", f"{a[0] - E['sag']:.1f}", f"{b[0]:.1f}{' jams' if b[0] < 0 else ''}", f"{c[0]:.0f} x {c[1]:,}", f"{clear(w, 90)[0]:.0f}", f"{opens_enough_at(w):.0f}°")
    o += ["", f"Needed: {need} mm (SYS-011), lying or standing.", "", "## How hard is the push?", "", f"Allowed {E['allowed_n']} N. Seals and hinges {E['drag_nm']['shut']} N m at the start, {E['drag_nm']['moving']} once moving, house {E['tilt_deg']:.0f}° out of level, gas spring at -20 °C. The hand is at the near end of the bar, the middle of the window, unless said otherwise.", ""]
    t("Way out", "Sash with screen, kg", "calm, N", "15 m/s on this side", "22", "starts by 89 N up to, m/s", "hand at the far end", "spring dead, calm, N", "spring dead, up to m/s", "swings fully open by itself up to, m/s"); t(*["---"] * 10); hard = lambda v: f"{v:.0f}{' too hard' if v > E['allowed_n'] else ''}"
    for k, w in OUT.items(): t(k, f"{sash_kg(w):.0f}", *[hard(push(w, v)) for v in (0, 15, 22)], f"{wind_limit(w):.0f}", f"{wind_limit(w, 'far end'):.0f}", hard(push(w, spring=False)), f"{wind_limit(w, spring=False):.0f}", f"{self_limit(w):.0f}")
    x = E["spring"]; b = K.W["bed, sun"]; o += ["", f"Gas spring of {x['n']} N, rear {x['rear_n']}, {spring_length(0):.0f} mm long shut and {spring_length(E['open_to']):.0f} open, never nearer than {min(spring_room(w['wide']) for w in OUT.values()):.0f} mm to the sash: " + ", ".join(f"{spring_nm(b, d):.0f} N m at {d}°" for d in (0, 45, 90, E['open_to'])) + f" at a bed window. Pulling the window shut takes up to {max(spring_nm(b, d) for d in range(101)) / size(b)[0] / .9:.0f} N at the far edge, {max(spring_nm(OUT['rear'], d) for d in range(101)) / size(OUT['rear'])[0] / .9:.0f} at the rear window.", "", "## Ice", ""]
    q = min(ice(w)[1] for w in OUT.values()); b = E["breaker"]
    o += [f"The bar moves {E['bar']['stroke']} mm and its cam lifts the far edge by {b['lift']} mm with {ice(K.W['bed, sun'])[0]:.0f} N. Weakest window, {q:.2f} N per mm of seam: that breaks a frozen seam " + ", ".join(f"{q / (v / 1e3):.1f} mm wide at {v} kPa ({n})" for n, v in E["ice_kpa"].items()) + ". A thicker crust is not shown to break.", "", "## Reel and crank", ""]
    t("Window", "Full reel, mm", "Turns", "Force at the crank, N", "Seconds"); t(*["---"] * 5)
    for k, w in K.W.items(): d, n, f, z = reel(w); t(k, f"{d:.0f}", f"{n:.0f}", f"{f:.0f}", f"{z:.0f}")
    o += ["", "## Stones", "", f"At {C['stones']['speed']} m/s square to the glass. Same energy as the steel ball that first cracked the outer pane; stones are softer and our panes are thinner, so this is a rough guide.", ""]; t("Glass", "Energy, J", "Stone, mm across"); t(*["---"] * 3)
    for k, (e, d) in stones().items(): t(k, f"{e:.1f}", f"{d:.0f}")
    o += [""]; t("Protection", "kg over the weight list", "Label"); t(*["---"] * 3)
    for k, x in C["road_glass"].items(): t(k, f"{road_kg(x):.1f}", x["label"])
    r = K.rail(); o += ["", "## Side rail", "", f"{r['kg_m']:.2f} kg per metre, {r['high']:.1f} mm high, groove {r['groove']:.1f} mm for a half zip of up to {C['rail']['coil']['mm']}, slot {r['slot']:.1f} mm.", ""]
    return "\n".join(o)


if __name__ == "__main__":
    f = K.HERE / "escape.md"; s = text()
    if "--check" in sys.argv: sys.exit(0 if f.read_text(encoding="utf-8") == s else "escape.md is out of date: run python sim/covers/escape.py")
    f.write_text(s, encoding="utf-8", newline="\n"); print(s)
