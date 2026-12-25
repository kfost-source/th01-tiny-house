# Gas duct of the floor battery: the mechanical parts

2026-12-25. **DRAFT for the pack thread and ICD-14.** Plain mechanics only: tube, slope, folding pipe, checks, weight. **Whether the arrangement protects anybody is not decided here;** see [fire-engineer-questions.md](fire-engineer-questions.md). Nothing drawn or tested. Sizes of the trays: `sim/floor-pack/pack.yaml`, branch `gate2/floor-pack`, 471623c. If the modules move, places and lengths below change.

| Part | Proposal | Label |
| --- | --- | --- |
| Tube | One for each half, never joined. 80 mm inside, **1.0 mm stainless steel, 316 grade** | ASSUMED. Pressure asks for almost nothing (0.4 N/mm² at 10 kPa); stones, salt and shaking set the wall |
| Joints | Welded or clamped flanges with flat seals. No push-fit, no flexible hose except one short metal bellows between module and frame | ASSUMED |
| Bends | Four at most, radius 120 mm or more, no T-piece except the tray's branch | ASSUMED |
| Slope | Falls 20 mm a metre **away from the module** to the foot of the rear wall: 46 mm over 2.3 m | CALCULATED |
| Drain | At that lowest point, a **screw cap, no float valve:** it holds the duct's pressure and cannot stick open. Emptied monthly and before frost | ASSUMED. Replaces the float in the vent page |
| Hold | Clamps every 0.5 m to the frame, none to the floor panel; 20 mm of air to foam, cables and tanks | ASSUMED; heat on neighbours not calculated |
| Riser | Outside on the rear wall, one near each rear corner, clear of glass door, lamps and the legal width | Layout must confirm |

## The folding pipe

- 1.5 m long, joint at the roof edge. **For the road it hangs down against the rear wall,** so it adds no height; a catch holds it at the lower end. Up, its end is about 4.9 to 5.0 m above the road.
- Joint: two flanges pressed together by a lever, with a flat seal. A pipe that is not fully upright cannot be locked.
- Wind on one pipe: 57 N and 43 Nm in a 22 m/s gust, 241 N and 180 Nm at 45 m/s (CALCULATED, drag 1.2 ASSUMED). Joint and wall fixing must take that; not designed. Shaking on the road not looked at.
- Before raising it: look up for branches and power lines. The raised pipe is the highest metal on the house: **lightning is open,** electrical thread.

## Frost, insects, rain

- Light hinged cap that opens by itself, and 10 mm steel mesh below it. Finer mesh ices up sooner.
- Look at cap and mesh yearly, after ice storms, and before the first night after storage.

## How the house knows

| Check | When | Finds | Does not find |
| --- | --- | --- | --- |
| **Switch at the lever,** wired so that a broken wire counts as "down" | Always | Pipe not locked | Blocked pipe, leak |
| **Blow test:** 20 L/s of clean air behind the filter, one minute. Clear tube about 50 Pa (CALCULATED) | Each evening | Blocked pipe; pipe missing | **Small leaks** |
| **Plug test:** test plug in the mouth, pump to 1 kPa, watch for five minutes | Each set-up and yearly | Leaks at joints and drain | |

A flap behind the test fan must hold the duct's full pressure. **If a check fails: nobody sleeps aboard,** and the alarm says why, without the home server.

**The plug must come out again.** It has a long red flag, and the evening blow test finds it if forgotten.

## Weight

| | Both halves, kg |
| --- | --- |
| Tubes, 7 m each, 1.0 mm (0.6 mm: 17; 1.5 mm: 42) | 28 |
| Pipes and joints | 8 |
| Membranes, flaps, fan, switch | 5 |
| Filters with cases, if used | 32 |
| **Total** | **73, without filters 41** |

Tubes CALCULATED, the rest ASSUMED.

**Checks:** author only.
