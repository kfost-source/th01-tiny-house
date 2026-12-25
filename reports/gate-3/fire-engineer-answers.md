# The fire engineer's letter, answered by ourselves

2026-12-25. The owner asked for this: nobody can be reached over the holidays, so we answer our own letter and go on. **These are our assumptions, not an engineer's judgment.** No fire test, no gas simulation. The letter is still to be sent and should still be, later.

**Result: go on designing and drawing the floor battery. Nobody sleeps aboard while it is in the house, until question 9 is passed and a fire engineer agrees.** We found no way to argue that rule away; Two published home papers point the same way, and neither is binding here: one is a sample handout of a superseded California code edition, the other a British specification that says of itself that it is not a British Standard.

SOURCED = published, read through a summarizing page reader, not word for word. CALCULATED = our hand sums. ASSUMED = our choice.

| Question | Our answer | So we build |
|---|---|---|
| 1. Sleep over it? | **No, for now** | Everything as if people will sleep there; the ban stays |
| 2. Which failure? | A whole module of 16 cells; two batteries count as one fire | Fuse at each battery, open frame, no credit for a maker’s no-spread claim |
| 3. Gas limits? | **Left out,** see below | The gas counts as not passed anywhere |
| 4. Pipe above the roof? | Yes, as the least bad way; still to be shown to be enough | Steel pipe outside the rooms, second mouth, nightly blow test |
| 5. Show the spread how? | **Left out,** see below | Nothing yet |
| 6. Filter? | Counts as zero | No filter |
| 7. Floor above? | 30 minutes at 60 °C, only just | 41 mm fire floor, stopped penetrations, held down |
| 8. Alarm and way out? | Low tone plus bed shaker, lit window | Ladders at both bed windows, one card |
| 9. Which test? | The whole arrangement, burning and not burning | A mock-up before anybody sleeps aboard |
| 10. Rated electrical parts? | Keep gas out and sparks away; cut the power at the gas alarm | No sparking part in the bay or within 1.5 m of a mouth unless it is rated |

