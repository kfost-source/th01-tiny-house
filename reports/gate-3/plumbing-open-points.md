# Plumbing: open points

**Wiring has drawn lines 905 to 923 anew by section 4 and names all places of section 5, 2026-12-27: [wiring-hot-lock.md](wiring-hot-lock.md). Hot water stays forbidden until the trial there has passed.**

**Since 2026-12-29 garden and dosing water go into no dirty tank: [their own way outdoors](garden-water-out.md) counts before every line here that says otherwise, the floor plug D9 included.**

2026-12-27, floor plan 5, shared numbers revision 27. Design stage: CALCULATED on paper, tried against the 3D model; trials with water and frost come next. It follows [DEC-066](../../decisions/DEC-066.md) and counts before [three plumbing points](plumbing-three-points.md) where the two differ.

**Result:**

1. **Frost: on paper every pipe that the front, kitchen and water bay valves empty is still at 1.5 °C or more when they open 1 °C late at -37 °C outdoors, with everything packed and every opening covered.** With one thing wrong it is 0.8 °C or more; **with two at once it can be -0.4 °C.** Draft 11 as drawn would have reached -3.4 °C in the very corner. The cure: metal from the walls to all seven valves, pipes cut across the corner, three valves moved. **SAF-22 stays unmet** until a trial in real cold.
2. **Scald, found by the reader of this page: hot water must wait for cold.** The house valve rests shut between draws, the hot valves stand open. So each hot tap would run about 1.3 s on hot water alone, with the two trips as the only guard. **New: both hot valves open only when a pressure switch on the cold side says "there". Until that is wired and tried, hot water stays forbidden** (SAF-18).
3. **The front valve box is closed against the gap behind the shower's sheets,** has a hood that comes off by hand and a rubber ring, and its floor leads leaks into the shower.
4. **The rooms unit's drain gets a dry flap indoors** and keeps its own way outdoors, so that a full dirty tank still leaves one unit cooling (SAF-21). **In frost the rear tank lasts 1.3 to 1.6 days.** **A full tank now runs over at z 181 into the hose of the rear frost drain,** 2.1 m from the rear door; the crest at z 350 of this page's earlier state would have flooded the trays' notch first. **The roof vent has a new way, clear of the garden's filter** ([DEC-080](../../decisions/DEC-080.md)). It meets the distance rule at every door, window and air intake; a service hatch and the size in deep cold stay open, so **SAF-46 stays unmet.**
5. **The house valve stays ahead of the water lamp.** Two vessels of 0.16 L give the first water of cold and hot taps; switches have places and settings.
6. **Leak tapes: two dishes confirmed, one replaced by a tray under the whole water bay, two places added,** drip rings on the pipes.
7. **CAD has places for every part named below. The heater's drain has two ways out since 2026-12-28:** outdoors, or over a weir into the front dirty tank if the flap outdoors sticks. The relief valves end in the same sump. **The heater stays empty until sump, both flaps and hose are built and tried.**
8. **Draining: 8.5 minutes in gloves with linked handles, 11.2 with slow hands,** 10 asked, all by hand sums. Single knobs 10.6 and 14.1; shower pan and pump carried out as well, single knobs: 14.2 in gloves. Two changes brought it down from 10.4: one lever for both heater drains, and a clip on the flush, so that cup and pressure tank run empty (1 minute, ASSUMED) while hands do the garden's tank. **SAF-22 stays unmet** until a trial, and for slow hands.

