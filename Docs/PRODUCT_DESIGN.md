# EDUverse: The Living Campus

Product design, 27 December 2026. **Direction approved by the project owner. Apart from Milestone 5, nothing in this document has been built.** The quality standard is in [QUALITY_PLAN.md](QUALITY_PLAN.md). Each stage still needs its own go-ahead.

**The end goal is the complete, realistic, explorable EDU campus.** *First Walk* is an early release on the way there. It does not replace the reconstruction, and finishing one milestone or release does not finish the project.

Milestone 5, the December 2021 entrance, comes first.

| Decision, 27 December 2026 | Status |
|---|---|
| *First Walk* as the first student-facing release | Approved. Building it needs a separate go-ahead |
| Corrected "2017 view" beside the untouched original | Approved with conditions (section 5) |
| Time Machine before the AI guide | Approved |
| AI guide only after EDU information is approved | Approved |
| Milestones 6 to 10 of the reconstruction plan | Kept |
| Visual upgrade from entrance to field before *First Walk* | Approved. Building it needs a separate go-ahead |
| Only original assets, or ones that may be published and shipped | Approved |
| Two student characters as a pilot, after the visual upgrade | Approved |

## Two tracks, one campus

**Campus track:** the reconstruction, which every other part depends on. **Experience track:** what players can do there. Work moves between them in stages, and each stage stops for review.

| Campus track | Experience track |
|---|---|
| 5. Entrance, December 2021 (built, conditionally accepted, walkthrough pending) | |
| | [Visual upgrade, entrance to field](VISUAL_UPGRADE_PLAN.md), approved as a step, not started |
| | *First Walk*, small polished version |
| 6. North gate, rest of the field, courts, platforms, stage | Time Machine for the entrance; more quest stops as places pass validation |
| 7. Slide and planted terraces | AI guide, once EDU information is approved |
| 8. Roof terrace and amphitheatre | Ambience and selected people, if performance allows |
| 9. Monument, hill paths and terrain | |
| 10. Rear buildings | |
| Verified interiors: library, main hall, café; classrooms and laboratories only with plans or photographs | |
| | Later: optional multiplayer, desktop release, browser access study |

The exact point where the tracks alternate after *First Walk* is the owner's choice at each review. **Browser access is a question to study, not a promise:** how a browser could show this campus, at what quality and running cost, has not been looked at yet.

## Summary

**The idea:** a walkable East Delta University campus that shows how it was rebuilt and how sure we are of each part.

**The first release:** *First Walk*, a short bilingual quest through the seven places that already exist and can already be walked. It ends with a badge.

**Order of the experience track**

| Step | What | Why here |
|---|---|---|
| 0 | Finish and review Milestone 5 | Everything else stands on it |
| 1 | Campus map data and evidence view | The quest, the guide and the Time Machine all need them |
| 2 | *First Walk* quest, with a guide that gives directions without AI | Smallest complete experience. Needs no paid service and no internet |
| 3 | Time Machine for the entrance | Uses models we mostly have |
| 4 | AI answers to questions about EDU | Needs approved EDU information and a paid service |
| 5 | People, sound and animation | Uses whatever performance is left |

**Four findings from the review change the original idea**

1. **The 2017 entrance model cannot go into the Time Machine as it is.** Its canopy and side block have known shape errors, up to about 9 m. Switching from 2017 to 2021 would present our modelling mistake as a change to the building. Section 5 has a fix that keeps the original model untouched.
2. **A 2021 campus cannot safely orient a 2026 fresher.** Signs, rooms and paths may have changed. The quest must teach about the campus *as it looked in December 2021* and must never be offered as current directions.
3. **There is little performance to spare.** Average speed is comfortable, but the slowest moments are already close to 30 FPS, and the Mac has shown memory warnings (section 6).
4. **We have no approved EDU information yet.** Until EDU supplies or approves some, the AI guide has nothing trustworthy to answer from.

