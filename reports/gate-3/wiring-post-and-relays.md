# Wiring: the busiest hour on a 30 A post, a hatch with a roof, relays that hold with less

2026-12-29. On paper: CALCULATED on a SIMULATED climate and a mostly ASSUMED list of machines; no part has been bought or tried. Decision: [DEC-091](../../decisions/DEC-091.md).

## In short

1. **The busiest hour asks 4.0 kW, 33 A. The post gives 2.9 kW, 24 A for hours on end.** In weather in which people may be aboard today (over 3 °C) it is 3.8 kW, 31 A.
2. **The post itself stays at 24 A,** because each inverter is set to take 12 A at most. The batteries give the rest by themselves.
3. **What gives way first: the battery's charging. Then, at 45% in a half, the garden lamps go to half light.** On a good post that happens in Minneapolis only, about 1 kWh a year.
4. **Half A is the weak side,** because it heats the rooms alone. **The garden unit has to help with the heating while half A is behind.** On a good post half A then stays at 50% or more in every hour of the three weather years, instead of 19%.
5. **The low power box gets one small hatch beside the falling ice, with a lid that opens into a sloping roof.** About 0.5 kg. Heads stay in the ice's way: broom first.
6. **Small relays need only about a third of their power once they are in.** A small switching circuit at each coil saves about 14 W, up to 22 W, of 80. It goes to the bench first; the plan keeps full power until then.
7. **The doorway fan runs only after a press on ON.** As drawn before, its 35 W ran day and night.
8. **A full can or a wet leak tray darkens the dosing machine by wire** and stops new water to it, as the garden asked.

## 1. The busiest hour on a 30 A post

`electronics/power/post_hour.py`, 10 seconds. Full garden, the renewed household list ([household page](../gate-2/household-power.md), column "on a post"), relays as counted today, climate hour by hour for three years, sun left out. When people cook, shower and use tools is ASSUMED: dinner at 18 h, showers after it, lamps and a 300 W tool all evening. The hob's lock is in it: while it is on and 20 minutes after, both units rest, and the heat comes later. So is the exchanger's: its fast step rests while the water heater runs.

| | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
| --- | --- | --- | --- | --- | --- |
| **Busiest hour, kW** | **4.0** | **4.0** | 3.8 | 3.6 | 3.6 |
| A at 120 V, if the post gave it all | 33 | 33 | 31 | 30 | 30 |
| Outdoors then, °C | -22 | -25 | 5 | 14 | 10 |
| **Busiest hour over 3 °C, kW** | 3.3 | 3.3 | **3.8** | 3.6 | 3.6 |
| Hours a year over 24 A | 221 | 572 | 501 | 204 | 394 |
| Hours a year in which half A asks over its 12 A | 1,233 | 1,641 | 1,674 | 1,082 | 1,326 |

**By hand, Minneapolis, 19 h:** rooms' unit at its full 1.1, hot water 0.6, frost heater 0.5, lamps 0.4, tool 0.3, lights and devices 0.2, trays and mats 0.3, steady loads with their losses 0.5: 3.9 kW. It agrees.

**What happens then, in this order.** These are the steps the control program has today:

1. The inlet stays at 24 A. The inverters first stop charging, then add power from the batteries.
2. **45% in a half:** its garden lamps go to half light.
3. **35%:** its lamps go dark; on half B the exchanger's fast step rests, and with it that part of the frost heater. Everyday fresh air and its frost heater go on, so the core stays free of ice.
4. **25% in either half: the strict saver, for the whole house.** All garden lamps dark, no hot water, no drying, internet from 18 to 20 h; sockets or cooker of that half rest too.
5. **12%:** the inverter of that half, and with it all heating on it. Alarms, valves and bed fans run on.

Three years walked hour by hour, batteries worn to 80%, charged to 95%, worst city Minneapolis:

