# SPDX-License-Identifier: GPL-3.0-or-later
"""Battery box as one design: does it fit, does it hold, what does it weigh, how warm does the house floor get.
  python sim/battery-box/box.py      writes results.txt and parts.csv. CALCULATED by hand formulas from the ASSUMED inputs in box.yaml; no finite elements, no test."""
import copy, csv
from pathlib import Path
import numpy as np, yaml
HERE = Path(__file__).parent; G = 9.81
B = yaml.safe_load((HERE / "box.yaml").read_text(encoding="utf-8"))


def sizes(b):
    f, c, w = b["foam"], b["case"], b["case"]["t"] + b["board"]["t"] + b["tray"]["t"]; x, y, z = c["inside"]
    return dict(x=x + 2 * (f["ends"] + w), y=y + 2 * (f["rails"] + w), below=f["below"] + w)


def section(plate, t, high, thick, foot):
    """Sheet with one rib as a beam. Second moment and distances of the neutral line from the outer face of the sheet and from the rib's top."""
    p = ((plate * t, t / 2, t), (foot * thick, t + thick / 2, thick), (thick * (high - thick), t + (high + thick) / 2, high - thick)); a = sum(q[0] for q in p); z = sum(q[0] * q[1] for q in p) / a
    return sum(q[0] * (q[2] ** 2 / 12 + (q[1] - z) ** 2) for q in p), z, t + high - z


def mass(b):
    s, c, f, t, r, l = sizes(b), b["case"], b["foam"], b["tray"], b["ribs"], b["lid"]; x, y, z = c["inside"]; X, Y = s["x"], s["y"]; h = t["up"] - b["place"]["bottom"]; five = lambda u, v, w: (u * v + 2 * (u + v) * w) * 1e-6
    ring = 2 * ((x + 2 * c["t"] + f["ends"]) * f["rails"] + (y + 2 * c["t"] + f["rails"]) * f["ends"]) * (z + f["below"]) * 1e-9 + (x * y * f["below"]) * 1e-9; rib = lambda q, m: r["n"] * m * q[1] * (q[2] + q[0] - q[1]) * r["rho"] * 1e-9
    m = {"tray, sheet": five(X, Y, h) * t["t"] * t["rho"] / 1000, "ribs under the packs": rib(r["floor"], X), "ribs in front and rear wall": rib(r["wall"], 2 * h), "watertight case": five(x, y, z) * c["t"] * c["rho"] / 1000, "fire board": five(x, y, z) * b["board"]["t"] * b["board"]["rho"] / 1000, "foam": ring * f["rho"], "lid, steel sheet": X * Y * 1e-6 * l["t"] * l["rho"] / 1000,
         "bars over the packs": l["bar_n"] * X / 1000 * l["bar_kg_m"], "wool over the lid": X * Y * 1e-9 * (l["zone"] - l["t"]) * l["wool_rho"]}
    return m | b["other_kg"]


def strength(b):
    p, c, t, r, l, L, bo = b["packs"], b["case"], b["tray"], b["ribs"], b["lid"], b["loads"], b["bolts"]; s = sizes(b); own = sum(mass(b).values()); packs = p["count"] * p["kg"]; full = own + packs; X, Y = s["x"], s["y"]; h = t["up"] - b["place"]["bottom"]; pitch = Y / r["n"]; px, py, pz = p["size"]
    q = L["shock_g"] * G * packs / (px * py * p["wide"]); out = {}
    def put(k, stress, limit): out[k] = (stress, limit, limit / stress)
    i, a, d = section(pitch, t["t"], *r["floor"]); M = q * pitch * X ** 2 / 8; lim = L["yield_factor"]
    put("3 g: sheet between the ribs", q * pitch ** 2 / 12 / (t["t"] ** 2 / 6), t["fy"] / lim); put("3 g: rib under the packs", M * d / i, r["fy"] / lim); out["3 g: sag of rib, mm"] = (5 * q * pitch * X ** 4 / 384 / t["E"] / i, None, None)
    put("3 g: front and rear wall as beams between the rails", L["shock_g"] * G * full / 2 * Y / 8 / (t["t"] * h ** 2 / 6), t["fy"] / lim)
    M = L["up_g"] * G * packs / l["bar_n"] * X / 8; w, e = l["bar"]; put("3 g upward: bars over the packs", M * w / 2 / ((w ** 4 - (w - 2 * e) ** 4) / 12), l["fy"] / lim)
    for g in (L["hold_g"], L["wish_g"]):      # along the road: packs press through case, board and foam on the wall; wall held by the tray floor and by the lid
        q = g * G * packs / (py * p["wide"] * pz * p["high"]); i, a, d = section(pitch, t["t"], *r["wall"]); M = q * pitch * h ** 2 / 8
        put(f"{g} g along: foam, kPa", q * 1000, b["foam"]["strong_kpa"]); put(f"{g} g along: sheet between the ribs", q * pitch ** 2 / 12 / (t["t"] ** 2 / 6), t["fy"]); put(f"{g} g along: rib in the wall", M * max(a * r["fy"] / t["fy"], d) / i, r["fy"])
        top = q * h / 2; put(f"{g} g along: lid as a flat beam between the rails", top * Y ** 2 / 8 / (l["t"] * X ** 2 / 6), l["fy"])
        F = g * G * full / 2 / bo["per_side"]; put(f"{g} g along: one bolt, bearing in the tray, N", F, 2.0 * bo["d"] * t["t"] * t["fy"]); put(f"{g} g along: one bolt, shear, N", F, .5 * bo["fu"] * bo["area"])
    put("8 g sideways: foam at the rail, kPa", L["hold_g"] * G * packs / (px * pz * p["high"]) * 1000, b["foam"]["strong_kpa"])
    return out, own, full


