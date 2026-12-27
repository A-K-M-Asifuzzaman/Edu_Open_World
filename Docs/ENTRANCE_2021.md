# Entrance, December 2021: reconstruction and test report

Milestone 5, 27 December 2026. Level: `/Game/EDU/Maps/L_EDU_Campus`. **Accepted by the project owner on 27 December 2026 after their own walkthrough, including the remaining limitations listed here.**

**December 2021 appearance, estimated scale.** The overall size may be wrong by about 7%, because nothing was measured on site. This is a historical reconstruction. It says nothing about the campus in 2026.

![The entrance in 2017 form and in December 2021 form](Screenshots/Entrance2021/before_after_1.jpg)

## 1. Result

| Question | Answer |
|---|---|
| Are the known shape errors corrected? | Yes. The canopy corner that was about 9 m out of place now agrees within 0.26 m. The two-storey block is L-shaped |
| Did the shape pass the limits set beforehand? | Yes, all four. The independent check passed narrowly: its worst point is 0.98 m against a limit of 1.0 m |
| Is it architecturally accurate? | **Not claimed.** It agrees with the videos at an estimated scale |
| Can you walk through it? | Yes. All movement checks pass on the final version (section 6) |
| Is it fast enough? | Yes, in the editor: 48 to 49 FPS on average, and 30.7 FPS or better in the slowest 1% while moving. Some earlier runs missed the limit ([details](#performance)) |
| Is the 2017 entrance still there? | Yes, unchanged, in `L_EDU_RealEntrance` |

**These were corrections to the model, not renovations of the campus.** The 2017 photographs never showed the rear of the canopy, and my first model guessed it wrongly.

## 2. How to open it

1. Open `MyProject.uproject` with Unreal Engine 5.9 and wait until loading finishes.
2. In the **Content Browser** at the bottom, open **Content → EDU → Maps** and double-click **L_EDU_Campus**.
3. Press the green **Play** button at the top, then click once inside the picture.
4. Walk with **W A S D**, look with the mouse, sprint with **Left Shift**, jump with **Space**, stop with **Esc**.
5. If Unreal asks to save when you close it, choose **Don't Save**, unless you changed something on purpose.

**A good route:** forecourt → under the canopy → up the dark steps to the doors → back along the curved hedge → up the stairs and walkway → down the road over the yellow hump.

To see the older version, open **L_EDU_RealEntrance** the same way.

## 3. What changed

46 new pieces replace 23 older ones, in this level only.

| Part | Now shows | Evidence |
|---|---|---|
| Canopy | Correct rear corners, blue-green glass in a white grid, fold line | V1 0:04, 0:10, 0:16, 0:37 |
| Two-storey block | L-shaped roof, upper windows, veranda, wedge-shaped lower terrace with pots | V1 0:04, 0:10, 0:16, 0:37 |
| Entrance hall | Steps and ramp on both sides of a low brick wall that stands about 1 m further out than in 2017 | V1 0:04, 0:10 |
| Road | Yellow hatched hump. The 2017 red line is gone | V1 0:07, 0:10, 0:37 |
| Planting | Cycads, clipped hedges, round potted bushes, bed south of the forecourt. The 2017 banana plant is gone | V1 0:07, 0:10, 0:37 |
| Tall brick wall | Short return that makes it L-shaped | V1 0:37 |
| Name sign | Bengali name on the terrace railing, as a separate piece that can be hidden. **2021 only.** The typeface, Tiro Bangla, is a stand-in | V1 0:07 |
| Colours and light | Warm forecourt, whiter walls, daylight | By eye. The video is colour-graded |

V1 and V2 are listed in [EDU_VIDEO_REFERENCES.md](EDU_VIDEO_REFERENCES.md). They are copyrighted. Only marked positions are stored here, no pictures from them.

![Seen from above, 2017 model and 2021 model](Screenshots/Entrance2021/before_after_2.jpg)

## 4. Shape check

### Method

1. Points were marked by hand in seven video pictures.
2. Four pictures were used to work out the shape: V1 0:04, 0:10, 0:16 and 0:37.
3. The other three, V1 0:07, V1 0:46 and V2 0:46, were **held back**. Their 18 marks were written down and locked before the 2021 parts were modelled, and were never used for fitting.
4. Unreal cameras were placed where the drones had been, so model and marks can be compared.

### Result

| Check | Points | Average | Largest | Limit | Result |
|---|---|---|---|---|---|
| Canopy corners | 4 | 0.13 m | 0.26 m | 0.5 m | Pass |
| Roof of the two-storey block | 15 | 0.11 m | 0.24 m | 1.0 m | Pass |
| Lower terrace | 3 | 0.17 m | 0.31 m | 1.0 m | Pass |
| **Held-back points, independent** | 18 | **0.30 m** | **0.98 m** | 0.5 m average, 1.0 m largest | **Pass, narrowly** |

Distances are at the estimated scale. They show that the parts have the right shape and fit together, **not that real sizes are correct**.

**Two things to know**

- **The first three rows are not independent.** The model was fitted to those points.
- **The glass was adjusted once after the first check.** The adjustment used only fitting pictures, but by then I had seen the first result (average 0.35 m, largest 0.71 m). It improved the average and worsened the largest value, which is the canopy's fold line in V2 0:46, filmed in 2022.

The marks file was locked at 13:41 on 27 December. Its SHA-256 is `5b55718928e668af0b61e0e4c56e453276d343b4cbb96970a3fa59d4cd70b774`.

### Reference against Unreal

Rings show where a place appears in the video. Blue crosses show the same place in the model. Orange rings are held-back points, yellow rings were used for fitting.

![V1 0:07, held back](Screenshots/Entrance2021/match_V1_0-07.jpg)
![V2 0:46, held back](Screenshots/Entrance2021/match_V2_0-46.jpg)
![V1 0:46, held back](Screenshots/Entrance2021/match_V1_0-46.jpg)
![V1 0:37, overhead](Screenshots/Entrance2021/match_V1_0-37.jpg)

To compare by eye, open [V1](https://youtu.be/cSn4YhZ0JJE) or [V2](https://youtu.be/0TouTM3mJMU) at the time printed under each picture.

## 5. How sure we are of each part

A grade describes the **least certain** part of a piece. The grades are also tags in Unreal.

| Grade | New pieces | Examples |
|---|---|---|
| A, measured on site | 0 | None |
| B, clearly seen in at least one solved view | 37 | Canopy, roof outline, lower terrace, front windows, steps, hump, hedges |
| C, estimated or partly hidden | 7 | Outer walls on the north, west and south, veranda, wing doors, hall walls and floor depth, return of the tall wall |
| D, not visible, only closes the shape | 2 | Inside of the lower and upper storey |

**Whole campus level now:** A 0, B 85, C 29, D 14. The three grades that were too generous in zone 1, and the one for the tall brick wall, are corrected from B to C in this level.

### Known differences

| Difference | Kind |
|---|---|
| The brick hall with the gabled roof behind the entrance is missing | Left out, later milestone |
| The amphitheatre, city and hills around the campus are missing | Left out |
| The plain ground has a gap behind the window wing and ends at the edge of the model. Visible only from the air | Fault, harmless on foot |
| No people, vehicles, conference banner or portrait banner | Left out on purpose |
| The university crest is missing on the name sign | Left out until EDU gives permission |
| Bushes and hedges show flat facets, and plants are generic | Simplified |
| North, west and south walls have no windows | None could be placed from the evidence |
| Nothing behind the doors and windows | Not modelled |
| Number of steps, slope of the ramp, height of the hump and of the water tanks | Estimated |
| Number of roof plants and hanging stems | Approximate |
| Sky is plain, without clouds or haze like the video's | Simplified |

## 6. Movement and safety checks

Simulated key presses moved the real game character in Play mode.

| Check | Result |
|---|---|
| Campus level, final version | 40 of 40 passed. One of the three runs before it had 39: a downhill walk on the stepped walkway stopped once, for a reason I did not find. It passed 8 of 8 repeats |
| 2017 entrance level | 19 of 19 passed |
| Shared character, controller and game mode | No compile errors |
| Missing files or materials in the log | None |
| Files that existed before this milestone | 455 of 457 identical by checksum. The two others were changed on purpose: the campus level and one engine setting |

**One unexplained failure.** In one earlier run, the walk down the whole stepped walkway stopped short, so that run scored 39 of 40. The same walk then succeeded 8 times out of 8, and in every full run since. The cause was not found. If you get stuck there, please tell me where.

**Checks that were changed.** The entrance moved, so some test routes and walls had to move with it, and nine checks were added. The performance laps now use the 2021 paths, because the old one ran through the new hedge.

**Not tested:** a person playing by hand, a gamepad, a packaged game.

## Performance

MacBook with M3 Pro and 18 GB, mains power, playing inside the Unreal editor. Every frame was timed. "1% low" is the average speed of the slowest 1% of frames; it shows how bad the stutters are.

### Final measurements

Each run walks and sprints the same laps for about five and a half minutes. Nothing else was running on purpose. All 36 routes finished in every run.

| Run | Picture size | Average | Walking, 1% low | Sprinting, 1% low | All, 1% low | Slowest frame | Frames over 50 ms |
|---|---|---|---|---|---|---|---|
| **A** | 3024 × 1898 | 48.4 | 35.5 | 30.7 | 31.8 | 139 ms | 6 of 14,096 |
| **B** | 3024 × 1898 | 49.4 | 36.8 | 37.4 | 37.2 | 50 ms | 0 of 14,387 |
| C | 2398 × 1548 | 55.3 | 34.7 | 38.2 | 37.1 | 109 ms | 3 of 16,094 |
| D | 2398 × 1548 | 55.3 | 40.1 | 40.1 | 40.5 | 54 ms | 1 of 16,116 |
| E | 2398 × 1548 | 55.4 | 40.7 | 40.5 | 39.6 | 81 ms | 2 of 16,122 |

**Use A and B for comparison.** C, D and E are faster mainly because the picture was 30% smaller than in all earlier tests. The editor had been restarted and its window came back smaller. A and B have about 7% more pixels than the earlier tests, so they are slightly harder.

**Standing still**, 12 seconds in each of five places: the average was 47 to 53 FPS in A and B. The 1% low was 33 or better, **with two exceptions**, both facing the canopy, which is the first test after pressing Play: **16.2** in run A and **22.4** in run E. Each had two slow frames.

### Earlier runs that did not meet the limit

These were made before the last fixes, at 3051 × 1750. They are listed so that the good runs do not hide them.

| Run | Average | Walking, 1% low | Sprinting, 1% low | Slowest frame | Conditions |
|---|---|---|---|---|---|
| 1 | 43.8 | 31.8 | 32.6 | 103 ms | Long editor session |
| 2 | 46.4 | **29.1** | 32.7 | 117 ms | Memory warning throughout, memory being sampled |
| 3 | 45.6 | **29.4** | 33.4 | 125 ms or more | Other work on the Mac. One route missed, because the test still used the 2017 path |
| 4 | 46.0 | 34.9 | 33.9 | 523 ms at the start | Detailed recording switched on. All frames together: 1% low **29.2** |

One further set was thrown away: the external drive disconnected in the middle of it. No project file was lost.

### What caused the stutters

| Cause | Evidence | Action |
|---|---|---|
| Unreal clears unused objects every 61 seconds, which cost one frame of about 55 ms | Seen in the detailed recording | **Changed to every 301 seconds** in `Config/DefaultEngine.ini`. Only about 30 objects a minute need clearing |
| The first 15 seconds after pressing Play | Graphics data is prepared and quality settings are applied | Not fixed. To be measured in a packaged game |
| Other programs and long editor sessions | Better numbers with a fresh editor and an idle Mac | Close other large programs |

The graphics chip sets the speed, at about 21 ms of a 22 ms frame in the detailed recording. Soft sun shadows (3.3 ms) and bounced light (3 ms) are the largest adjustable costs. **Neither was reduced**, because the limits are met and the picture would suffer.

I cannot say how much of the improvement comes from the engine setting and how much from the quieter Mac, because both changed.

### Memory

| | Reading |
|---|---|
| Unreal editor after runs A to E | 9.8 GB, highest 10.7 GB |
| macOS memory pressure right after the runs | Normal |
| About half an hour later, after the movement checks and picture captures | **Warning**, editor at 10.4 GB, 54% of memory reported free. Not critical |
| During earlier run 2 | **Warning throughout**, with 8.6 to 10.5 GB in the editor and other large programs open |
| Campus models and textures | About 0.3 GB. Most of the rest is the editor and full-size screen images |

During A to E, memory was read only between runs, so that reading it would not disturb the timing. A short warning in between could have been missed.

**Not measured:** a packaged game, battery power, a full session with the external monitor connected.

## 7. Against the approved criteria

From the [Phase 5 plan](PHASE_5_PLAN.md#visual-acceptance-criteria).

| # | Criterion | Result |
|---|---|---|
| 1 | Canopy corners within 0.5 m | **Pass**, 0.26 m at most |
| 2 | L-shaped block meets the canopy, corners within 1.0 m | **Pass**, 0.24 m at most |
| 3 | Lower terrace present, corners within 1.0 m | **Pass**, 0.31 m at most |
| 4 | At least 8 held-back points, average 0.5 m, none over 1.0 m | **Pass, narrowly**: 18 points, 0.30 m, 0.98 m |
| 5 | Glass grid visible from above and below, bar count matches | **Partly verified.** Visible from both sides. Bar spacing was measured in two pictures. The bars were not counted one by one |
| 6 | Every 2021 item present and in place | **Present.** Positions of planting were judged by eye |
| 7 | No 2017-only item left | **Pass.** The red line, banana plant and bare planter are not in the level |
| 8 | Same order of colours as the video | **Pass by my eye.** Yours decides |
| 9 | Differences listed | **Done**, section 5 |
| 10 | Someone who knows EDU recognises it | **Not verified. Only you can judge this** |
| 11 | Every changed piece has an honest grade | **Done** |
| 12 | Date, scale and no 2026 claim | **Done** |

| Technical check | Limit | Result |
|---|---|---|
| Older levels unchanged | Identical | **Pass** |
| Movement checks | All | **Pass** on the final version, with one unexplained earlier failure |
| Average FPS | 30 everywhere, 40 overall | **Pass**: 47 or more everywhere, 48.4 and 49.4 overall |
| Slowest 1%, walking and sprinting | 30 FPS | **Pass in all five final runs**, lowest 30.7. Two of four earlier runs failed at 29.1 and 29.4 |
| Recurring stalls | None | **Pass**: the one-minute stall is gone. Single slow frames of up to 139 ms still happen, mostly just after pressing Play |
| Editor memory | 12 GB | **Pass**: 10.7 GB at most |
| Memory pressure | No severe warning | **Partly met.** Normal right after the final runs, but the middle level, "warning", returned later and lasted all through earlier run 2. The highest level, "critical", was never recorded |
| Extra triangles | About 25,000 | **Over: 37,747 in the new pieces**, before subtracting the 23 replaced ones. It was a guideline |
| Security scan before a push | Clean | Repeated before any push. Nothing has been pushed |

## 8. What to look at in your review

1. Would someone who knows EDU recognise the entrance?
2. Is the canopy the right shape and height when you stand under it?
3. Do the steps, the ramp and the low wall look right?
4. Is the Bengali sign spelled and placed correctly?
5. Are the brick, white walls and forecourt about the right colour?
6. Do you get stuck, slide or float anywhere?

**The most useful single measurement** is still the length of the entrance window wall, with a tape. It would settle the scale.

## 9. Files

| File | Purpose |
|---|---|
| `Tools/EDU_Entrance2021/entrance_2021.py` | Every shape, with its evidence note |
| `Tools/EDU_Entrance2021/validate_2021.py` | Shape check and the ring pictures |
| `Tools/EDU_Entrance2021/held_out_points.json` | The held-back marks |
| `Tools/EDU_Entrance2021/build_2021.py` | Imports the pieces and builds the level |
| `Tools/EDU_Entrance2021/EDU_Entrance2021.blend` | Editable Blender copy |
| `Content/EDU/Entrance2021/` | The Unreal assets |