## 1. What makes it different

> Walk the campus, see the evidence behind every wall, and learn your way around in Bangla or English.

| Strength | What the player notices | Already in place |
|---|---|---|
| **Honest reconstruction** | Turn on a view that colours each part by how well it is known | Every modelled piece carries an evidence grade: 85 seen in photographs or video, 29 estimated, 14 not visible and assumed |
| **Real places, tested routes** | Tasks lead to places that exist, along paths that have been walked in testing | 40 automatic checks in the campus level |
| **A guide that admits what it does not know** | Answers show their source, or say "I don't have a verified answer" | Design only |
| **Time travel with dates** | Each version shows its date and what is uncertain | Two entrance models; one needs correcting |
| **Bangla and English as equals** | Every text and answer in both languages | Bengali name sign only |

This is a positioning choice. I have not surveyed other university recreations, so it is not a claim that nobody else does this.

## 2. First complete playable experience: *First Walk*

**Goal:** one polished walk with a beginning, a middle and an end. Target length: 8 to 12 minutes, to be checked with real players.

**Start:** the forecourt. The player picks Bangla or English, then sees one line: "This is the campus as it looked in about December 2021. Sizes are estimated."

| # | Stop | Task | What it teaches | Place exists? |
|---|---|---|---|---|
| 1 | Forecourt and canopy | Find the tall white canopy | Moving, looking, the main landmark | Yes, Milestone 5 |
| 2 | Entrance steps | Walk up to the doors | Where the main entrance is | Yes, Milestone 5 |
| 3 | Stepping stones to the EDU letters | Follow the stones across the edge of the field | Using the map | Yes |
| 4 | Guard house | Find it, then turn on the evidence view | Front seen, sides and back assumed | Yes |
| 5 | Playing field and garden | Cross the field to the garden | Finding a route without a marker | Yes |
| 6 | Potted path and EDU sign | Match the sign to its name in the other language | Reading the campus in both languages | Yes |
| 7 | Evidence challenge | Find one part that is estimated and one that is clearly seen | How a historical reconstruction works | Yes |

**End:** a badge screen with the player's chosen name, the stops completed, the date and "Virtual completion badge. Not issued by East Delta University."

**Left out on purpose:** interiors, classrooms, courts, stage, slide, multiplayer, voice, combat, points and leaderboards. None of the stops depends on a place or room that has not been built.

**University facts:** a stop may show a fact about EDU only if it has an approved source. Without one, it talks only about what can be seen and how the place was rebuilt.

## 3. Gameplay and user journeys

### How a stop works

1. The guide gives a short task in the chosen language.
2. The player walks there. The map and a "show me the way" button are always available.
3. The player does one small thing: look, choose, match or answer.
4. A card explains the place, with its evidence grade and source.
5. Progress is saved, and the next stop opens.

A wrong answer explains and lets the player try again. Nobody can fail or get stuck.

### Who it is for

| Player | Wants | Journey |
|---|---|---|
| **New student** | To feel at home before arriving | *First Walk*, badge, free exploring |
| **Future student or parent, at a distance** | To see the place | Free walk, guide's directions, cinematic views later |
| **Former student** | To remember | Time Machine at the entrance |
| **Researcher or teacher** | To see how it was made | Evidence view, source list, comparison report |

### Screens

Title and language, objective line, map, place card, evidence view, settings, badge. Settings include text size, mouse speed, camera motion and captions. Colour is never the only signal in the evidence view; patterns and letters are used too.

### Saved data

Language, settings, finished stops and the badge name. All of it stays on the player's computer. There are no accounts, no tracking and no student numbers.

## 4. AI campus guide

### Two separate jobs

| | "Where is it? Take me there" | "Tell me about it" |
|---|---|---|
| **Answered from** | Campus map data | Approved documents |
| **Uses AI?** | Only to understand unusual wording. It never makes up the route | Yes |
| **Works offline?** | Yes | No |
| **If unknown** | "That place is not in this reconstruction" | "I don't have a verified answer", with where to ask EDU |

