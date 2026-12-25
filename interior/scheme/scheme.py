# SPDX-License-Identifier: GPL-3.0-or-later
"""Weight, moisture, heat, price and light of the interior schemes in scheme.yaml, on the shorter gooseneck.   python interior/scheme/scheme.py
Plans are copies of the layout's boxes (plans/, branch gate2/interior-short, commit b20e3fc). Writes results.json and results.txt. CALCULATED from ASSUMED places."""
import json
from pathlib import Path
import yaml

HERE = Path(__file__).resolve().parent; C = yaml.safe_load((HERE / "scheme.yaml").read_text(encoding="utf-8")); M = C["materials"]; R = C["rules"]
PLANS = {k: json.loads((HERE / "plans" / f"{k}.json").read_text()) for k in ("short",)}
ZERO = dict(kg=0, usd=0, buffer=0, heat_mj=0, reflect=0)


def mat(n): return M[n] if n != "none" else ZERO


def areas(p):
    """m2 of every surface, from the boxes of a plan."""
    W, H, L, F0, Z = (p[k] / 1000 for k in ("W", "H", "length", "F0", "Z")); s = p["skylight"]; sky = (s[1] - s[0]) * (s[3] - s[2]) / 1e6; g = [((z[2] - z[1]) * (z[4] - z[3]) / 1e6, z[1] < 0 and z[0] != "rear") for z in p["glass"]]
    door = (p["door"][1] - p["door"][0]) / 1000 * 2.0; a = dict(walls=2 * (L + W) * H - sum(x for x, d in g if not d) - door - (W * (H - Z) if F0 else 0), ceiling=L * W - sky, deck_walls=0, deck_ceiling=0)
    if F0: a.update(deck_walls=(2 * -F0 + W) * (H - Z) - sum(x for x, d in g if d), deck_ceiling=-F0 * W)
    cover = 0; board = low = high = extra = cushion = 0; parts = {}
    for n, x in p["boxes"].items():
        q = [v / 1000 for v in x["box"]]; w, d, h = q[1] - q[0], q[3] - q[2], q[5] - q[4]
        if x.get("outside") or q[5] <= 0: continue
        if q[4] < .2 and n not in ("table", "far bench" if F0 else "") and "inside" not in x and n not in ("garden tanks", "garden tanks 2", "drinking water", "water treatment", "side wall 1", "side wall 2"): cover += w * d
        if n in R["cabinets"] and not (n == "bed" and F0):
            if n in ("sun bench", "far bench", "bed"): b = 2 * w * h + 2 * d * h if n != "bed" else w * h + d * h; f = w * h; b += w * d if n != "bed" else 0
            else: b = w * h + 2 * d * h + 2 * w * d; f = w * h
            parts[n] = b; board += b
            if x["box"][5] <= R["low_below_mm"] + (0 if q[4] < 1 else p["Z"]): low += f
            else: high += f
            if "bench" in n: cushion += w * d + 2 * .08 * (w + d)
        if n in R["walls"]: b = max(w, d) * h; parts[n] = b; board += b; high += b * (2 if h > 2 else 1)
        if any(n.startswith(e) for e in R["extra_fronts"]): extra += w * (h if "dosing" in n else .5)
    root = p["boxes"]["root trays, vines above"]["box"]; cover += (root[1] - root[0]) * (root[3] - root[2]) / 1e6      # its base goes to the floor
    X = p["boxes"]; m2 = lambda n: (X[n]["box"][1] - X[n]["box"][0]) * (X[n]["box"][3] - X[n]["box"][2]) / 1e6; bath = X["bath wall"]["box"][1] * X["stair wall"]["box"][3] / 1e6 - m2("bath wall") - m2("stair wall") - m2("shower") - m2("toilet") - m2("linen cabinet")
    free = dict(lower=L * W - cover - bath, treads=m2("stairs"), deck=-F0 * W - m2("bed") - m2("clothes shelf"))      # the bath has its own vinyl
    a.update(free_floor=sum(free.values()), floor_parts=free, board=board, low_front=low + extra, high_front=high, cushion=cushion, board_parts=parts)
    st, lo = p["boxes"]["stacked shelves"]["box"], p["boxes"]["low shelves"]["box"]; w = [(root[1] - root[0]) / 1000, (root[3] - st[3]) / 1000, (st[1] - st[0]) / 1000, (lo[1] - lo[0]) / 1000]; hh = [1.45, 1.26, (st[5] - st[4]) / 1000, (lo[5] - lo[4]) / 1000]
    a["fixed_strip"] = (w[0] + w[1]) * (p["H"] - 2105 + 150) / 1000      # two strips that overlap by 150 mm, 55 mm apart, between the trough on the garden glass and the ceiling: 1,089 cm2 for air, none straight for light
    a.update(blind_w=sum(w), blind=sum(x * y for x, y in zip(w, hh)), curtain=2 * (2.146 if F0 else .62) * (H - Z - .25 if F0 else 2.1)); return a