## 1. Can people sleep over it?
- SOURCED: California's 2019 home code, as [one fire district's sample handout](https://www.woodsideca.gov/DocumentCenter/View/94/Energy-Storage-system-3-foot-separation-requirements-PDF) gives it (R327; the sheet says "SAMPLE ONLY", the edition has since been replaced), bars such batteries from sleeping rooms and from habitable space, asks 914 mm to doors and windows outdoors, and 914 mm **between units**. The [British PAS 63100:2024](https://bsigroup.com/siteassets/pdf/en/insights-and-media/insights/brochures/pas-63100-2024.pdf) (6.5.5, not a British Standard) bars them outright from **voids, roof spaces and lofts**, and keeps outdoor enclosures and the outdoor vent 1 m from escape routes, doors, windows and other vents. We found no rule that settles a towable home, for or against.
- **The question neither of us can dodge:** a closed-in bay under the floor is close to what PAS calls a void. We have no reading that makes it not one.
- **Least bad choice:** build with the battery, and use the house by day on conditions, until question 9 is passed:
  - nobody sleeps aboard, naps included;
  - nobody aboard alone who would need help getting out, and no guest who is still to be shown the ways out;
  - siren, shaker, both ladders, both window lights and the cards fitted and tried first;
  - everybody leaves at the first alarm, and nobody goes back.
  By day the danger is smaller, not gone.

## 2. Which failure?
- SOURCED: [European ship guidance](https://emsa.europa.eu/tags/download/7643/5061/23.html) wants one cell set off in three witnessed tests without the next one going; if modules may follow, the gas must be shown to be led away. The common battery standard IEC 62619 passes if no fire comes out; it does not count cells ([battery-spread](https://github.com/kfost-source/th01-tiny-house/blob/gate3/battery-spread/reports/gate-3/battery-spread.md)).
- ASSUMED: a maker's "no spread" claim lowers the odds, not the design case, until we have read the report. After a crash, flood or scrape: every cell. No design here covers that, so everybody stays 40 m away and nobody sleeps aboard until the battery has been checked.

## 3. Which limits?
- **Left out:** an automatic safety filter stopped our work on the gas amounts, so there is no answer here.
- **Least bad choice:** treat the gas as not passed, whatever battery is chosen. The sleeping ban rests on this.

## 4. Pipe above the roof?
- **The pipe itself is settled by the gas thread** in [gas-pipe-decision.md](https://github.com/kfost-source/th01-tiny-house/blob/gate3/floor-battery-vent/reports/gate-3/gas-pipe-decision.md): one round 80 mm pipe for each battery, up to 1.5 m above the panels, no filter counted, nothing opening under the floor. Two cells venting at once are already over the pressure we believe the battery allows, and a whole module is not covered. We take their answer and have nothing to add.
- SOURCED: ship guidance leads the gas straight to open air, through steel ducts that do not pass the living rooms, and treats 1.5 m round an outlet as an area for burnable gas.
- ASSUMED: yes, as the least bad way. **Its own dangers:** blocked by ice, wasps or a slipped joint; a leak low by the front door; the 1.5 m round the mouth.
- So: steel, outside the rooms, one pipe a battery, never joined; second mouth higher up behind a membrane; blow test at dusk and through the night. A failed blow test means nobody stays aboard.
- **Distances, from the papers above and SAF-01:** no mouth within 1 m of a way out, and at least 1 m from every door, window and other vent. The second mouth sits high on the rear sun-side corner, so the sun-side bed window and the glass door must be measured against it on the drawing, and the lit window of question 8 must never be the one under a mouth. **Still to be measured.**
- Still to be solved: a pipe blocked low down. No way out can be shown for it. The gas thread owns the pipe.

## 5. Simulation, test, or both?
- **Left out:** an automatic safety filter stopped our work on the gas amounts, so there is no answer here. The gas thread has its own answer in gas-pipe-decision.md, also still to be reviewed; the laboratory test of question 9 decides in the end.

## 6. Gas filter?
- ASSUMED, and the same in [gas-pipe-decision.md](https://github.com/kfost-source/th01-tiny-house/blob/gate3/floor-battery-vent/reports/gate-3/gas-pipe-decision.md): counts as zero until a laboratory shows otherwise. None is fitted: a clogged filter is a blocked pipe.

## 7. The floor above?
- SOURCED: the [European ship guidance](https://emsa.europa.eu/tags/download/7643/5061/23.html) is good practice, not binding, and asks a 60 minute rating (A-60) for the **boundaries of the battery space itself**. Between battery and people it sets no rating at all: it says to keep the battery out of the accommodation. That is a point against our whole arrangement, not a target we miss by 30 minutes.
- Our own requirement SAF-01 asks the floor above the battery to stay under **60 °C for 30 minutes.**
- CALCULATED (`sim/fire/barrier.py`, rerun today): the 41 mm build-up passes 60 °C after **34 minutes** at a steady 800 °C and **30** at 1,000, counting no heat leaving the cold side. Counting the 20 mm air gap as working air, 42 and 36. The older 39 and 35 minutes were to 75 °C, not to our 60.
- **So: it just passes SAF-01 on paper, with nothing to spare, and only against a steady flame.** A rating like the ships' is set with a rising furnace curve, which our hand sum is not, so the two cannot be compared. Fitting, screws, edges and joints are not in the sum.
- Rail to rail, 20 mm open air above it, held down against about 4 kN a bay, both ends of the bay open. `fire-barrier.md` wants no gap, because still air helps little and flame can get into a gap; the gap comes from the blast work, which needs it. **The two pages disagree, and the gap owner is the blast study.** Until they agree, count the sealed figures, 34 and 30 minutes.
- A closed box is out: 2 to 4 bar on paper, the lid holds 0.16.
- **Every penetration of this floor** (battery cables, sensor wires, the hold-down parts) must be filled with a stopping tried to the same 30 minutes, and both edges of the air gap closed to flame. Who checks it, and when, is still to be settled.

## 8. Alarm and way out?
- SOURCED: in the [studies quoted here](https://core.ac.uk/download/10827561.pdf) 31% of young adults in deep sleep slept through the usual high tone at 75 dBA, none through a 520 Hz tone. The same [review](https://link.springer.com/content/pdf/10.1007/s10694-022-01265-8.pdf) finds strobe lights wanting. On shakers it says only that they **may** help deaf and hard of hearing people, perhaps less for older people, with no agreed way to measure them and only 36 people asked, so our shaker is unproven and counts only if it is fixed where the head really lies. The sleepers expected a signal; real nights are worse.
- So: 520 Hz siren, at least 75 dBA at the pillow with the bed door shut, plus a shaker under the mattress. No spoken choices. One lit window.
- Asleep: both by the lit bed window, the door side one unless it is the bad side. Awake: front door at the first alarm, else the glass door. Then forward past the truck, 40 m, upwind, nobody goes back.
- CALCULATED: both out after about 66 seconds, slow ones 131, with help up to 169. The project's own limits for getting out are still **unmet.**

## 9. Which test before anybody sleeps aboard?
- SOURCED: the 2026 American storage rule, as [a consultant tells it](https://www.energy-storage.news/nfpa-855-2026-edition-updates-and-what-they-mean-for-energy-storage-projects/), asks for a large fire test where one unit must not set off the next, and for a test with the escaping gas lit on purpose.
- So, by a laboratory, never by us: real battery, frame, pipe, fire floor and a piece of house floor with the windows' places marked. Three runs: gas not lit, gas lit, pipe blocked. Measure poison and burnable gas at every way out, heat above the floor, pressure in the bay.
- Pass: no fire spreads from one battery to the other **in the test**, although the design still counts both as one fire; gas at the way out within limits the fire engineer sets; the floor's top under **60 °C** for 30 minutes (SAF-01), and the stopping of every penetration tried with it. SAF-10 asks for a way out that stays bearable for three times the measured escape time and at least 3 minutes, so with our slowest 169 seconds that is about 8.5 minutes instead of 3. Then five unannounced night trials, both out within 3 minutes, and a fire engineer's yes.

## 10. Rated electrical parts inside?
- SOURCED: ship guidance lets no battery gas into rooms and cuts the power when gas is found.
- ASSUMED: none inside, if the bay is open to the outdoors and the floor above has no hole into the rooms. Anything that can spark stays out of the bay and 1.5 m from both mouths, or it is rated. That includes roof plugs, fans, climate units and lights.
- **When the sensors fail,** the house behaves as if there were gas: a lost or silent sensor counts as gas, fans and units off, everybody out, nobody sleeps aboard. Which gas is watched for, at what level and where the sensors sit, is the gas thread's to set and is not written down yet.
- At the gas alarm fans and climate units stop, both battery contactors open; siren, shaker, window light and gas sensors run on their own small supply. Room lamps are not switched.

## What this decides for the battery choice
1. A gas outlet stays a must-have. Among candidates that have one, smaller cells and a readable spread report come first.
2. One place or two: both count as one fire, but the California sheet asks 914 mm between units. Neither layout keeps it: the two places were about 440 mm apart. [DEC-055](../../decisions/DEC-055.md) puts both side by side and departs from the 914 mm knowingly. One place needs one frame and one fire floor.
3. No product we know removes the sleeping ban.

**Not in this page:** gas amounts, limits and spread (questions 3 and 5). **Still to be solved:** a pipe blocked low down, a whole battery burning after a crash or water.