### Campus map data

One file lists every place and every walkable link. The game, the quest, the map and the guide all read the same file.

| Field | Example |
|---|---|
| Fixed ID | `guard_house` |
| Names, Bangla and English, plus other spellings | "Guard house", marked "our description, not an official name" |
| Status | Built, seen but not built, or unknown |
| Evidence grade, source and date | C; V1 0:10 and 0:13; December 2021 |
| Versions in which it exists | 2021 |
| Links to other places | Path points, and whether a movement test has passed |

The 21 areas and 16 extra features in the [masterplan](CAMPUS_MASTERPLAN.md) are the starting content.

**Four rules enforced by code, not by asking the AI nicely**

1. The AI may return only a place ID from the list. Any other ID is rejected.
2. The game works out the route, using only links that passed a movement test.
3. Distances are shown as "about", because the scale may be off by about 7%.
4. Room numbers are not a field in the data, so there are none to give out. If someone asks, the guide says it does not have them.

### Questions about EDU

This uses RAG, "retrieval-augmented generation": the system first finds passages in approved documents, then the AI writes an answer using only those.

1. The game sends the question to a small helper program, the **guide service**.
2. The service finds the best matching passages. If nothing matches well enough, it stops and says so.
3. The AI answers in the player's language and marks which passage supports each statement.
4. The service checks the answer. A statement without a source is removed. If nothing remains, the player sees "I don't have a verified answer".
5. The game shows the answer, the source title and the date it was last checked.

Every document has an owner, a source, an approval, a "last checked" date and an expiry date. Expired documents are not used. Text inside a document is treated as information, never as an instruction.

**Bangla needs its own testing.** Players will write Bangla script, English, a mixture, and Bangla in English letters ("library kothay?"). Search quality must be measured for all four.

### Technology

| Part | Recommendation | Reason |
|---|---|---|
| AI model | Claude Opus 5.6 through Anthropic's API, called only by the guide service | It can attach a source passage to each statement. Test quality first, then see whether a cheaper model does as well |
| AI on the Mac itself | Not recommended | The editor alone uses about 10.5 GB of 18 GB |
| Search | Start with keyword search plus meaning-based search over a small file. No separate database | Early content will be a few dozen pages |
| Guide service | Small Python program on the same Mac at first | Keeps the access key out of the game. A key inside a game can be extracted |
| Connection from Unreal | Try the engine's HTTP Blueprint plugin; otherwise a very small C++ part | The plugin is marked experimental in 5.9. Xcode is installed, but C++ has not been tried in this project |
| Bangla text | Add an openly licensed Bengali font | I found no Bengali font in the engine's font folders |

**Cost:** the listed price is $4 per million input tokens and $20 per million output tokens (price list dated 10 December 2026). If a question uses 6,000 input and 800 output tokens, that is about **$0.04 a question, or $40 for 1,000**. The token counts are assumptions, and Bangla text may use more. Nothing will be bought without approval.

**Privacy:** this model requires Anthropic to keep requests for 30 days. Players must be told that before their first question, and asked not to type personal details. The guide service keeps no question log by default.

## 5. EDU Time Machine

### A version of the campus is a record, not just a level

| Field | Entrance 2017 | Campus 2021 | Campus 2026 |
|---|---|---|---|
| Reference date | November 2017 | December 2021 | – |
| Evidence | Three photographs, one day | Two videos, 2021 and 2022 | None found |
| Area covered | Entrance only | Entrance and field | – |
| Scale | Estimated, ±7% | Estimated, ±7% | – |
| Shown as | Available after correction | Available | "No evidence yet". Cannot be opened |

### The 2017 problem, and the fix

The 2017 photographs were taken from the ground and never showed the rear of the canopy. The 2021 overhead view later proved the guess wrong. The building did not change shape; the model was mistaken.

