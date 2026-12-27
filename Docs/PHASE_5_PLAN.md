# Phase 5 plan: entrance update and next reconstruction order

27 December 2026. **This is the plan as approved. Milestone 5 has since been built and awaits review: [ENTRANCE_2021.md](ENTRANCE_2021.md).** Sections 1 to 3 describe the state before it.

**This project is a historical reconstruction, not a record of the campus in 2026.** The newest usable view was published in August 2022. Two public photographs from May 2023 show only people and an event backdrop. No 2024–2026 view was found.

| Decision, 27 December 2026 | Status |
|---|---|
| Reference date: December 2021 | Approved by the project owner |
| Keep the original 2017 entrance model | Approved |
| Correct the canopy and the L-shaped two-storey block first | Approved |
| Start of modelling, Milestone 5 | Approved |
| Finished milestone | Conditionally accepted. **The owner's walkthrough is pending** |

"December 2021" is when video V1 was published (5 December). It was filmed on or before that day; the exact date is not stated.

### Scale: still unverified

Nothing has been measured on site. The overall scale may be wrong by about 7%, which means about ±1 m on the 15 m window wall, ±2 m on the 29 m side of the two-storey block, and ±7 m over 100 m of walking. **Tolerances in this plan compare the model with the video. They do not show that real sizes are correct.**

## 1. What is built and what is missing

![Status of the 21 areas](PHASE_5_STATUS.png)

| Status | Areas |
|---|---|
| **Built, for review** (5) | 4 Road, 5 Forecourt, 6 Walkway and stairs, 7 Potted strip, 15 Guard house (front seen; sides and back assumed) |
| **Partly built** (5) | 1 Hill (only the bank with the letters), 2 Field (about three quarters of its length), 10 Roof terrace (simple strip), 11 Two-storey block (wrong outline), 12 Canopy (rear and glass top wrong) |
| **Grey block only** (11) | 3 Courts, 8 Lower grass, 9 Amphitheatre, 13 and 14 Metal-roof halls, 16 Basketball, 17 Badminton, 18 Green platform, 19 White platform, 20 Covered stage, 21 Slide |

