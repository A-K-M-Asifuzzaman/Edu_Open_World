# Real EDU entrance: reconstruction and comparison report

27 December 2026. Level: `/Game/EDU/Maps/L_EDU_RealEntrance`.

**Historical reconstruction of the entrance as it looked in 2017.** It is kept as a historical reference. The December 2021 version is a separate model: [ENTRANCE_2021.md](ENTRANCE_2021.md). Neither shows verified 2026 conditions.

**Not declared architecturally accurate. Two shape errors are known: the rear of the canopy and the outline of the two-storey block** (sections 6 and 9). Nothing has been measured on site. The overall size may be wrong by about 7% either way, so no dimension here is good to the centimetre.

Words used in this report:
- **Observed:** can be seen in a named photograph or video frame.
- **Estimated:** calculated from images using the method described.
- **Assumed:** chosen without direct evidence, to complete the scene.

## 1. Result in brief

| Question | Answer |
|---|---|
| Does the main shape match the 2017 photographs? | Yes, for the sides they show: the canopy, column, window wall, railing and tall brick wall. Their outlines fall on the photographs (section 3) |
| Were the two known errors fixed? | Yes. Average difference at those corners went from about 1.0 m to 0.1 m (section 4) |
| Do materials and light match? | Partly. Brick, concrete and sky are recognisable but simplified (section 5) |
| Is the size right? | Unknown within ±7%. One tape measurement would settle it |
| Which year does it show? | 2017, with the stair and planter corner positioned from a 2021 video |

## 2. Evidence and its terms

