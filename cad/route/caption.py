# SPDX-License-Identifier: GPL-3.0-or-later
"""Write a line of words under pictures: python cad/route/caption.py CAPTIONS.yaml INFOLDER OUTFOLDER. CAPTIONS maps the picture's first letter to its words; "all" stands before each."""
import sys
from pathlib import Path
import yaml
from PIL import Image, ImageDraw, ImageFont
C = yaml.safe_load(Path(sys.argv[1]).read_text(encoding="utf-8")); out = Path(sys.argv[3]); out.mkdir(parents=True, exist_ok=True)
for f in sorted(Path(sys.argv[2]).glob("*.png")):
    if f.name[0] not in C: continue
    p = Image.open(f).convert("RGB"); font = ImageFont.load_default(24); lines = [C["all"] + " " + C[f.name[0]][0], *C[f.name[0]][1:]]; s = Image.new("RGB", (p.width, p.height + 24 + 34 * len(lines)), "white"); s.paste(p, (0, 0)); d = ImageDraw.Draw(s)
    for i, t in enumerate(lines):
        assert d.textlength(t, font) < p.width - 40, t
        d.text((20, p.height + 12 + 34 * i), t, "black", font)
    s.save(out / f"th01-house-draft-v4-{f.stem[2:]}.png", optimize=True)
print("captions written", len(list(out.glob("*.png"))))