def fit(b):
    s, pl, p, l = sizes(b), b["place"], b["packs"], b["lid"]; stack = p["high"] * p["size"][2]; top = pl["bottom"] + s["below"] + b["case"]["inside"][2]; low = stack + s["below"] + pl["bottom"] - pl["rail_z"][0]
    return {"outside, along x across, mm": (s["x"], s["y"]), "free to each rail, mm": (pl["rail_gap"] - s["y"]) / 2, "height left for lid and barrier under the house floor, mm": pl["floor"] - top, "free over the packs, mm": b["case"]["inside"][2] - stack,
            "in front of the packs for fuses and cables, mm": b["case"]["inside"][0] - p["size"][0], "to the inside of the rear wall if it grows both ways, mm": pl["wall_behind"] - (s["x"] - 620) / 2, "to the outer rear edge, mm": pl["wall_behind"] + pl["edge_more"] - (s["x"] - 620) / 2,
            "tray must go down so that the packs pass under the rails, mm": low, "tray sides pass under the rails after, mm": b["tray"]["up"] - pl["rail_z"][0], "air under the tray today, mm": pl["bottom"]}


def floor_heat(b, wool_mm, hot, minutes=None):
    """1D, 1 mm grid: hot gas on the lid, wool, then the house floor (skin, foam, skin). Returns C at the floor's underside and on top."""
    f, l = b["fire"], b["lid"]; n1, s, core = int(wool_mm), f["skin_mm"], f["floor_mm"] - 2 * f["skin_mm"]; n = n1 + f["floor_mm"]; T = np.full(n, float(f["start_c"])); k = np.r_[np.zeros(n1), np.full(s, f["skin_k"]), np.full(core, f["floor_k"]), np.full(s, f["skin_k"])]
    c = np.r_[np.full(n1, l["wool_rho"] * f["wool_cp"]), np.full(s, f["skin_rho"] * f["skin_cp"]), np.full(core, f["floor_rho"] * f["floor_cp"]), np.full(s, f["skin_rho"] * f["skin_cp"])] * .001; dt = .1
    for _ in range(int((minutes or f["minutes"]) * 60 / dt)):
        k[:n1] = f["wool_k"][0] + f["wool_k"][1] * T[:n1]; R = .0005 / k; q = np.r_[(hot - T[0]) / R[0], (T[:-1] - T[1:]) / (R[:-1] + R[1:]), (T[-1] - f["start_c"]) / (R[-1] + .1)]; T += (q[:-1] - q[1:]) * dt / c
    return T[n1], T[-1]


def variants():
    for name, tray in (("aluminium 2.5 mm", dict(t=2.5)), ("aluminium 3 mm", {}), ("aluminium 4 mm, as drawn before", dict(t=4.0)), ("stainless steel 1.2 mm", dict(t=1.2, rho=7900, fy=205, E=200000))):
        b = copy.deepcopy(B); b["tray"].update(tray); s, own, full = strength(b); worst = min(((v[2], k) for k, v in s.items() if v[2] and not k.startswith("20 g"))); yield name, mass(b)["tray, sheet"], own, worst


def report():
    out, own, full = strength(B); L = ["Battery box, CALCULATED from ASSUMED inputs. N/mm2 unless named. 3 g with 1.5 on yield, 8 and 20 g against yield.", ""]
    L += [f"{k}: {v if isinstance(v, tuple) else round(v, 1)}" for k, v in fit(B).items()] + ["", f"box without packs {own:.1f} kg, with packs {full:.1f} kg", ""]
    L += [f"{k}: {v[0]:.1f}" + (f" of {v[1]:.0f}, reserve {v[2]:.2f}{'' if v[2] >= 1 else '  TOO LITTLE'}" if v[1] else "") for k, v in out.items()] + [""]
    L += [f"tray of {n}: sheet {m:.1f} kg, box {o:.1f} kg, least reserve up to 8 g {w[0]:.2f} ({w[1]})" for n, m, o, w in variants()] + [""]
    z = B["lid"]["zone"] - 1
    for hot in B["fire"]["hot_c"]:
        for mm, w in ((z, "wool in full"), (z - B["lid"]["bar"][0], "over the bars")): u, t = floor_heat(B, mm, hot); L.append(f"{hot} C under the lid for {B['fire']['minutes']} min, {mm} mm {w}: underside of the house floor {u:.0f} C, top {t:.0f} C")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    t = report(); (HERE / "results.txt").write_text(t, encoding="utf-8", newline="\n"); print(t)
    with open(HERE / "parts.csv", "w", newline="", encoding="utf-8") as fh: w = csv.writer(fh, lineterminator="\n"); w.writerow(("part", "kg")); w.writerows((k, round(v, 1)) for k, v in mass(B).items()); w.writerow(("SUM without packs", round(sum(mass(B).values()), 1)))
    print((HERE / "parts.csv").read_text())