| Post, and who heats | Lowest charge of half A | of half B | Lost in a year |
| --- | --- | --- | --- |
| 120 V, rooms' unit alone | 19% | 84% | 1 kWh of lamp light |
| **120 V, garden unit helps** | **50%** | 73% | nothing |
| Weak post, 108 V, rooms' unit alone | **9%** | 80% | 39 kWh of light, 11 of hot water and sockets, **3 of heat: inverter A goes off in deep cold** |
| **Weak post, 108 V, garden unit helps** | **20%** | 32% | 4 kWh of light, 1 of hot water |

In weather over 3 °C the lowest charge is 54% on a good post and 44% on a weak one, both in Seattle.

- **Three ways were compared.** *More lamps on half B:* too small, it moves 0.2 kW. *A bigger post, 50 A:* new inlet, cable and switches, and many places have only 30. ***The garden unit helps with the heating while half A is 10 points under half B:*** no new part.
- **What it costs:** that unit does one job at a time, so in damp hours it goes on drying and half A waits. A steady half and half was tried as well and is worse: it drains half B instead.
- **If the help fails** (program down, garden unit out), the first and third rows of the table count. For cold nights the rules already ask for both units and a warm-weather limit with one.
- **Asked of the control program:** this help; today the garden unit joins only when the rooms are too cold.
- **In frost the program already wakes people,** at night, once either half is at 80% on a post: "THE POST GIVES LESS THAN THE HOUSE USES, WAKE UP". At 20% it sends everybody out. **By this count the first call comes on 106 frost nights a year in Minneapolis and 63 in Denver; with the help 83 and 39, on a weak post 116 and 77,** although the heat holds in all those nights with the help. An alarm that rings that often teaches people to ignore it. The 20% mark is touched on a weak post in Minneapolis: 9 nights without the help, and with it the lowest hour lies right at 20%. **Asked of control program and climate: look at the 80% mark again, together with the help.** Until then it stays as it is.
- **Bedtime on a post, open:** half A is under its 80% mark at 21 h on 161 evenings a year in Minneapolis and 247 in Seattle (131 and 237 with help), because showers and lamps have just used it. The green lamp then waits until the post has filled the battery. Next step: hot water heated before dinner, or a later look at the mark. Nobody sleeps aboard today in any case.
- **On the coldest days the energy itself is just used up:** 69 kWh in Minneapolis, where 24 A give 69. Nobody is aboard then under today's 3 °C rule.
- **Against the food page:** its worst months take 26 to 29 kWh a day; here 37 to 49. This count leaves out the sun and the warmth of the garden's machines and adds the tool, so it lies on the careful side.
- **Single minutes:** a hob at 1.8 kW or a starting unit draws more than its hour's mean. `size.py` checks those: at most 2,394 W running and 3,294 W starting on inverter B in frost. **Its cold rating is 2,400 W, so 6 W are to spare,** and there the frost heater, garden unit, trays and hood run together.
- **Unproven:** the inverters' support from the battery with a real post, the setting of 12 A each (since 2026-12-29 14 and 10, [newer page](wiring-program-wires.md)), real habits.

## 2. Hatch on the low power box

The box hangs under the floor on the sun side, x 100 to 1,100, its front flush with the wall. Ice of about 0.2 kg (ASSUMED) can fall from the exchanger's outlet, x 50 to 190; from 1,980 mm over the floor it brings about 4 J. Climate asked for a sloping lid with a rim ([rear-wall-leak.md](rear-wall-leak.md), section 5). Data: `electronics/power/low_box.yaml`.

| Way | For | Against |
| --- | --- | --- |
| A fixed sloping roof along the box | always there | sticks out of the wall: too wide for the road |
| One lid over the whole front | plain | its first 90 mm are right under the ice; open, it blocks the bath window's ladder |
| **One hatch, x 205 to 485, z -440 to -170** | hands and plug beside the ice, ends 15 mm before the bath window | head and shoulder still reach under the outlet; an opening of 280 x 270 |

