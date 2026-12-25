# Pictures of version 4: what to show, from where

**2026-12-25. A plan only, nothing is rendered yet.** The pictures wait for the drawing of version 4 with seats, climate boxes and the split battery, because pictures of version 3 would show stools that are already out. Places, lenses and light: `interior/scheme/version-4/shots.yaml`. **Every place ASSUMED, by eye.**

![Camera places](../../interior/scheme/version-4/cameras.svg)

| | Picture | Light | Waits for |
| --- | --- | --- | --- |
| **1** | through the front door: garden straight ahead | day, evening | version 4 |
| **2** | the long view to the front | day, evening | climate boxes drawn |
| 3 | the long view to the rear, glass door | day, grey day | climate boxes drawn, rear steps |
| **4** | two places at the table | day, evening | version 4 |
| **5** | the kitchen: steel worktop, hood, no window behind the hob | day, evening | hood air, refrigerator |
| 6 | the garden close | day | nothing |
| 7 | the bath: curtains, folded basin, way out | day | nothing |
| 8 | stairs and bed door | evening, night | rails |
| **9** | the bed | day, evening | nothing |
| 10 | open cupboards | grey day | storage |
| **11** | outside, door side | day, night | battery's sides |
| 12 | outside, sun side | day | nothing |
| 13 | outside, rear with steps | day, night | steps, guard bar |

**Bold: the six rendered first,** 12 pictures with their light. All 13 make 22.

**Rules for every picture**

- **Pictures 1 and 4 show seats that nobody may use yet.** Their caption adds: "Seats not to be used until a gas test has passed."
- It shows only what is in the plan. No people, at most two small terracotta things, nothing on the floor of a way out.
- **Release bars, extinguisher, signs and vents stay visible,** also when a picture would look calmer without them.
- Colors come from `interior/scheme/surfaces.yaml` and `interior/outside/outside.yaml`.
- Caption: "Impression, not evidence. Not built."
- Wide lenses make small rooms look larger. **Each picture names its lens, and the plan stands beside the pictures.**

**Before rendering:** run `python interior/scheme/version-4/shots.py` on version 4. It tells whether a camera stands in a box or looks at the back of one. On version 3 no camera stands in a box and nothing covers what it should show. It tries boxes only, no walls and no curtains.
