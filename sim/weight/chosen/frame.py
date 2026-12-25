# SPDX-License-Identifier: GPL-3.0-or-later
"""The frame in parts, read from the trailer study's chassis/frame-v1.yaml. Used for the places only; the total stands in items.yaml. R: name, likely, low, high kg, metres behind the pin.
Run:  python sim/weight/chosen/frame.py   prints the sums and the middle of the frame"""
from pathlib import Path
import yaml
D = yaml.safe_load((Path(__file__).resolve().parents[3] / "chassis/frame-v1.yaml").read_text(encoding="utf-8"))
R = [(p["part"], p["kg"][1], p["kg"][0], p["kg"][2], p["x"] / 1000) for p in D["parts"]]
if __name__ == "__main__":
    m = sum(r[1] for r in R); print(f"version {D['version']}: parts {m:.0f} kg, {sum(r[2] for r in R):.0f} to {sum(r[3] for r in R):.0f}, middle {sum(r[1] * r[4] for r in R) / m:.2f} m behind the pin; the trailer study counts {D['weight']['frame_kg']}")