- **Lid:** a flat tray of glass fibre, 3 mm, hinged at the top, in a pocket of the wall 28 mm deep. Held open it slopes 20° down and reaches about 222 mm out: a roof over plug and hands. **A rim, 25 mm high, on the outer edge and both sides keeps a piece of ice from sliding onto the arm;** two 10 mm gaps let water out at the outer corners. Sizes: [solar-on-roof-wiring.md](solar-on-roof-wiring.md), section 5.
- **It falls shut by its own weight.** One folding stay holds it open and has to be lifted out by hand; a cord at the hinge stops the lid at 20°, 15 mm clear of the ladder.
- **Shut at once after plugging in,** with two catches. Open, it is an edge 0.6 m over the road beside a way out. "Hatch shut" joins the evening round. The cable leaves downward through a rubber lip in the pocket. Shut, the lid and its rim lie flush with the wall for the road and leaves the way under the window's ladder free.
- Behind the hatch: shore plug, earth-fault switch, the guard's display. The rest of the front is screwed on.
- **The lid protects hands and plug. A head bent over the hatch is still under the ice, and 4 J there hurt and can cut.** So the broom comes first: ice off the sill, from the side, before anybody bends there. Ice out of reach: wait for warmer hours or wear a helmet.
- **A condition: the sill drips at x 100 or less, away from the hatch.** Climate agrees: x 90 to 95, clear of the red switch as well ([rear-wall-leak.md](rear-wall-leak.md), section 5).
- **Trial:** a steel ball of 0.2 kg from 2.2 m, ten times, at -20 °C, on the open lid; then rain on the open lid with the plug in.
- **A warm cable of 2 to 4 W in the outlet's sill** is drawn only if climate's trial shows icicles.
- **Weight:** 0.5 kg more (ASSUMED).

## 3. Relays that hold with less power

On a day off the grid the relays draw 80 W, 54 of them in 130 small ones. A relay needs its full power for a moment, to pull in. The maker's sheets name both: **0.36 W to pull in and 0.12 W to hold for the small type, 0.5 and 0.18 W for the larger** (SOURCED, read by machine: [SIR 4](https://pdf.directindustry.com/pdf/elesta-gmbh/sir-4-sensitive-series/13781-845615.html), [SIR 6](https://pdf.directindustry.com/pdf/elesta-gmbh/sir-6-sensitive-series/13781-845621.html)). `electronics/power/coil_hold.py` sets the hold 15% over the maker's, for a bay at 70 °C and a supply down to 22 V.

| Way | Saves, of 80 W | What a fault does |
| --- | --- | --- |
| A resistor and a capacitor at each coil | 6 W | Falls open or draws full power. A capacitor can hold the relay in for a moment after the feed goes. After a blackout shorter than about 0.12 s the capacitor is still full, and the relay may stay out |
| **A small switching circuit at each coil: full power for a moment, then 10 or 14 mA** | **22 W on all, about 14 W with the self-holding relays left out** (a plain current source: 16 and 11) | Shorted: full power, as today. Open: the relay falls out, as with a broken wire. **The dangerous one: charge left in the circuit keeps the relay in after the feed goes.** The bench test's 50 ms catch it |
| Relays that stay in without power | about 50 W | **Forbidden:** they stay closed when the power goes. The whole plan rests on relays that fall open |
| Relays that rest while their machine is off | about 3 W (estimate) | Fewer proofs that a contactor has let go. Left as it is |

