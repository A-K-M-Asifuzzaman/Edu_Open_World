# Visual upgrade, stage 1: entrance to playing field

27 December 2026. The first visual milestone of EDUverse, covering packages V0 and V2 to V5 of the [visual upgrade plan](VISUAL_UPGRADE_PLAN.md). **Conditional pass by the owner on 27 December 2026**, with open issues in section 7. The project as a whole is not finished, and Milestones 6 to 10 are unchanged.

The work is in its own level, `Content/EDU/Maps/L_EDU_Slice01`. The Milestone 5 campus, the 2017 entrance, the prototype and the template level were not changed.

## 1. Before and after

Same camera, same place. Top: before. Bottom: after.

| View | Picture |
|---|---|
| Entrance from the air | [V1_0-04](Screenshots/VisualUpgrade1/V1_0-04.jpg) |
| Forecourt and road from the air | [V1_0-10](Screenshots/VisualUpgrade1/V1_0-10.jpg) |
| Campus and field from the air | [V1_0-16](Screenshots/VisualUpgrade1/V1_0-16.jpg) |
| Forecourt, eye level | [P1](Screenshots/VisualUpgrade1/P1_forecourt.jpg) |
| Brick, close | [P2](Screenshots/VisualUpgrade1/P2_brick_close.jpg) |
| Path into the field | [P3](Screenshots/VisualUpgrade1/P3_field_path.jpg) |
| Garden | [P4](Screenshots/VisualUpgrade1/P4_garden.jpg) |
| Back to the entrance | [P5](Screenshots/VisualUpgrade1/P5_to_the_entrance.jpg) |
| The packaged game while running (after only) | [Game](Screenshots/VisualUpgrade1/packaged_game.jpg) |

## 2. Compared with the real campus

Compared by eye with three moments of the December 2021 video (0:04, 0:10 and 0:16). The video is colour-graded towards green and blue, so its colours are a guide, not a measurement. Its pictures belong to the film maker and are **not** in this repository.

| Subject | Video | Now | Verdict |
|---|---|---|---|
| Building shape | – | Not changed. The shape check gives the same result as in Milestone 5 | Same |
| Brick | Even rust-red with fine horizontal lines | Even rust-red, fine courses and joints | Close |
| Canopy and column | White panels with thin joints | White panels, light rain marks | Close |
| Entrance floor | Pale tiles with small dark inserts | Same pattern | Close. Tile size estimated |
| Forecourt | Pale brown concrete, stains, tyre marks | Worn concrete with joints and stains | Close, but slightly greyer. Stains placed by eye |
| Field | Worn, brown and dull green | Worn, brown and dull green | Closer than before, still lighter and yellower |
| Hedges, cycads | Clipped hedges, feathery cycads | Leafy hedges, feathery cycads | Close |
| Large tree by the garden | Open, wide, feathery | Dense and round | **Not matched** |
| Sky | Layered winter cloud | Layered cloud from a real sky photograph | Similar mood, not the same sky |
| Horizon | City, towers, hills | Tree-covered hills only | **Not matched, on purpose.** No building was invented |

## 3. What was added

### Materials

| Surface | Source |
|---|---|
| Brick, entrance tiles, wear and stain maps | Made for this project by `make_textures.py` |
| Forecourt, walkways, plaster, white panels, dark stone | Poly Haven *concrete_floor_worn_001*, recoloured |
| Road | Poly Haven *asphalt_04* |
| Roof edge, tree bark | Poly Haven *concrete_moss* |
| Field, lawns | Poly Haven *leafy_grass* and *forrest_ground_03*, blended by wear |
| Glass | Made for this project |

### Models and sky

| Item | Source |
|---|---|
| Bushes, hedges, cycads, pot plants, three trees, two grass tufts | Made for this project in Blender. The leaf picture is from Poly Haven *shrub_04* |
| Hills on the horizon | Made for this project in Blender. Generic, not surveyed |
| Sky | Poly Haven *kloofendal_overcast_puresky* |

7 of the 11 approved downloads are used. The other four did not improve the picture enough; the reasons are in the [asset list](ASSET_DOWNLOADS.md). All are CC0, which allows use in a public project and a playable build. Nothing was bought, and no AI-generated pictures were used.

### Not upgraded yet

Terrace tiles, stepping stones, window frames, roller shutters, railings, plant pots, water tanks, signs and the player figure. The rounded edges on walls and steps, planned in V2, are also not done.

## 4. Speed and memory

Packaged game on the MacBook M3 Pro with 18 GB, mains power, full screen (2294 × 1438 real pixels), the same 85-second walk and sprint each time. "1% low" is the average speed of the slowest 1% of frames.

| Run | Average FPS | 1% low | Slowest frame | Frames over 33 ms | Slowest frame in the first 15 s | Game memory |
|---|---|---|---|---|---|---|
| Before 1 | 68.7 | 58.2 | 18.5 ms | 0 | 960 ms | 4.61 GB |
| Before 2 | 69.7 | 59.9 | 17.6 ms | 0 | 678 ms | 4.60 GB |
| Before 3 | 69.4 | 59.7 | 17.8 ms | 0 | 690 ms | 4.60 GB |
| **After 1** | **51.0** | **41.8** | 25.8 ms | 0 | 1121 ms | 5.75 GB |
| **After 2** | **51.5** | **42.3** | 24.3 ms | 0 | 721 ms | 5.97 GB |
| **After 3** | **51.8** | **42.4** | 24.6 ms | 0 | 703 ms | 5.98 GB |

Averages, 1% lows and frame counts leave out the first 15 seconds, which have their own column. macOS memory pressure stayed "normal" and the game's log had no errors in all six runs.

