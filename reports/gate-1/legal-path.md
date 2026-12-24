# Gate 1, job 4: the legal path

Status: Concept. 2026-12-24. Serves gap C-19, SYS-001 and SYS-011. This is engineering research, not legal advice. **Nothing here says that TH-01 is legal, certified or safe.** Only the authorities named in the [compliance matrix](../../requirements/compliance-matrix.csv) can decide that.

## The answer

1. **Design basis: build and inspect the house to NFPA 1192, the recreational vehicle (RV) standard.** It is the only one of the five paths that fits a small house that moves often, and several places that allow wheeled homes ask for it.
2. **The legal category is a separate choice, made place by place.** Building to the RV standard does not make the house a legal home. The federal RV exemption covers only vehicles designed for recreation and not as a primary residence, and our brief describes a home. Never declare it an RV in one place and a permanent home in another without checking that both can be true.
3. **Make the body narrower than 8 ft.** At today's 2,550 mm (8.37 ft) the house meets the federal size test for a *manufactured home*, if it is designed as a dwelling. Below 2,438 mm (8.00 ft) it does not, and it also meets the 96 inch width limit that some states keep on smaller roads. We recommend **2,420 mm as the largest finished width**. This is the owner's choice: see [DEC-004](../../decisions/DEC-004.md).
4. **Build to the stricter of the RV standard and the tiny-house appendix of the residential code** wherever both can be met within the weight cap. That keeps the later door to a local dwelling permit as wide as possible. It does not open it.

Confidence: high on the federal size test and the RV exemption, medium on state rules, low on any one city until its office answers.

## Why 8 feet matters

