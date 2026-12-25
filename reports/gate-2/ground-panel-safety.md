# Ground solar panels on wet grass (HZ-71, HZ-50)

2026-12-25. Desk study with hand sums. Everything is still to be bought, built and tested, and no electrical code was read, only quotes from codes. One separate reviewer: 12 findings, acted on; the corrected text still needs a second review. Builds on section 7 of `reports/gate-3/electrical-safety.md` (branch `gate1/solar-safety`, 3fabbbd).

**Question:** can the eight ground panels be made safe enough to use on wet or dewy grass?

**Answer: not today. None of the ways, alone or together, is good enough with parts we could find.** The rule stays: **no ground panels on wet ground, dew included.**

**The way worth designing:** panels of about 24 V, each on its own lead, feeding converters at the house that are *isolated*, meaning no wire joins the panel side to the battery or the house frame. A cut lead or panel then shows about 29 V instead of 122, and the first bared wire has no path through the ground. **One part is missing:** a converter that is isolated, lifts 20 V to 57 V and also tracks the sun like a solar controller. We found each half of that, not both in one.

**Its price:** about 29% less power from the ground panels, at least 26 kg more, roughly $5,500. The house is already near or over its weight limit, so those kilograms must come out somewhere else.

## Is 15 V the right limit?

**It is the strict international limit, and we could not disprove it. Two US rules give 30 V.** All three were read as quotes, not in the standards themselves.