Sixteen entries were missing from the numbered list, among them the north gate, the speed hump and the language monument. They are now in the [masterplan](CAMPUS_MASTERPLAN.md#features-added-after-the-review).

## 2. Which areas have enough evidence

"Enough" here means that shape and relative position can be checked in at least two separate views. **No area has enough evidence for exact sizes.**

| Area | Shape and position | Heights | Verdict |
|---|---|---|---|
| Entrance, canopy, forecourt | Strong: three 2017 photos, overhead view and four other 2021–22 views | Estimated | **Ready** |
| Courts, both platforms, stage | Strong: overhead view and four angled views. Court markings give the best scale on campus | Platforms and stage need one more solved camera | **Ready after a camera check** |
| East end of the field | Good | Slope estimated | **Ready** |
| North gate | Fair: overhead and distant angled views | Estimated | **Simple version only** |
| Slide and its planted terraces | Good: front view, angled view | Slope not measured | **Ready after a camera check** |
| Roof terrace and amphitheatre | Strong from above, including the curved rows of seats | No view from the side or from the stage | **Plan yes, heights no** |
| Two-storey block | East front and roof good | East front only | **East front and roof only** |
| Language monument | One close view, distant views | Hill height unknown | **Monument yes, its place no** |
| Hill and paths | Partly hidden by trees | Unknown | **Not ready** |
| Metal-roof halls | Roofs only | Unknown | **Not ready** |
| Lower grass (area 8) | One overhead view | Unknown | **Not ready**, and may not be campus land |
| South and west sides of the buildings | Not seen | Not seen | **Not ready** |
| Classrooms, laboratories | Nothing usable | Nothing | **Do not build** |
| Library, café, main hall | Single rooms seen, no floor plan | Unknown | **Later**, as separate rooms only |

## 3. Aligning the entrance with 2021–2022

**Target date: December 2021, approved.** That video has the overhead view and the best close views. The August 2022 video is the second check. Where the two years differ, 2021 wins and the difference is written down.

**The 2017 version stays.** `L_EDU_RealEntrance` and every asset it uses remain as they are. Changed parts become new assets in their own folder, `/Game/EDU/Entrance2021`, and only `L_EDU_Campus` uses them. Unchanged parts are shared, which saves memory.

### Shape errors to correct first

![Shape errors from above](PHASE_5_ENTRANCE_ERRORS.png)

| Part | In the model | In the 2021 overhead view | Difference |
|---|---|---|---|
| **Canopy, south-west rear corner** | 15.5 m west, 10.4 m south of the reference corner | 6.7 m west, 13.3 m south | **About 9 m** (8.7–9.9 m over the possible scales) |
| Canopy, north-west rear corner | 11.7 m west, 3.3 m south | 9.7 m west, 3.1 m south | About 2 m |
| Canopy, two front corners | | | 0.5 m or less |
| **Two-storey block, outline** | Rectangle, about 17 × 11 m | L-shaped with six corners, set at an angle, longest side about 29 m, reaching behind the canopy | Wrong shape and size |
| Lower terrace in front of the block | Missing | Wedge-shaped, with pots along the edge | Missing |

- **How it was found:** the model's corners were projected into the frame at V1 0:37 and compared with the traced outline. The closer overhead view at V1 0:34 shows the same canopy shape: it ends in the inner corner of the block.
- **Why it was missed:** the 2017 photographs were taken from the ground and never showed the rear. The rear was drawn by extending visible edges, yet it was graded "clearly seen".
- **These are mistakes in the model**, not changes to the building since 2017. A different overall scale would not remove them, because the front corners already agree.
- **The traced outline is also an estimate**, taken from one video frame.

The corrected confidence grades are in the [entrance report](REAL_ENTRANCE_RECONSTRUCTION.md#6-how-sure-we-are-of-each-part).

### Changes to make

| Part | 2017 version | 2021 version | Seen in both years? |
|---|---|---|---|
| Canopy top | Pale panels | Blue-green glass in a white grid, with a fold line | Yes |
| Hump | Red painted line | Yellow hatched hump at the foot of the road; no red line | Yes |
| Planter island | Grass and banana plant | Cycad and a clipped hedge inside the white edge | Yes |
| Stair and kerb walls | Grey concrete | White, with a clipped hedge along the kerb | Yes |
| Bed below the tall brick wall | Plain grass | Round bushes and a second cycad | 2021 clear, 2022 less so |
| Window court | Straight planting | Curving hedge in front of the windows | Yes |
| Tall brick wall | Single slab | L-shaped, with a short return | Yes |
| Forecourt | Grey | Warm, worn, pinkish concrete | Yes |
| Beds south of the forecourt | Missing | Hedge beds between the motorbike parking and the potted strip | Yes |
| Roof edges | Bare | Rows of potted plants; roof tanks | Yes. In 2022 there is much more hanging growth |
| Bengali name sign on the terrace railing | None | Present | **2021 only.** Build as a separate piece that can be hidden; leave out the crest |
| Conference banner, portrait banner | None | Temporary | Leave out |
| People, motorbikes, cars | None | Present | Leave out |

## 4. Recommended order

The order follows the main walking route: gate, road, forecourt, field, courts, stage. Each milestone ends with a stop for review.

| Milestone | Content | Why here |
|---|---|---|
| **5. Entrance 2021** | Section 3 | Most visible place, strongest evidence, known errors |
| **6. Main route completed** | Simple north gate; rest of the field and path; courts, fence, both platforms, covered stage | Completes one walk across the campus, on its best-measured ground |
| **7. Slide** | Slide, side stairs, planted terraces, pergola, pool | Very recognisable, and beside the end of the route |
| **8. Roof terrace and amphitheatre** | Tiled terrace, stairs, curved seating, tiled passage | Clear plan, but heights need a photograph first |
| **9. Monument and hill paths** | Language monument, paths, hill shape | Needs the hill's height |
| **10. Rear buildings** | Other sides of the two-storey block, both halls | Needs new photographs |
| **Later. Interiors** | Library, main hall, café, one room at a time | Needs floor plans. Classrooms and laboratories wait for photographs |

If new photographs arrive, any milestone they complete can move forward.

### What each milestone rests on

| Milestone | Evidence on file | Must be settled before it starts | Leave out unless new evidence arrives |
|---|---|---|---|
| 5 | 2017 photographs; V1 0:07–0:19, 0:34, 0:37, 0:46; V2 0:46, 5:40 | Your review of `L_EDU_Campus` and your approval | Rear and side walls of the block, doors in shadow |
| 6 | V1 0:37; V2 0:51–1:16, 1:55–2:10, 2:50–3:00 | One solved camera for the heights of the platforms and stage | Gate details, anything behind the stage |
| 7 | V1 0:22; V2 2:05–2:10 | One solved camera for the slope | What the pool is for, terraces hidden by trees |
| 8 | V1 0:34, 0:37; V2 5:00 | Seat height and number of rows, from a photograph or measurement | Underside of the terrace, route up from the ground |
| 9 | V2 0:36, 1:08–1:16, 4:00–4:20 | Height of the hill; start and end of the paths | Woodland away from the paths |
| 10 | V1 0:37; V2 2:30–2:40, 4:25–4:55, 5:10–5:30 | Ground photographs of every side to be built | Hall interiors and uses |

## 5. Next milestone: Entrance 2021

**Start only when** the review of `L_EDU_Campus` is finished and you approve this milestone. The December 2021 date is already approved.

**Included:** everything in section 3. **Not included:** the gate, courts, amphitheatre, interiors, and any building not visible in the entrance views.

**Order of work:** shape first, appearance second. Colours, planting and signs wait until criteria 1–4 pass.

### What the distances mean

The 0.5 m and 1.0 m limits measure **agreement between the model and the video, at the estimated scale**. Passing them shows that the parts have the right shape and fit together. **It does not prove architectural accuracy**, because the whole model could still be about 7% too large or too small. Real sizes can only be claimed after a measurement on site. Then the scale is corrected, everything is rebuilt, and all checks are repeated.

### Visual acceptance criteria

| # | Criterion | How it is checked |
|---|---|---|
| | **Shape, highest priority** | |
| 1 | **Canopy:** all four corners within 0.5 m of the overhead view. Now about 9 m at the worst corner | Marked points, V1 0:37; shape confirmed at V1 0:34 |
| 2 | **Two-storey block:** L-shaped, with the inner corner meeting the canopy. Every roof corner visible in the frame within 1.0 m | Marked points, V1 0:37 |
| 3 | **Lower terrace** in front of the block present, visible corners within 1.0 m | Marked points, V1 0:37 |
| 4 | At least 8 other points, **chosen before modelling and never used for fitting**, average 0.5 m or less and none over 1.0 m | V1 0:07 and 0:46, V2 0:46 |
| | **Appearance** | |
| 5 | Glass canopy grid visible from above and below. Bar count matches wherever the bars can be counted | V1 0:19, 0:34, 0:46 |
| 6 | Every "2021 version" item in section 3 is present and in the right place | Pass or fail for each row |
| 7 | No 2017-only item remains: red line, banana plant, bare planter | Walk through the level |
| 8 | Same order of colours as the video: walls lightest, forecourt warm, upper road darker and greyer, brick red-brown | Side by side, by eye. The video is colour-graded, so exact colours are not compared |
| 9 | From the four camera positions, every missing, simplified or assumed part is listed as a known difference | V1 0:07, 0:10, 0:19, 0:46 |
| | **Recognition and honesty** | |
| 10 | Someone who knows EDU recognises the entrance with the floating place names hidden | Your judgement |
| 11 | Every changed piece has a grade that covers its least certain part, in Unreal and in the report | Comparison with section 6 of the entrance report |
| 12 | The report says "December 2021 appearance, estimated scale", gives the ±7%, and makes no claim about 2026 | Reading |

### Technical criteria

| Check | Limit |
|---|---|
| 2017 entrance, prototype and Third Person levels | Files identical by checksum |
| Movement tests | All 31 campus and 19 entrance checks, plus new checks for the hump and the changed walls |
| Average FPS, standing, walking and sprinting | At least 30 everywhere, and at least 40 overall (now 45.0) |
| Slowest 1% while walking and sprinting | At least 30 FPS (now 33.6 and 31.0) |
| Memory | Pressure stays "normal"; editor at 12 GB or less (now 10 GB) |
| Security | Full history scan clean before any push |

## 6. Staying within the Mac's limits

1. **Glass:** the canopy glass is the main risk to frame rate. Use a solid, reflective-looking material above and a simple bright one below. Try real transparency only if the measurements allow it.
2. **Plants:** hedges and potted plants repeat, so draw them as instances of a few shapes.
3. **Triangles:** about 25,000 extra at most for this milestone. The present zone added about 32,000.
4. **Textures:** reuse the existing ones, at 2K or smaller. Hardware ray tracing stays off.
5. **Trees:** measure before and after adding any group. The hill in milestone 9 is the largest future cost.
6. **Splitting the level:** move to streamed sub-levels when memory pressure reaches "warning", or the average falls below 35 FPS.

## 7. References needed

A normal phone at 1x is enough. Turn location and date on, overlap photos by about two thirds, avoid faces and number plates, and ask EDU for permission first. **Dated photographs from now are also the only way to show the campus as it is in 2026.**

### The ten most useful

| # | Photograph or measurement | Settles |
|---|---|---|
| 1 | **Length of the entrance window wall**, with a tape | Scale of everything |
| 2 | Standing on the amphitheatre stage, looking up at the seats; then from the top row | Heights for milestone 8 |
| 3 | Height of one amphitheatre step and the number of rows | Same |
| 4 | Covered stage and both platforms from the side, with a person of known height or a ruler | Heights for milestone 6 |
| 5 | Speed hump to the near edge of the blue courts, with a tape | Joins both halves of the campus |
| 6 | North gate from outside and inside, straight on | Gate |
| 7 | Slide from the side, and the number of side steps | Slope for milestone 7 |
| 8 | South and west sides of the two-storey block, corner to corner | Milestone 10 |
| 9 | Both metal-roof halls from the ground, every side you can reach | Milestone 10 |
| 10 | The three 2017 entrance photographs, repeated today from the same places | What has changed since |

### By area

| Area | Have | Still needed |
|---|---|---|
| Entrance | 2017 photos; V1 0:07–0:19, 0:34, 0:37, 0:46; V2 0:46, 5:40 | Items 1 and 10. Close-ups of brick, canopy panel and paving with a ruler |
| Gate and road | V1 0:37; V2 1:08–1:16 | Item 6. Road width |
| Courts, platforms, stage | V2 0:51–1:04, 1:55–2:10, 2:50–3:00 | Items 4 and 5. Whether the courts still look the same |
| Slide | V1 0:22; V2 2:05–2:10 | Item 7 |
| Terrace, amphitheatre | V1 0:34; V2 5:00 | Items 2 and 3. How visitors reach the terrace |
| Hill, monument | V2 0:36, 4:00–4:20 | Monument size; a photo every 5 m along the path; its start and end |
| Two-storey block | V1 0:07, 0:37; V2 0:46, 2:40 | Item 8 |
| Halls | V2 2:30–2:40, 4:55, 5:20 | Item 9. What they are used for |
| Interiors | [INTERIOR_PLAN.md](INTERIOR_PLAN.md) | Floor plans from EDU, even a fire-escape plan |

**Best single item:** a site plan from EDU or its architect.

## 8. Manual review of L_EDU_Campus

1. Is the way from the forecourt to the field, the letters and the guard house right?
2. Do the slopes feel right underfoot, especially from the letters down to the garden?
3. Are the guard house, garden, potted path and EDU sign the right size beside the character?
4. What is wrong, missing, or no longer there today?
5. Does the character get stuck, slide or float anywhere?
6. What is "Guard house" really called and used for?

V1 and V2 are listed in [EDU_VIDEO_REFERENCES.md](EDU_VIDEO_REFERENCES.md). They are copyrighted, so no frame is stored here. The May 2023 photographs are [PID-0015895](https://commons.wikimedia.org/wiki/File:Hasan_Mahmud_Speech_East_Delta_University_Chattogram_2023-05-19_(PID-0015895).jpg) and [PID-0015896](https://commons.wikimedia.org/wiki/File:Hasan_Mahmud_Minister_of_Information_and_Broadcasting_briefs_journalists_Chattogram_2023-05-19_(PID-0015896).jpg) on Wikimedia Commons.