| | Original 2017 model | New "2017 view" |
|---|---|---|
| Level | `L_EDU_RealEntrance`, unchanged | New pieces in a new folder |
| Shape | As first built, errors included | The corrected 2021 structure, where no change was seen |
| Finishes and planting | 2017 | 2017: pale canopy panels, red line, banana plant |
| Used for | Showing how the reconstruction improved | The Time Machine |

Reusing the 2021 structure for 2017 is itself an **assumption**, because the rear was not photographed in 2017. Those parts would be graded C or lower and labelled.

**Conditions set by the owner**

- The original 2017 model stays unchanged.
- The corrected view rests on independently verified 2017 references.
- A difference between the years appears only if evidence supports it. Otherwise it is marked uncertain or left out of the comparison.
- Corrections to the model are never described as renovations of the campus.

### How it works in Unreal

- **Shared base:** ground, road, walkway, field, sky and light.
- **One separately loaded part per version.** Milestone 5 already shows where the line runs: 46 new pieces replaced 23 older ones.
- **Only one version is loaded at a time**, to protect memory.
- **Built in a new level**, `L_EDU_TimeMachine`. All existing levels stay as they are.

**Switching:** the player chooses a date, the picture fades, the version changes, and the player stands in the same place. If the ground there is different or blocked, they move to the nearest tested safe point.

**Always visible:** the date, and "estimated reconstruction". The evidence view works in every version. Outside the area a version covers, the player is told that no evidence exists for that date.

**A new version may be added only with** dated references from at least two viewpoints, permission to use them, a validation report like the one for Milestone 5, and the owner's approval.

## 6. Dependencies and performance

### What the project has today

| Part | State |
|---|---|
| Code | Blueprints only: one character, one controller, one game mode. No menu, quest, save or dialogue system |
| Levels | Ordinary single-file levels. At this size there is no need for World Partition |
| Rebuilding | Scripts in `Tools/` rebuild the reconstructed parts. They are the reason the project can be reproduced |
| Start level | **Still Epic's template level.** A packaged game would open the wrong map |
| Packaged game | Never built or measured |
| Useful engine parts present | StateTree and Smart Objects, for characters; Common UI, for menus |
| Avoid for now | MassAI and MassCrowd, both marked experimental and meant for large crowds |

### Measured in the editor, after Milestone 5

| | Two final runs | Four earlier runs |
|---|---|---|
| Average | 48.4 and 49.4 FPS | 43.8 to 46.4 FPS |
| Walking, slowest 1% | 35.5 and 36.8 | 29.1 to 34.9 |
| Sprinting, slowest 1% | 30.7 and 37.4 | 32.6 to 33.9 |
| Longest single frame | 139 and 50 ms | 103 to 523 ms |
| Editor memory, highest | 10.7 GB | 13.0 GB |
| macOS memory pressure | Normal right after the runs, **warning** half an hour later | **Warning** throughout one run |

