# Plumbing: six open points

2026-12-27, floor plan 5, shared numbers revision 27. Design stage: CALCULATED on paper, tried against the 3D model; trials with water and frost come next. It follows [DEC-066](../../decisions/DEC-066.md) and counts before [three plumbing points](plumbing-three-points.md) where the two differ.

**Result:**

1. **Frost: on paper every pipe that the front, kitchen and water bay valves empty is still at 1.0 °C or more when they open, at -37 °C outdoors, with the linen cabinet packed and both openings of its strip covered.** The new heat sum also shows that the older page was too kind: **as drawn until now the lowest bend, in the very corner, would have been at -3.4 °C.** Three changes cure it: pipes cut across the corner, metal from the corner to both valves, thicker foam. **SAF-22 stays unmet** until a trial in real cold.
2. **The front valve box is closed against the gap behind the shower's sheets,** has a hood that comes off by hand and a rubber ring, and its floor leads leaks into the shower.
3. **The rooms unit's drain gets a dry flap indoors** and keeps its own way outdoors, so that a full dirty tank still leaves one unit cooling (SAF-21). The trays' tee, the capped floor funnel and the tank's room are checked: **in frost the rear tank lasts 1.3 to 1.6 days.**
4. **The house valve stays ahead of the water lamp. A vessel of 0.16 L behind the lamp** gives the first water of each tap; pressure switch and flow switch have places and settings.
5. **Leak tapes: two dishes confirmed, one replaced by a tray under the whole water bay, two tapes added,** drip rings on the pipes.
6. **CAD has places for every part named below. One clash found: the 25 L tank under the stairs stands where the mixer and its coil have to go.** Proposed: the tank stands upright against the front wall.

**Weight: 1.2 kg more (ASSUMED). The likely sum becomes 5,667 kg of 5,670;** the middle of the estimates rises as much, to about 5,754, 84 over.

Numbers in `water/plumbing/plumbing.yaml`; sums in `frost_grid.py`, `open_points.py`, `empties.py`, `ceiling_fit.py`. x from the front wall, y from the sun wall, z over the lower floor, mm.

## 1. Frost

`frost_grid.py` cuts the house level and lets heat flow through walls, foam, sheets and gaps on a grid of 5 mm. Each place gets a share: 0 is as warm as the room, 1 as cold as outdoors. A valve protects a pipe as long as its own share is about as large as the pipe's.

| Share, linen cabinet packed, strip covered | Draft 11 | **Now** |
| --- | --- | --- |
| **Lowest bend of both pipes** | 0.287, in the corner at 20/20 | **0.244, at 70/70** |
| Pipe behind the packed linen cabinet | 0.213 | 0.213 |
| Linen cabinet's strip | 0.087 to 0.109 | the same |
| Heater bay, places for the pipes | 0.086 to 0.152 | the same; its cold corner (0.251) stays free of pipes |
| **Frost valves DV-110, DV-111** | 0.172, 0.178 | **0.242, 0.244** |

Coldest pipe when the valve opens, 1 °C late (at 2 °C instead of 3):

| | -10 °C outdoors | -20 °C | -37 °C |
| --- | --- | --- | --- |
| Draft 11 | 0.3 | -1.1 | **-3.4** |
| **Front, now** | 2.0 | 1.9 | **1.9** |
| Front, metal at the valves come loose | 1.9 | 1.8 | 1.6 |
| Kitchen, sink cupboard packed and tight | 1.7 | 1.4 | **1.0** |
| Water bay | 2.3 | 2.6 | 3.0 |

- **Tried as well:** cabinet empty, air that turns over in the gaps, walls that lose a third more, both together, box open to the gap. Front 1.6 °C or more, kitchen 0.6 with the poor walls.
- **Another room may be colder than the bath** by 3.1 °C (at -10) to 4.4 °C (at -37) before a pipe there reaches 0 °C; 2.4 with the metal loose.
- **The strip's openings are now a comfort only.** Grilles and rails may go.

**What changes in the corner:** the pipes leave the sun wall at x 118 and run slanting to 70/70, then to the front wall at 20/118. Aluminium of 2 mm, 70 high, z 190 to 260, lies on both walls from their corner and ends in a clamp round each valve body, under the pipes; the alarm sensor is screwed to it. Foam on the shower's side 20 mm instead of 15.

**The price: the valves open and the alarm sounds in a warmer room.**

