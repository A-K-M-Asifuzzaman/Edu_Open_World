# Campus zone 1: playing field, guard house and EDU letters

27 December 2026. Level: `/Game/EDU/Maps/L_EDU_Campus`. **Historical reconstruction.** Reference date: December 2021. It does not show verified 2026 conditions. The entrance in this level was updated to December 2021 later the same day: [ENTRANCE_2021.md](ENTRANCE_2021.md). This report describes the level before that update.

This is a reconstruction from video, not a survey. **The overall scale is unverified and may be wrong by about 7%.** No size here was measured on site.

![Stepping stones, guard house and EDU letters](Screenshots/CampusZone1/2_stones_letters.jpg)

## 1. How to play it

1. Open `MyProject.uproject` in Unreal Engine 5.9.
2. In the Content Browser open **Content > EDU > Maps** and double-click **L_EDU_Campus**.
3. Press the green **Play** button at the top, then click once inside the picture.
4. Walk with **W A S D**, look with the mouse, sprint with **Left Shift**, jump with **Space**, stop with **Esc**.

You start on the forecourt. A good first walk: turn to the field, follow the stepping stones to the EDU letters, take the concrete path below them, cross the field to the garden, then follow the potted plants to the EDU sign.

## 2. What was built, and what it rests on

V1 is the 2021 video and V2 the 2022 video in [EDU_VIDEO_REFERENCES.md](EDU_VIDEO_REFERENCES.md). They were studied only; no footage is stored here.

| Part | Seen in | Observed | Estimated or assumed |
|---|---|---|---|
| Playing field | V1 0:10, 0:13, 0:37 | Outline near the entrance, worn dry middle | Slope from solved cameras; small bumps left out |
| Stepping stones | V1 0:13, 0:37 | Line from the road wall to the letters | Count, about 26 |
| Guard house, front | V1 0:10, 0:13 | Brick piers, orange door, roller shutter, dark glazed room, planted roof | What the building is used for |
| Guard house, sides and back | Not seen clearly | | All of it |
| EDU letters and bank | V1 0:13, 0:37; V2 0:36, 0:41 | White letters on a grass bank, low white wall, path, two lamps | Slope of the bank |
| Two red and white poles | V2, 2022 | Bands and position beside the letters | Height. The flag is left out |
| Hillside above the letters | Partly hidden by trees | Trees and planting | Shape of the ground |
| Garden | V1 0:37 | Hedge, flower rows, clipped bushes | Number of plants |
| Potted path | V1 0:28–0:31, 0:37 | Beds and rows of pots on both sides | Each plant is generic |
| EDU sign | V1 0:28, 0:37 | Dark stone block, steps, metal letters and wording | Typeface is a stand-in |
| South boundary wall | V1 0:37 | Its line | Height |
| Everything east of the overhead picture | Not seen from above | | Path and field edges continued in a straight line |

Each piece also carries a grade in `Tools/EDU_RealCampus/manifest.json`: 21 pieces are B (seen clearly), 3 are C (estimated) and 1 is D (assumed). None is A (measured).

**Three B grades are too generous**, because they cover hidden parts. They were corrected to C in Unreal with Milestone 5: `GuardHouse_Walls` (sides and back assumed), `Bank_Path` (east end continued by estimate) and `Field_Grass` (east end not seen from above).

The place names floating in the level are labels for visitors. They do not exist on the campus. "Guard house", "Playing field" and "Garden" are our descriptions, not official names.

## 3. Comparison with the 2021 video

Three Unreal cameras were placed where the drone was at 0:10, 0:13 and 0:37. Yellow rings mark where a place appears in the video. Blue crosses mark the same place in the model.

![0:13](Screenshots/CampusZone1/match_0-13.jpg)
![0:37](Screenshots/CampusZone1/match_0-37.jpg)
![0:10](Screenshots/CampusZone1/match_0-10.jpg)

| Points | Count | Average distance | Largest distance |
|---|---|---|---|
| Used to place the cameras or the pieces | 13 | 0.22 m | 0.56 m |
| **Not used, so an independent check** | 9 | **0.54 m** | **0.96 m** |

These distances assume the estimated scale. They show that the parts fit together, not that the sizes are right.