| ID | Source | Terms | Used for |
|---|---|---|---|
| S5, S6, S7 | [Entrance 01](https://commons.wikimedia.org/wiki/File:Entrance_of_the_East_Delta_University_01.jpg), [02](https://commons.wikimedia.org/wiki/File:Entrance_of_the_East_Delta_University_02.jpg), [03](https://commons.wikimedia.org/wiki/File:Entrance_of_the_East_Delta_University_03.jpg), by Kritzolina, 22 November 2017 | CC BY-SA 4.0 | Main shape, colours, comparison images |
| V1 | [Video by Riaz Mohammed Films](https://youtu.be/cSn4YhZ0JJE), December 2021, at 0:19 and 0:37 | All rights reserved | Studied only, to position the lower stair and planter corner |
| V2 | [Video by Mohammod Mostafa](https://youtu.be/0TouTM3mJMU), August 2022 | All rights reserved | Studied only, for context |

- **The comparison images** in `Docs/Screenshots/RealEntrance` contain parts of the 2017 photographs. They are therefore CC BY-SA 4.0 too, and must keep the credit printed on them.
- **No video frame is stored in the project.** Only the positions of a few points are recorded, in `check_video_alignment.py`.
- **No photograph is used as a texture.** The surface textures were generated for this project.

## 3. Shape compared with the photographs

The position of each photographer was calculated from marked points in the three photographs. Unreal cameras stand at the same places, so the views can be compared directly.

![Photograph 1 and Unreal](Screenshots/RealEntrance/compare_1.jpg)
![Photograph 2 and Unreal](Screenshots/RealEntrance/compare_2.jpg)
![Photograph 3 and Unreal](Screenshots/RealEntrance/compare_3.jpg)

### Outlines

Yellow lines are the model's edges drawn over the photograph.

![Outline on photograph 1](Screenshots/RealEntrance/outline_1.jpg)
![Outline on photograph 2](Screenshots/RealEntrance/outline_2.jpg)
![Outline on photograph 3](Screenshots/RealEntrance/outline_3.jpg)

| Element | Average difference in the photographs (3,648 pixels wide) | Largest |
|---|---|---|
| Canopy tip | 2.1 px | 3.8 px |
| Terrace railing | 1.8 px | 3.6 px |
| Tall free-standing wall, top corners | 6.1 px | 10.1 px |

**What this proves, and what it does not.** The model was built from these same photographs, so a close match shows consistency, not independent accuracy. The nearest thing to an independent check is the 2021 aerial view. There, the canopy tip, canopy corner and terrace end agreed within about 0.1–0.2 m at the assumed scale. It is not fully independent, because the same points helped to locate the drone.

### Differences in shape you can see

| Element | Observed in the photographs | In the model |
|---|---|---|
| Canopy panel joints | Lean slightly | Vertical |
| Canopy top | A grid of glass panels (2021 video) | A simple lattice with pale panels |
| Tall brick wall | Has a short return, L-shaped from above (2021 video) | One straight slab |
| Kerb wall along the road | Near photograph 2, its top is higher | Roughly 0.1–0.2 m too low there |
| Electricity pole | – | Stands about 2% of the picture width too far left in photograph 3 |
| Buildings behind the entrance | Large brick halls, water tanks | Left out: outside this milestone |
| Hillside behind the walkway | Rough ground, bricks and a tarpaulin in 2017 | Plain grass |

### Proportions and dimensions

Every value is **estimated**. The range uses 1.35–1.55 m per railing-post spacing, with 1.45 m used in the model.

| Dimension | Model | Possible range |
|---|---|---|
| Canopy tip above the forecourt | 8.1 m | 7.6–8.7 m |
| Canopy edge depth | 1.1 m | 1.0–1.2 m |
| Column length | 6.9 m | 6.4–7.4 m |
| Column diameter, bottom / top | 1.0 / 0.6 m | ±7% |
| Column lean | 9.9° | Does not depend on scale |
| Window wall length | 14.8 m | 13.7–15.8 m |
| Tall wall, height above grass / width | 6.7 / 3.7 m | ±7% |
| Walkway and lower stair width | 1.7 m | 1.6–1.9 m |
| Climb of the whole walkway | 6.4 m | 5.9–6.8 m |
| Road slope | 15% | Does not depend on scale |

## 4. The two corrections

![Stair from the forecourt, before and after](Screenshots/RealEntrance/before_after_stair_from_forecourt.jpg)
![Stair from the road, before and after](Screenshots/RealEntrance/before_after_stair_from_road.jpg)
![Planter, before and after](Screenshots/RealEntrance/before_after_planter.jpg)

| Corner | Aerial view, before → now | Second video view, before → now |
|---|---|---|
| Planter, north corner | 0.85 → 0.01 m | Hidden by a hedge |
| Stair, far wall at the walkway | 0.87 → 0.10 m | 1.21 → 0.19 m |
| Stair, far wall at the foot | 0.92 → 0.24 m | 1.29 → 0.07 m |
| Stair, near wall at the walkway | 1.10 → 0.08 m | 1.11 → 0.03 m |
| Stair, near wall at the foot | 0.61 → 0.14 m | 1.34 → 0.05 m |
| Planting wall, lower end | 0.79 → 0.21 m | 0.47 → 0.13 m |
| End wall beside the tall brick wall | Missing → 0.01 m | Missing → 0.12 m |
| **Average** | **0.96 m before, 0.11 m now, both views together** | |

Read "0.01 m" as "fitted to this view", not as centimetre accuracy. The new corners were calculated from these frames together with the 2017 photographs, so this table is not an independent check either. Run `check_video_alignment.py` to repeat it.

**What changed**
- **Lower stair:** moved and turned to the observed line. It now has a landing at the bottom, a flight, and a landing at the top. Before, it was a single flight.
- **Walls:** the near wall, the far wall and the end wall running to the tall brick wall were added as their own editable piece, `Walkway_LowerWalls`.
- **Handrail:** now follows the far wall, level at the bottom and then rising, as in photograph 1.
- **Planting bed beside the stair:** reshaped to meet the new walls.
- **Planter island:** the north corner moved about 0.9 m and down about 0.2 m.
- **Filler ground:** two small holes in the plain grass, visible from the forecourt, were closed.

**A correction to my earlier finding:** part of the "stair error" was mine. I had compared two different corners. The handrail post at the top of the slope was already in the right place. The bend, the lower landing and the walls were what was wrong or missing.

**Still uncertain**
- **Height of the lower landing:** estimated. The near wall hides it in every source.
- **Number of steps:** estimated at 13 in the lower flight. The 2021 video shows real steps there, but the few that are visible look wider apart, so the true number may be lower.
- **Planter height at the corrected corner:** a compromise. Photographs 1 and 3 disagree by about 0.1 m.
- **Changes between 2017 and 2021:** the planter may have been rebuilt. The model mixes the two years at that corner.

## 5. Materials and light

| Surface | Observed | Model | Match |
|---|---|---|---|
| Brick | Red-brown, thin courses, recessed horizontal bands, uneven tone | Generated brick with bands; more even, slightly darker | Recognisable |
| Canopy and column | Off-white panels, light grey in dusk light | White-grey panels with rings on the column | Good |
| Stair and kerb walls | Bright white tops, pale grey sides | Grey concrete with light staining; bluer and darker | Partial |
| Steps and landings | Pale cream stone or tile | Cream | Good |
| Windows | Dark frames, pale blinds, café visible inside | Dark frames, pale blinds, no interior | Partial |
| Road and forecourt | Pale worn concrete, darker road uphill, faint red line | Same division; the red line is too strong | Partial |
| Plants | Grass, one young banana plant, trailing strip by the kerb | Simplified shapes | Weak |
| Light | Hazy dusk, almost no shadows | Hazy dusk, but the tall wall casts a visible shadow on the road | Partial |

## 6. How sure we are of each part

The level has 59 separate pieces. Each carries its evidence grade as a tag in Unreal.

| Grade | Pieces | Examples |
|---|---|---|
| A, measured on site | 0 | None |
| B, clearly seen in a photograph | 41 | Canopy, column, window wall, railing, tall wall, walkway, planter |
| C, estimated, partly hidden or seen once | 13 | Upper floor of the left wing, entrance doors, retaining walls |
| D, assumed, only to close the scene | 5 | Ground beyond the site, rear of the buildings |

The background trees are assumed as well. They are reused from the prototype.

### Grades corrected on 27 December 2026

The table above shows the grades as first given, which are still the tags in Unreal. Six of them were too high. A piece counted as "clearly seen" when only its front was visible. **A grade must describe the least certain part of a piece.**

| Piece | Was | Now | Reason |
|---|---|---|---|
| `Canopy_RearBeam` | B | **C, wrong** | Its far end was hidden in 2017. The 2021 view puts it about 9 m away |
| `Canopy_Roof_Right` | B | **C, wrong** | Follows the same wrong rear corner |
| `Canopy_RightBeam` | B | **C** | Front confirmed. Rear end about 2 m off |
| `Wing_SideWall` | B | **C, wrong** | Front seen. Rear part does not follow the real L-shape |
| `Wing_Bands` | B | **C, wrong** | Drawn around the wrong outline |
| `FreestandingWall` | B | **C** | Front seen. The short return that makes it L-shaped is missing |

`Wing_Front`, `Wing_UpperFloor`, `Wing_Railing` and `Facade_TerraceFloor` stay at C, and `Wing_Core` at D. Their outlines are now known to be wrong or simplified, not just uncertain.

**Corrected totals:** A 0, B 35, C 19, D 5. The tags in Unreal will be updated when modelling is approved, because changing them would change the level.

## 7. Gameplay tests

**Automated: 18 of 18 passed** on the final version, using simulated key presses in Play mode. They cover:
- **Start:** the player appears on the forecourt with the shared EDU character and controls.
- **Six walking routes:** forecourt to doors, the new lower stair, the whole walkway up and down, the road, and the ramp by the windows. The character ended at the expected place and height each time.
- **Nine barriers:** windows, brick block, wing wall, tall brick wall, kerb wall, far kerb and three outer limits all stop a sprinting character.
- **Column:** the character slides around it and cannot pass through.
- **Falling:** the character never dropped through the ground.

A separate session of 331.6 seconds (five and a half minutes) then ran 38 routes without getting stuck.

| Other check | Result |
|---|---|
| This level, the prototype and the Third Person level all open | Yes: 88, 541 and 65 objects |
| Every mesh in them has its materials | Yes, none missing. BlueCube is still in the Third Person level |
| Blueprint errors in the Unreal log | None. The Blueprint files have not changed since Milestone 2. A forced recompile was not run |
| Prototype and Third Person files | Identical to the Milestone 2 commit |

**Not tested:** how the game feels to a person, camera comfort in tight places, and every possible spot along each wall. Automated success does not prove any of these. Your own play-through does.

![Lower stair from the bottom](Screenshots/RealEntrance/walk_2_lower_stair_up.jpg)
![Lower stair from the top](Screenshots/RealEntrance/walk_3_lower_stair_down.jpg)

## 8. Performance

Measured on the MacBook with M3 Pro and 18 GB, on mains power, playing inside the Unreal editor. The view was 3051 × 1750 pixels. Unreal may draw at a lower size and enlarge the picture; the size it used was not measured. Every frame was timed.

"1% low" is the average speed of the slowest 1% of frames. It shows how bad the stutters are.

| Situation | Average FPS | Median FPS | 1% low FPS | Slowest frame |
|---|---|---|---|---|
| Standing: forecourt, facing the canopy | 41.7 | 41.9 | 30.4 | 41 ms |
| Standing: under the canopy | 41.2 | 41.5 | 20.6 | 86 ms |
| Standing: at the doors, looking out | 41.7 | 41.8 | 30.6 | 36 ms |
| Standing: lower stair landing | 41.4 | 41.8 | 17.5 | 125 ms or more |
| Standing: top of the road, whole scene | 44.4 | 44.6 | 28.6 | 51 ms |
| **Walking**, 104 seconds | 42.1 | 42.4 | 26.6 | 98 ms |
| **Sprinting**, 126 seconds | 41.8 | 42.1 | 27.6 | 94 ms |
| **All together**, 291 seconds | **42.0** | **42.2** | **26.7** | 125 ms or more |

- **The 30 FPS target:** met on average everywhere, standing and moving. It is not perfectly steady. The 1% low falls below 30 in most situations.
- **Stutters:** 8 of 12,198 frames took longer than 50 ms, and one took 125 ms or more. Unreal's timer stops counting at 125 ms, so its true length is unknown. The cause was not investigated.
- **Short samples:** each standing test lasted 12 seconds, so one stutter pulls its 1% low down sharply.
- **An earlier run** on almost the same model gave a 41.8 average and a 23.2 1% low, with 18 frames over 50 ms. The average is repeatable; the stutters vary.

| Memory during the final run | Reading |
|---|---|
| Unreal editor | 13–14 GB |
| macOS memory pressure | Level 2, "warning". It returned to normal shortly after the earlier run ended |
| Swap in use, all programs | 7.3 GB, steady. Nothing was written to swap during the run |
| Heat or power slowdown | None recorded by macOS |

**No optimisation was made.** The frame rate meets the target and the level has only about 31,000 triangles. **Memory is the real limit**: the editor uses most of this Mac's 18 GB. Close other large programs while working. Memory should be watched before any more of the campus is added.

**Not measured:** graphics memory, a packaged (stand-alone) build, battery power, full-screen play, and memory with other programs closed.

### Unreal log

| Message | Meaning |
|---|---|
| 222 warnings about mesh "tangents" | Imported pieces lack texture-direction data. The surface materials are placed by world position, so no visible fault was found |
| 24 audio sample-rate warnings | Mac audio device query. Sound was not part of this work |
| About 33 quality-setting warnings | A quality level had already been set by command |
| 2 connection errors | From the automation link to Unreal, not from the game |
| Crashes, failed assertions, Blueprint errors | None |

## 9. Remaining inaccuracies

**Found later, on 27 December 2026:** compared with the 2021 overhead view, the south-west rear corner of the canopy is about 9 m out of place (8.7–9.9 m over the possible scales). The two-storey block is drawn as a rectangle of about 17 × 11 m, but it is L-shaped, with a longest side of about 29 m. Neither rear was visible in the 2017 photographs. Details: [PHASE_5_PLAN.md](PHASE_5_PLAN.md).

1. The overall scale, ±7%.
2. The lower landing's height and all step counts.
3. The canopy top and its panel joints.
4. The L-shaped return of the tall brick wall.
5. The kerb wall's height near photograph 2.
6. White surfaces are too grey, the red line is too strong, and shadows are too strong for dusk.
7. No café interior, simple plants, and no neighbouring buildings.
8. The mixture of 2017 and 2021 evidence at the stair and planter.
9. Everything graded C or D in section 6.

**Most useful next evidence:** the length of the window wall, measured with a tape; the number of steps in each flight; and a photograph of the lower stair from the bottom.

## 10. How to review it yourself

1. Open `MyProject.uproject`.
2. In the **Content Browser** at the bottom, open **Content → EDU → Maps** and double-click **L_EDU_RealEntrance**.
3. Press the green **Play** button. Click once in the view.
4. Move with **W A S D**, look with the mouse, sprint with **Left Shift**, jump with **Space**. Press **Esc** to stop.
5. Walk this route: forecourt → under the canopy → entrance doors → along the windows → up the lower stair → up the walkway → back down the road.
6. To stand where the photographer stood, stop Play. In the **Outliner** on the right, search for `PhotoCamera`. Right-click **PhotoCamera_1** and choose **Pilot**. Compare the view with `compare_1.jpg`. Press the eject button at the top left of the view to leave the camera. Repeat for 2 and 3.
7. If Unreal asks to save when you close it, choose **Don't Save**, unless you changed something on purpose.

**Please judge:**
- Would someone who knows EDU recognise this without being told?
- Is the lower stair the right shape, and does it have the right number of steps?
- Does the canopy feel the right height when you stand under it?
- Do the brick and white walls look the right colour?
- Which year should it show: 2017, or 2021–2022?

## 11. How it is built

Every piece is a separate asset, so one can be replaced without touching the rest. The scripts are in `Tools/EDU_RealEntrance`.

| File | Purpose |
|---|---|
| `entrance_geometry.py` | Every shape, as plain numbers. `UNIT_CM` sets the overall scale: change it, rebuild, and the pieces resize together |
| `solve_cameras.py`, `photo_points.py` | Work out where the photographs were taken from |
| `check_video_alignment.py` | Compares stair and planter with the video points |
| `render_check.py` | Makes the pieces in Blender and exports them |
| `build_level.py` | Imports them and builds the Unreal level |
| `test_entrance.py`, `capture.py`, `make_comparisons.py` | Tests, screenshots and comparison images |