Full figures and causes: [Milestone 5 report](ENTRANCE_2021.md#performance). At 48 FPS a frame takes about 21 ms, and 30 FPS allows 33 ms. The **average** therefore has about 12 ms spare, but the **slowest moments** have very little, so new features must not add stutter.

### Expected cost of each feature

These are **budgets to test against, not measurements**. A feature that goes over is simplified or dropped.

| Feature | Frame time | Extra memory | Main risk |
|---|---|---|---|
| Quest, map, cards, badge | 0.5 ms | 100 MB | Low |
| Evidence view | 1 ms while on | 50 MB | Low |
| Guide, in the game | 0.3 ms | 50 MB | Waiting for the network; must never freeze the game |
| Guide service, separate program | – | 300 MB | Adds to memory pressure |
| Time Machine | 0 ms between switches | 300 MB | A stall during the switch, hidden by the fade |
| 6 to 8 walking people near the player | 3 ms | 400 MB | **High.** First thing to cut |
| Sound | 0.3 ms | 100 MB | Low |
| Moving leaves, birds, flag | 1 ms | 50 MB | Shadows of moving plants |
| Changing time of day | Not budgeted | – | **High.** Prefer two or three fixed light settings |

### Outside dependencies

| Need | From whom | Blocks |
|---|---|---|
| Approved EDU information in Bangla and English | EDU | AI answers |
| Permission for EDU's name, badge wording and any crest | EDU | Public release |
| A Bangla speaker to review all text | You, or someone you choose | *First Walk* release |
| One measurement of the window wall | Someone on site | Any claim about real size |
| Paid AI access | Your approval | AI answers |
| Licensed characters, sounds and animation | Checked one by one | Campus life |

## 7. Backlog, in order

Size compares items with each other: **S** small, **M** medium, **L** large.

### P0: before any new feature

| ID | Item | Size | Needs |
|---|---|---|---|
| 0.1 | Finish Milestone 5: report, local commit, your review | M | – |
| 0.2 | Set the correct start level | S | 0.1 |
| 0.3 | Build a packaged game once and measure it. All later targets use this result | M | 0.2 |
| 0.4 | Reduce the slow frames just after pressing Play. The one-minute stall is fixed | M | 0.3 |

### P1: *First Walk*

| ID | Item | Size | Needs |
|---|---|---|---|
| 1.1 | Campus map data file, and a check that every route was tested | M | 0.1 |
| 1.2 | Bangla text test: font, letter joining, line breaks | S | – |
| 1.3 | Evidence view | M | 1.1 |
| 1.4 | Quest steps, progress and saving | M | 1.1 |
| 1.5 | Objective line, map, cards, settings, title | L | 1.2 |
| 1.6 | Directions without AI | M | 1.1 |
| 1.7 | Text for seven stops, both languages, reviewed | M | 1.4 |
| 1.8 | Badge | S | 1.4 |
| 1.9 | Automatic test that plays the whole quest | M | 1.4–1.8 |
| 1.10 | Try-out with 5 people new to the project | M | 1.9 |

**Stop for review.**

### P2: Time Machine

| ID | Item | Size | Needs |
|---|---|---|---|
| 2.1 | Version records | S | 1.1 |
| 2.2 | Corrected "2017 view" as new pieces | L | 0.1 |
| 2.3 | New level, switching and safe positions | M | 2.1 |
| 2.4 | Date and uncertainty display, side-by-side comparison | M | 1.3, 2.3 |

**Stop for review.**

### P3: AI answers

| ID | Item | Size | Needs |
|---|---|---|---|
| 3.1 | Agree approved content with EDU | L | EDU |
| 3.2 | 100-question test in four writing styles, including trick questions | M | 3.1 |
| 3.3 | Search only, no AI, measured on 3.2 | M | 3.2 |
| 3.4 | Guide service with sources and checks | L | 3.3, your approval of cost |
| 3.5 | Chat screen in the game | M | 1.5, 3.4 |

**Stop for review.**

### P4: campus life

| ID | Item | Size | Needs |
|---|---|---|---|
| 4.1 | Sound: birds, wind, distant traffic | S | 0.3 |
| 4.2 | Two or three fixed light settings | M | 0.3 |
| 4.3 | Leaves and flag in the wind | S | 0.3 |
| 4.4 | Two test people, measured, then up to eight | L | 0.4, 4.1 |
| 4.5 | Cinematic camera tour | M | 4.2 |

### Campus track

Milestones 6 to 10 of the [reconstruction plan](PHASE_5_PLAN.md#4-recommended-order) and the [interior plan](INTERIOR_PLAN.md) continue as written. New places join the quest only after they pass their own validation.

### Later, not sized

| Item | First step |
|---|---|
| Verified interiors | Floor plans or photographs, and EDU's permission |
| Desktop release | The packaged build in 0.3, then installation on a second computer |
| Browser access | A written comparison of the options, their quality and their running cost |
| Multiplayer | A separate design, only if the single-player campus is finished well |

## 8. Acceptance criteria

### *First Walk*

| # | Must be true | Checked by |
|---|---|---|
| 1 | The quest can be finished from start to badge in both languages | Automatic test, 10 of 10 runs in each |
| 2 | Every stop and route uses a place marked "Built" and a tested link | Automatic check of the data file |
| 3 | Closing the game at any stop and reopening it keeps progress | Automatic test at all seven stops |
| 4 | At least 4 of 5 new players finish without help | Observed try-out |
| 5 | The 2021 date is shown at the start and on the badge | Reading |
| 6 | Every fact about EDU has an approved source | Content list |
| 7 | All Bangla text is approved by a fluent reader, with no broken letters | Review of screenshots |

### Guide

| # | Must be true | Checked by |
|---|---|---|
| 8 | No invented place, route or room number in the 100-question test | 0 allowed |
| 9 | Questions with no approved answer are declined | At least 95% |
| 10 | Answerable questions are answered correctly, with the right source | At least 85%, reported separately for each writing style |
| 11 | Directions work with the internet off | Test |
| 12 | The first words appear within 5 seconds, in 9 of 10 questions | Measured |
| 13 | No access key in the game files or Git history | Scan before every release |

### Time Machine

| # | Must be true | Checked by |
|---|---|---|
| 14 | No difference is shown between versions unless evidence or a label supports it | Piece-by-piece list |
| 15 | 50 switches from different places: never inside a wall, never falling | Automatic test |
| 16 | The original 2017 level and its files are byte-identical | Checksums |
| 17 | Each switch takes 3 seconds or less, and memory returns to its earlier level | Measured |

### Every release

| # | Must be true | Checked by |
|---|---|---|
| 18 | At least 30 FPS on average in every standing, walking and sprinting test, and at least 30 FPS in the slowest 1% while moving | Three runs, all reported |
| 19 | Editor at 12 GB or less, macOS memory pressure normal with other large apps closed | Sampled during the test |
| 20 | All 40 campus and 19 entrance checks still pass | Automatic |
| 21 | Every outside asset has its licence recorded | List in the README |

## 9. Risks and unknowns

| Risk | Effect | Response |
|---|---|---|
| Freshers treat the 2021 campus as today's | Lost students, lost trust | Date always visible. Not offered as current directions until dated 2026 photographs exist |
| EDU does not approve, or objects | No public launch under this name | Ask before release. Keep "not an official EDU project" everywhere |
| No approved information | No AI answers | *First Walk* and the Time Machine work without it |
| The AI gives a wrong answer about fees, admission or rules | Real harm to a student | Leave those topics out of the first version and send players to EDU's office |
| Poor results in Bangla | Unfair to the main audience | Measure each writing style separately. Release only what passes |
| Memory limit of 18 GB | Stutter, warnings | One version loaded at a time, no AI on the Mac, close other apps while testing |
| Moving people cost too much | Below 30 FPS | Two first, then measure. Cut before anything else |
| Too many big ideas at once | Nothing finished | A stop for review after each stage |
| Scale is wrong by up to 7% | Distances mislead | "About" on every distance until something is measured |

**Not known yet**

- Whether EDU wants this, and who would approve the content.
- How fast a packaged game runs compared with the editor.
- What causes the remaining single slow frames, up to 139 ms.
- Whether the engine shows Bangla correctly in menus.
- Whether players enjoy the evidence view, or see it as homework. The try-out will tell.
- What has changed on campus since August 2022.

## Decisions still open

| # | Question | Recommendation |
|---|---|---|
| 1 | Who contacts EDU about content, name and badge? | You, soon, because it takes longest and blocks the most |
| 2 | After *First Walk*: Milestone 6 or the Time Machine first? | Decide at the *First Walk* review |
| 3 | Is an online, paid AI service acceptable later? | Decide after the search-only test, item 3.3 |