| Source | Limit in wet places, direct current | Read how |
| --- | --- | --- |
| IEC 61140 | 60 V dry without large contact, **15 V everywhere else** | [Industry summary](https://www.ieee802.org/3/ad_hoc/PDCC/public/2021/ES1_LPS_SELV_1_0821.pdf) |
| US pool rules, NEC Article 680 | **30 V** continuous, 12.4 V if chopped 10 to 200 times a second | Training papers [1](https://pacodealliance.com/wp-content/uploads/2023/12/Article-680-Swimming-Pools-by-Mike-Holt.pdf), [2](https://www.electricalassociation.com/Images/images/Online/PDFs/Education/PowerPoints/2021/Powerpoint2020NECCodeHighlightsPart1.pdf) |
| UL 1310, power supplies | **30 V** | Quoted in UL's [firefighter study](https://fsri.org/sites/default/files/2021-07/PV-FF_SafetyFinalReport.pdf) |

What a current does (direct current, UL study): felt from 2 mA, cannot let go from 40, deadly above 240. It uses 500 ohm as the worst body. NASA allows [0.4 mA in normal use, 2 mA for a startle, and calls 40 mA catastrophic](https://www.nasa.gov/sites/default/files/atoms/files/electrical_shock_technical_brief_ochmo.pdf).

**30 V is not harmless:** 29 V drives 34 mA through a body of 850 ohm and 58 mA through 500, enough to hold a hand on the wire.

**Proposed, for the electrician to accept:** nothing bare above 15 V in normal use, and never above 30 V after one failure, plus no path to earth. A panel that keeps 15 V even when cut would need half the voltage again and about four times the copper. We did not design it.

## What each way does

CALCULATED with `electronics/ground-panels/touch.py`, worst cold morning; every row is in [results.md](../../electronics/ground-panels/results.md). Which failure leads to which voltage is our judgement. Weight, price and minutes are added to today's design, mostly ASSUMED; ranges are in the results.

| Way | One failure | With its protection dead as well | kg | USD | Min | Parts found |
| --- | --- | --- | --- | --- | --- | --- |
| Today | Cut lead or panel: **122 V, 244 mA**. The [300 mA earth-fault device](https://www.morningstarcorp.com/wp-content/uploads/datasheet-ground-fault-protection-device-en.pdf) looked at would not trip | the same | 0 | 0 | 0 | |
| 1. Screened lead, check contacts | House end trips, sun end stays at 122 V. Cut panel: 122 V | 122 V | 6 | 700 | 1 | Cable and plugs separately (electrical study), no complete set |
| 2. Shutdown at the panel | Lead: 122 V for up to 30 s. **Cut panel: 61 V stays** | 122 V | 5 | 450 | 0 | [Tigo TS4-A-F](https://ressupply.com/documents/tigo/TS4-A-F_Data_Sheet.pdf), $38 to 45, "under 30 s". No faster one found |
| 3. Dry stands or mats | 122 V. A wet mat conducts | 122 V | 12 | 400 | 4 | Many |
| 4. Mount off the ground | 122 V, harder to reach. A wing on the house can tip it empty in about 21 m/s of wind (roof study) | 122 V | 30 | 1,500 | 0 | None ready |
| 5. Converter at the panel, 120 V lead | Lead: 120 V AC until a breaker acts. Cut panel: 61 V across it, none to earth | 120 V AC | 24 | 1,900 | 2 | [APsystems EZ1-LV](https://www.solar-electric.com/lib/wind-sun/APsystems_Microinverter_EZ1-LV_Datasheet.pdf), $299 |
| 6a. Small panels, plain booster at the house | Cut lead or panel: 29 V. **Booster shorted or its minus loose: 57 V or more on the lead** | 57 V | 18+ | 5,000 | 3+ | [Genasun GVB-8-WP](https://cdn.shopify.com/s/files/1/0756/6913/files/GVB-8-WP_Manual.pdf), $205, a real solar controller |
| **6b. Small panels, isolated converter at the house** | **Cut lead or panel: 29 V, none to earth.** Isolation broken: 57 V, but behind whole insulation | 57 V | 26+ | 5,500 | 3+ | [Victron Orion-Tr 24/48-8.5](https://www.victronenergy.com/upload/documents/Datasheet-Orion-Tr-DC-DC-converters-isolated-100-250-400W-TR.pdf): isolated, can be switched off, **not a solar controller** |

**Best with today's panels: 1, 2 and 3 together,** with an earth-fault trip that also stops the shutdown units and opens both poles. A bared core then soon loses its path to earth. A hand across both cores for up to 30 s, and 61 V at a cut panel, stay. Not good enough.

**Way 5 is the fallback to study.** Its lead is guarded like any garden socket. Open: common ground-fault breakers are [not made for power flowing backwards](https://iaeimagazine.org/columns/ul-question-corner/high-frequency-hf-rated-gfcis-and-ul-3700-plug-in-pv-pipv-certifications/); the breaker must open both wires; the 430 W panel passes the 60 V input limit on the worst morning (60.9 V); nothing is said about battery inverters; and it charges the battery through the inverter, which makes the frost stop (SAF-02) harder. A single 24 V panel is below its 27 V working range.

## The design to work out (6b)

- **Sixteen 175 W panels, two on each of the eight boards:** 2.80 kW instead of 3.44. They stay part of the house. [Sunman SMF175M](https://master-instruments.com.au/file/67268/1/Sunman-SMF175M-4X09UW.pdf), 23.9 V, 3.0 kg, 1,504 x 673 mm.
- **Never two in a row:** that gives 58 V. The usual solar plugs allow this mistake between neighbours, so they must be replaced by plugs that fit only the house.
- **Eight isolated converters in an outside box,** one for each board, with a remote switch for the frost, over-voltage and red-switch stops.
- **An insulation check of the leads before each start,** because a broken isolation or a bared wire shows no other sign.
- **Boards without metal,** so nothing can become live. Feet lift plugs and boxes about 150 mm.
- The earth-fault trip opens the ground leads too. **No ground panels on shore power** until the miswired-post guard is chosen, unless the isolation is shown to hold that voltage: the converter's is only 200 V DC.

**Why not the plain booster (6a)?** It is a real solar controller and lighter, but its minus is joined to the battery and the house frame. One shorted booster puts 57 V on an open plug, a miswired campsite post reaches the grass, and it has no stop input. Our panel's 9.50 A also passes the manual's 8 A short-circuit limit, though the manual accepts panels that work at up to 9 A.

**Power:** in full sun about 2.3 kW reaches the battery instead of 3.3. The 15 m leads lose 6.8% and weigh 25 kg instead of 7. Losing the harvest of this share against losing all eight panels on wet days is still to be compared.

## Still to be proven

1. No isolated solar controller for 20 V input was found. Whether the Victron unit can work straight from a panel is unknown; it may collapse the panel's voltage.
2. The small panel's sheet gives no temperature figure. The voltage is 29.2 V with one figure of its family and **30.7 V with the harsher one, over 30.** -34 °C comes at night; the coldest sunlit hour is milder.
3. No US listing or seller was found for the panels, and no price for this one.
4. The insulation check, the box, the plugs and the boards are still to be designed. Their weight and the fused 57 V cable are not in the figures.
5. A person lying in a puddle, a child or an animal is not covered by the sums.
6. Whether the new boards, 1,504 x 1,346 mm, fit the stowing place.

**Before the rule can be lifted:** the missing converter found or designed, a wet lead and a wet panel cut on purpose and tried with a test resistor, and a licensed electrician's acceptance.

## Next

- Electrical: judge 6b, then 5; rerun the crop light with 16 small panels and with wet days counted.
- Requirements: the two-step limit above for SAF-09 and HZ-71 is a proposal, still to be settled.
- With the owner's yes only: ask makers about the converter on a panel and the panel's temperature figure.
