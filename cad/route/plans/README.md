# Plan files: one house, one file

`models/house.py` draws a whole house from one of these files and `params/th01.yaml`. No length of a house stands in the script.

```text
python cad/route/plan.py cad/route/plans/dummy-step.yaml              what is missing or impossible in the file, in words
python cad/route/build.py house --plan cad/route/plans/dummy-step.yaml   draw it, match check, clash check
python cad/route/house_weights.py cad/route/plans/dummy-step.yaml     weights beside the plan's list, load on the hitch
```

`dummy-step.yaml` (with a floor over the truck) and `dummy-flat.yaml` (one level) are the examples to copy. They are made-up bodies, not TH-01.

**A house that is not final cannot be released or uploaded.** It needs `status: final` and `final: {date: 2026-12-31, decision: DEC-123}`, a real date and a decision that is in `decisions/`. Until then `build.py` only writes to `_scratch`. An upload starts only after every other check has passed. The only other bodies that may leave are the two examples, exactly as they stand here.

**What a house must also pass:** travel width and height; length from `ends.front` to `ends.rear`; the weight cap, line by line with the largest of drawn, plan and budget; and the share on the hitch, empty and loaded. The limits are those of the parameter file in use, so a plan for another trailer needs that trailer's file (`TH01_PARAMS`).

## Axes

Millimeters. x from the inside of the lower room's front wall to the rear, y from the inside of the sun-side wall to the far side, z from the finished lower floor up. The floor over the truck has negative x. These are the axes of `interior/concepts.yaml`.

## Keys

| Key | Meaning |
| --- | --- |
| `name`, `status`, `final`, `dummy` | Small letters, digits, hyphens; `trial` or `final`; date and decision; `dummy: true` only in the two examples |
| `sizes_are` | Always `finished hole`: the opening after its edge is closed. The visible glass is 70 mm smaller on every side of a window (frame 65, gap 5) and 45 mm at the skylight |
| `coupler_x` | Hitch pin or ball |
| `ends` | `front` and `rear`: x of the foremost point of the coupler and of the rearmost light, trim or guard. The frame is still to be drawn, so the length is checked from these |
| `body` | Inside `length`, `width`, `height` of the lower room, `floor_above_road`, and `deck: {front, floor}` or `null` |
| `wheels` | Finished covers in the room: `x` from and to, `inward` from the wall, `top` above the floor. Both sides the same |
| `openings` | `name`, `kind`, `side`, `u`, `v`, `opens`. `u, v` are x, z on sides `sun` and `far`; y, z on `front`, `rear` and `step` (wall under the deck); x, y on `roof` and `floor`. Kinds: `window`, `skylight`, `door`, `hatch`, `hole` (ducts, vents, drains) |
| `blocks` | Everything that stands in, under or on the house, see below |
| `undrawn` | Every weight without a part: `line` (budget line, or `cargo` and `travel_water`), `item`, `kg`, `at: [x, y, z]` of its middle. Both loads are needed, split by place, or the load on the hitch is wrong |
| `list_kg` | The plan's own total per budget line, to compare with |
| `axle` | `x` of the middle between the axles. Their own weight goes in `undrawn` at that x |

## Blocks

| Key | Meaning |
| --- | --- |
| `kind` | `space`: an outline from the plan. `parts`: real loose parts from `models/equipment.py` and `models/devices.py`, named in `use`, stacked upward from the low corner of the box. `battery`: box with six packs, arranged by the script |
| `boxes` | One or more `[x0, x1, y0, y1, z0, z1]`; several make one stepped part. `parts` and `battery` take one |
| `number` | Part number, not for `parts` |
| `kg` | `{budget line: kg}`. The line of the part number is drawn; shares of other lines are counted as still to be drawn, at the middle of the block |
| `label` | Where the weight of a `space` comes from: ASSUMED, CALCULATED, SOURCED, SIMULATED or MEASURED |
| `more_places` | Shifts `[x, y, z]` of further copies; `kg` is for all together |
| `travel: false` | Not there on the road |
| `home` | Shift `[x, y, z]` of its place at home, or `false` if it is not there. Without it, it stays where it is |
| `inside` | Names of blocks that hold it completely, on purpose. Every other overlap is a clash, and so is a block that sticks out |
| `turn` | 90, 180 or 270 degrees, for `parts` |

A `battery` stays where it is: no copies, no home place. Keys that a kind does not use are refused.

Openings stay at least 40 mm apart (ASSUMED) and clear of the wheel covers. The wider strips of wall that the shell study wants (300 mm between openings and to an end corner, 500 mm to the step corner, `interior/concepts.yaml`) are named as `look` in a trial and refused in a final plan.

Outlines that stand against a wall are notched for the 40 x 40 x 2 mm inside angles, and the build says which. A block that an angle would run through is refused. Real parts are not: they must keep clear.
The lower leg of the floor angle runs on under the front door; its upright leg stops there, because the skirt of the sill takes its place.
Still to be drawn, because nothing is agreed: frame, glue strips on it, doublers at the step, frames of door and hatch, leaf of the hatch.
