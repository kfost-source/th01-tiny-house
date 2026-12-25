# Which license covers what, before the first release

2026-12-25. Desk check of the repository, the brief (8.8) and public license texts. **No release was made, nobody was contacted. This is not legal advice.** Web pages were read through a page reader, some from stored copies.

**Answer:** the three licenses in [LICENSES](../../LICENSES/README.md) fit and can stay. Eight points are open. **The most urgent one is free to avoid: nothing should go to a free Onshape account yet.**

**The repository is already public and already offers its files under these licenses.** Whoever has a copy keeps its license. So a later change binds only later copies. The two additions below only give more rights; a stricter license would not reach old copies. It also means that material of others must be kept out **before each upload**, not before a release.

> **Answered on 2026-12-25: yes, with the two additions ([DEC-051](../../decisions/DEC-051.md)).** Since then the table, the notices in programs, the list for other files, the note on the dosing machine and `THIRD-PARTY.md` are in place. The text below is the state before. **Still open:** conflict 1 (Onshape, a question of its own), conflict 2 (FreeCAD fields, CAD thread), and a line inside each text file, which waits until the open branches are joined.

## One question for the owner

> **Do you confirm the three licenses, with two additions?** Hardware CERN-OHL-S 2.0, software GPL 3.0 or later, documents CC BY-SA 4.0. Added: (1) the build guide and the build plan may also be used under the hardware license; (2) our programs that draw parts, with the helpers they need, may be used under either the hardware or the software license.

**We recommend yes.** It costs nothing. Anyone may build and sell the house, and must keep improvements they pass on open. After outsiders contribute it is hard to change.

## Open conflicts first