Federal law ([42 USC 5402(6)](https://uscode.house.gov/us/usc/t42/s5402/)) calls a transportable dwelling a manufactured home when it passes **any one** of these size tests. A HUD rule adds that an RV certified to the right standard, and not designed as a primary residence, is exempt ([24 CFR 3282.15](https://www.law.cornell.edu/cfr/text/24/3282.15)).

| Test | Limit | TH-01 today | At 2,420 mm |
| --- | --- | --- | --- |
| Body width on the road | 8 ft (2,438 mm) or more | 8.37 ft: **meets it** | 7.94 ft: no |
| Body length on the road | 40 ft or more | 22 ft: no | 22 ft: no |
| Area when set up | 320 ft² or more | 184 ft²: no | 175 ft²: no |

All TH-01 figures are CALCULATED from `params/th01.yaml` (length 6,700 mm). Width counts projections that hold interior space, but not eaves ([24 CFR 3280.2](https://www.law.cornell.edu/cfr/text/24/3280.2)). A fold-out sunspace would count toward the area.

A July 2026 law ([Public Law 119-101](https://uscode.house.gov/us/usc/t42/s5402/)) changed the definition from "on a permanent chassis" to "with or without a permanent chassis". Removing the wheels is therefore no way out. The size tests did not change. States have about a year to accept homes without a chassis, so check again at Gate 2. HUD itself wrote in 2018 that it has no authority over tiny homes below these sizes ([83 FR 57677](https://www.govinfo.gov/content/pkg/FR-2018-11-16/html/2018-24950.htm)).

**What this does not solve.** Below 8 ft the house leaves the federal system and falls under state building, modular or RV law, which may be stricter. California's housing department wrote in 2016 that a tiny home outside every recognized category must meet the state building code before anyone may live in it ([bulletin](https://www.hcd.ca.gov/sites/default/files/docs/building-standards/ib-2016-01.pdf)). A housing lawyer should confirm the size reading.

What the narrower body costs, all CALCULATED:

| Item | Sum | Change |
| --- | --- | --- |
| Outside footprint | 0.13 m × 6.7 m | −0.87 m² (5.1%) |
| Roof solar, at the density in gap C-02 (0.193 to 0.225 kW/m²) | 0.87 m² × density | −0.17 to −0.20 kW |
| Shell area | 2 × 0.13 × 6.7 + 2 × 0.13 × 2.7 | −2.4 m² |
| Shell mass, at 9.1 to 12.4 kg/m² | 2.4 m² × mass per area | −22 to −30 kg |

The inside narrows too, and thicker walls (gap C-03) add to it. With 1.5 mm skins and no lining, CALCULATED:

| Wall core | Inside width, 2,550 mm body | Inside width, 2,420 mm body |
| --- | --- | --- |
| 75 mm | 2,394 mm | 2,264 mm |
| 108 mm | 2,328 mm | 2,198 mm |
| 130 mm | 2,284 mm | 2,154 mm |

The layout, roof, wall and crop work must price that together.

## Five paths compared

Scores 1 (poor) to 5 (good) are ASSUMED judgments. Weights: moves freely 30%, honest about living in it 25%, possible for one house 20%, fits the design 15%, accepted in enough places 10%.

| Path | Moves | Honest | One-off | Fits | Accepted | Score | Main reason |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **A. RV, NFPA 1192** | 5 | 2 | 4 | 4 | 4 | **3.8** | Made for travel. Temporary use by definition |
| B. Park model, ANSI A119.5 | 2 | 2 | 3 | 1 | 4 | 2.3 | Below 320 ft² it must be a unit that *needs* a special road permit. Ours is sized not to |
| C. Dwelling, residential code with tiny-house appendix | 1 | 5 | 3 | 3 | 2 | 2.8 | Approved for one site, or by a state program |
| D. HUD manufactured home | 1 | 5 | 1 | 1 | 4 | 2.3 | A federal factory approval system, far too heavy for one house |
| E. ICC/THIA 1215 tiny-house standard | 1 | 5 | 1 | 3 | 1 | 2.3 | Not published |

**Biggest weakness of A:** the brief describes a home, with a year-round garden. Selling or labeling it as an RV while telling people to live in it full time would contradict the exemption. With the narrower body the federal question no longer rests on that label, but the state and local one does. So path A is a way to build and inspect, not a promise about living in it.

**Path B:** the RV Industry Association gives the park model limits as no more than 400 ft², and a special movement permit if under 320 ft² ([RVIA](https://rvia.org/system/files/media/file/Tiny%20Homes.pdf)). New Jersey uses the same test ([NJAC 5:23-4D](https://www.nj.gov/dca/codes/codreg/pdf_regs/njac_5_23_4D.pdf)). Some cities and inspectors still accept A119.5 for small units, so ask before relying on it.

**Path E:** the first draft closed for comment on 2025-11-24 and the committee was still working through comments in the autumn of 2026 ([ICC](https://www.iccsafe.org/committees/is-osmth/)). It is meant for permanent occupancy, so it is the one to watch. Check again at Gate 2.

## Where people may live in it

These examples were chosen because their sources could be read, and to show how differently places treat the same house. They are not a recommendation of where to go.

| Place | What we found | What it means for TH-01 |
| --- | --- | --- |
| Maine | A ["tiny home"](https://legislature.maine.gov/statutes/29-A/title29-Asec101.pdf) is built to ANSI A119.5 or NFPA 1192, is up to 400 ft², fits the road limits and is made for **permanent living**. By law it is **not** an RV. It gets a [state title](https://www.maine.gov/sos/bmv/vehicles/titles/tiny-and-manufactured-homes), and towns [must allow it](https://legislature.maine.gov/statutes/30-A/title30-Asec4363.html) where single-family houses are allowed, under the same land rules | The closest match found: our design basis, with an honest label as a home. Open question: how a self-built one gets its title, since new ones need a certificate of origin |
| Colorado | A state "tiny home" is on a chassis, for long-term living, up to 400 ft², and is [not an RV and not a manufactured home](https://codes.findlaw.com/co/title-24-government-state/co-rev-st-sect-24-32-3302/). It is [built to the residential code](https://www.archuletacounty.gov/wp-content/uploads/2024/11/Tiny-Homes.pdf). | Path C. An 8.37 ft body may be shut out as a manufactured home (our reading, to confirm) |
| Washington | A tiny house is built to the state building code. For houses built elsewhere, the state [checks plans, inspects the work and issues an insignia](https://www.lni.wa.gov/licensing-permits/manufactured-modular-mobile-structures/tiny-homes/). In mobile home parks, cities [may not ban](https://app.leg.wa.gov/RCW/default.aspx?cite=35.21.684) an RV or wheeled tiny house used as a main home, with safety and toilet conditions | Path C, or a park. The state also inspects RVs made by one person |
| Oregon | An RV may be a home [in a park with water, power and sewer](https://oregon.public.law/statutes/ors_197.493). A county [may allow one](https://oregon.public.law/statutes/ors_215.490) on some rural lots, but for a **tenant** who owns or leases it, while the landowner lives in the main house | In a park with hookups. The rural rule does not let landowners live in their own RV |
| Los Angeles | Allowed as a second dwelling with a [certified label and many design rules](https://dbs.lacity.gov/sites/default/files/efs/pdf/publications/adu/ib-p-zc-2020-021-guidelines-for-construction-of-adu.pdf) | **Conflicts:** no single-piece composite cladding, no equipment on the roof, no slide-outs, a steep roof over half the area, and water, sewer and power must be connected |
| San Diego | [Similar](https://www.sandiego.gov/sites/default/files/dsdib403.pdf): label from a national body, wheels hidden, no gas | Possible, connected to utilities |
| West Sacramento | [Allowed as a main or second home](https://ceqanet.lci.ca.gov/2025050147) since 2025 | But in April 2026 the state [told the city](https://www.hcd.ca.gov/sites/default/files/docs/policy-and-research/ordinance-review-letters/west-sacramento-adu-findings-04072026.pdf) that only the building code or a manufactured home qualifies as a second dwelling. California rules are moving |

**Pattern:** most permissions want an outside certification label, utility hookups, or a main house on the same lot. A fully off-grid home, alone on its own land, is the hardest case.

## On the road

| Topic | Finding | Effect |
| --- | --- | --- |
| Whose rule is the width? | The federal 102 inch rule covers commercial vehicles. FHWA says [RVs are not covered](https://ops.fhwa.dot.gov/FREIGHT/publications/size_regs_final_rpt/), so each state decides | The basis given for 2,590 mm in the brief and `th01.yaml` is wrong for this house |
| 96 inch roads | [New York](https://www.nysenate.gov/legislation/laws/VAT/385) starts from 96 inches and allows 102 on listed highways and, outside New York City, on roads with lanes of 10 ft or more. A [trade source](https://askthervengineer.com/your-know-it-all-guide-to-rv-width-and-why-it-matters/) lists AL, AZ, IL, MD, MO, NY, TN, WV and DC with 96 inch limits on some roads | A body and fenders within 2,438 mm avoid the question |
| Weight rating | Trailers rated at 10,000 lb or less follow [FMVSS 110](https://www.law.cornell.edu/cfr/text/49/571.110): tire placard, cargo label, and water counted as cargo. Reflective tape is required on wide trailers rated [over 10,000 lb](https://www.law.cornell.edu/cfr/text/49/571.108), except those made only for living or office use | Rate the trailer at exactly 10,000 lb. Fit the tape anyway |
| Who certifies the trailer? | NHTSA letters differ. In [1986](https://nhtsa.gov/node/57996) it said a person assembling a trailer for their own use is not governed by the federal standards. In [1970](https://www.nhtsa.gov/node/64176) and [1972](https://www.nhtsa.gov/node/65806) it said trailers built by do-it-yourselfers must meet the lighting standard | The 1972 letter answered a publisher of do-it-yourself plans: the rules bind the finished trailer, not the plans. Meet the standards anyway, and put every step needed for that in our build guide. Anyone who builds to sell must certify and [label](https://www.law.cornell.edu/cfr/text/49/567.4) each trailer |
| Brakes | In an RVIA [table from 2017](https://www.rvia.org/system/files/media/file/Trailer%20Brake%20Requirements.pdf) almost every state with a clear entry requires brakes well below our weight, many on all wheels. The table came through damaged and breakaway rules could not be read | Keep brakes on every wheel and a breakaway system, as in the brief |
| Title and plate | A one-off trailer usually needs receipts, an inspection and a state-issued number, for example in [Connecticut](https://portal.ct.gov/dmv/vehicle-services/get-vehicle-inspection/homemade-trailers) and [Texas](https://prod-origin.txdmv.gov/sites/default/files/body-files/Assembled_Trailers_Information_Sheet.pdf) | Keep every receipt and photo from the first weld. A bought, certified chassis with its own papers is simpler |

## What it changes in the design

1. **Outside label.** The RV Industry Association inspects its member factories, so it is unlikely to serve one house. An independent inspector is needed. One, NOAH, is [reported](https://thetinylife.com/noah-tiny-house-certification/) to accept self-built houses if the trailer design carries an engineer's stamp (2023, secondary source, price not confirmed). Inspections may start before the walls are closed (Washington's do), so choose the inspector before the build.
2. **Old and new editions.** The federal RV exemption names the **2015** editions of both standards ([24 CFR 3282.16](https://www.ecfr.gov/current/title-24/subtitle-B/chapter-XX/part-3282/subpart-A/section-3282.16)). The industry now uses NFPA 1192 of **2026** and A119.5 of **2025** ([RVIA](https://www.rvia.org/standards-regulations/association-and-ansi-adopted-standards)). Check the design against both NFPA editions.
3. **Battery voltage.** The low-voltage RV standard reaches [60 V DC](https://ia601909.us.archive.org/9/items/ansi-rvia-lv-standard-for-low-voltage-systems-in-conversion-and-recreational-vechicles/ANSI%20RVIA%20LV%20-%20Standard%20for%20Low%20Voltage%20Systems%20in%20Conversion%20and%20Recreational%20Vechicles.pdf) (2020 edition). A 48 V battery fits if its charging voltage stays under 60 V. Solar strings above that fall under other electrical rules. Whether NFPA 1192 of 2026 has lithium battery rules is unknown to us.
4. **Ceilings.** The tiny-house appendix asks for 2,032 mm (6 ft 8 in) in living spaces and 1,930 mm (6 ft 4 in) in kitchen and bathroom ([2021 text, Seattle version](https://seattle.gov/documents/Departments/SDCI/Codes/SeattleResidentialCode/2021SRCAppendixQ.pdf)). Lamps and ducts may not hang lower. Use these as layout limits.
5. **Exits.** A secondary source says NFPA 1192 wants at least two separate ways out of the sleeping and living spaces, which matches SYS-011. Sizes are UNREAD.
6. **Greywater reuse must ship switched off.** Oregon treats greywater as [sewage](https://www.oregon.gov/deq/Residential/Documents/onsite-RVsitingWWfs.pdf) that may not go on the ground, and allows toilet flushing only at its [strictest level](https://www.epa.gov/waterreuse/oregon-onsite-collected-waters-onsite-non-potable-water-reuse), with bacteria tests three times a week. California needs [disinfection](https://19january2025snapshot.epa.gov/waterreuse/summary-californias-water-reuse-guideline-or-regulation-onsite-non-potable-water-reuse) and local approval. Both rules were written for buildings; how they apply to a vehicle is open. Reuse saves only 5 L/day (ASSUMED budget), so it is a weak reason to take on this burden. Size the waste tanks as if reuse were never allowed (gaps C-06, C-07).

7. **Foam walls and fire.** The recommended basis does **not** ask for gypsum board over the foam, as far as we could read. The clause text comes from NFPA committee papers of the 2021 cycle, not the 2026 edition, which is still UNREAD.

| Rule set | What it asks of foam in walls and ceilings | Applies to TH-01? |
| --- | --- | --- |
| [NFPA 1192](https://docinfofiles.nfpa.org/files/AboutTheCodes/1192/1192_A2025_REC_AAA_FD_Agenda_08_23.pdf), clause 6.3.1 in those papers | Foam may not be the **exposed** inside surface. That surface needs a flame spread index of 200 or less (ASTM E84 or UL 723) | Yes, our design basis. The skin with its coating must be tested |
| [24 CFR 3280.208](https://www.law.cornell.edu/cfr/text/24/3280.208) | 5/16 in gypsum board or an equivalent, or full-scale fire tests. Foam flame spread 75 or less, smoke 450 or less. Floors are not named | Only to a HUD manufactured home. Not if DEC-004 option A is chosen and holds, or the RV exemption applies |
| Residential code R316.4 ([2018, North Carolina](https://ncosfm.gov/residential/0316-spray-foam-tg-thermal-barrier/open)) | An approved thermal barrier: gypsum board, wood panel, or a system tested to NFPA 275 | Only on path C, such as Colorado or Washington |

**A rule that does not ask for a barrier does not make the wall safe.** Two people would sleep inside plastic foam behind a thin skin. Before the wall is frozen, a fire engineer should judge it (HZ-01, HZ-05), at least for the kitchen, the battery bay, the bed and both exit routes. Without a barrier, path C stays closed unless a tested lightweight barrier is added. This is the one place where we do not follow answer 4 above by default, because gypsum board everywhere would cost 280 to 370 kg (ASSUMED, wall core study).

## Inputs and method

Question: which legal identity should the design follow? Sources were found by web search and read on 2026-12-24 through a page reader that returns summaries and short quotes, sometimes from a stored copy up to three months old. **We have not compared clause wording with the official text ourselves.** Do that before anyone relies on a clause. Sources marked "secondary" or "trade" are weaker.

## Checks

- Widths, areas and changes recalculated by script: 2,550 mm = 8.366 ft, 2,420 mm = 7.940 ft, 2.42 × 6.7 m = 174.5 ft².
- Reading the federal definition in the statute, the regulation and the HUD notice gave the same three size tests.
- A separate reviewer checked the federal rules, New York, the vehicle letters and the sums, and found no error there. The reviewer did find that our first draft misread Maine, blurred the RV standard with RV status, and left out the inside width. All are corrected here. The Los Angeles and West Sacramento rows, the brake table, the title pages, the 96 inch list and the greywater sources were **not** checked by the reviewer.
- Failed: the Colorado state rules page and the NFPA scope page did not open. County and statute copies were used instead.

## Not covered

Canada and other countries, insurance, product and publisher liability, loans, taxes, building-permit fees, fire districts, wildfire zones, powered axles, and the electrical, plumbing and gas codes in detail. No authority has been contacted, because that needs the owner's approval.

## Next

| Action | Who |
| --- | --- |
| Decide the body width (DEC-004) | Owner |
| Correct the basis of `travel_width`, and the width itself if approved, in `th01.yaml` | Chief engineer |
| Read NFPA 1192 (2015 and 2026) and fill in the UNREAD rows. Look for free read-only access first, then ask the owner before buying | Compliance |
| Choose the inspector, and ask them about one self-built house | Compliance, after the owner approves contact |
| Choose the first place to park, then ask that office | Owner, then compliance |
