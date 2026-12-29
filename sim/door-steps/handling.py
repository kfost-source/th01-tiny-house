# SPDX-License-Identifier: GPL-3.0-or-later
"""Taking a flight off and hanging it with a stand on wheels (SAF-40, DEC-092). Hand sums on the folded packet, CALCULATED from the ASSUMED sections of steps.yaml. mm, kg; u outward from the holder's outer face, z over the road, as there.
The stand's carriage takes the flight by the flat heads of its pivots: hook 1 under tread 2's rear pivots, hook 2 under tread 1's front pivots once the flight is folded. The middle of its weight lies between the two, so it can neither tip nor slide on the stand. For the way through the door it comes down onto rollers at the carriage; its middle is over the sill before the links leave them, so no hand carries.
  python sim/door-steps/handling.py"""
from math import atan, cos, degrees, hypot, radians, sin, tan
import steps as S
STAND = dict(clear=830, tube=40, high=1250, foot=450, kg=18.0, bar_u=30, rollers=60)      # clear width between the uprights, their height, wheels' contact to each side along u, weight, rollers to each side of the uprights' line; nearest the uprights come to the house, outside the guard bar, whose outer face is at u -9
SILL = dict(u=-203, z=845, block=58, inner=-500, outer=180, over=10)      # wall's outer face; blocks under the lower links, places from the packet's middle; the outer pair hangs on hinges, swung up, and springs down once past the rollers; air over the sill
STAY = dict(wall=280, leaf=350, wide=150, load=890, factor=1.5, pipe=((380, 590), 112))      # glass door: eyes' distances from the hinge line on wall and leaf; second position, degrees; push at the leaf's outer edge, N; battery gas pipes on the wall, from and to off the hinge line, how far they stand out
SLOPE = .05                                        # greatest slope of the ground, chosen


def parts():
    """The bare flight as (kg, place along u, folded and hanging): plate, three treads, links, bands."""
    w = S.weights(); D = S.D; c = cos(S.FOLD); mid = S.A0 + S.GAP / 2; area = 3 * D["treads"]["deep"] + 372
    g = w["plate and three gratings"]; bar = w["eight crossbars"] / 8; pin = (w["16 pivots with plugs and bushings"] + w["eight tie bars"]) / 4; fill = w["fillers in the first tread's rear crossbar and the plate's front one"] / 2; cage = w["two sockets with cages"] / 2
    rows = [(g * 372 / area + 2 * bar + pin + fill + w["third bar under the plate"] + w["four slings, clips, quick pins"], mid - 30)]
    for i in (1, 2, 3): rows.append((g * D["treads"]["deep"] / area + 2 * bar + pin + (fill if i == 1 else 0) + (cage if i in D["rail"]["posts_on"] else 0), mid + S.ALONG[i] * c))
    rows.append((w["four links"] + w["fillers in the four links"], mid + S.ALL / 2 * c)); rows.append((w["four bands on the posts, two knee frames"], mid + S.ALL / 2 * c)); return rows


def bare(): return sum(k for k, _ in parts())
def middle(): return sum(k * u for k, u in parts()) / bare()
def pivot(side, level, angle=None):
    """u, z of a pivot, hanging at the holders."""
    a = S.FOLD if angle is None else angle; return S.A0 + (S.GAP if side == "B" else 0) + S.ALONG[level] * cos(a), S.D["plate"]["pivots_z"] - S.ALONG[level] * sin(a)


def study():
    m, u = bare(), middle(); rows = parts(); mid = S.A0 + S.GAP / 2; h1, h2 = pivot("A", 2), pivot("B", 1); down = pivot("A", 2, S.LEVEL)
    folding = sum(k * (x - mid) for k, x in rows[1:]) / (S.ALONG[2] * cos(S.FOLD))      # winch's pull at hook 1 to fold, plate still on the holders
    lift = SILL["z"] + SILL["block"] + SILL["over"] + S.LK["high"] / 2; b = STAND["bar_u"]; past = S.A0 + (S.ALL + 48) * cos(S.FOLD) - u      # pivots' height over the sill; lower links' outer end from the middle
    return dict(bare=m, middle=u, hook_1_u=h1[0], hook_1_z=h1[1], hook_2_u=h2[0], hook_2_z=h2[1], hook_1_z_at_start=down[1], stand_follows=h1[0] - down[0], winch_folding=folding, winch_all=m + 3, pull_out_free=S.D["holder"]["arm_u"][1] - S.D["plate"]["u"][0], hook_1_over_sill=lift,
                inner_block_inside=SILL["u"] - (b + SILL["inner"]), shoes_down_after=SILL["outer"] + STAND["rollers"] + 20, shoes_on_sill_after=b + SILL["outer"] - SILL["u"], rollers_until=past + STAND["rollers"], middle_inside_then=SILL["u"] - (b - past - STAND["rollers"]), push=m * .3)


def tip():
    """Level push at the packet, kg, that lifts a wheel of the stand at its highest place on the greatest slope: out from the house, along the wall."""
    q = study(); w = q["bare"] + STAND["kg"]; return w * (STAND["foot"] / q["hook_1_over_sill"] - SLOPE), w * ((STAND["clear"] + STAND["tube"]) / 2 / q["hook_1_over_sill"] - SLOPE)


def clear():
    """Room beside the uprights, mm: to the outdoor units on the door side, to the board under the flight's wheels, to the pivots' heads, height under the holders for the feet."""
    v = STAND["clear"] / 2; return dict(units=1560 - 1080 - v - STAND["tube"], board=v - S.D["foot"]["board"][1] / 2, heads=v - S.LK["v"] - S.LK["wide"] / 2 - S.D["pivot"]["head"])


def stay():
    """The glass door's two bars between one eye on the wall and one on the leaf: lengths, how far the first slides on the leaf between shut and 90 degrees, force at 90 degrees with the factor, its pull out of the wall, N; air between the leaf's outer face and the gas pipes at the second position."""
    s = STAY; w, l = s["wall"], s["leaf"]; a = radians(180 - s["wide"]); long = hypot(w, l); force = s["load"] * S.D["doors"]["rear"]["leaf"] / (w * l / long) * s["factor"]
    return dict(long_bar=long, slides_from=long - w, short_bar=hypot(l * cos(a) - w, l * sin(a)), force=force, out_of_wall=force * l / long, leaf_to_pipes=s["pipe"][0][0] * tan(a) - s["pipe"][1], touches_at=180 - degrees(atan(s["pipe"][1] / s["pipe"][0][0])))


def report():
    a, c = tip(); out = ["CALCULATED by handling.py from ASSUMED sections. Design stage, trial with a dummy planned.", ""]
    return "\n".join(out + [f"  {k}: {v:.1f}" for k, v in (study() | {"tips_along": a, "tips_across": c} | {"room_" + k: v for k, v in clear().items()} | {"stay_" + k: v for k, v in stay().items()}).items()]) + "\n"


if __name__ == "__main__":
    text = report(); print(text); (S.HERE / "handling.txt").write_text(text, encoding="utf-8", newline="\n")