| | Conflict | Why it matters | What we propose |
| --- | --- | --- | --- |
| **1** | **Onshape's free plan gives everybody more than our license does.** Its [terms](https://www.onshape.com/legal/terms-of-use) (dated 2020-07-15) say that for public documents of free users made since 2018-08-07 the owner grants any third party a license to use, copy, change and pass on "without restriction". A LICENSE tab does not limit that. The free plan is also meant for non-commercial work | "Improvements stay open" would no longer hold for that copy. **Once an outsider has added work under our license, the owner may not give that wider right for them at all** | **Upload nothing of the house yet.** The parity reports in this branch say "Onshape NOT RUN". The brief wants the Onshape model, so this is a later question of its own: accept it, pay for a plan, or leave Onshape out. Settle it before the first outside contribution |
| **2** | **Our FreeCAD files say "All rights reserved",** in the license field and in the link beside it. It is a preset; found in all three files here and in three more on `gate2/house-scripts` | The file contradicts our license | The CAD route writes `CERN-OHL-S-2.0` and its address into both fields (CAD thread) |
| **3** | **The build guide needs the hardware license too.** That license counts as source all that is needed to make the product, installation information included ([text](https://opensource.org/?p=2172), 1.8). The guide is CC BY-SA only. CERN's FAQ calls Creative Commons the usual choice for manuals, so whether the guide is "needed" is a judgment | The owner breaks nothing. But who passes on a changed house with a changed guide may face two share-alike licenses that do not accept each other | Addition 1. Simpler but against the brief's default: the hardware license alone |
| **4** | **Programs that draw parts are GPL, the parts are hardware.** CERN's [FAQ](https://ohwr.org/project/cernohl/wikis/FAQ) says its S license and the GPL are not compatible; it speaks of chip designs, not of CAD programs, so this is our own caution | The program is the form in which a part is changed. `cad/route/`, `chassis/`, `layout/`, `climate/sleeves/`, `interior/` | Addition 2, **helpers included,** because the part programs load them. Weak side: someone may pass on changes under one of the two only |
| **5** | **Much here was made by an AI program.** The US Copyright Office [says](https://copyright.gov/newsnet/2025/1060.html) that giving prompts is not enough for copyright; human choice, arrangement and changes can be | Parts may have no copyright, so nobody could be held to "keep it open". Using the files stays free either way. For hardware copyright is [thin anyway](https://certification.oshwa.org/process/hardware.html) | Say in the release that AI was used, claim nothing more. Ask a lawyer only if enforcing ever matters |
| **6** | **Most files name no license, and none names a holder.** 207 of 653 files carry a license line; no text file (`.md`) does | The brief asks for a notice in every file that can hold one; CERN's [guide](https://cdn.hackaday.io/files/1888788080956352/cern_ohl_s_v2_user_guide.pdf) also asks for a copyright line | After the yes, a script adds the line to texts, diagrams and requirement files. One list, `REUSE.toml` ([standard](https://reuse.software/spec-3.3/)), covers tables, pictures and models. To claim that standard, the overview must move out of `LICENSES/`. Which name stands there is the owner's choice; the account name `kfost-source` is enough for a start |
| **7** | **Six programs carry the hardware tag** against our own table: `sim/air-and-gas/air_gas.py`, `sim/road-and-leaks/road_leaks.py`, `sim/interfaces/dosing_cases.cpp`, `tests/test_air_gas.py`, `test_bom.py`, `test_road_leaks.py`. The reviewer counted 12 more on open branches | A reader gets two answers | Correct them after the yes, or make them "either" where they draw parts |
| **8** | **The note on the Nutrient Dosing Machine is incomplete.** Its software is MIT and one symbol file is CC BY-SA 4.0; our note names only CERN-OHL-P 2.0 and CC BY 4.0 | No harm: none of its files is copied here | Complete the note after the yes |

## Onshape: three ways

Prices from Onshape's [page](https://www.onshape.com/en/pricing), terms from its [terms of use](https://www.onshape.com/en/legal/terms-of-use) of 2020-07-15; both stored copies of 2026-12-24, read through a page reader.

| | A. Without it, for the first release | B. Free plan, knowingly | C. Paid plan |
| --- | --- | --- | --- |
| Cost | none | none | **$1,500 a year** (Standard, one person, billed yearly, no monthly plan) |
| Our license | holds everywhere | that copy may be used without sharing changes, for good | a public document can carry a LICENSE tab with our terms, which then count |
| Risk | the brief's third model is missing | the plan is for non-commercial work; once others have contributed, we may not give their work away like that | after cancelling, Onshape may delete the content; what falls back to free may become public under its terms: unclear |
| What strangers get | FreeCAD, STEP and Blender files; FreeCAD is free to install | also a model to turn in the browser | the same as B |

**What is lost without Onshape:** a model that anyone can turn in the browser, moving doors and folding parts there, and one independent check: whether our solids survive in a CAD program with another geometry core. Reading our STEP file a second time does not replace it (DEC-026). SYS-012 asks for three equal models, so its Onshape part would stay **not shown**.

**Decided on 2026-12-25: A.** The coordinator chose it under the owner's standing word to go with what is recommended; the owner can change it. The release page must say openly that the Onshape model is missing. Nothing is burned: B or C can follow any day, while B cannot be taken back. If that one check is wanted sooner, a plain test part that says nothing about the house can go to the free plan.

## Which license for which kind

| Kind | Where | License | Remark |
| --- | --- | --- | --- |
| CAD models, drawings, floor plans, sections, wiring and pipe diagrams | `*.step`, `*.FCStd`, `*.blend`, `chassis/chassis.png`, `electronics/power/one-line.svg`, `water/diagram.svg`, `interior/plans.png`, `interior/section.png`, `layout/plans.png` | CERN-OHL-S 2.0 | A diagram one builds from is hardware, not a picture |
| Circuit boards | none in this branch | CERN-OHL-S 2.0 | KiCad's symbols and footprints come with their own terms; add their note when the first board arrives |
| Shared numbers, design data, results, parts list | `params/`, `*.yaml`, `*.csv`, `*.json`, `bom/` | CERN-OHL-S 2.0 | Bare facts may have no copyright at all |
| Programs that draw parts, and their helpers | see conflict 4 | **CERN-OHL-S 2.0 or GPL 3.0 or later** | Addition 2 |
| All other programs, tests, control logic and its settings | `*.py`, `*.cpp`, `software/` | GPL 3.0 or later | The output of a program is not under the program's license. CERN's FAQ treats software and hardware of one project as separately licensed, so the control program may stay GPL only |
| Build plan and build guide | `manufacturing/`, `docs/build-guide/` | **CC BY-SA 4.0 or CERN-OHL-S 2.0** | Addition 1 |
| Reports, handbook, rules, decisions, renders | `reports/`, `handbook/`, `requirements/`, `decisions/`, `interior/view_*.png` | CC BY-SA 4.0 | May go into work under GPL version 3, [not the other way](https://creativecommons.org/2015/10/08/cc-by-sa-4-0-now-one-way-compatible-with-gplv3/) |
| Weather files | `data/weather/` | not ours, NASA's terms | Credit stands there; the data version NASA asks for is unknown |

**The kind of file decides, not the folder.**

## Three ways compared

| | A. Share alike (today) | B. Middle | C. Free for all, nearly as the dosing machine |
| --- | --- | --- | --- |
| Hardware / software / documents | CERN-OHL-S / GPL 3 / CC BY-SA | CERN-OHL-W / LGPL or MPL / CC BY-SA | CERN-OHL-P / MIT / CC BY |
| Who sells a changed house | must open the changes | must open changes to our parts only | may keep them closed |
| Mixing the kinds | needs the two additions | easier | no trouble |
| Use of the dosing machine | allowed | allowed | nearly the same licenses |
| Fits the brief | **yes, its default** | partly | partly |

**A, with the two additions.** The house is for people to live in; a hidden change to a safety part is the last thing we want. A cannot force safety, only openness. C would be right if wide use by companies mattered more.

A license that forbids selling was not considered: it is not open source.

## What we may not pass on

| Material | In the repository? | Rule for us |
| --- | --- | --- |
| Makers' drawings, 3D models, photos | None found. File names, the diagrams' text and the three Blender files were searched. **The pictures were not looked at,** and most are stored apart from this copy | Link. Draw our own simple stand-in from published sizes |
| Data sheets and manuals | None. About 200 links to PDF files | Link and write down single values with the source. Copy no page, table or picture |
| Standards of UL, NFPA, ICC, ANSI, SAE | None found by a word search, only clause numbers and short summaries. Not compared with the originals, which we do not have | Link and clause number. **UL's standards body goes further:** its [policy](https://ulse.org/wp-content/uploads/2026/07/ULSE-External-Copyright-Policy-Jul-2026.pdf) of July 2026 asks for written permission before any part is reproduced **or put into an AI tool.** How far that binds is a legal question; we keep to it |
| NOAH's and trade groups' pages | Short quotes and our summaries | Keep quotes to a few words, with the link |
| Federal rules (CFR) and federal reports | Summaries | Free to use in the US. States' texts: check each before copying |
| Weather | Five NASA files | Allowed with credit; NASA asks to be told, which needs the owner's yes |
| Food values | `garden/nutrients_usda.csv` with USDA's record numbers; `garden/dry_store.csv` from websites that copy USDA | USDA's own data is [public domain, CC0](https://fdc.nal.usda.gov/index.html). Credit it for both files, and take the second one's values from there before a release |
| Python packages, simulation programs | Only names and versions | Nothing to pass on. Most that the scripts load are BSD, MIT, Apache 2.0 or alike (package index, 2026-12-25). Copyleft ones: **Blender's own module, whose [makers say](https://www.blender.org/support/faq/) that published scripts using it must be under the GPL,** so `cad/route/blender_job.py` and `interior/render.py` must always stay available under the GPL; in the tool test only, Gmsh (GPL) and Honeybee (AGPL); FreeCAD and IfcOpenShell (LGPL, from memory). Blender files themselves belong to whoever made them. If a release ever bundles programs, each license must go along |
| Brand names | In the parts list | Say that they belong to their owners and that nobody endorses the house |
| The brief, the tool list, personal data | Not found as files. The requirement sentences are repeated in `requirements/system.sdoc`, as intended. The owner's full name is the author of 39 commits | A name in the history stays public. The owner should know; removing it would rewrite the history, not advised |

**This changes the reading hour:** questions 24 and 25 of the [look-ups](../gate-3/look-ups.md) are UL papers. Their notes should not come to us unless UL's terms allow it. The other publishers' terms are still to be read by the person at the screen.

## Before the first release, in this order

1. The owner's answer to the question above.
2. Then we change, in one pull request: the table, `REUSE.toml`, the tags, the FreeCAD preset, the dosing machine note, and notices in texts, diagrams and requirement files, set by a script. Add a check that stops wrong tags and the FreeCAD preset in new branches.
3. For GitHub to show a license, the main folder needs a full, unchanged license text; a short overview [is not recognised](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository), and several texts may show unclearly. An overview for people is enough; the promise to be recognised is not needed.
4. `THIRD-PARTY.md`: weather, food values, brand names, packages.
5. `CONTRIBUTING.md`: contributors confirm that the work is theirs and that they accept both additions.
6. A `NOTICE` with the address of the source, "no warranty", "concept, do not build".

## Weak points

- License texts were read as summaries. Patents, trademarks, product liability and building plans as a protected work were not studied. **A license with "no warranty" does not remove the duty to warn.**
- The open branches were searched by file name and key words, not read.
- That the free Onshape plan still has these terms must be read on the page itself before any upload.
- **Reviewed separately,** 12 findings, worked in and not reviewed again. The worst: the first draft read as if the licenses were still to be given, while the public repository already gives them; and the freedom for part programs did not reach the helpers they cannot run without.