The video frames themselves are copyrighted, so they are not shown here. Open [V1](https://youtu.be/cSn4YhZ0JJE) at the times above to compare by eye.

## 4. Known differences

1. **Fixed in Milestone 5.** The entrance was still the 2017 version. The 2021 video shows a yellow speed hump, a cycad in the planter and a banner, and no red line.
2. **Fixed in Milestone 5.** The entrance had two shape errors, seen from above. The rear of the canopy extends too far back, by about 9 m at one corner, and the two-storey block has the wrong outline. See [PHASE_5_PLAN.md](PHASE_5_PLAN.md).
3. The EDU letters sit slightly higher in the model than in the video at 0:13.
4. Trees and plants are simple shapes, not the real species.
5. The sign's typeface, the pole height and the ground above the letters are guesses.
6. The dry patch in the field has blocky edges.
7. There is no ground beyond the edge of the modelled area. From high above you can see where it stops.
8. Nothing here shows how the campus looks in 2026.

## 5. Tests

Simulated key presses moved the real game character in Play mode. **31 of 31 checks passed** on the final version:

| Check | Result |
|---|---|
| Start on the forecourt with the right character and controls | Passed |
| 6 entrance routes, including the stairs and the road | All reached the end at the right height |
| 6 new routes: stones to letters, path below the letters, field to garden, potted path and sign steps, field to guard house, field back to the doors | All reached the end at the right height |
| 14 walls and limits, plus the leaning column | All stopped the character |
| Ground scan at 3,956 points | No holes |
| Jump and land | Passed, 128 cm |
| Never fell through the ground | Passed |

- **Two faults found and fixed.** Openings beside the guard house and on the horizon were found by eye. The ground scan then found missing ground in a hillside corner that players cannot reach.
- **Older levels:** the entrance level passed its own 19 checks. The prototype, Third Person and blockout levels open. All 386 game files that existed before this zone are unchanged, compared by checksum.
- **Not tested:** a person playing with their own hands, a gamepad, and a packaged build.

## 6. Performance

MacBook with M3 Pro and 18 GB, mains power, playing inside the Unreal editor at 3051 × 1750. Unreal may draw at a lower size and enlarge the picture; the size it used was not measured. Every frame was timed.

"1% low" is the average speed of the slowest 1% of frames. It shows how bad the stutters are.

| Situation | Average FPS | Median FPS | 1% low FPS | Slowest frame | Frames over 50 ms |
|---|---|---|---|---|---|
| Standing: forecourt, facing the canopy | 45.0 | 45.5 | 27.1 | 72 ms | 1 |
| Standing: forecourt, facing the field | 46.0 | 46.5 | 34.1 | 33 ms | 0 |
| Standing: middle of the field, facing the entrance | 45.4 | 45.9 | 36.6 | 34 ms | 0 |
| Standing: potted path, facing the sign | 45.1 | 45.6 | 36.2 | 33 ms | 0 |
| Standing: top of the road, whole scene | 47.3 | 47.6 | 29.0 | 64 ms | 1 |
| **Walking**, 118 seconds | 44.8 | 45.2 | 33.6 | 71 ms | 2 |
| **Sprinting**, 118 seconds | 44.9 | 45.4 | 31.0 | 101 ms | 3 |
| **All together**, 296 seconds | **45.0** | **45.5** | **32.3** | 101 ms | 7 of 13,334 |

- **The 30 FPS target:** met on average everywhere, and by the 1% low while walking and sprinting. Two 12-second standing tests had a 1% low just under 30, each with one stutter.
- **Compared with the entrance alone**, measured earlier the same day at the same window size: 42.0 average and 26.7 1% low. This does not mean the bigger level is lighter. The computer had more free memory this time.
- **Stutters:** the cause of the 7 slow frames was not investigated.

| Memory during the run | Reading |
|---|---|
| Unreal editor | 10 GB |
| macOS memory pressure | Level 1, "normal", in all 23 samples |
| Memory macOS reported free | 27–33% |
| Swap in use, all programs | 7.3–7.4 GB, left from earlier. Nothing new was written to swap |
| Heat or power slowdown | None recorded by macOS |

The zone adds about 32,000 triangles. **No optimisation was made**, because the target is met. **Not measured:** graphics memory, battery power, full-screen play and a packaged build.

## 7. Files

| File | Purpose |
|---|---|
| `Tools/EDU_RealCampus/field_zone.py` | All shapes and positions, with evidence notes |
| `Tools/EDU_RealCampus/EDU_FieldZone.blend` | Editable Blender copy |
| `Tools/EDU_RealCampus/build_campus_level.py` | Builds the Unreal level |
| `Tools/EDU_RealCampus/test_campus.py` | Movement and performance tests |
| `Tools/EDU_RealCampus/check_field_alignment.py` | Comparison with the video |

`L_EDU_Campus` is a new level. The entrance, prototype and Third Person levels were not changed.
