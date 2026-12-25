# SPDX-License-Identifier: GPL-3.0-or-later
"""Side view and Blender views of the better short gooseneck. Illustration, not evidence.   python interior/short/pictures.py [table] [garden] [outside]"""
import json, os, subprocess, sys
from pathlib import Path
import plan as P

HERE = Path(__file__).resolve().parent; K = P.K; P.run(); f = K.section(P.A); f.axes[0].set_title("Gooseneck 1.0 m shorter: cut along the house, looking at the door side", loc="left", fontweight="bold"); f.savefig(HERE / "side view.png", dpi=120, facecolor="white", bbox_inches="tight")
c = K.copy.deepcopy(P.c); c["lamps"] = [[1990, 2570, 2110, 1540], [-2360, -440, 40, 1340], [3700, 4600, 2120, 1860]]
c["views"] = dict(table=dict(eye=[1250, 1330, 1600], to=[4700, 1000, 930], lens=18, exposure=.8), garden=dict(eye=[4560, 1300, 1400], to=[1300, 1050, 1150], lens=17, exposure=.8), outside=dict(eye=[7600, -6300, 1500], to=[1150, 900, 900], lens=30, exposure=-.4))
c |= dict(units=[P.c["boxes"][n]["box"] for n in ("outdoor unit, rear", "outdoor unit, rear, upper")], W=K.W, H=K.H, F0=K.F0, Z=K.D["floor"], floor=K.E["floor"], axle=K.E["axle"]["planned"], pv=list(K.C["roof"]["centres"].values())); t = Path(os.environ["TEMP"]) / "th01_short.json"; t.write_text(json.dumps(c))
if sys.argv[1:]: subprocess.run([os.environ["TOOL_BLENDER"], "-b", "--factory-startup", "-P", str(HERE.parent / "render.py"), "--", str(t), str(HERE), *sys.argv[1:]], check=True)
