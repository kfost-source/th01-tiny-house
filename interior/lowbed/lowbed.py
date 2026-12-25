# SPDX-License-Identifier: GPL-3.0-or-later
"""Is there room for a low bed of 700 x 1,900 mm at the rear? Three places on the floor.   python interior/lowbed/lowbed.py
mm, x from the front of the lower room, y from the sun side. Writes results.json and lowbed.svg."""
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
END, WIDE = 5076, 2146      # room end ASSUMED: first plan file 4,676 plus 400 for the 7.8 m house, until the new plan is out
BED = (1900, 700)
DOOR_CLEAR, HOB_CLEAR, PASSAGE = 1500, 1000, 600      # bed fire study; the same, from the pan's middle; interior rules
FRONT_DOOR = (899, 1800)
GARDEN, MACHINE, REAR_DOOR = (1562, 3638, 844), (3583, 4646, 620), (700, 1460)      # front faces; rear door's y ASSUMED from the free wall
BAY = (2280, 3465, 1536)      # power bay moved 300 mm to the front; low shelves and a mushroom box stand under it
ROW, HOB_AT = 1300, 560       # kitchen row, pan's middle from its front end
KITCHEN = (3466, 4766)
BAY_UNDER = 1340              # underside of the power bay; the mattress lies at 400
PAN_Y = WIDE - 630 + 260


def gap(px, py, box):
    """Pan's middle to the nearest edge of a bed (x0, x1, y0, y1)."""
    return math.hypot(max(box[0] - px, 0, px - box[1]), max(box[2] - py, 0, py - box[3]))


def places():
    aisle = 1546 - GARDEN[2]                                   # garden front to the low shelves
    a = (END - DOOR_CLEAR - BED[0], END - DOOR_CLEAR, GARDEN[2], GARDEN[2] + BED[1])
    row = FRONT_DOOR[1]                                        # C: kitchen right behind the front door, bed against the rear wall
    c = (END - BED[0], END, WIDE - BED[1], WIDE)
    back = END - ROW                                           # B: the bed starts right behind the front door
    b = (row, row + BED[0], WIDE - BED[1], WIDE)
    return {
        "A": dict(what="table and stools become a bed in the aisle", box=a, long=BED[0], beside=aisle - BED[1], at_the_hob=WIDE - 630 - GARDEN[2] - BED[1], hob=gap(KITCHEN[0] + HOB_AT, PAN_Y, a), over_front_door=max(0, FRONT_DOOR[1] - a[0]), kitchen=KITCHEN, bay=BAY[:2]),
        "B": dict(what="bed under the power bay, kitchen slid to the rear wall", box=b, long=BED[0], beside=b[2] - GARDEN[2], hob=gap(back + HOB_AT, PAN_Y, b), over_front_door=0, kitchen=(back, END), bay=BAY[:2], spare=back - b[1], over_head=BAY_UNDER - 400, head_free=BAY[0] - b[0], to_glass_door=END - b[1]),
        "C": dict(what="sofa bed on the far wall, power bay elsewhere", box=c, long=BED[0], beside=c[2] - GARDEN[2], hob=gap(row + HOB_AT, PAN_Y, c), over_front_door=0, kitchen=(row, row + ROW), bay=None, spare=c[0] - row - ROW, beside_machine=c[2] - MACHINE[2], over_glass_door=max(0, REAR_DOOR[1] - c[2])),
    }


def draw(p):
    s, top = .19, 60; out = []; X = lambda v: 20 + v * s
    def box(x0, x1, y0, y1, fill, text, y): out.append(f'<rect x="{X(x0):.0f}" y="{y + y0 * s:.0f}" width="{(x1 - x0) * s:.0f}" height="{(y1 - y0) * s:.0f}" fill="{fill}" stroke="#24302a"/><text x="{X((x0 + x1) / 2):.0f}" y="{y + (y0 + y1) / 2 * s + 4:.0f}" text-anchor="middle">{text}</text>')
    for n, (k, q) in enumerate(p.items()):
        y = top + n * 490
        out.append(f'<text x="20" y="{y - 12}" font-size="17" font-weight="bold">{k}: {q["what"]}</text>')
        box(0, END, 0, WIDE, "#fbfaf6", "", y); box(*GARDEN[:2], 0, GARDEN[2], "#dbe7d3", "garden", y); box(*MACHINE[:2], 0, MACHINE[2], "#ede9e1", "dosing machine", y)
        if q["bay"]: box(*q["bay"], BAY[2], WIDE, "#e6d9c8", "power bay above", y)
        a, b = q["kitchen"]; box(a, b, WIDE - 630, WIDE, "#e8ddcb", "", y); out.append(f'<text x="{X(b - 330):.0f}" y="{y + 1880 * s:.0f}" text-anchor="middle">kitchen</text><circle cx="{X(a + HOB_AT):.0f}" cy="{y + PAN_Y * s:.0f}" r="{HOB_CLEAR * s:.0f}" fill="none" stroke="#b03a2e" stroke-dasharray="5 4"/><circle cx="{X(a + HOB_AT):.0f}" cy="{y + PAN_Y * s:.0f}" r="9" fill="#b03a2e"/>')
        x0, x1, y0, y1 = q["box"]; out.append(f'<rect x="{X(x0):.0f}" y="{y + y0 * s:.0f}" width="{(x1 - x0) * s:.0f}" height="{(y1 - y0) * s:.0f}" fill="#7d8f6b" fill-opacity=".75" stroke="#24302a" stroke-width="2"/><text x="{X((x0 + x1) / 2):.0f}" y="{y + (y0 + y1) / 2 * s + 4:.0f}" text-anchor="middle" font-weight="bold">bed</text>')
        out.append(f'<rect x="{X(FRONT_DOOR[0]):.0f}" y="{y + WIDE * s - 3:.0f}" width="{901 * s:.0f}" height="8" fill="#2f6f9f"/><text x="{X(1350):.0f}" y="{y + WIDE * s + 20:.0f}" text-anchor="middle">front door</text><rect x="{X(END) - 4:.0f}" y="{y + REAR_DOOR[0] * s:.0f}" width="8" height="{760 * s:.0f}" fill="#2f6f9f"/><text x="{X(END) + 10:.0f}" y="{y + 1080 * s:.0f}">rear glass door</text>')
    out.append(f'<text x="20" y="{top + 3 * 490 - 30}">Red dot: pan on the hob. Dashed: 1 m from it, no cloth inside. Seen from above, front of the house on the left. Room end is assumed.</text>')
    (HERE / "lowbed.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1130 {top + 3 * 490}" font-family="Arial, sans-serif" font-size="13" fill="#24302a"><rect width="1130" height="{top + 3 * 490}" fill="#fff"/>' + "".join(out) + "</svg>\n", encoding="utf-8")


def main():
    p = places(); draw(p)
    r = {k: {n: (round(v) if isinstance(v, float) else v) for n, v in q.items()} for k, q in p.items()}
    (HERE / "results.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(r, indent=1))
    return r


if __name__ == "__main__":
    main()