def scheme(who, s):
    p = PLANS[who]; a = areas(p); x = C["schemes"][s]; foam = R["foam_share"] * (a["ceiling"]); rows = {}
    def add(k, m, area, kg=None): m = mat(m); rows[k] = dict(m2=round(area, 1), kg=area * (m["kg"] if kg is None else kg), usd=area * m["usd"], buffer=area * m["buffer"], heat=area * m["heat_mj"])
    add("coat on the shell, lower room", x["coat"], a["walls"] + a["ceiling"] - x["clay_m2"], x.get("coat_kg")); x["clay_m2"] and add("clay", "clay plaster 2 mm", x["clay_m2"])
    add("sound ceiling", x["ceiling"], foam); add("floor covering", x["floor"], a["free_floor"]); add("board", x["board"], a["board"]); add("low fronts, wood to touch", x["low"], a["low_front"]); add("high fronts and inner walls", x["high"], a["high_front"])
    if a["deck_walls"]: add("coat over the truck (in the 20 kg deck line)", x["coat"], a["deck_walls"] + a["deck_ceiling"], x.get("coat_kg"))
    return a, rows


def lamps(who):
    g = C["light"]; o = {}; k = g["strip"]["lm_per_w"]
    for n, q in g["places"].items(): w = q["lux"] * q["m2"][who] / q["reach"] / k; o[n] = dict(watts=round(w, 1), wh_day=round(w * q["hours"] * q["dim"], 1))
    return o


def spill(who, a):
    """Light of the garden lamps on a room: flux out of the glass over the lit surface, many bounces. Hand sum, not a light simulation."""
    q = C["garden_lamps"]; lm = q["watts"] * q["umol_per_j"] * q["lux_per_umol"]; p = PLANS[who]; W, H, L = p["W"] / 1000, p["H"] / 1000, p["length"] / 1000; S = 2 * (L * W + L * H + W * H)
    open_ = [lm * f / (S * q["room_loss"]) for f in q["out"]]; b = C["blind"]["passes"]; return dict(lamp_lumens=round(lm), room_lux_open=[round(e) for e in open_], melanopic_open=[round(e * q["melanopic"]) for e in open_], room_lux_blind=[round(open_[i] * b[i], 1) for i in range(3)], melanopic_blind=[round(open_[i] * b[i] * q["melanopic"], 1) for i in range(3)], worst_for_10=round(10 / q["melanopic"] / open_[2], 3))


