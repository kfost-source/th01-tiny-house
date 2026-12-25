# NOT SENT

*Draft of 2026-12-25 to the makers of the batteries compared in `floor-pack.md`. Nobody has received it. It may go out only after the owner's yes. Fill in the brackets by hand; keep the filled copy out of the public repository.*

---

**Subject: Fire test report and conditions of use for [battery]**

Hello,

We are designing a one-off tiny house on a road trailer, in which two people sleep. We are considering [number] of your [battery], in two halves of 48 V, each lying in a closed tray under the floor. A steel pipe for each tray would lead gas above the roof if a cell fails. Everything is still to be bought. Before we choose, a fire engineer will need answers to these questions. "We don't know" and "we don't allow this" are useful answers.

**Fire test**

1. May we have the full laboratory report of the cell-to-cell fire test for this exact model and version, with appendices? Is anything inside different from the one tested?
2. How many runs were made, at what charge and starting temperature? Which cell was started, and how?
3. How many cells ran away in each run, and how was that checked? How hot did the cells beside it get? At what temperature does this cell's valve open?
4. How many litres of which gases came out, how fast at the strongest, and how many grams of hydrogen fluoride, measured how? Did the gas burn, or was it kept from burning?
5. How hot was the case, where, and for how long was it watched? Was a fan, cooling fluid or extinguisher running, and is there a result without it? Was a second battery connected?
6. Was it tested with two cells failing at once, crushed, in salt water, or with aged cells?

**Our use, please answer in writing**

7. Where does gas leave the case? Was a pipe fitted in the test, at what pressure does the outlet open, what thread or flange does it have, may a pipe sit on it, and what back pressure is allowed? **If it has no outlet: can one be fitted by you, and would the fire test still hold?**
8. May it lie flat in a closed tray under a floor that is vented to the outside, be towed on roads, meet road salt and spray? Which way may it lie to the direction of travel? May it be carried at both ends, with steel stops against the case, for 20 g along the road and 8 g across? What shaking was it tested for?
9. May we have a drawing with plugs, bolts and valves, the free space it needs, the listings it holds or has applied for (UL 1973 above all), the price, and delivery in the US?

**Electrical**

10. May one battery run alone at 48 V, and with which extra parts, of what size, weight and price? What current may it give for hours?
11. Is a switch built in that cuts the battery off, on one pole or both, and can an outside wire open it? Do you offer a sealed contactor inside the battery, and what does it do in gas that can burn?
12. What fuse does it have or need: size, and the largest short-circuit current it can break? What short-circuit current can the battery give?
13. Is precharge for the inverters built in, or must we add it, and for how much capacitance?
14. Can we read each cell's voltage and temperature, over which connection, and is its description open to customers?
15. Which signals come out by plain wire: charge allowed, discharge allowed, fault, overheating?
16. What are the lowest temperatures for use, charging and storage?
17. May we have the full installation and service manual?

[Only one of these lines]

- *EPTechnologies:* Is the 48 V version the same inside as the ship version with the DNV approval, and does that fire test cover it?
- *RoyPow:* Is the lasting current of one MBmax14.3H 100 or 140 A? Your papers give both.
- *Expion360:* Does every cell have its own fuse, and was one cell forced to fail in a full battery?
- *MG Energy Systems, RS230:* May we have the report of the spread test under IEC 62619, 7.3.3? How many cells ran away in each run? Did the flooding fluid of your manual run in that test, and is there a result without it? What are size, weight and price of the Master LV for two batteries that each work on their own? Your manual asks for a moisture-free place: is an open steel frame under a towed house allowed, with IP65? What is the state of the Lloyd's approval? For the gas pipe: what length, bends and counter-pressure do you allow, at what pressure does the relief open, does it stand 1 kPa of test air from the pipe side, and what gas temperature do the seals of flange kit MG3000473 stand? May the kit be used outside a rack?

The design will be published as open source. Please mark anything that we may read but not publish.

Thank you,

[name]
[how to reach me]

---

**Not for the letter:** what counts as an answer is in `battery-test-report-check.md` (branch `gate3/battery-spread`, 44ac0c5). Even a perfect report leaves the gas path to be judged for a whole battery. Questions 1 to 9 come from the cell and pack threads, 10 to 17 from the electrical and pack threads' lists of unknowns. Checked by the author only.
