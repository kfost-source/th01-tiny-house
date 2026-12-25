# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Compare the light model with the machine's own parts data and write its weights.

python cad/route/dosing_machine_source.py FOLDER          FOLDER is the machine's repository. It is only read. Writes dosing_machine_weights.csv
python cad/route/dosing_machine_source.py FOLDER --check  writes nothing and ends with an error if anything has changed
"""
import csv, io, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from models.dosing_machine import D, HERE, shape  # noqa: E402

src = [q for q in json.loads((Path(sys.argv[1]) / "v3/cad/layout-3/layout3_parts.json").read_text(encoding="utf-8")) if q["group"] != "Fluids"]; kg, bad = {q["n"]: 0.0 for q in D["parts"]}, []
FRAME = D["parts"][0]["n"]; used = set(); loose = 0.0; other = {}
for s in src:
    n = next((q["n"] for q in D["parts"] if any(re.search(c, s["name"]) for c in q["carries"]) and ("group" not in q or q["group"] == s["group"])), None) or next((q["n"] for q in D["parts"] if q.get("group") == s["group"]), None); m = s["mass_kg"] or 0
    if n: kg[n] += m; used.add(n)
    else: loose += m; other[s["group"]] = other.get(s["group"], 0) + m
if gone := set(kg) - used: bad.append(f"parts {sorted(gone)} find nothing in the machine's list")
copies = {q["n"]: q.get("copies", [[0, 0, 0]]) for q in D["parts"]}; M = D["machine"]; allowance = M["empty_kg"] - sum(kg.values()) - loose; kg[FRAME] += loose + allowance
S = {q["n"]: shape(q) for q in D["parts"]}; mid = {n: (lambda c: [sum(c0 + k[i] for k in copies[n]) / len(copies[n]) for i, c0 in enumerate((c.X, c.Y, c.Z))])(s.center()) for n, s in S.items()}
each = {n: round(kg[n] / len(copies[n]), 4) for n in kg}; rest = {n: each[n] * len(copies[n]) for n in kg if n != FRAME}; each[FRAME] = round(M["empty_kg"] - sum(rest.values()), 4)
c = [(M["empty_kg"] * M["center"][i] - sum(rest[n] * mid[n][i] for n in rest)) / each[FRAME] for i in range(3)]      # the frame's own center is typed so that the whole machine balances where its own data say
b = S[FRAME].bounding_box(); inside = all(lo < v < hi for lo, v, hi in zip((b.min.X, b.min.Y, b.min.Z), c, (b.max.X, b.max.Y, b.max.Z)))
if not inside: bad.append(f"the frame's center {c} would lie outside the frame")
if min(each.values()) <= 0: bad.append("a part without weight")
box = [min(getattr(s.bounding_box().min, a) + min(k[i] for k in copies[n]) for n, s in S.items()) for i, a in enumerate("XYZ")] + [max(getattr(s.bounding_box().max, a) + max(k[i] for k in copies[n]) for n, s in S.items()) for i, a in enumerate("XYZ")]
true = [min(q["box"][i] for q in src) for i in range(3)] + [max(q["box"][i + 3] for q in src) for i in range(3)]
off = [round(a - t, 1) for a, t in zip(box, true)]
print(f"{len(src)} parts of the machine without liquids, {len(D['parts'])} kinds and {sum(map(len, copies.values()))} pieces here"); print("outside of this model", [round(v, 1) for v in box]); print("of the machine's data", [round(v, 1) for v in true], "difference", off)
print(f"weight {sum(each[n] * len(copies[n]) for n in each):.2f} kg; in the frame's figure: {loose:.2f} kg of parts not drawn {({k: round(v, 2) for k, v in other.items()})} and {allowance:.2f} kg allowance; frame balances at {[round(v) for v in c]}")
if any(abs(v) > 1.5 for v in off[:2] + off[3:]) or abs(off[2]) > 6: bad.append("the outside differs by more than 1.5 mm (6 below, where the data's wheel boxes are too large)")
o = io.StringIO(); w = csv.writer(o, lineterminator="\n"); w.writerow(["part", "kg each", "center"]); w.writerows([n, f"{each[n]:g}", " ".join(f"{v:.1f}" for v in c) if n == FRAME else ""] for n in each); f = HERE / "dosing_machine_weights.csv"
if "--check" in sys.argv:
    if not f.exists() or f.read_text(encoding="utf-8") != o.getvalue(): bad.append(f"{f.name} is not what the machine's data give")
elif not bad: f.write_text(o.getvalue(), encoding="utf-8", newline="\n")
if bad: raise SystemExit("WRONG\n" + "\n".join(bad))
print("as it should be")