**Weight: 1.8 kg more (ASSUMED), 0.1 less than this page's earlier state. On draft 12's 5,668 kg the likely sum becomes 5,669.8 of 5,670:** full. **Since then, 2026-12-28: 2.3 kg more** for the roof vent's real length, the heater's drain, front tank's vent, cleaning cap and gauge lines, on the joined list's 5,639: about **5,641 of 5,670.** On draft 12's older list, climate's 0.78 kg less, garden's 0.02 and wiring's 0.4 kg more made 5,669.5. The entry steps need more to come out, see [Weight](#weight).

Numbers in `water/plumbing/plumbing.yaml`; sums in `frost_grid.py`, `plumbing_points.py`, `empties.py`, `ceiling_fit.py`. x from the front wall, y from the sun wall, z over the lower floor, mm.

## 1. Frost

`frost_grid.py` cuts the house level and lets heat flow through walls, foam, sheets and gaps on a grid of 5 mm. Each place gets a share: 0 is as warm as the room, 1 as cold as outdoors. A valve protects a pipe as long as its own share is about as large as the pipe's.

| Share, everything packed, openings covered | Pipe | **Its valve** |
| --- | --- | --- |
| Front, as drawn in draft 11: lowest bend in the corner at 20/20 | 0.287 | 0.172, 0.178 |
| **Front, now:** lowest bend at 70/70 | **0.243** | **0.241, 0.244** |
| Behind the packed linen cabinet; its strip | 0.213; 0.087 to 0.109 | the same |
| Heater bay, places for the pipes | 0.086 to 0.152 | the same; its cold corner (0.251) stays free of pipes |
| **Kitchen,** cold drop; hot drop | 0.396; 0.381 | 0.396; 0.395 |
| **Water bay,** house valve and pressure tank | 0.132 | 0.119 (DV-104) |
| Water bay, behind the house valve; suction | 0.129; 0.094 | 0.122 (DV-102); 0.113 (DV-106) |

Coldest pipe when the valve opens, 1 °C late (at 2 °C instead of 3):

| °C, at outdoors | Front | Kitchen | Water bay |
| --- | --- | --- | --- |
| **As designed,** -10 / -20 / -37 | 2.0 / 1.9 / **1.9** | 2.0 / 2.0 / **2.0** | 1.8 / 1.7 / **1.5** |
| Air stands still in the gaps, half the heat, -37 | 1.8 | 1.9 | 1.3 |
| Walls lose a third more, -37 | 1.8 | 2.0 | 1.3 |
| Valve bodies all of plastic, -37 | 1.3 | 2.0 | 1.3 |
| Metal comes loose, -37 | 1.6 | 1.3 | **0.8** |
| **Two at once:** metal loose and plastic bodies, -37 | 0.9 | 1.7 | 0.6 |
| **Two at once:** metal loose and air stands still, -37 | **-0.4** | 0.1 | -0.3 |
| Draft 11 as drawn, -10 / -20 / -37 | 0.3 / -1.1 / **-3.4** | 1.8 / 1.6 / 1.3 | 1.6 / 1.3 / 0.8 |

- **Tried as well:** cupboards empty, air that turns over, box open to the gap: 1.5 °C or more.
- **Another room may be colder than the bath** by 3.1 °C (at -10) to 4.4 °C (at -37) before a pipe there reaches 0 °C; 2.4 with the metal loose.
- **The linen strip's openings are now a comfort only.** Grilles and rails may go.

**Metal,** aluminium of 1.5 mm, 70 high, flat on the walls and clamped round each valve's body, near its feeler:

- **Front corner:** the pipes leave the sun wall at x 118 and run slanting to 70/70, then to the front wall at 20/118. Metal on both walls, z 190 to 260, under the pipes; the alarm sensor is screwed to it. Foam on the shower's side 20 mm instead of 15.
- **Water bay:** z 40 to 110 from the outer corner along both walls, out to all three drains. DV-104 and DV-106 change places, DV-102 moves 20 mm.
- **Sink cupboard:** z 385 to 455 on the far wall behind both drops, out to DV-108 and 109.

**The price: valves open and the alarm sounds in a warmer room,** and a person can shut a frost valve again only when it is over 7 °C itself:

| Room, °C, at -10 / -20 / -37 outdoors | Alarm stops the water | Valve opens | Valve can be shut again |
| --- | --- | --- | --- |
| Front | 9.9 / 13.1 / **18.6** | 7.1 / 10.3 / 15.7 | 12.5 / 15.7 / 21.2 |
| Sink cupboard, openings free | 9.2 / 12.0 / 16.7 | 6.6 / 9.4 / 14.2 | 11.8 / 14.5 / 19.3 |
| **Sink cupboard, packed and covered** | 14.8 / **21.4 / 32.5** | 11.5 / 18.1 / 29.2 | 18.1 / 24.7 / 35.8 |
| Water bay | 7.1 / 8.5 / 10.8 | 4.8 / 6.2 / 8.5 | 9.4 / 10.7 / 13.1 |

- **So the sink cupboard's openings are required:** two of 100 cm², in the plinth and under the worktop, and a rail that keeps goods 60 mm off the rear. Covered, the house would lose its water in a room of 21 °C at -20 °C, and people would learn to defeat the alarm. The sum counts a fifth of the 1.5 L/s of air that a hand estimate gives.
- **Bath and kitchen stay at 20 °C or more when it is colder than -20 °C outdoors.** To shut the front valves again at -37 °C the bath needs 22 °C.
- **If the kitchen's sensor fails too,** an open valve is fed by the pump until "pressure low" stops it.
- **Outside this sum:** the way up and down (metal is counted as tall as the room), the suction pipe under the dosing machine, pipes above the cabinets, draughts, sun, wet foam, screws, and heat that flows up or down. **Trial (VT-13): thermometers on the lowest bend, behind the packed cabinet, in the strip, at the check valve in the heater bay, on both valves; the pipes empty, the heating off on a cold night.** Passed when every pipe stays within 1 °C of its own valve.
- A stuck valve still leaves about 1 L in the front pipes, and slow hands need 11.2 minutes to drain, 10 asked.

**Other cures looked at:** thicker foam alone (opens in a room of 19 °C at -37 and leaves the corner bend colder than the valve); a third valve in the linen strip (its water has no way out there); metal lining in the strip and behind the cabinet (helps, but the packed cabinet already passes without it).

## 2. The front valve box

Outside x 43 to 138, y 43 to 128, z 130 to 370, as before.

- **Closed behind:** a strip of foam 20 mm between sheets and walls round the opening, at x 118 to 138 and y 108 to 128, with a floor and a top, glued to walls and sheets. Water from the box has no way behind the sheets.
- **Pipes come in through sleeves** of 25 mm that fall inward and start 30 mm ahead of the strip: water that runs along a pipe ends in the box.
- **Hood in one piece with its foam:** pull off two knobs, undo two captive thumb screws, lift it off. Flange of 12 mm on both sheets with a soft rubber ring of 4 mm; the shafts pass rubber bushes. Then 103 mm across the corner and 208 high are free: tight, for one hand and a valve with pushed joints; a mock-up decides.
- **Floor:** falls to the shield round both outlets. A leaking joint drips into the shower, where it is seen. A leak of 0.5 L/min there has no tape: it runs down the drain until somebody looks or the flow meter's rule for leaks shuts the water.
- **Test:** shower spray on the box for 10 minutes, then 0.5 L poured into it: dry behind the sheets both times.

## 3. Rooms unit's drain, warm trays and the rear dirty tank

**The rooms unit keeps its own hole at 4,440/110.** Joined to the trays' way it would hang on the same tank as the garden unit: one full tank or one blocked pipe would stop both units' cooling (SAF-21). New is a dry flap in the stub, z 15 to 97, indoors where it stays warm: closed against cold air, insects and smell, opened by a few millimetres of water. The funnel's rim rises from 120 to 150 mm, 43 under the hose. **It can be reached from indoors on paper:** with the bay's front open, a tube or flat fingers (70 by 38 mm) pass under the pump to the rim, and funnel and flap, two push-in pieces, lift one after the other over the suction pipe and come out forward (`plumbing_points.py`). For that the flap is at most 82 mm tall and the suction pipe drops to z 90 right behind the overflow; 3 mm are left under the pump's tee. A whole hand is too thick; the mock-up decides. Stuck shut, the flap fills the funnel and its contact stops this one unit. Candidate: a waterless trap for climate units, 3/4 in, $37 ([shop page](https://www.supplyhouse.com/DiversiTech-WTRAP-Asurity-3-4-Waterless-Trap)); whether it works upright under 35 mm of water has to be tried. Under 5 °C outdoors this unit still does no drying.

**The trays' way stays as house draft 12 draws it:** through the wall, dry trap, backwater valve, branch on the sink's drain at 4,340/1,635, z 87 to 133, behind the sink's own trap. **The sink's drain bends 70 mm higher for it,** from 4,456/1,851/250 to 4,340/1,635/200 instead of 180 and 130: 74 mm of straight pipe now stand between bend (159) and cupboard floor (85). A bought tee needs about 100 (from memory), so this is a **strap-on boss** clamped round the pipe. The kitchen's frost line joins at 4,398/1,743/225, still falling. Kitchen, trays' drain and plumbing files carry the new heights.

| Rear dirty tank, 63 L to its stop | Lasts |
| --- | --- |
| Kitchen water only, 21 L a day | 3.0 days |
| Trays at their most, 15 L a day | 1.8 days |
| Warm season, garden unit takes half the caught water | 2.4 to 2.8 days |
| **Frost: trays at their most and the garden unit dries alone** | **1.3 days (Atlanta) to 1.6 (Denver)** |

- **After the stop** 7 L are left: 10 hours of trays alone, 4.4 with everyday sink use. The stop rests the garden unit's cooling and drying; the trays run on. So the message at 75% under 3 °C stays needed. "Tank full" sits in the water chain too (line 903): then every tap rests until somebody empties it.
- **If nobody empties it,** water rises in the pipes. How high decides whether the lid holds, at its widest cell of 280 mm; polyethylene gives way at about 20 N/mm² (from memory):

| Water stands to | Lid, N/mm² | Push on the floor plug D9, N |
| --- | --- | --- |
| The trays' notch, z 285 | 10 | 4 |
| **Overflow, z 181** | **8** | 3 |
| The sink's waste, z 717, overflow blocked: 0.7 L more are enough | **21, breaks** | 10 |

- **New: an overflow of its own,** thin 32 mm pipe, 1.26 m: from the lid at 4,330/500 up to its crest at z 181, over the suction pipe, down through its own hole at 4,330/180, outside the frame's rail, straight on to the sun side at **4,330/-50.** The frost drain's fixed pipe now ends beside it at 4,330/-100 in place of 4,150, about 0.3 m behind the rear tyre and out of its spray; its hose grows from 1.3 to 1.5 m and ends where it did. It ends in open air over the funnel of the rear frost drain's hose, whose end lies 2.1 m from the rear door. Everything up to the floor is indoors. It carries 0.39 L/s before water reaches the trays' notch, 0.32 with the house one degree out of level (CALCULATED); the sink's tap gives about 0.13 (8 L/min). A full sink let go at once can bring more for some seconds; then the backwater valve in the trays' way has to hold.
- **A dry flap** in its downward leg, z 60 to 160, under a screwed cleaning cap at 4,330/180, z 205 to 235: it comes out upward and the leg is flushed from there. It keeps cold air, insects and smell out. Product to be chosen; it has to open for a trickle of 0.7 L an hour.
- **Its bare end would freeze shut within 1 to 3 hours at -20 °C.** So 0.35 m of the trays' heating cable, 4 W in 13 mm foam, keeps it open down to -31 °C (CALCULATED); wiring gives it a supply and a thermostat of its own at 3 °C (line 320).
- **In frost it buys hours only.** The hose beyond freezes, water falls at the pipe's end, 1.0 m from the rear door, and ice grows up toward it: a slippery way out. The message at 75% stays needed, and a full tank is emptied the same day. D9 stays shut while "tank full" shows. **A flap stuck shut** brings back the last row of the table: try it at every frost drain.
- **The tank also needs air: the roof vent.** 32 mm pipe from the overflow's crest: 4,330/340/262, 4,394/250/280, 4,394/104/290, 4,394/104/1,720, 4,376/104/1,790, through the roof to z 2,900, 0.34 m over it. Roof panel 4 has to begin at y 160 in place of 46, so that a flange of 40 fits, and ends at 2,214, 9 mm before the roof's edge angle: shell decides. Distances by `vent()` in `plumbing_points.py`, rule of [DEC-078](../../decisions/DEC-078.md); air intakes are measured level and against 3,048 mm, as the legal thread advises, which also asks for an end at z 2,900 or more:

| Opening | Distance, m | Over its top, m | |
| --- | --- | --- | --- |
| Rear glass door | 1.22 | 0.97 | meets, 0.92 asked |
| Bath window | 3.34 | 0.88 | meets, 3 m |
| Front door | 3.37 | 0.85 | meets, 3 m |
| Air flap for the hood, an intake | 4.14 level | 0.60 | meets, 3.05 m level |
| Bed air intake | 4.59 level | 0.50 | meets, 3.05 m level |
| Hatch of the power bay | 2.61 | 0.55 | **misses** as an opening like any other |
| Mouth of the battery's gas pipes | 1.33 at home, 0.53 on the road | | **misses** the 2.3 m kept round a possible flame |

- **The front tank breathes through the same hole in the roof.** Climate's page asks 3.05 m level from both holes that draw air in ([rear-wall-leak](https://github.com/kfost-source/th01-tiny-house/blob/gate3/climate-leak-paper/reports/gate-3/rear-wall-leak.md), section 5). Three ways were compared: a roof hole of its own over the front (misses, 3.05 m begins at x 2,946), under the floor to the rear (past battery and guard, freezes), **along the ceiling to the rear tank's vent: taken.** 32 mm pipe: 590/1,590 up from the tank's grey side in the bath's corner to z 2,320, 1,190/1,475/2,332, along the aisle's ceiling beside the pipe channel to 4,376/1,475/2,396, across to **4,376/104/2,423,** where it joins. The toilet chamber's own pipe at 540/1,590 joins it at z 1,130. Always rising 2%, so its water runs back with the house 1° out of level too. **It carries sewer gas through bath, aisle and closed garden: joints glued and tested with pressure, none pushed, a seal where it leaves the bath.** A thin cover in the bath, 518 to 618, 1,568 to 1,608. For a licensed plumber: one roof pipe for two tanks, which one plug of frost closes for both; and its bore of 28 mm over 9 m when the 3 in valve dumps the toilet chamber, which can pull on flaps and toilet seal.

  **A battery's gas can burn at its mouth, and the vent leads to a tank full of air and sewer gas.** Its end over the roof is aluminium; battery and fire thread have to judge the distance.

  Fixed glass (garden window, skylight) is left out. The bay hatch opens for service only and two screwed panels part the bay from the rooms: whether it counts is for shared numbers. The plan names no hole for fresh air into the exchanger yet: it has to keep 3,048 mm level too. **In long deep cold a 32 mm vent can close with frost;** the US code asks for 3 in through the roof in such places (from memory). Foam from z 2,010 up to the ceiling, over the rooms unit's gutter, and a licensed plumber judges the size. The pipe throws a thin shadow on roof panel 4, its loss still to be summed.
- **The capped floor funnel D9 becomes a screwed plug with a rubber ring,** tight to 0.1 bar, with a loose funnel for pouring.
- **Warmth:** 15 L of meltwater a day cost 3 W to bring from 1 to 5 °C. One mat of 60 W then holds 5 °C down to -27 °C in still air instead of -28.

## 4. Switches, lamp, pressure tanks

**The house valve XV-102 stays ahead of the lamp.** Behind it, valve, air inlet and drain would need a second set, and a dead end would stand full of water that has yet to pass the lamp. Instead two stainless vessels of 0.16 L stand behind the lamp: AC-103 on the cold side, AC-104 on the hot main behind the second hot valve.

| | Setting | What it does |
| --- | --- | --- |
| Pump | **2.0** to 2.7 bar, each within 0.1 | room for the switches below it |
| Pressure tank AC-101, 8 L, at 4,547/113 | gas 1.8 bar | 0.5 to 1.9 L for the night, by the pressure at bedtime |
| **Vessels AC-103, AC-104** | gas 0.3 bar | **50 mL are left when the switch calls: 1.0 s of a slowing tap.** Lamp (1 s) and valve (0.3 s) need 1.3, so a tap may pause for 0.3 s |
| **Pressure switches PS-102 and PS-104** on the cold side, PS-103 on the hot | shut at 1.0 bar falling, open at 1.3 rising, each within 0.1 | "water is wanted" |
| **PS-102 and PS-104, upper contact** | 1.3 bar rising, lets go at 1.0 | **"cold water is there", only when both say so.** Either one alone calls for water, so a stuck one leaves the cold taps running (wiring, 2026-12-28) |
| **Flow switch FS-102,** between XV-102 and the flow meter | 0.57 L/min within 20% | holds the lamp on while a slow tap runs |
| **End switch ZS-102** on the house valve | "shut" | lamp is lit whenever "shut" is missing |

**Order of a draw:** pressure falls on either side; lamp; house valve; cold side over 1.3 bar; both hot valves. At the end the hot valves shut first, 5 s before the house valve.

- **Why the hot valves wait.** With them open at rest, as lines 907 and 908 stand today, a hot tap finds hot water pushed by the heater's vessel and next to no cold, and a mixer is counted on for nothing without cold water (`scald.py`). `plumbing_points.py` goes through thirteen dead parts, with and without water ahead of the house valve, before and after the lamp: today's wiring lets hot water in without cold **in the ordinary draw already.** With the wait and two cold switches no single dead part does it. With PS-102 alone one case stayed: stuck on "there" while the pump's water is gone. Behind the switches stand the two trips at 46 °C as before, 49 °C at the tap or less on paper.
- **Why a second switch:** a cooled mixer holds its cold port shut, so a hot tap may leave the cold side's pressure where it is.
- **What people feel:** a cold tap may pause for 0.3 s; a hot tap gives lukewarm water for a second, may pause for about half a second, then runs warm. Air inlets may hiss. To try on a board.
- **A house valve stuck open:** missing "shut" lights the lamp and keeps it lit, by wire, also while the water chain is latched. So water passes a lit lamp until the pressure tank is empty. **In these states it stays dark:** a refrigerant alarm at 3%, one gas fan at a unit without air, after smoke, carbon monoxide, battery gas or fire outside, on "Travel", with both halves off, and with supply A dead ([wiring's list](wiring-hot-lock.md)). **After any of them: no tap until the reset, then run each tap for a minute.** The flow meter is the second watch: more than 0.05 L while XV-102 has no power. **Then: lamp on, main valve and pump off, message "use the canister".** Shutting everything through the chain, as an earlier state of this page asked, would have put the lamp out with 0.5 to 1.9 L still under pressure.
- **Water in the pipes ahead of the lamp stands still until the valve opens,** because the vessels serve the taps first. Under 1 mL may creep past the dark lamp (ASSUMED).
- **Pipes shut in by the valve:** warmed from 10 to 30 °C they rise to 3.4 bar, under the relief valve's 4. Cooled by 10 °C the cold side stays at 1.87 bar, the hot main cooled from 43 to 20 °C at 1.72, both over the switch's 1.0: a cooling pipe calls no lamp.
- **The coil between both hot valves** is shut in as well: 10 °C warmer means 1.5 to 3 bar more. Its own frost drain DV-107 lets a few mL go at 4.5 bar at most (maker's sheet). **So the hole asked for the heater's drains serves here too, and mixer, coil and both hot valves must hold 6 bar.**
- **Why the pump starts at 2.0, and what the house valve may take.** With the pump running and one tap of 6 L/min, 1.49 bar stand at PS-102; "there" needs up to 1.4 (CALCULATED). The example valve's sheet names 0.55 bar, either to open or as a loss. As a loss it would keep hot water shut. **Buying condition for XV-102: at most 0.05 bar lost at 6 L/min, and an end switch.**
- **Two taps at once: hot water rests from about 6.3 L/min together,** until one tap closes. So a shower turns cold when somebody opens the kitchen tap. That is the safe side, and a nuisance. If the board trial confirms it, a separate switch with lower marks gives "there" (0.15 kg).
- **First filling after a drain:** 18 L at 10 L/min take over 100 s, and the guard PS-101 stops everything after 30 s. It needs the button that bridges the guard for 4 minutes and opens XV-106 for the by-pass, with XV-105 shut and the heater off.
- **A tap that drips 1 mL a minute** calls lamp and valve every 35 to 48 minutes. A thin stream under 0.57 L/min makes them come and go about once a minute. 
- **Heater with the house valve shut:** its water grows into its own vessel AC-102, 3.1 bar from 8 to 65 °C.
- **To find before buying:** gap and range of the pressure switches (a gap of 0.3 bar), contacts for milliamps, US drinking water listing of all of them, setting of the flow switch for water that runs downward, whether it empties, a house valve with an end switch.

- **Each vessel's gas can be read and filled from the front,** once a year with its water side empty: AC-101 and AC-103 by thin lines to a plate at 4,500 to 4,560, 222 to 232, z 700 to 730; AC-102 by one to 440/1,660/450 and AC-104 at its own valve, both under the third tread. Plate marked "AC-101 1.8 bar" and "AC-103 0.3 bar". A line that leaks empties its vessel: tight for a week before use, to be tried.
- **PS-104, a second cold switch like PS-102,** 4,466 to 4,502, 57 to 132, z 115 to 151, off the line to the riser; PS-102 above it, z 159 to 195. Stubs rise 3 to 9 mm so they empty, both plugs face the front. **Twice a year:** pull one cold switch's plug, open a cold tap, it runs while hot rests; then the other plug. Its 0.2 kg stand on wiring's page, branch `gate3/wiring-last-points`, still to reach main.

## 5. Leak tapes

| Place | Answer |
| --- | --- |
| Foot of the bath cover, dish 1,124 to 1,178, 858 to 904 | **Confirmed, with a rubber ring round each pipe** 60 mm over its bend, cut slanting, low side at y 899. Without it water runs along the bath pipe past the dish |
| Behind the sink cupboard, dish 4,340 to 4,418, 2,102 to 2,142 | **Confirmed** |
| Water bay floor, dish 4,380 to 4,424, 3 to 84 | **Replaced:** it caught the riser only. Now a tray 4,380 to 4,634, 3 to 218, rim 20, under pump, filter, tank and lamp, collars round both holes |
| **New: floor of the sink cupboard** | Lip of 10 mm, front feet 3 mm higher, tape along the rear edge. It holds about 1.5 L; the 0.3 L that a stopped garden unit still drips stays there |
| **New: floor behind the shower's sheets,** both gaps: 3 to 38, 44 to 150 and 3 to 870, 3 to 38 | Bare tape without a rim, for a leak along the pipes behind the sheets |

All five shut the water only; cooling goes on.

## 6. Places for CAD

Tried against the 1,896 parts of [house draft 12](../gate-2/house-draft-v12.md) (older drawings of the same pieces left out): **0 overlaps.** The sizes of pump, filter, valves and lamp are ASSUMED until products are chosen.

**Water bay,** middle of the port, x/y/z:

| Part | Place | Outline |
| --- | --- | --- |
| Suction foot SJ, pump P-101, tee PO | 4,500/180/85, 4,475/168/220, 4,475/140/200 | pump upright, 4,425 to 4,525, 118 to 216, 220 to 440 |
| Pressure tank AC-101 | 4,547/113/530 | 206 across, z 560 to 895; **two bands at z 664 and 804 on a sheet of its own (below).** Its T-piece stands in the line, so all water flows past it |
| Filter F-101, air inlet VB-104 | 4,590/150/420, 4,590/45/450 | 4,531 to 4,649, 95 to 213, 120 to 455 |
| House valve XV-102, air inlet VB-102 | 4,590/45/450, 4,530/45/450 | valve 4,555 to 4,625, 15 to 85, 420 to 510 |
| Flow switch FS-102, flow meter FT-101, lamp UV-101 | 4,530/45, z 420, 400, 300 | lamp 4,500 to 4,560, 15 to 75, 200 to 380 |
| Vessel AC-103 with PS-102; PS-104 | 4,457/45/265 | 4,419 to 4,496, 7 to 84, 265 to 360; switches in section 4 |
| Drains DV-104, 106, 102, lying | 4,600/150, 4,560/170, 4,540/90, z 40 | outlets over the hole at 4,560/110 |

**Front corner:** DV-110 from 70/70/300 by 99/64/284 to 99/64/262; DV-111 from 70/70/335 by 86/86/328, 86/86/284, 62/89/276 to 62/89/262; bodies 75 high; outlets in `corner_drain`. The model's pipes and valves there follow already; metal, strip, sleeves and hood are still to be drawn.

**Taps:** shower valve on the front wall at 20/440/1,100, fed from 20/420/320 and 20/460/365, head at z 2,050. Basin: cold 1,165/884/355, 1,155/850/420, 1,130/800/650; hot 1,147/873/390, 1,132/850/450, 1,106/800/650. Kitchen: both drops go up from z 470 to 640, over the wall rail, then to 4,440/2,082 and 4,440/2,056.

**Traps:** kitchen line, lying trap y 2,005 to 1,885 and backwater valve y 1,865 to 1,800 as drawn; branch of the trays at 4,340/1,635, z 87 to 133, on the raised bend.

**Heater bay.** Pipes come through the stair wall at x 20, z 395 (cold) and 421 (hot), over the heater's box, whose top is at 380.

- **The place is free:** the garden's 25 L tank has left the stairs for the rear corner ([DEC-076](../../decisions/DEC-076.md)). Mixer, both hot valves and the coil of 7.2 m keep heights of 385 to 665.
- **Buttons FILL, RINSE 1, RINSE 2** in one hand-held box on 1.5 m of cable (wiring, 2026-12-28), parked at 402 to 460, 1,652 to 1,740, z 610 to 650 under the third tread. It is taken out to be pressed, because the coil 27 mm below can scald after a trip. **Switches:** one at the handle of HV-102, two contacts at the knob of DV-107. PS-101 with two contacts sits over the filter, 4,572 to 4,608, 136 to 172, z 460 to 535.
- Coil: middle 350/1,775, 225 across, 11 turns, z 387 to 583, falling all the way. Second hot valve XV-106 inside it, vessel AC-104 with PS-103 upright over it, z 545 to 645. Mixer 350/1,990, first hot valve 420/2,010, check valve CV-101 290/2,050. The garden's top-up now leaves the riser in the rear corner at 4,400/20/1,684 and climbs 8 mm to XV-104.
- **The heater's drain: one closed box, two ways out.** 108 x 72 mm, x 14 to 122, y 1,646 to 1,718, z 3 to 170, in the corner that the wool box leaves free (10 to 125, 1,642 to 1,735). A weir at y 1,668, z 34, parts it; a lid in two halves closes round both rods.
  - **Door side:** DV-103 at 54/1,690 and DV-107 at 96/1,690, outlets at z 40, over the 40 mm pipe through the frame's hole at **67/1,690** to z -410; dry flap at z -60 to -10, then an open drop of 40 mm into the hose of 4.6 m to 3,100/-900.
  - **Sun side:** the relief valves' pipe comes down here from its funnel over the wool (95 to 155, 1,644 to 1,680, z 385 to 425). **From here a 32 mm pipe runs in the 50 mm slot under the wool box to 440/1,667 and down into the front dirty tank (D7).** A soft duckbill in its mouth keeps smell out and comes out by a cord into the box. The hole at 440/1,667 was the garden tank's; the one at 600/1,667 goes.
  - **Flap outdoors stuck, nobody there** (CALCULATED, `stuck_flap()`): the heater's vessel first presses out a jet, and the water climbs to z 142 for a moment, lid at 170. Then it settles at z 44 and runs into the front tank.
  - **It finds room there, all year:** 22.5 L of heater, coil and pipes come; over today's 90% stop 9.9 L are free, over a stop at 75% 24.8. **So taps and shower rest at 75% of the grey side from now on.** Price: grey water lasts 2.3 days in place of 2.8, longer than the drinking tank's 2.0; with two carried canisters 2.3 days in all in place of the handbook's 2.4.
  - **Two cups at every set-up and each autumn,** 0.2 L each: through a tube into the door side, it has to arrive outdoors; then through the relief funnel into the sun side, nothing may arrive outdoors, or the way to the tank is shut.
  - **A tape in the sun side** has its own battery and buzzer, and also shuts pump, tank valve and house valve: with a dead frost sensor the pump would empty the tank into the open drains.
  - **Left over:** both ways blocked at once; the front tank or its tubes frozen, after about a day at -20 °C with its warming mats dead; blocked tubes between the grey chambers (then 11 L find room). Then hot water reaches the heater bay's floor.
  - **For a plumber:** both outlets hang inside the box, so weir and second way stand in for an air gap. After a day with both ways blocked, peroxide goes through the pipes before anyone drinks.
  - One lever at z 450 on two rods turns both drains, reached through the lifted third tread; pipes from the stair wall run at y 1,760. The feeds into the corner are still to be drawn.
  - **With the hose shut by ice, up to 65 °C hot water falls 1.1 m from the front door: everybody stands 2 m away first, as before.**
- **The heater stays empty** until this pipe, flap and hose are built and tried, and hot water stays forbidden until the hot-lock trial.

**Reaching the parts in the water bay is still to be shown:** pump and filter stand 6 mm apart in front of house valve, meter and lamp, and the rooms unit's hose passes 1 mm beside the pump. Asked: quick couplings on both, so the front row comes out in a minute for the lamp trial twice a year, or a wider spread; a cardboard mock-up decides.

**Basin:** the tap's pipes end inside the basin's housing, and touch the drawn bowl that folds down (507 mm³ each). CAD and interior check that it still folds.

### What holds the water treatment (2026-12-29)

A reader of the collection found the vessels' old wall plates (x 3,310 and 3,550) where the dosing machine now stands. The parts themselves moved to the rear corner on 2026-12-28; here are their fixings. `water/plumbing/bay_holder.py`, sizes in `water_bay_holder` of `plumbing.yaml`. **Drawn and calculated on paper, pull test planned.**

| Group, with all its water | kg | Wall | M6 bolts | Hardest pull on one | Of shell's limit |
| --- | --- | --- | --- | --- | --- |
| Pressure tank AC-101 | 12.5 | sun | x 4,440 and 4,600, z 640 and 780 | **0.64 kN** | **0.97** |
| Pump, lamp, house valve, small vessel, switches | 7.5 | sun | x 4,440 and 4,600, z 230 and 490 | 0.22 | 0.5 |
| Filter with PS-101 | 4.5 | rear | y 120 and 190, z 480 and 530 | 0.46 | 0.7 |

Pulls: SAF-08 with 1.5 and any one bolt open, everything full although it rides drained. Weights are partly ASSUMED and rounded up. **Shell says yes to all five plates** (gate3/shell-open-points e58747bc, section 4): SIMULATED with every neighbour pulling, 1.12 for the model in it; its own separate reader is still to come. **Two conditions stay: the rear bolts stand at x 4,600 at most (at 4,610 the upper strips reach 1.1 to 1.2, over the limit), and 0.64 kN is all the upper strips take, so the tank stays at 8 L.** The fixing list's rougher rule gave 0.84 kN there.

**Plates behind the inner skin, to be ordered with the panels** (aluminium, closed bushes flush with the skin):

| Wall | Along | z | Thick |
| --- | --- | --- | --- |
| Sun, four strips | x 4,410 to 4,630 | 190 to 270, 450 to 530, 600 to 680, 740 to 820 | 3 |
| Rear | y 80 to 230 | 440 to 570 | 4 |

**What sits on them, aluminium 6082:**

- **Pressure tank:** a sheet of 5 mm, x 4,425 to 4,630, z 527 to 820, with two L-shaped ribs of 8 mm. **It stands on the ribs' feet in shaped rubber saddles and leans into their uprights as in a cradle.** Two stainless bands of 16 x 0.5 at z 664 and 804 hold it back. Two straps of the same go over its top against the upward jump, 368 N, and one alone holds it (23 N/mm²). Grip is left out of every sum.
- **Lamp, house valve, small vessel:** clipped to a sheet of 4 mm, x 4,420 to 4,630, z 205 to 515. **The pump** stands off on an arm of 5 x 70 that passes ahead of the garden's down pipe. Both cold switches hang from a tongue at z 197.
- **Filter:** an angle of 5 mm on the rear wall, two fingers over its head, PS-101 between them. The head is screwed up to the fingers, hole places by the chosen filter.
- **Hardest bending,** 4 g with 1.5: the tank's sheet at a bolt with its neighbour open, 191 of 240 N/mm². At a weld: 83 of 115, the ribs of the tank. Hand formulas, book values.

**Neighbours:**

| Neighbour | Room |
| --- | --- |
| Dosing machine's rear shoe plate (gate3/machine-hold 5a21689c), ends at x 4,292 | 118 to our plates |
| The machine itself ends at x 4,203, its leak tray at 4,130 | 200 and more |
| Garden tank's ledge plate, begins at z 870 | 50; its 0.28 kN is counted |
| Inside angle at the corner, begins at x 4,636 | 6 |
| Garden's down pipe | **1 to the pump's back plate, 1.5 to the bare bands, 2 to the switches' tongue: clip the pipe beside each** |
| Garden's dry flap | 10 to a foot of the pressure tank |

- **3D check with the garden tank's, the dosing machine's and shell's newest branches joined:** 0 overlaps, `ceiling_fit.py` with 161 pieces against 2,007 parts and `feed_tank_fit.py` with its eight free ways, both PASS. The wall plates themselves are compared by their edges only (table above).
- **Order of fitting:** wall plates with the panel; the filter's angle, then both sheets, with their bolts; then pipes, pump, filter; the tank last: set on its feet, then bands, then straps. Pump, filter and tank still come out forward, each alone.
- **Weight:** holders 2.3, bands and straps 0.4, bolts and bushes 0.25, wall plates 0.8, together 3.7 kg. The weight list has held 15 kg for straps and mounts of all water parts and 42 for hard points and plates since before this page, so the likely sum stays (ASSUMED; shared numbers decide).
- **Open:** pull test of a strip; shaking trial with the tank full; the real shape of the tank's round bottom; how loud the pump is through its arm (rubber feet, SYS-010).
- **Fresh separate reader:** bolt pulls, plates and distances repeated and confirmed. Its worst finding: the first drawing hung the tank on the bands' grip, which bare bands of this size are too weak for, over feet that stood clear of it. Now feet, cradle and straps carry it; these mends are read by the author only.

## Weight

| | kg |
| --- | --- |
| Metal in the front corner, 1.5 mm (CALCULATED) | 0.15 |
| Metal in water bay and sink cupboard, 1.5 mm (CALCULATED) | 0.22 |
| Strip, flange, rubber ring 0.15; thicker foam 0.05 | 0.20 |
| Tray in the water bay 0.10; tapes, rings, lip 0.15 | 0.25 |
| Dry flap | 0.05 |
| Cold side, both switches counted in DEC-069 already: vessel ([maker's sheet](https://www.altecnic.co.uk/wp/wp-content/uploads/2025/01/PV016E-St-Expansion-Vessel-Data-Sheet.pdf), 0.204), tees 0.15, pipe 0.07 | 0.42 |
| Hot side: vessel, switch, tee; end switch of the house valve | 0.45 |
| Overflow of the rear tank (CALCULATED) | 0.21 |
| Its dry flap | 0.10 |
| Heating cable and foam at its end | 0.05 |
| Four switches at 0.15 and 0.05 each; 0.40 were counted | 0.10 |
| Rail in the sink cupboard | 0.05 |
| Plug with loose funnel in place of the capped funnel D9 | -0.10 |
| Two openings cut out of the sink cupboard (CALCULATED) | -0.09 |
| Grilles and rails of the linen strip go | -0.10 |
| Empty conduit for a later shower loop goes | -0.15 |
| **Together** (ASSUMED but the named) | **1.8** |

**Against this page's earlier 1.89:** the mends add 0.41 and take out 0.39 (old vent 0.20, funnel, openings). The switches weigh 0.10 more than counted, and 0.20 goes because two of them stood in DEC-069 as well. Now 1.81. With climate's 0.78 less, garden's 0.02 and wiring's 0.4 of cables the likely sum is **5,669.5**. Strap-on boss, quick couplings and the pressure tank's strap have no line yet. Of the roof vent, `supports.py` holds a part already; the missing 1.3 m stand in the next table.

Against main 0f908f56 this is plumbing's whole difference; every other piece is a change of place. In the middle of the estimates it adds the same.

**Could come out next, without weakening frost, scald or leak protection:** a 5 L vessel at the heater in place of the 8 L one, about 0.5 (RECOMMENDED: the scald and pressure sums count 5 L already; a product with a named weight is still to be found). **At a price:** 5 L for the pressure tank too, about 0.5, for less water at night and more pump starts; the flow switch, 0.15, for a slow tap that pulses; the spare air inlet at the basin, 0.15, only after the board trial.

### Since house draft 12: 2026-12-28

| | kg |
| --- | --- |
| Roof vent of the rear tank, 1.3 m longer than the list held (CALCULATED; front tank's two vents ASSUMED at 5.5 m) | 0.20 |
| Foam round its last 0.4 m; its end over the roof in aluminium | 0.07 |
| Tee with cleaning cap over the overflow's flap | 0.08 |
| Gauge lines of three vessels, plate | 0.10 |
| Two rods with levers at the heater's drains | 0.10 |
| Tape with battery and buzzer at the drain funnel | 0.05 |
| Front tank's vent to the rear one, 9.0 m where 5.5 stood (CALCULATED) | 0.54 |
| Its clips and cover in the bath | 0.25 |
| Closed sump with weir in place of the funnel | 0.10 |
| Relief pipe and second way with dry trap, where 0.8 m of D7 stood | -0.05 |
| Flush clip | 0.01 |
| Heater's drain: pipe 0.10, funnel and dry flap 0.13 | 0.23 |
| Its hose, 4.6 m, laid on arrival | 0.55 |
| Longer pipes in the heater bay, 0.59 m | 0.07 |
| Garden's top-up branch, 0.05 m shorter | -0.01 |
| **Together** (ASSUMED but the named) | **2.29** |

Likely sum: 5,639 of [revision 29](../../params/th01.yaml) + 2.3 = **5,641 of 5,670.** The middle of the estimates stays over the limit as before. Out of `supports.py`, and left out of this sum until shared numbers say that the list held them: shelf and posts under the small tank 1.40, garden drain D5 with its two valves 1.5, drain D8 0.06. The garden page names the same pieces, so they count once.

## For the others

- **CAD, new on 2026-12-28:** `rear_tank_vent` (new way), `heater_outlet`, `heater_bay` (button box, switches), PS-101 in `guards`, PS-102 and PS-104, sump, D7's new way and `front_tank_vent`, roof panel 4 from y 160, tee of the garden's top-up at 4,400/20/1,684; D5 and D8 go.
- **CAD:** section 6; the sink drain's bend is already 70 mm higher in `kitchen.yaml`, `outdoor_units.yaml` and `ceiling_water.yaml`; metal at all seven valves (`frost_metal`, `corner_drain`), strip, sleeves and hood of the front box; tray and tapes of section 5; flap and higher funnel; overflow and roof vent (`rear_tank_overflow`, `rear_tank_vent`), roof panel 4; suction pipe's new drop (`suction_way`); screwed plug D9; strap-on boss; two openings and the rail at the sink cupboard; the linen strip's grilles and rails out.
- **Wiring, before any hot water:** lines 907 and 908 get "water wanted, lamp lit, PS-102 and PS-104 over 1.3 bar, PS-101 has pressure" and let go 5 s before XV-102; PS-103 beside PS-102 in line 917; ZS-102 lights the lamp by itself, also with the chain latched. Then five places of tape instead of three; a lead from TS-107 to the metal in the front corner. The hot valves' coils then rest between draws. **New since wiring-hot-lock.md:** the contact of PS-101 in 908; marks 1.0 and 1.3 bar, pump 2.0 to 2.7; the filling button (section 4) and the rinse buttons; 4 W for the overflow's end. PS-102 and FS-102 stand in DEC-069's 1.3 kg only.
- **Control program:** the rule for a house valve stuck open (section 4); PS-102 or PS-104 "there" for minutes while XV-102 is shut and water flows: stuck switch, hot valves off; frost alarm by sensor, table of section 1; message at 75% of the rear tank under 3 °C.
- **Shared numbers:** 1.8 kg, line by line above; pump 2.0 to 2.7 bar; SAF-46's 3 m against "3 ft over the opening"; SAF-22's text (on paper 1.5 °C or more as designed, 0.8 with one thing wrong, -0.4 with two; trial to come, slow hands and stuck valve stay); SAF-18 waits for the new wiring; bath and kitchen at 20 °C under -20 °C outdoors; failure rows for PS-102 or PS-104 stuck on "there" (hidden until the plug test), a flap stuck shut, a vessel that has lost its gas, metal come loose, a blocked tank vent, an overflow frozen or stuck shut (all in: FM-W39, W43 to W47); test, now in PT-08, PT-61 and PT-64: spray on the box, a hot draw from rest with a thermometer at the tap. Climate asked for a row on a backwater valve that leaks: FM-W38 has it.
- **Garden:** the tank hangs on the walls now; its down pipe ends in the frost drains' hole of 60 at 4,560/110. That hole is large enough: the pipe takes 380 of about 2,400 mm², all three frost valves together need about 150 (CALCULATED). Still asked: a dry flap in its overflow, which is an open way for cold air from outdoors to the tank's lid; HV-107 drains its feed line.
- **Frame and shell:** the overflow's hole at 4,330/180; the vent's at 4,376/104 in the roof.
- **Battery and fire:** the vent's end 1.33 m from the mouth of the battery's gas pipes, 0.53 on the road.
- **Shared numbers:** failure rows for the heater's drain flap stuck (now into the front tank), both ways blocked, the front tank frozen, a vent closed by frost, a gauge line that leaks. **The bay's service hatch counts as an opening,** because people and tools stand there with the bay open: 2.61 m misses, until a licensed plumber says otherwise.
- **Wiring and control program:** the level contact of the front tank's grey side moves from 90 to 75%, in the door-side chamber (y 1,510 to 1,763); a dead contact counts as full. The sump's tape joins the chain of the leak tapes.
- **Shell and trailer have agreed** ([shell's page](https://github.com/kfost-source/th01-tiny-house/blob/gate3/shell-open-points/reports/gate-3/shell-open-points.md), section 1): heater's drain at 67/1,690, cut 50; overflow at 4,330/500 and 4,330/180, cut 42; rooms unit's drain cut 35; roof vent cut 42. Under 4,330/180 the way is free, foam included: the rear leg starts at y 250, pipe and sleeve stay at y 240 or less (trailer). **Holes 440/1,667 and the slot serve only pipes that end in the front dirty tank under them:** two vents and the heater's second way.
- **Shell has agreed to the new holes over the front tank:** one slot for both vent pipes, x 519 to 611, y 1,569 to 1,611, ends round, oval sleeve of 86 x 36 inside; D7 through the garden tank's old hole at 440/1,667, cut 42. The hole at 600/1,667 goes. Both openings weigh 0.3 kg with sleeves, counted by shell. One roof hole at 4,376/104 serves both tanks.
- **Handbook card 7:** fire outside, "Travel", supply A dead and one gas fan without air are missing among the states with a dark lamp. **Guide 5 and `docs/build-guide/water.md`:** 2.3 days with two canisters in place of 2.4; the rear frost pipe ends at x 4,330, hose 1.5 m.
- **Handbook and build guide:** drain list with the garden's tank (lever HV-106, drain of the feed line, plug of P-501), rule for the dark lamp, `water.md` without the tank under the stairs.
- **Interior:** the sink cupboard's openings and the 60 mm at its rear stay free.

## Checks

- `empties.py`: every one of 9 sections empties, also with one planted fault caught at a time (`tests/test_plumbing.py`).
- `ceiling_fit.py`: 1,896 parts of draft 12, 161 new pieces, 0 overlaps besides the holes meant for them; the roof vent counts on roof panel 4 moving by 114 mm, and vent, PS-101, suction pipe and the holders of the water treatment stand in the old reserved block of the water bay.
- **Fourth reader, 2026-12-28,** on vent, heater's drain and places: eight points, among them knobs out of reach, the flap that could flood the stairs and the battery's gas mouth. Mended or named above. **Fifth reader, on those mends:** eight more, worst the stuck flap that nobody could see, both cold switches turned the wrong way, and the relief funnel D7: **its old line along y 1,750 ran through the wool box. Solved the same evening by the sump of section 6, with the flap.** These last mends read by the author only. Frost shares of DV-103 and 107 at their new place are still to be summed.
- **Sixth reader, on the sump, the front tank's vent and the draining times:** eight points, worst the jet from the heater's vessel and a front tank already full when the cold comes. Mended above, read by the author only.
- **Second fresh reader, 2026-12-27:** the vent's crest at z 350 stood over the trays' notch, the parts list bought PS-102 with old marks and left out three parts, the coil had no relief. Mended above. **Third reader on these mends:** eight more points, among them the freezing end, two taps at once and the suction pipe in the funnel's way. Worked in here and tried by programs; read by the author only.
- **Older figures this page replaces:** the frost tables of [three plumbing points](plumbing-three-points.md); its sum took the box to be as cold as the corner, and the grid shows it was warmer.
- **Fresh separate reader, 13 findings, all worked in here or named as open.** It repeated the front corner with a grid of its own and agreed. It found the hot draw without cold water, a lamp that went out while a stuck valve still passed water, vessels that were empty too early, the coldest pipes of the water bay left out of the frost sum, the kitchen's gap counted too kindly, and the lid under a full sink. The mends are tried by programs and tests (`tests/test_plumbing.py`) and read by their author only.
