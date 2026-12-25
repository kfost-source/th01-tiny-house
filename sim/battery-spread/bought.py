# SPDX-License-Identifier: GPL-3.0-or-later
"""A bought, closed battery module in a floor tray: what one failed cell, or all of them, does to its case, the tray, the floor above and the module beside it.
Each part is one lump of heat. The inside of the case is ASSUMED. Flame outside the case, pressure, melting and leaks are NOT modelled.
  python3 sim/battery-spread/bought.py      writes bought.txt. Inputs, sources: bought.yaml, cell_spread.yaml"""
from pathlib import Path
import math, sys
import numpy as np
import yaml
from scipy.special import k0, k1
import cell_spread as S

HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "fire")); M = yaml.safe_load((HERE / "bought.yaml").read_text(encoding="utf-8")); CP = S.I["cp"]
import barrier as B  # noqa: E402


def gap(mm, a, b, eps=0.8, k=0.05):
    e = 1 / (2 / eps - 1); return k / (mm / 1000) + e * 5.67e-8 * ((a + 273) ** 2 + (b + 273) ** 2) * (a + b + 546)


def order(n, first):
    """Cells by distance from the first one, two rows of eight."""
    return sorted(range(n), key=lambda i: (abs(i // 2 - first // 2) + abs(i % 2 - first % 2), i))


def fire(cells, step, heat="high", board=None, first=0, name="roypow", dt=1.0, burnt=0.0, stays=None, floor=None, **change):
    """Forced: so many cells fail, one every `step` seconds. Whether they do is cell_spread.py's question; here only what follows. Hottest value of each part, C.
    stays: share of the hot gas's heat left in the lid. burnt: share of the gas that burns in the case and heats its lid. change: other values for the tray; floor: for what lies above."""
    m = M[name]; c = S.I["cells"][m["cell"]]; k, g, t, f, o = M["case"], M["gas"], dict(M["tray"], **change), dict(M["floor"], **(floor or {})), M["other"]; n = m["cells"]; board = f["board_mm"] if board is None else board
    L, W, H = m["size"]; T = np.full(n, float(M["start"])); lid = side = tray = other = float(M["start"]); Cc = c["kg"] * CP; Cl = m["case_kg"] * k["lid_share"] * k["cp"]; Cs = m["case_kg"] * k["cp"] - Cl
    Ct = t["kg"] * t["cp"]; Co = m["kg"] * 1000; face = c["w"] * c["h"]; foot = c["t"] * c["w"]; top = foot; out = M["outside"]
    ks = S.I["between"]["aerogel"]; when = {i: j * step for j, i in enumerate(order(n, first)[:cells])}; put = {i: 0.0 for i in when}
    Q = S.I["heat"][heat] * c["kg"] * 1000; blow = g["gone"] * c["kg"] * g["cp"] * g["over"] * 1000 * (stays or g["lid"]) + burnt * M["gas_litres_per_ah"]["usual"] * c["ah"] * g["kj_per_l"] * 1000; best = {}; under = above = float(M["start"]); Rboard = board / 1000 / f["board_k"]; Cb = max(board, 1) / 1000 * f.get("board_rho", 800) * 1000 * L * W
    pairs = [(i, i + 2, face, 1) for i in range(n - 2)] + [(i, i + 1, c["t"] * c["h"], 0) for i in range(0, n, 2)]
    for s in range(int(M["hours"] * 3600 / dt)):
        now = s * dt; q = np.zeros(n); ql = qs = qt = qo = 0.0
        for i, w in when.items():
            if now >= w and put[i] < 1:
                q[i] += Q / 60; ql += blow / 60 + (g["burn_kj"] * 1000 / 60 if i == first else 0); put[i] += dt / 60
        for i, j, a, sheet in pairs:
            U = 1 / (m["sheet_mm"] / 1000 / (ks["k20"] + (ks["k400"] - ks["k20"]) / 380 * max(0, (T[i] + T[j]) / 2 - 20)) + c["t"] / S.I["kx"]) if sheet else 1 / (.003 / .1 + c["w"] / 25)
            x = U * a * (T[i] - T[j]); q[i] -= x; q[j] += x
        x = k["foot_w_m2k"] * foot * (T - side); q -= x; qs += x.sum()
        x = gap(k["lid_gap_mm"], T, lid) * top * (T - lid); q -= x; ql += x.sum()
        ends = np.array([face if i < 2 or i >= n - 2 else 0 for i in range(n)]) + c["t"] * c["h"]
        x = gap(k["side_mm"], T, side) * ends * (T - side); q -= x; qs += x.sum()
        x = 60 * .45 * 1.3e-3 * 2.5 / .1 * (lid - side); ql -= x; qs += x                                     # along the steel, small
        x = gap(t["gap_mm"], side, tray) * L * W * (side - tray); qs -= x; qt += x
        x = gap(20, side, tray) * 2 * (L + W) * H * (side - tray); qs -= x; qt += x
        x = gap(f["gap_mm"], lid, under) * L * W * (lid - under); ql -= x; qb = x
        x = gap(o["gap_mm"], tray, other) * o["area"] * (tray - other); qt -= x; qo += x
        qt -= t["under_w_m2k"] * L * W * 1.2 * (tray - out); qo -= 5.0 * (2 * L * W * .5) * (other - max(out, M["start"]))
        Uf = f.get("back") or f["foam_k"] / (f["foam_mm"] / 1000)
        if board: x = (under - above) / Rboard * L * W; dead = Uf * L * W * (above - f["room"]); under += (qb - x) * dt / (Cb / 2); above += (x - dead) * dt / (Cb / 2)
        else: under += (qb - Uf * L * W * (under - f["room"])) * dt / (4000 * L * W); above = under
        T += q * dt / Cc; lid += ql * dt / Cl; side += qs * dt / Cs; tray += qt * dt / Ct; other += qo * dt / Co
        rest = [T[i] for i in range(n) if i not in when]
        for key, v in (("rest", max(rest) if rest else None), ("lid", lid), ("case", side), ("tray", tray), ("board", under), ("floor", above), ("other", other)):
            if key == "floor" and v >= M["marks"]["foam"]: best.setdefault("foam after", (now / 60, now / 3600))
            if v is not None and v > best.get(key, (-1, 0))[0]: best[key] = (float(v), now / 3600)
    return best


def barrier():
    """Weight a square metre, and heat of 800 C through it after 30 and 60 min with free air above and with none."""
    b = M["barrier"]; n = "two boards"
    for mm in b["boards_mm"]: B.I["layers"].setdefault(f"micro {mm} mm", dict(B.I["layers"]["micro 20"], mm=mm))
    B.I["builds"][n] = ["steel 0.5"] + [f"micro {mm} mm" for mm in b["boards_mm"]] + ["steel 0.5"]
    try: return B.mass(n), B.thick(n), {x: [B.heat(n, x, 60, g)[0][m] for m in (30, 60) for g in (True, False)] for x in ("shell", "jet", "furnace")}
    finally: del B.I["builds"][n]


def spots(hot=None, k=None):
    """How much hotter the cold skin is at a weak point, K, steady: a stainless and a plain screw right through; a joint in one board only; the same joint through both boards, looked through by radiation. hot: fire side, C; k: of the cold skin. Hot gas flowing through a slit is not counted."""
    b = M["barrier"]; hot = hot or b["hot"]; k, h, t = k or b["skin"]["k"], b["skin"]["h"], b["steel_mm"] / 1000; d = sum(b["boards_mm"]) / 1000; w = b["screw"]; m = math.sqrt(h / (k * t)); x = m * w["r"]
    res = k0(x) / (2 * math.pi * k * t * x * k1(x)); dT = hot - 50; out = []
    for v in ("stainless", "plain"): G = w[v] * w["area"] / d; out.append(dT * G * res / (1 + G * res))
    line = 1 / (2 * math.sqrt(h * k * t)); g = b["joint"]["gap_mm"] / 1000; out.append(b["joint"]["k"] * dT / (d / 2) * g * line)
    s = 5.67e-8 * ((hot + 273) ** 4 - 323 ** 4) * g * (g / d * math.log(2 * d / g)); return out + [s * line]      # last: rough share of light that passes a deep slit with dark walls


def poison(name="roypow"):
    m = M[name]; c = S.I["cells"][m["cell"]]; kwh = c["ah"] * 3.2 / 1000; return {k: v * kwh for k, v in M["hf_g_per_kwh"].items()}, {k: v * c["ah"] for k, v in M["gas_litres_per_ah"].items()}


def small(k, heat, corner=False, others=0, hours=2):
    """The pack of small round cells, cell_spread.rounds() with its own sizes; others: parallel cells emptying a tenth of themselves into the shorted one."""
    s, c = M["small"], M["small"]["cell"]; keep = dict(S.I["round"]); S.I["round"].update(kg=c["kg"], ah=c["ah"], d=c["d"], h=c["h"], rows=s["rows"], side=s["side"], mm=s["gap_mm"])
    try: return S.rounds(k, heat, corner, others * c["ah"] * 3.2 * 3.6 / 10)
    finally: S.I["round"].clear(); S.I["round"].update(keep)


def open_frame(cells, step, tray=None, **k):
    """The same module in the open frame, fire floor 6 mm over its lid. One lump a side is too rough for the fire floor's cold side: use barrier() for that."""
    p = M["open"]; return fire(cells, step, floor=p["floor"], **dict(p["tray"], **(tray or {})), **k)


def flame():
    """Hand sum: minutes until the near face of the cells behind the long side of the other battery reaches its valves' heat, if burning gas reaches it. Thick wall heated evenly, or the whole cell warm, whichever comes later in heat; case not counted."""
    p = M["open"]["flame"]; c = S.I["cells"]["280 Ah"]; k = p["k_near"]; rho = c["kg"] / (c["t"] * c["w"] * c["h"]); a = k / rho / S.I["cp"]; d = c["w"]; rise = M["marks"]["valve"] - M["start"]; out = {}
    for q in p["kw_m2"]:
        t = 0                                                   # face of a slab with a dry back: q d / k (Fo + 1/3) once warm through, 2 q sqrt(a t / pi) / k before
        while max(0, q * 1000 / k * (d * (a * t / d ** 2 + 1 / 3) if a * t / d ** 2 > .25 else 2 * math.sqrt(a * t / math.pi))) < rise: t += 1
        out[q] = t / 60
    return out


def report():
    o = ["A bought module in our floor tray. Lumps of heat, inside of the case ASSUMED. SIMULATED, sim/battery-spread/bought.py. Degrees C, hottest value and after how many hours.", "", "RoyPow size, 16 cells of 280 Ah, high heat, 25 mm of fire board under the floor"]
    names = dict(rest="hottest cell that did not fail itself", lid="lid", case="rest of case", tray="tray", board="fire board, underside", floor="above the board, at the floor's foam", other="module beside it")
    for label, n, step in M["cases"]:
        b = fire(n, step); o.append(f"  {label}"); o += [f"    {names[k]}: {v[0]:.0f} ({v[1]:.1f} h)" for k, v in b.items() if k in names]; o += [f"    foam of the floor reaches {M['marks']['foam']} after {b['foam after'][0]:.0f} min"] if "foam after" in b else []
    o += ["", "All 16 fast, floor's foam and the module beside it, by fire board"]
    for mm in (0, 12, 25, 40): b = fire(16, 60, board=mm); o.append(f"  {mm} mm: foam {b['floor'][0]:.0f}, at 75 after {b['foam after'][0]:.0f} min, other module {b['other'][0]:.0f}")
    o += ["", "All 16 fast, what the module beside it depends on (valves opened from 129 to 140 in tests; its nearer row is hotter than this average)"]
    for n, k in (("free air under the tray, nothing burns", {}), ("still air, skirt or snow, 3 W/m2K", dict(under_w_m2k=3)), ("a fifth of the gas burns in the case", dict(burnt=.2)), ("half of it burns", dict(burnt=.5)), ("still air and a fifth burns", dict(under_w_m2k=3, burnt=.2))): b = fire(16, 60, **k); o.append(f"  {n}: {b['other'][0]:.0f}, tray {b['tray'][0]:.0f}")
    hf, l = poison(); o += ["", "One 280 Ah cell: hydrogen fluoride " + ", ".join(f"{k} {v:.0f} g" for k, v in hf.items()) + "; all gas " + ", ".join(f"{k} {v:.0f} L" for k, v in l.items()),
          "All 16: hydrogen fluoride " + ", ".join(f"{k} {v * 16:.0f} g" for k, v in hf.items()) + "; all gas " + ", ".join(f"{k} {v * 16:.0f} L" for k, v in l.items())]
    o += ["", "EPT Svenner size, same cells assumed, 102 kg, no gas outlet"]
    for n, c, step, k in (("one cell, 30% of the gas heat stays", 1, 0, {}), ("one cell, all of it stays because there is no outlet", 1, 0, dict(stays=1.0)), ("all 16 fast, 30% stays", 16, 60, {}), ("all 16 fast, all stays", 16, 60, dict(stays=1.0)), ("all 16 fast, all stays, still air under the tray", 16, 60, dict(stays=1.0, under_w_m2k=3)),
                       ("one cell, all stays and a fifth of the gas burns in the case", 1, 0, dict(stays=1.0, burnt=.2)), ("one cell, all stays and half burns", 1, 0, dict(stays=1.0, burnt=.5)), ("all 16 fast, all stays, a fifth burns, still air", 16, 60, dict(stays=1.0, burnt=.2, under_w_m2k=3))):
        b = fire(c, step, name="ept", **k); o.append(f"  {n}: lid {b['lid'][0]:.0f}, tray {b['tray'][0]:.0f}, floor foam behind 25 mm of plain board {b['floor'][0]:.0f}" + (f" (75 after {b['foam after'][0]:.0f} min)" if "foam after" in b else "") + f", other module {b['other'][0]:.0f}")
    o += ["", "The open frame as drawn, RoyPow size: lid, frame and tubes, underside of the fire floor. How its cold side warms: the barrier's own table below, which counts 800 and 1,000 C on that underside"]
    for n, c, step, k in (("one cell", 1, 0, {}), ("one cell, a fifth of the gas burns in the case", 1, 0, dict(burnt=.2)), ("all 16 fast", 16, 60, {}), ("all 16 fast, a fifth burns, still air", 16, 60, dict(burnt=.2, tray=dict(under_w_m2k=3))), ("all 16 at once", 16, 0, {}), ("all 16 fast, half the gas burns", 16, 60, dict(burnt=.5)), ("all 16, one every 10 s, a fifth burns", 16, 10, dict(burnt=.2)), ("EPT, all 16 fast, all stays, a fifth burns, still air", 16, 60, dict(name="ept", stays=1.0, burnt=.2, tray=dict(under_w_m2k=3)))):
        b = open_frame(c, step, **k); o.append(f"  {n}: {b['lid'][0]:.0f}, {b['tray'][0]:.0f}, {b['board'][0]:.0f}")
    o.append("  flame on the other battery, near face of its cells at 140: " + ", ".join(f"{k} kW/m2 {v:.1f} min" for k, v in flame().items()))
    m, t, h = barrier(); o += ["", f"Barrier under the floor: {t:.0f} mm, {m:.1f} kg/m2, cold side after 30 and 60 min, with open air above (without)"]
    for x, v in h.items(): o.append(f"  {dict(shell='800 C at once', jet='1,000 C at once', furnace='furnace curve')[x]}: {v[0]:.0f} ({v[1]:.0f}), {v[2]:.0f} ({v[3]:.0f})")
    o.append("  hotter by, K, steady: stainless M5 screw through it, plain steel screw, 2 mm joint in one board only, 2 mm slit through both")
    for n, a in (("800 C, upper skin plain steel", {}), ("1,000 C, upper skin plain steel", dict(hot=1000)), ("800 C, upper skin stainless", dict(k=M["barrier"]["stainless_skin"])), ("1,000 C, upper skin stainless", dict(hot=1000, k=M["barrier"]["stainless_skin"]))): o.append(f"    {n}: " + ", ".join(f"{v:.0f}" for v in spots(**a)))
    o.append("  weight: " + ", ".join(f"{n} {a * b:.2f} m2 {a * b * m:.0f} kg" for n, (a, b) in M["barrier"]["bays"].items()))
    s = M["small"]; c = s["cell"]; w = c["ah"] * 3.2 / 1000; o += ["", f"Pack of small round cells, {c['ah']} Ah each, {s['side'] * s['rows']} cells: hottest neighbour"]
    for n, a in (("air between, usual heat", (s["k"][0], "usual")), ("plastic between, usual heat", (s["k"][1], "usual")), ("plastic, high heat", (s["k"][1], "high")), ("plastic, high heat, corner", (s["k"][1], "high", True)), ("plastic, usual heat, its 14 parallel cells empty a tenth into it", (s["k"][1], "usual", False, 14)), ("the same, high heat", (s["k"][1], "high", False, 14)), ("the same, high heat, corner", (s["k"][1], "high", True, 14)), ("a tenth, usual heat, corner", (s["k"][1], "usual", True, 14)), ("they empty a third, usual heat", (s["k"][1], "usual", False, 14 * 10 / 3)), ("a third, high heat", (s["k"][1], "high", False, 14 * 10 / 3)), ("a third, usual heat, corner", (s["k"][1], "usual", True, 14 * 10 / 3)), ("a third, high heat, corner", (s["k"][1], "high", True, 14 * 10 / 3))): o.append(f"  {n}: {small(*a):.0f}")
    o.append(f"  one cell: hydrogen fluoride {w * 16:.2f} to {w * 36:.2f} g, gas {c['ah'] * .75:.1f} to {c['ah'] * 1.5:.1f} L; whole pack {w * s['side'] * s['rows'] * 16:.0f} to {w * s['side'] * s['rows'] * 36:.0f} g, {c['ah'] * s['side'] * s['rows'] * .75:.0f} to {c['ah'] * s['side'] * s['rows'] * 1.5:.0f} L")
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    text = report(); (HERE / "bought.txt").write_text(text, encoding="utf-8", newline="\n"); print(text)