| Outdoors | Front valves open at a room of | Frost alarm at a room of (18 °C in draft 11's page at -37) |
| --- | --- | --- |
| -10 °C | 7.1 °C | 9.9 °C |
| -20 °C | 10.3 °C | 13.1 °C |
| -37 °C | 15.7 °C | **18.6 °C** |

- **The sink cupboard, packed and tight, would open its valves in a room of 15 °C at -20 °C, and of 24 °C at -37.** Two openings of 100 cm², in the plinth and under the worktop, bring that to 10 and 15 °C if air then climbs along the wall. Without them the fault is on the safe side: about 1 L runs into the dirty tank and the alarm sounds.
- **Outside this sum:** draughts, sun, wet foam, screws, and heat that flows up or down. **Trial (VT-13): thermometers on the lowest bend, behind the packed cabinet, in the strip, at the check valve in the heater bay, on both valves; the pipes empty, the heating off on a cold night.** Passed when no pipe is colder than its valve by more than 1 °C.
- A stuck valve still leaves about 1 L in the front pipes, and slow hands still need 11.9 of 10 minutes to drain.

**Other cures looked at:** thicker foam alone (opens in a room of 19 °C at -37 and leaves the corner bend colder than the valve); a third valve in the linen strip (its water has no way out there); metal lining in the strip and behind the cabinet (helps, but the packed cabinet already passes without it).

## 2. The front valve box

Outside x 43 to 138, y 43 to 128, z 130 to 370, as before.

- **Closed behind:** a strip of foam 20 mm between sheets and walls round the opening, at x 118 to 138 and y 108 to 128, with a floor and a top, glued to walls and sheets. Water from the box has no way behind the sheets.
- **Pipes come in through sleeves** of 25 mm that fall inward and start 30 mm ahead of the strip: water that runs along a pipe ends in the box.
- **Hood in one piece with its foam:** pull off two knobs, undo two captive thumb screws, lift it off. Flange of 12 mm on both sheets with a soft rubber ring of 4 mm; the shafts pass rubber bushes. Then 103 mm across and 208 high are free, enough for one hand and a valve with pushed joints.
- **Floor:** falls to the shield round both outlets. A leaking joint drips into the shower, where it is seen. A leak of 0.5 L/min there has no tape: it runs down the drain until somebody looks or the flow meter's rule for leaks shuts the water.
- **Test:** shower spray on the box for 10 minutes, then 0.5 L poured into it: dry behind the sheets both times.

## 3. Rooms unit's drain, warm trays and the rear dirty tank

**The rooms unit keeps its own hole at 4,440/110.** Joined to the trays' way it would hang on the same tank as the garden unit: one full tank or one blocked pipe would stop both units' cooling (SAF-21). New is a dry flap in the stub, z 15 to 115, indoors where it stays warm: closed against cold air, insects and smell, opened by a few millimetres of water. The funnel's rim rises from 120 to 150 mm, 43 under the hose. Stuck shut, the flap fills the funnel and its contact stops this one unit. Candidate: a waterless trap for climate units, 3/4 in, $37 ([shop page](https://www.supplyhouse.com/DiversiTech-WTRAP-Asurity-3-4-Waterless-Trap)); whether it works upright under 35 mm of water has to be tried. Under 5 °C outdoors this unit still does no drying.

**The trays' way stays as house draft 12 draws it:** through the wall, dry trap, backwater valve, branch on the sink's drain at 4,340/1,635, z 87 to 133, behind the sink's own trap. **The sink's drain bends 45 mm higher for it,** from 4,456/1,851/225 to 4,340/1,635/175 instead of 180 and 130: the branch now sits on straight pipe between bend (135) and cupboard floor (85). The kitchen's frost line joins at 4,398/1,743/200, still falling. Kitchen, trays' drain and plumbing files carry the new heights.

| Rear dirty tank, 63 L to its stop | Lasts |
| --- | --- |
| Kitchen water only, 21 L a day | 3.0 days |
| Trays at their most, 15 L a day | 1.8 days |
| Warm season, garden unit takes half the caught water | 2.4 to 2.8 days |
| **Frost: trays at their most and the garden unit dries alone** | **1.3 days (Atlanta) to 1.6 (Denver)** |

- **After the stop** 7 L are left, 10 hours of meltwater. The stop rests the garden unit's cooling and drying; the trays run on. So the message at 75% under 3 °C stays needed.
- **If nobody empties it,** water rises in the pipes to the trays' notch at z 285. **The capped floor funnel D9 becomes a screwed plug with a rubber ring,** tight to 0.1 bar; the water pushes on it with only 4 N. The tank's lid then carries about 10 N/mm² where its walls stand farthest apart, 280 mm; polyethylene gives way at about 20 (from memory). Hours, no weeks.
- **Warmth:** 15 L of meltwater a day cost 3 W to bring from 1 to 5 °C. One mat of 60 W then holds 5 °C down to -27 °C in still air instead of -28.
- **Still open:** the tank's vent has to end higher than z 310, or the full tank runs out there.

## 4. Switches, lamp, pressure tank

**The house valve XV-102 stays ahead of the lamp.** Behind it, valve, air inlet and drain would need a second set, and a dead end would stand full of water that has yet to pass the lamp. Instead a stainless vessel of 0.16 L, AC-103, stands behind the lamp.

| | Setting | What it does |
| --- | --- | --- |
| Pump | 1.4 to 2.7 bar | as before |
| Pressure tank AC-101, 8 L, at 4,547/113 | gas 1.2 bar | 0.7 to 3.2 L for the night, by the pressure at bedtime |
| **Vessel AC-103,** behind the lamp | gas 0.8 bar | **31 to 74 mL at once, past the lamp earlier; at 6 L/min that covers 0.3 to 0.7 s** of the second in which the lamp lights |
| **Pressure switch PS-102,** same tee | shuts at 0.9 bar falling, opens at 1.2 rising, each within 0.1 | "water is wanted"; both under the pump's start |
| **Flow switch FS-102,** between XV-102 and the flow meter | 0.57 L/min within 20% | holds the lamp on while a slow tap runs |

- **Water in the pipes ahead of the lamp stands still until the valve opens,** because the vessel serves the tap first. Under 1 mL may creep past the dark lamp (ASSUMED).
- **Pipes shut in by the valve:** warmed from 10 to 30 °C they rise to 3.2 bar, under the relief valve's 4; without the vessel about 9. Cooled by 10 °C they stay at 1.3 bar, over the switch, so a cool night calls no lamp.
- **A tap that drips 1 mL a minute** calls lamp and valve every 31 to 74 minutes. A thin stream under 0.57 L/min still makes them come and go about once a minute.
- **Heater with the house valve shut:** its water grows into its own vessel AC-102, 3.1 bar from 8 to 65 °C. The check valve before it holds that apart in every state, so the night changes nothing.
- **A house valve stuck open can be found:** the flow meter FT-101 stands behind it. **It counts more than 0.2 L while XV-102 has no power: alarm, main valve and pump off.** Asked of the control program.
- **To find before buying:** gap of the pressure switch, contacts for milliamps, US drinking water listing of all three, setting of the flow switch for water that runs downward, and whether it empties.

## 5. Leak tapes

| Place | Answer |
| --- | --- |
| Foot of the bath cover, dish 1,124 to 1,178, 858 to 904 | **Confirmed, with a rubber ring round each pipe** 60 mm over its bend, cut slanting, low side at y 899. Without it water runs along the bath pipe past the dish |
| Behind the sink cupboard, dish 4,340 to 4,418, 2,102 to 2,142 | **Confirmed** |
| Water bay floor, dish 4,380 to 4,424, 3 to 84 | **Replaced:** it caught the riser only. Now a tray 4,380 to 4,634, 3 to 218, rim 20, under pump, filter, tank and lamp, collars round both holes |
| **New: floor of the sink cupboard** | Lip of 10 mm, front feet 3 mm higher, tape along the rear edge. It holds about 1.5 L; the 0.3 L that a stopped garden unit still drips stays there |
| **New: floor behind the shower's sheets,** 3 to 38, 44 to 150 | For a leak along the pipes behind the sheets |

All five shut the water only; cooling goes on.

## 6. Places for CAD

Tried against the 1,896 parts of [house draft 12](../gate-2/house-draft-v12.md) (older drawings of the same pieces left out): **0 overlaps.** The sizes of pump, filter, valves and lamp are ASSUMED until products are chosen.

**Water bay,** middle of the port, x/y/z:

| Part | Place | Outline |
| --- | --- | --- |
| Suction foot SJ, pump P-101, tee PO | 4,500/180/85, 4,475/168/220, 4,475/140/200 | pump upright, 4,425 to 4,525, 118 to 216, 220 to 440 |
| Pressure tank AC-101 | 4,547/113/530 | 206 across, z 560 to 895; **strap at z 650 and 800, inserts in the sun wall at x 4,440 and 4,654.** Its T-piece stands in the line, so all water flows past it |
| Filter F-101, air inlet VB-104 | 4,590/150/420, 4,590/45/450 | 4,531 to 4,649, 95 to 213, 120 to 455 |
| House valve XV-102, air inlet VB-102 | 4,590/45/450, 4,530/45/450 | valve 4,555 to 4,625, 15 to 85, 420 to 510 |
| Flow switch FS-102, flow meter FT-101, lamp UV-101 | 4,530/45, z 420, 400, 300 | lamp 4,500 to 4,560, 15 to 75, 200 to 380 |
| Vessel AC-103 with PS-102 | 4,457/45/265 | 4,419 to 4,496, 7 to 84, 265 to 360 |
| Drains DV-106, 104, 102, lying | 4,600/150, 4,560/170, 4,520/110, z 40 | outlets over the hole at 4,560/110 |

**Front corner:** DV-110 from 70/70/300 by 99/64/284 to 99/64/262; DV-111 from 70/70/335 by 86/86/328, 86/86/284, 62/89/276 to 62/89/262; bodies 75 high; outlets in `corner_drain`. The model's pipes and valves there follow already; metal, strip, sleeves and hood are still to be drawn.

**Taps:** shower valve on the front wall at 20/440/1,100, fed from 20/420/320 and 20/460/365, head at z 2,050. Basin: cold 1,165/884/355, 1,155/850/420, 1,130/800/650; hot 1,147/873/390, 1,132/850/450, 1,106/800/650. Kitchen: both drops go up from z 470 to 640, over the wall rail, then to 4,440/2,082 and 4,440/2,056.

**Traps:** kitchen line, lying trap y 2,005 to 1,885 and backwater valve y 1,865 to 1,800 as drawn; branch of the trays at 4,340/1,635, z 87 to 133, on the raised bend.

**Heater bay.** Pipes come through the stair wall at x 20, z 395 (cold) and 421 (hot), over the heater's box, whose top is at 380.

- **The clash:** mixer, both hot valves and the coil of 7.2 m need heights of 385 to 665. The 25 L tank (x 10 to 470, z 440 to 610) fills them.
- **Proposed: the tank stands upright, x 10 to 223, y 1,650 to 2,140, z 440 to 735,** the same 28 L. Its legs change with it. **Garden and layout have to agree.**
- Coil: middle 350/1,775, 225 across, 11 turns, z 387 to 583, falling all the way. Second hot valve XV-106 inside it. Mixer 350/1,990, first hot valve 420/2,010, check valve CV-101 290/2,050, garden valve XV-104 440/1,920.
- **Still without a place:** the outlet of the heater's frost drains DV-103 and 107, 16 L of up to 65 °C. The front dirty tank has 13 L free over its stop, too little, so it needs a hole in the floor that layout and frame agree on.

## Weight

| | kg |
| --- | --- |
| Metal from the corner to both valves (CALCULATED) | 0.20 |
| Strip, flange, rubber ring 0.15; thicker foam 0.05 | 0.20 |
| Tray in the water bay 0.10; tapes, rings, lip 0.15 | 0.25 |
| Dry flap | 0.05 |
| Vessel behind the lamp ([maker's sheet](https://www.altecnic.co.uk/wp/wp-content/uploads/2025/01/PV016E-St-Expansion-Vessel-Data-Sheet.pdf), 0.204) | 0.20 |
| Pressure switch, flow switch, tee 0.35; pipe 0.07 | 0.42 |
| Grilles and rails of the linen strip go | -0.10 |
| **Together** (ASSUMED but the two named) | **1.2** |

**Could come out, none taken:** 5 L vessels in place of both 8 L ones, about 1.0 (enough by the sums, no product found yet); a spare air inlet at the basin 0.15; the flow switch 0.15, for a pulsing slow tap.

## For the others

- **CAD:** section 6; the sink drain's bend is already 45 mm higher in `kitchen.yaml`, `outdoor_units.yaml` and `ceiling_water.yaml`; metal, strip, sleeves and hood of the front box; tray and tapes of section 5; flap and higher funnel in the water bay; screwed plug D9; two openings of 100 cm² at the sink cupboard; the linen strip's grilles and rails out.
- **Wiring:** PS-102 and FS-102 as told in lines 917 and 918; XV-102 stays where line 906 has it; five tapes instead of three in the chain, one of them behind the shower; a lead from TS-107 to the metal in the front corner.
- **Control program:** the flow meter's rule for a house valve stuck open; frost alarm at a room of up to 19 °C at -37 °C outdoors; message at 75% of the rear tank under 3 °C.
- **Shared numbers:** 1.2 kg; SAF-22's text (on paper 1.0 °C or more with everything covered, trial to come, slow hands and stuck valve stay); failure rows for a flap stuck shut, a vessel AC-103 that has lost its gas (lamp and valve come and go at each drip), metal come loose at the valves; test: spray on the box. Climate asked for a row on a backwater valve that leaks: FM-W38 has it.
- **Garden and layout:** the 25 L tank upright; the heater's drain hole.
- **Interior:** nothing may stand on the sink cupboard's openings.

## Checks

- `empties.py`: every one of 9 sections empties, also with one planted fault caught at a time (`tests/test_plumbing.py`).
- `ceiling_fit.py`: 1,896 parts of draft 12, 108 new pieces, 0 overlaps.
- **Older figures this page replaces:** the frost tables of [three plumbing points](plumbing-three-points.md); its sum took the box to be as cold as the corner, and the grid shows it was warmer.
