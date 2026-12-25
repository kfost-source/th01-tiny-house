# What can fail in the garden and the dosing machine

2026-12-25. Desk work with simulated dosing faults. Table: [safety/fmea-garden.csv](../../safety/fmea-garden.csv), 42 rows in the form of `safety/fmea.csv`; these come on top of that file's rows W24, W26, W27 and W31.

**Result: the worst thing the garden can do is make people ill through raw food.** One thing is enough today, germs that get in: leaves are eaten raw and nothing shows the germs. Acid in an eye comes second: two slips, and people notice at once. Garden water at a drinking tap comes third **through the pipes** (seven failures together for plant food, three for caught water) but not **through people:** a jug or a wrong hose is enough.

**Fourteen of the 42 failures can hurt somebody on their own**, eleven more could not be judged, and seventeen cannot. "On its own" means: this one failure, with the house as it is designed today and rules that are only proposed left out. Nothing here has been built or tried.

![Fault trees](../../safety/garden-trees.svg)

## Asked for two trees, drawn three

The task expected acid on a person and garden water in the drinking water as the two worst. Germs in food were added, because by this table they are worse than the second: likelier, unseen, and Listeria can kill. `HZ-12` gives food poisoning harm 3, "needs a doctor". **Proposed: harm 4.**

| Outcome | Fewest things that must go wrong together | Which |
| --- | --- | --- |
| Germs in food | 1 today, 2 once loop food is cooked by rule | Ill person, dirty hands, seed or water; then **and** eaten raw all the same |
| Acid blinds an eye | 2, **because no 15 minutes of rinse water is shown** | Coupler drips **and** no goggles; box unlocked **and** cap opened |
| Garden water at a tap, by hand | 1 today, 2 with labels, keyed couplings and a dye test | Jug filled from the wand or the feed tank; hoses mixed up, both have the same 3/4 inch thread |
| Caught water at a tap, through the pipes | 3 | Overflow of the feed tank blocked, its refill stays open, drinking line loses pressure (M-27, open) |
| Plant food at a tap, through the pipes | 7 | See the tree |

"Fewest" is a count, not odds. A common cause, such as a bad repair or a hard road, can bring several at once.

## The worst gaps

Score is harm x likelihood x how hard it is to notice, 1 to 5 each, ASSUMED. It sorts the work; it is not a probability.

| Score | Gap | Smallest fix | Rows |
| --- | --- | --- | --- |
| 60 | **Germs in the loops, unseen.** SAF-19 has no rule for them | Take over "cook all food from the loops until three monthly tests are clean" as a rule | G01 |
| 60 | **Shoots and sprouts:** germs in the seed. Shoots are not in SAF-19 | Same laboratory rule for shoots as for sprouts; cooked until then | G03 |
| 48 | **Eye rinse** is drawn on paper only | No acid aboard before it has run 15 minutes, lukewarm, without power | D22 |
| 48 | **Mushroom spores,** no safe level for a home | Mushrooms stay optional; box under suction | G06 |
| 40 | **Mist for the mushrooms: no document says which water.** Water that stood warm can carry *Legionella* | Fresh drinking water each day, tank dried between batches | G08 |
| 32 | Acid box or cabinet left unlocked | Lock that shows it is open; place still to be chosen | D02 |
| 32 | **Drinking hose and nutrient hoses fit each other** | Another thread or keyed coupling on every nutrient and feed hose; dye test after each repair | D17 |
| 32 | 120 V lamps over wet tubs | Damp-rated lamp, ground-fault breaker, plugs above the water, plug pulled before spraying | G11 |
| 30 | **The same pack in tanks A and C: the machine gives no alarm** | Shaped fillers tried in real; one tank refilled at a time | D10 |

**One link nobody had written down (D04):** rejected batches carry acid into the waste tank. If somebody then pours a cleaner with chlorine into the toilet or a drain, poisonous gas can come back up in a small bathroom. The label "no chlorine" is planned at the dosing bay and the sink; **it is needed at the toilet too.**

## Who has to act

| Who | What | Rows |
| --- | --- | --- |
| Requirements | A rule for loop food and shoots in SAF-19; HZ-12 to harm 4; day and dose limits of SAF-15 as in [VT-17](vt-17-dosing-faults.md) | G01, G03, D13 |
| Water | Couplings that cannot be mixed up; label at the wand; mist water; label at the toilet | D17, D18, G08, D04 |
| Layout | Place for acid box, eye rinse and salts; tray of 45 L | D02, D22, D19, D21 |
| Electrical | Lamps and plugs over wet tubs | G11 |
| Controls | No feeding permit after the second stop in 24 h; alarm from the loop pH probe; cut the machine's power, and keep it off, when acid leaves the bottle unasked | D13, D08, D23 |
| Garden routines | Two makes of pH test liquid, a look after each calibration and weekly; alkalinity strip at each outside fill | D24, D25 |

**Left out:** pests and sprays, allergies to a crop, knives, lifting, and lamps that burn (row P28 of the main table). Two faults at once are covered only by the trees and by eight simulated pairs.