| Limit | Result |
|---|---|
| At least 30 FPS | Met: 51 |
| 1% low of at least 30 | Met in all three runs: 42 |
| No frame over 100 ms after the start | Met: 26 ms at most |
| Graphics time, planned as +1.3 ms for walls, ground, sky and plants after a saving of 1.5 ms | **Missed: +4.7 ms.** The saving (package V1) was not found: ray tracing off and softer shadows gave nothing. Cheaper bounced light was not tried |
| Extra memory, planned as 550 MB for these packages | **Missed: about 1.4 GB** |

The two missed limits are planning budgets. The speed limits themselves are met, with room to spare.

**Cost of each step**, one run each:

| Version | Average FPS | 1% low | Graphics time |
|---|---|---|---|
| Before | 69.3 | 59.3 | 14.3 ms |
| + walls | 69.2 | 58.8 | 14.3 ms |
| + ground | 67.5 | 58.0 | 14.7 ms |
| + sky and light | 66.5 | 57.4 | 14.9 ms |
| + plants, first version | 50.9 | 35.0 | 19.4 ms |

Plants are by far the most expensive part. Leaves were therefore stopped from casting their own shadows (the solid cores still do), and the grass was made lighter.

**Tried and not kept:** ray tracing off, coarser distant detail, softer shadow detail: no useful gain. Capturing the sky light only once was removed again, because the packaged game then became much too dark.

**The stutter at the start** is one frame of about 0.7 to 1.2 seconds in the first second, while the graphics card prepares its programs. It is not removed. The game now stays black for one second and fades in, so it is hidden.

### Editor memory

Freshly started editor, playing the upgraded level: up to **12.1 GB**, just over the 12 GB limit, and macOS showed the "warning" level throughout that test. Milestone 5 measured 10.7 to 12.3 GB. Playing the two older levels afterwards took about 11 GB with normal pressure. After a long working session the editor reached 13 GB. Restarting it helps, and so does closing other large programs.

## 5. Gameplay checks

Simulated key presses moved the real game character.

| Check | Result |
|---|---|
| Upgraded level, 40 campus checks | 40 of 40, twice |
| Upgraded level, 19 entrance checks | 17 of 19 |
| Milestone 5 campus, same 19 checks | The same 17 of 19, so the visual work did not cause the two misses. The 19 checks were written for the 2017 level. In 2021 a hedge changes the window route, and the field now lies beyond the old south limit |
| Milestone 5 campus, 40 campus checks | 40 of 40 |
| 2017 entrance level, 19 entrance checks | 19 of 19 |
| Shape check against the video | Passed, unchanged |
| Packaging | No errors, no warnings |
| Fade-in in the packaged game | First picture black, later pictures normal |

**Not tested:** a person playing by hand, a gamepad, other computers, and the opinion of people who know the campus.

## 6. Known defects

1. The large tree by the garden is too dense and round. Tree species are generic.
2. The field is still lighter and yellower than in the video.
3. The city, towers and neighbouring roofs behind the campus are missing, because their shapes are not verified.
4. The grey "EDU" letters on the sign are hard to see against the hills.
5. The edge between the field and the ground beyond it is visible from some places.
6. The player is still Unreal's grey mannequin.
7. The surfaces listed under "Not upgraded yet" look simpler than the rest.
8. The pause at the start is hidden, not solved.
9. The plants take more than a fifth of the graphics time.

## 7. Open issues after the review

### Unresolved: editor memory above the limit

The editor used 12.1 GB while playing the upgraded level from a fresh start. The limit is 12 GB, and macOS showed a memory warning. The packaged game is not affected: 6.0 GB, normal pressure. The cause has not been isolated. Work on it is step A of the [next plan](VISUAL_UPGRADE_2_PLAN.md).

### Explained, not yet changed: double-click opens the template level

`GameDefaultMap` in `Config/DefaultEngine.ini` still names Unreal's Third Person level, and a game started without instructions opens that one. Test: the same packaged game, with only this setting overridden at launch, opened in `L_EDU_Slice01`. The lasting correction is one line, followed by a new package and three double-click tests. Until then the starter file next to the game stays in use.

### Explained: the two entrance checks that do not pass

Both belong to the 2017 level, where they still pass. Milestone 5 had already taken them out of the campus checks and replaced them.

| Check | Expects (2017) | Now (2021) | Verdict |
|---|---|---|---|
| Blocked by south limit | A wall at the south edge of the small 2017 level | The playing field begins there. New checks test the real limits around the field, and they pass | **Outdated** |
| Ramp along the windows | A ramp, ending at one exact height | The 2021 hedge stands across the route and a flat court replaced the ramp, so the floor is 8 to 14 cm higher. The new check "court beside the curved hedge" passes | **Outdated** |

Three tests to rule out a real fault:

- **Solid objects:** 146 in the Milestone 5 level and 146 in the upgraded level, with the same shapes, positions and collision settings.
- **Repeats:** both checks failed every time on both levels, 6 of 6 for the ramp.
- **One difference, explained:** on the upgraded level the character ran out of time in 2 of 6 ramp walks, while sliding along the hedge. The Milestone 5 level does the same, 3 of 6, when it is slowed down to 25 frames per second. With two more seconds, the upgraded level arrives 6 of 6 times. The cause is the slower editor, not the level.

No regression was found. The 19 checks will only be used on the 2017 level from now on.

## 8. Undo and repeat

Every step has an undo in `Tools/EDU_Slice01`: `surfaces.py` (`apply(..., undo=True)`), `sky.py` (`light(undo=True)`) and `foliage.py` (`dress(undo=True)`). `measure.py` repeats the timed walk and `views.py` the pictures.