def main():
    res = {}; L = []; P = L.append; B = C["baseline_kg"]; m = C["model_buffer"]; air = m["volume_m3"] * 1.2 * .000157 * 1000; need = air * (m["times"] - 1); low = air * (m["low_times"] - 1); cb = C["contents_buffer"]
    P(f"Moisture the house model expects the room to store: {need:.0f} g for each 1% of humidity (low case {low:.0f}); belongings give about {cb[1]} ({cb[0]} to {cb[2]})")
    for who, name in (("short", "Shorter gooseneck"),):
        a0, r0 = scheme(who, "0 as listed now"); res[who] = dict(areas={k: (round(v, 1) if not isinstance(v, dict) else {n: round(z, 2) for n, z in v.items()}) for k, v in a0.items()}); P(f"\n== {name}: " + ", ".join(f"{k} {v:.1f}" for k, v in a0.items() if not isinstance(v, dict)) + " m2")
        base = {k: v["kg"] for k, v in r0.items()}; base["coat on the shell, lower room"] = B["coat"][who]; base["sound ceiling"] = B["sound ceiling"][who]; base["floor covering"] = B["floor covering"][who]
        bl = a0["blind"] * M["garden blind"]["kg"] + a0["blind_w"] * C["blind"]["extra_kg_per_m"] + a0["fixed_strip"] * C["blind"]["strip_kg_per_m2"]; tex = dict(blind=bl, curtain=a0["curtain"] * M["bed curtain"]["kg"] + 1, lamps=C["light"]["metres"][who] * C["light"]["channel_kg_per_m"] + 2.5); wool = a0["cushion"] * 1.6
        for s in C["schemes"]:
            a, r = scheme(who, s); kg = sum(v["kg"] for k, v in r.items() if "deck" not in k) if s[0] != "0" else sum(v for k, v in base.items() if "deck" not in k); deck = sum(v["kg"] for k, v in r.items() if "deck" in k)
            buf = sum(v["buffer"] for v in r.values()) + wool * M["wool cloth"]["buffer"] + cb[1]; b0 = sum(v for k, v in base.items() if "deck" not in k); refl = (a["low_front"] * mat(C["schemes"][s]["low"])["reflect"] + a["high_front"] * mat(C["schemes"][s]["high"])["reflect"]) / (a["low_front"] + a["high_front"]) or M["board now"]["reflect"]
            res[who][s] = dict(rows={k: {n: round(z, 1) for n, z in v.items()} for k, v in r.items()}, kg=round(kg, 1), against_list=round(kg - b0, 1), with_blind=round(kg - b0 + (bl if s[0] != "0" else 0), 1), deck_kg=round(deck, 1), usd=round(sum(v["usd"] for v in r.values())), buffer=round(buf, 1), buffer_range=[round(buf - cb[1] + c) for c in (cb[0], cb[2])], times=round(1 + buf / air, 1), heat_mj=round(sum(v["heat"] for v in r.values())), cupboard_reflect=round(refl, 2))
            same = sum(v["kg"] - r0[k]["kg"] for k, v in r.items() if k in r0 and "deck" not in k) + r.get("clay", {"kg": 0})["kg"] if s[0] != "0" else 0
            res[who][s]["same_area"] = round(same, 1); res[who][s]["same_area_with_blind"] = round(same + (bl if s[0] != "0" else 0), 1)
            z = res[who][s]; P(f"{s:18} {z['kg']:6.1f} kg  {z['same_area']:+6.1f} at the same areas, {z['same_area_with_blind']:+6.1f} with the garden blind ({z['against_list']:+.1f} against the list's own areas) | stores {z['buffer']:5.1f} g/% = {z['times']} times the air | burns {z['heat_mj']:5} MJ | ${z['usd']:,} | cupboards reflect {z['cupboard_reflect']}")
            if s[0] in "0A": [P(f"      {k:46} {v['m2']:5} m2 {(base[k] if s[0] == '0' else v['kg']):6.1f} kg {v['heat']:6.0f} MJ ${v['usd']:,.0f}") for k, v in r.items()]
        res[who]["textiles_and_lamps_kg"] = {k: round(v, 1) for k, v in tex.items()} | dict(room_for=B["trim, curtains, lamps"][who]); P(f"blind {tex['blind']:.1f}, bed curtain with rail {tex['curtain']:.1f}, lamps with channels and drivers {tex['lamps']:.1f} kg; the list has {B['trim, curtains, lamps'][who]} kg for trim, curtains and lamps")
        thick = a0["board"] * 2.7; res[who]["if_skins_are_1_mm_kg"] = round(thick, 1); P(f"if the aluminium board only comes with 1.0 mm skins: +{thick:.0f} kg")
        l = lamps(who); res[who]["lamps"] = l | dict(total_w=round(sum(v["watts"] for v in l.values()), 1), wh_day=round(sum(v["wh_day"] for v in l.values()))); P("lamps, W full: " + ", ".join(f"{k} {v['watts']}" for k, v in l.items()) + f"; all {res[who]['lamps']['total_w']} W, {res[who]['lamps']['wh_day']} Wh a day")
        res[who]["garden_light"] = spill(who, a0); P(f"garden light: {res[who]['garden_light']}")
    q = res["short"]["areas"]["board"]; P(f"way back, poplar board in A: {q * (M['poplar board']['kg'] - M['aluminium board']['kg']):+.0f} kg, {q * (M['poplar board']['heat_mj'] - M['aluminium board']['heat_mj']):+.0f} MJ, ${q * (M['poplar board']['usd'] - M['aluminium board']['usd']):+,.0f}")
    (HERE / "results.json").write_text(json.dumps(res, indent=1) + "\n"); (HERE / "results.txt").write_text("\n".join(L) + "\n"); print("\n".join(L)); return res


if __name__ == "__main__": main()