- **Choice: the switching circuit, on the bench first.** 14 W is about what the household page's "15 W" lever wins: 9 to 16 days a year without a hookup. All of them at 22 W would bring roughly 13 to 23 (scaled from that page). Half of 74 W, the goal, is out of reach this way.
- **The self-holding relays keep full power,** 18 W in all. One knock on the road could drop such a relay for good, and a battery half would then wait for the professional. Any other relay that drops stays out until its line is switched again; the bench has to show how to notice that.
- **No ready-made chip fits yet:** the one looked at, [DRV120](https://www.ti.com/document-viewer/DRV120/datasheet/specifications), holds 33 mA at its lowest listed setting; 10 and 14 are needed.
- **Bench trial, ten relays of each type, 70 °C, three days:** pull in at 23.2 V, hot; fall open within 50 ms when the feed goes; pull in again after gaps of 5 ms to 1 s; stay in while shaken at 5 g; circuit shorted, open, and with each part loose. One relay that stays closed ends the idea.
- **Seen on the way, it concerns today's plan too: a hot relay may stay out after a blink.** A coil that was in for hours in a bay at 70 °C needs 22.9 V (small) or 23.5 V (larger) to pull in again; the shared 24 V supply is about 23.2 V on half B alone. At 23.2 V it is enough up to about 60 °C, at 22 V only up to about 50. Falling out is the safe side, but the house stands still. The trial of the 24 V supply gets a line: a blink with hot relays, and its lower mark goes from 22.5 to 23.2 V. A coil on the holding circuit stays cooler and needs 22.3 to 22.7 V.
- **The 24 V converters:** the maker's sheet for the DDR-480C-24 names no draw at rest, so the 15 W each stay ASSUMED. **Reading one of them on a bench, at rest and at 160 W, comes before any relay work:** 5 W in place of 15 would win 6 to 19 days (household page).

## 4. Doorway fan

Line 421 let it run whenever there was air and supply B was up: 35 W, 0.84 kWh a day, on no household list. Handbook card 3 uses it when cooling is lost, with the garden doors open, **only while the panel shows the gas sensor working and quiet.** Climate uses it while one unit is out.

- **Two buttons, ON and OFF, beside the main switch on the bath wall,** away from units and garden slot. They carry only the coil of relay KDF in the power bay (line 330; the fan itself 334), so the fan's own current is switched outside the gas area.
- **Every gas alarm and every blackout ends it.** It then rests until somebody presses ON again.
- Words at the button: "Doorway fan. ON only while the panel shows the gas sensor working and quiet."

## 5. Dosing machine: full can, wet tray

Asked by the garden: a torn drain hose brings 7.5 L a minute, the tray holds 5.4. Drawn on sheet E4, on the house's power, so it works while the machine is dark.

- **First float, 9 L in the can:** the feed pump P-501 stops, so no new batch gets water (line 440).
- **Second float of another make at 13 L, and a leak tape** in one row (331). Full, wet or cut: relay KCAN lets go. **It takes the machine's 24 V (425), shuts the valve in the drain hose (333), stops P-501 (444) and lights a lamp** (332): "Stopped. Look at can and tray, may be acid. Then reset."
- **It stays off until a person presses reset at the machine,** after can and tray are empty and the acid bottle is out. A blackout of supply B or a gas alarm asks for the same look and press.
- **From the 3% refrigerant warning on, all of it is dark:** machine, valve, floats, tape, lamp and button, by relays outside the gas area (335). The valve also shuts whenever the machine loses its power for another reason.
- **The tape:** round the whole tray and along its middle, x 3,300 to 4,130, y 257 to 650, z 147, 12 mm wide, **and a second tape with a contact of its own in the trough** of 2.66 L under coupling 3554 (`gate3/machine-hold`). Its plug pulled counts as wet. **Asked: wet at 0.5 L, all shut within 15 s.** On paper yes: tape unit 3 s, relay 0.02, valve 10 s (ASSUMED). Then 0.5 L and what runs in 13 s, 1.6 L, lie in a tray for 5.4. **The trough is the tight place:** full about 19 s after a hose tears, so 6 s are left for the water to reach the tape. The tape there lies at the lowest point. Buying conditions: valve shut within 10 s by its own stored force, tape unit within 3 s, its contact open when it is dead.
- **The daily emptying ends without a stop and without reset.** Floats and trough each have a plug at the can. **Two short pins in each plug part first and meet last;** they and the switch under the can hold a relay KDP (337). One of them open: machine and valve dark at once, no lamp, and the relay leaves floats and trough out of the row, because nothing drains then. KCAN lets go 0.2 s late (a small capacitor), so that KDP is first. The tray's own tape keeps watch. All back in: it goes on by itself.
- **Order, for page 17 of the handbook: machine off, both plugs out first. That shuts the valve; wait 15 s, only then open the coupling.** Trough off, can out. Back: can in until it clicks, trough on, hose coupled, **both plugs last.** A forgotten plug keeps the machine dark: that is the check.
- **A real stop stays a stop.** Full, or wet with the plugs in, it is kept through the emptying, and reset works only with can and both plugs in place. More than a few drops in the trough mean a leaking coupling: page 17 keeps the machine off until it is mended.
- **One fault:** a contact stuck in the machine's line leaves the valve, which still shuts. With the whole relay stuck in, machine and valve run on: at a full can the 9 L float still stops the water, at a wet tray nothing does. With a stuck reset button or holding contact the first stop comes, and the machine then starts by itself when the row is dry again.
- **So once a month, six tries, machine idle:** 9 L float up: the feed pump alone stops, no lamp. 13 L float up, then tape wet with a damp cloth: each time pump, machine and valve are off and the lamp shines. Float down and tape dry again: the machine has to stay dark until reset. Can out: machine and valve off, no lamp. **Tray and trough are wetted one after the other, each with a reset between them,** can and plugs in place.
- **Trial:** a cup of 0.5 L poured under each hose joint, and 7.5 L a minute into the trough: seconds until the valve is shut, 19 at most in the trough. Each plug pulled: machine and valve dark, no lamp.

## For the others

- **Control program:** the garden unit's help and the 80% mark as in section 1; its texts still say that the doorway fan starts by itself after a blackout (`logic.py`, `settings.yaml`); the doorway fan's text says "press ON beside the main switch".
- **CAD:** hatch and lid from `electronics/power/low_box.yaml`; buttons for the doorway fan beside the main switch; reset and lamp at the dosing machine.
- **Climate:** the sill's drip at x 100 or less, clear of hatch and red switch. A yes to the frost heater's order in section 1.
- **Garden:** floats, switch, tape and spring valve are yours to choose; the valve may draw 5 W while it moves and 1 W to stay open: supply B then carries 19.6 of its 20 A at the worst moment.
- **Shared numbers:** 0.8 kg in all (0.5 hatch, 0.3 relays, tape and buttons, ASSUMED); DEC-091. **Food page:** its open question on the highest hour is answered in section 1.
- **Handbook:** hatch shut after plugging in and in the evening round; ice first; card 3 names the fan's button; the six monthly tries of section 5; after a blackout the lamp at the dosing machine shines: look, then press. **Bench list:** converter at rest, hot relays after a blink, current circuit.

## Checks

- **Two fresh separate readers (Claude):** ten and eight points, all mended or named here. The largest: the frost heater was counted twice, the hob's lock was left out, and the steps at which things let go differed from the control program. The first count said 5.2 kW; 4.0 stands. The second reader found the drain valve live in gas, a daily emptying that would have lit the acid lamp, and the many night calls in frost. **The mends after the second reader are read by their author only.**
- Whole suite, 2026-12-29 in the cloud: 3,316 passed, 9 skipped, 3 failed. Two of the three were wiring tests that had to learn the new shared feed (lines 335, 336) and the can's switch; both pass now. The third, `test_release_never_clears_the_read_only_mark_itself`, fails only in the cloud, which works as root. Three small fuses (331 to 333) came in after that run; the sheets were drawn anew and the wiring tests that touch them ran again.
- The start lock keeps its fingerprint 8d0f484bf57d36ea. Relays and contactors: 245.

**Later addition (2026-12-29), trough and daily emptying:** relay KDP and a tape unit of its own, about +0.1 kg, 246 relays. A separate reader (Claude) found that the first drawing followed an order that nobody can carry out (the trough stands in front of the can) and could forget a leak; both are mended and held by `tests/test_low_box.py`. **The mends are read by their author only.**
