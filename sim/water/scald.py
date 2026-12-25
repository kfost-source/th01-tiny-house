# SPDX-License-Identifier: GPL-3.0-or-later
"""Hot water that is never hotter than 49 C outside the heater: can two people still shower, and how long is the nightly hour at 60 C with its cooling down? python sim/water/scald.py
Well-mixed tank, which is the hard case. CALCULATED from inputs.yaml; cold water 10 C, mixed water 40 C, 48 C working setting."""
import json, math, pathlib, yaml
I = yaml.safe_load((pathlib.Path(__file__).parent / "inputs.yaml").read_text(encoding="utf-8")); H = I["heater"]; C = H["volume_l"] * 4186
def shower(t, litres=I["shower"]["fresh_l"], minutes=I["shower"]["minutes"], cold=10.0, mixed=40.0):     # tank temperature after one shower drawn evenly
    n = int(minutes * 60); ok = True
    for _ in range(n):
        q = litres / n; hot = q * min(1, (mixed - cold) / (t - cold)); ok &= t >= mixed; t += (H["w"] - hot * 4186 * (t - cold)) / C; t = min(t, 60)
    return t, ok
def fall(a, b, room): ua = H["standby_w"] / (60 - 21); return C / ua * math.log((a - room) / (b - room)) / 3600
if __name__ == "__main__":
    o = {}
    for start in (60.0, 48.0):
        a, ok1 = shower(start); wait = max(0, (min(start, 48) - a) * C / H["w"] / 60); b, ok2 = shower(a); o[f"from_{start:.0f}"] = dict(after_first=round(a, 1), first_ok=ok1, after_second_at_once=round(b, 1), second_ok=ok2, minutes_to_48_again=round(wait))
    o["heat_48_to_60_min"] = round(12 * C / H["w"] / 60); o["cool_60_to_49_h"] = {r: round(fall(60, 49, r), 1) for r in (18, 21, 27)}; o["night_total_h"] = {r: round(12 * C / H["w"] / 3600 + 1 + fall(60, 49, r), 1) for r in (18, 21, 27)}
    # let 60 C water out through the loop: replace part of the tank with 10 C water instead of waiting
    o["litres_drained_to_cool_at_once"] = round(H["volume_l"] * math.log(50 / 39), 1); print(json.dumps(o))
