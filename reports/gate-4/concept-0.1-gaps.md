# What is missing for a first public release, "Concept 0.1"

2026-12-25. Brief 8.8. **No release was made, no tag set, no license changed.** The label Concept means: ideas only, do not build.

**Result: not ready. Three things must be settled first; the rest is a few days of tidying.** A Concept release needs no passed tests. It needs to be honest, complete for what it claims, and easy to open.

## Must be settled first

1. **The owner confirms the license table** in `LICENSES/README.md`. The table itself asks for this before the first tagged release, and it is hard to change once others contribute.
2. **A house on the chosen trailer,** the shorter gooseneck (owner, 2026-12-25): floor plan, frame and CAD that belong together. I advise waiting for it, because old and new figures side by side invite mistakes.
3. **Merge the finished branches.** Several branches hold work that `main` lacks, among them sway, controls, frame and weight. Without them the release would be kinder to the design than our own newest results are.

## What a release must contain, and what we have

| Brief 8.8 asks | State | Missing |
| --- | --- | --- |
| Tagged source | No tag, no release | Tag `v0.1.0` after the points above. **No Onshape copy before version 1.0.0** (owner, 2026-12-25); the release text says so, sentence in [release-licenses.md](release-licenses.md#the-onshape-copy-for-version-100) |
| STEP files | Loose parts, joints, old frame, old layout | A house. Mark or leave out the old bumper-pull files |
| PDF drawings | **None** | General arrangement, sections, one-line and pipe diagram as PDF |
| Parts list | `bom/`, 33 of 44 lines with a price, about 26,600 dollars | The open lines; license and source of each |
| Build guide | Draft in `docs/build-guide/`, build plan in `manufacturing/`, both marked not for building | A house to describe; for Concept the draft may go along with that warning on top |
| Test results | [Virtual tests](virtual-tests.md), [physical tests](physical-tests.md) | Repeat on the release version |
| Change log | `CHANGELOG.md`, all under "Unreleased" | Cut to a readable 0.1 section |
| Known problems | Spread over status, hazards, risk register | **One page**, worst first, copied into the release text |
| Checksums | None | SHA-256 list made by the release script |

## Smaller gaps

- **`README.md` and `reports/STATUS.md` hold old figures** beside new ones. The README's weight lines are corrected here; the rest needs one careful reading once the chosen house is drawn.
- **The repository's one-line description on GitHub still says "under 10,000 lb".** It is 12,500 lb.
- **GitHub shows no license,** because the texts sit in `LICENSES/` and there is no file it recognises in the main folder. A short `LICENSE.md` that points there would do; it adds no new terms, but it touches licensing, so the owner should see it first.
- **List of things made by others:** only the dosing machine and the weather are named. Python packages, fonts, pictures and textures are not listed with their licenses.
- **`SAFETY.md`** should carry the worst known failures by name (fire escape, wet braking, frost charging, heat), not only the fields that are unproven.
- **Clean rebuild:** works on a clean Linux machine ([report](clean-rebuild.md)). On Windows three CAD steps are open, and an outsider is still to come.
- **Git LFS allowance:** downloads by the public count against the owner's 10 GiB a month (brief 8.8). Put the big files in the release itself.
- **Privacy:** run `python tools/privacy_check.py` on the owner's computer, with the private word list, over the whole history. In the cloud that list is missing, so only the public rules run.
- **Release text:** the Concept label, "Do not build, live in or tow", known problems and what is still to be reviewed must stand in the first lines, not at the end.

## Order

1. Owner: license table (minutes).
2. Merge, then house CAD, then drawings.
3. Known problems page, release script with checksums, third-party list.
4. Rebuild on GitHub's machine and on a clean Windows computer.
5. A separate reviewer reads the release as a stranger would. **Then ask the owner for the yes to publish.**
