# SPDX-License-Identifier: GPL-3.0-or-later
"""Where can the battery box stand so that its fire leaves the front door free? Balance and gaps for each place, both finalists, six panels.
  python interior/short/battery_places.py      CALCULATED from ASSUMED weights and places. Axle places: trailer thread, 5.50 and 7.50 m behind the hitch"""
import os; os.environ["PANELS"] = "6"
import plan as P, bumper as B, sketch as S
K, k = P.K, S.k; P.run(); LEN = 620; PIN = K.E["pin"]


def share(o, ball, ax):
    return 1 - sum(r[2] * ((ax if r[3] == "axle" else r[3]) - ball) for r in o) / (ax - ball) / sum(r[2] for r in o)


def report(name, o, ball, ax, door, q, note):
    tube = (ax - 450 - 55 - 60 - 50, ax + 450 + 55 + 60 + 50)      # axle tube, 60 mm play, 50 mm clear
    hit = q[0] < tube[1] and q[1] > tube[0]; gap = max(door[0] - q[1], q[0] - door[1])
    print(f"{name:34s} axle {ax}  box {q[0]}-{q[1]}  door {door[0]}-{door[1]}  gap to door {gap:5d}  tubes {'HIT' if hit else 'clear'} ({tube[0]}, {tube[1]})  hitch share {share(o, ball, ax):.3f}  {note}")


def short(q, ax):
    c = K.copy.deepcopy(P.c); b = c["boxes"]["battery box"]["box"]; b[:2] = q; o = K.masses(c); return o


for n, q in (("short, first drawing", (1800, 2420)), ("short, behind the axles", (3680, 4300)), ("short, at the rear wall", (4050, 4670))):
    for ax in (3063, 3113, 3163): report(n, short(q, ax), PIN, ax, P.c["door"], q, "")
for ax in (3163, 3230): q = (ax + 617, ax + 617 + LEN); report("short, close behind the axles", short(q, ax), PIN, ax, P.c["door"], q, "")
DRAWN = (3970, 4590)
for door in ((3175, 3935), (2700, 3460), (2600, 3360)):
    for n, q in (("bumper, first drawing", DRAWN), ("bumper, axle at 7.50 m", (3775, 4395)), ("bumper, behind the axles", (5685, 6305))):
        B.BATTERY = q; o = B.rows(500); [report(n, o, -2437, ax, door, q, "") for ax in (5063, 5199)]
for ax in (5063, 5199, 5263, 5300):
    q = B.BATTERY = (ax + 617, ax + 617 + LEN); report("bumper, close behind the axles", B.rows(500), -2437, ax, (3175, 3935), q, "")
