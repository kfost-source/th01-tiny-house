# The fire engineer's letter, answered by ourselves

2026-12-25. The owner asked for this: nobody can be reached over the holidays, so we answer our own letter and go on. **These are our assumptions, not an engineer's judgment.** No fire test, no gas simulation. The letter was not sent and should still be, later.

**Result: go on designing and drawing the floor battery. Nobody sleeps aboard while it is in the house, until question 9 is passed and a fire engineer agrees.** We found no way to argue that rule away; two published home rules point the same way.

SOURCED = published, read through a summarizing page reader, not word for word. CALCULATED = our hand sums. ASSUMED = our choice.

| Question | Our answer | So we build |
|---|---|---|
| 1. Sleep over it? | **No, for now** | Everything as if people will sleep there; the ban stays |
| 2. Which failure? | A whole module of 16 cells; two batteries count as one fire | Fuse at each battery, open frame, no warning time counted |
| 3. Gas limits? | **Left out,** see below | The gas counts as not passed anywhere |
| 4. Pipe above the roof? | Yes, as the least bad way; not shown to be enough | Steel pipe outside the rooms, second mouth, nightly blow test |
| 5. Show the spread how? | **Left out,** see below | Nothing yet |
| 6. Filter? | Counts as zero | No filter |
| 7. Floor above? | 30 minutes, the least we accept | 41 mm fire floor, 20 mm air above it, held down |
| 8. Alarm and way out? | Low tone plus bed shaker, lit window | Ladders at both bed windows, one card |
| 9. Which test? | The whole arrangement, burning and not burning | A mock-up before anybody sleeps aboard |
| 10. Rated electrical parts? | Keep gas out and sparks away; cut the power at the gas alarm | No sparking part in the bay or within 1.5 m of a mouth |

## 1. Can people sleep over it?
- SOURCED: California's home rule, as [one town's sheet](https://www.woodsideca.gov/DocumentCenter/View/94/Energy-Storage-system-3-foot-separation-requirements-PDF) gives it, bars such batteries from sleeping rooms and from spaces opening into them, and outdoors asks 914 mm to doors and windows. The [British PAS 63100](https://bsigroup.com/siteassets/pdf/en/insights-and-media/insights/brochures/pas-63100-2024.pdf) also bars voids and 1 m round escape routes, doors and windows. Both are for houses. We found no rule that settles a towable home, for or against.
- **Least bad choice:** build with the battery and use the house by day; sleep elsewhere until question 9 is passed. By day the danger is smaller, not gone: awake people leave at the first alarm.

## 2. Which failure?
- SOURCED: [European ship guidance](https://emsa.europa.eu/tags/download/7643/5061/23.html) wants one cell set off in three witnessed tests without the next one going; if modules may follow, the gas must be shown to be led away. The common battery standard IEC 62619 passes if no fire comes out; it does not count cells ([battery-spread](https://github.com/kfost-source/th01-tiny-house/blob/gate3/battery-spread/reports/gate-3/battery-spread.md)).
- ASSUMED: a maker's "no spread" claim lowers the odds, not the design case, until we have read the report. After a crash, flood or scrape: every cell. No design here covers that, so everybody stays 40 m away and nobody sleeps aboard until the battery has been checked.

## 3. Which limits?
- **Left out:** an automatic safety filter stopped our work on the gas amounts, so there is no answer here.
- **Least bad choice:** treat the gas as not passed, whatever battery is chosen. The sleeping ban rests on this.

## 4. Pipe above the roof?
- SOURCED: ship guidance leads the gas straight to open air, through steel ducts that do not pass the living rooms, and treats 1.5 m round an outlet as an area for burnable gas.
- ASSUMED: yes, as the least bad way. **Its own dangers:** blocked by ice, wasps or a slipped joint; a leak low by the front door; the 1.5 m round the mouth.
- So: steel, outside the rooms, one pipe a battery, never joined; second mouth higher up behind a membrane; blow test at dusk and through the night. A failed blow test means nobody stays aboard.
- Not solved: a pipe blocked low down. No way out can be shown for it. The gas thread owns the pipe.

## 5. Simulation, test, or both?
- **Left out:** an automatic safety filter stopped our work on the gas amounts, so there is no answer here. The laboratory test of question 9 decides in the end.

## 6. Gas filter?
- ASSUMED: counts as zero until a laboratory shows otherwise. None is fitted: a clogged filter is a blocked pipe.

## 7. The floor above?
- SOURCED: ships ask 60 minutes between battery and people.
- CALCULATED: our 41 mm passes 75 °C on its cold side after 39 minutes at 800 °C and 35 at 1,000. That fits 30 minutes, **not 60.**
- People need 1 to 3 minutes to be out, so 30 is accepted with one condition: nobody counts on staying inside. Rail to rail, 20 mm open air above, held down against about 4 kN a bay, both ends of the bay open. A closed box is out: 2 to 4 bar on paper, the lid holds 0.16.

## 8. Alarm and way out?
- SOURCED: in the [studies quoted here](https://core.ac.uk/download/10827561.pdf) 31% of young adults in deep sleep slept through the usual high tone at 75 dBA, none through a 520 Hz tone. Bed shakers work well, strobe lights poorly ([review](https://link.springer.com/content/pdf/10.1007/s10694-022-01265-8.pdf)). The sleepers expected a signal; real nights are worse.
- So: 520 Hz siren, at least 75 dBA at the pillow with the bed door shut, plus a shaker under the mattress. No spoken choices. One lit window.
- Asleep: both by the lit bed window, the door side one unless it is the bad side. Awake: front door at the first alarm, else the glass door. Then forward past the truck, 40 m, upwind, nobody goes back.
- CALCULATED: both out after about 66 seconds, slow ones 131, with help up to 169. The project's own limits for getting out are still **not met.**

## 9. Which test before anybody sleeps aboard?
- SOURCED: the 2026 American storage rule, as [a consultant tells it](https://www.energy-storage.news/nfpa-855-2026-edition-updates-and-what-they-mean-for-energy-storage-projects/), asks for a large fire test where one unit must not set off the next, and for a test with the escaping gas lit on purpose.
- So, by a laboratory, never by us: real battery, frame, pipe, fire floor and a piece of house floor with the windows' places marked. Three runs: gas not lit, gas lit, pipe blocked. Measure poison and burnable gas at every way out, heat above the floor, pressure in the bay.
- Pass: no spread to the second battery; gas at the way out within limits the fire engineer sets; the floor's top under 75 °C for 30 minutes. Then five unannounced night trials, both out within 3 minutes, and a fire engineer's yes.

## 10. Rated electrical parts inside?
- SOURCED: ship guidance lets no battery gas into rooms and cuts the power when gas is found.
- ASSUMED: none inside, if the bay is open to the outdoors and the floor above has no hole into the rooms. Anything that can spark stays out of the bay and 1.5 m from both mouths, or it is rated. That includes roof plugs, fans, climate units and lights.
- At the gas alarm fans and climate units stop, both battery contactors open; siren, shaker, window light and gas sensors run on their own small supply. Room lamps are not switched.

## What this decides for the battery choice
1. A gas outlet stays a must-have. Among candidates that have one, smaller cells and a readable spread report come first.
2. One place or two: for fire no difference we can show, both count as one fire. **Weight may decide.** One place needs one frame and one fire floor.
3. No product we know removes the sleeping ban.

**Not in this page:** gas amounts, limits and spread (questions 3 and 5). **Not solved:** a pipe blocked low down, a whole battery burning after a crash or water.
