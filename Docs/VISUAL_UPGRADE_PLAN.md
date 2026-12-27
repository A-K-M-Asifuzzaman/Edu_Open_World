# Visual upgrade plan: entrance to playing field

Step Q1 of the [quality plan](QUALITY_PLAN.md). 27 December 2026. **Approved. Packages V0 and V2 to V5 are built and received a conditional pass (Stop A). Next: [visual upgrade 2](VISUAL_UPGRADE_2_PLAN.md). Results: [VISUAL_UPGRADE_1.md](VISUAL_UPGRADE_1.md).** V1 gave no saving. V6 to V8 have not started.

| Before building starts | Status |
|---|---|
| Visual upgrade before *First Walk* | Approved |
| Asset policy (section 3) | Approved |
| Two student characters, only after the visual quality is approved | Approved |
| Owner's own walkthrough of Milestone 5 | Done, accepted |
| This plan, with its download list (section 9) | Approved |

## 1. The result in one page

One short walk looks and feels finished: forecourt, canopy, steps, stepping stones, edge of the playing field, and back.

| Your request | What the player will see | Package |
|---|---|---|
| Realistic materials | Fine brick courses with joints, white metal panels, tinted canopy glass, dark window frames | V2 |
| Detailed surfaces and paths | Stained, worn concrete with tyre marks, a different road surface, soil and leaves along the edges | V3 |
| Natural sky, clouds, light | Soft layered clouds, bright winter morning, a horizon that no longer stops | V4 |
| Better plants | Dense clipped hedges, real-looking cycads, leafy trees, patchy dry-season grass | V5 |
| Better movement | A dressed student who starts, stops and turns naturally, with feet on the ground | V6 |
| Premium opening | 30 seconds, ending exactly where the player takes over | V7 |
| Two students | A later pilot with its own approval | V8 |
| Stable on the M3 Pro | Every package is measured and must stay inside its limit | All |

**Not included:** new buildings, interiors, the rest of the campus, quests, vehicles, crowds, moving day and night, rain.

### Two rules that decide every conflict

1. **The checked shapes do not move.** Rounded edges may change a corner by at most 2 cm. All Milestone 5 shape checks are repeated.
2. **Beauty never adds architecture.** No new sign, window, path or building without evidence. Stains and leaves are decoration and are marked as such.

## 2. Where we start

Read from the project and the Milestone 5 pictures.

| Subject | Today | Consequence |
|---|---|---|
| Materials | 77 variants of only 3 base materials, 12 picture files for all of EDU | Surfaces look plastic, however good the shapes are |
| Round things | Bushes, pots and hedges show flat facets | The most visible fault. First to fix |
| Sky | Plain blue, no clouds | Empty horizon, flat light |
| Player | Grey test figure from the Unreal template | Reads as a test, not a campus |
| Movement | One speed of 3.5 m/s, a run rather than a walk | Rushed. The feet may slide |
| Labels | Floating names in the view | Must go from a student release |
| Start level | The game still starts in Unreal's template level | A packaged game would open the wrong place |
| Ray tracing | Switched on in the project, though hardware ray tracing is not used for light | May cost memory for nothing. To be measured |

### What the reference videos show

Observed in V1 at 0:04, 0:07, 0:16, 0:40, 0:43 and 0:46. The footage is colour-graded, so colours are a guide, not a measurement.

| Subject | Observation | Change to earlier plans |
|---|---|---|
| **Sky** | **Bright, layered cloud with very soft shadows** | The quality plan said "clear winter morning". Corrected |
| Brick | Orange-red, very fine courses, broad horizontal bands | Lighter and more orange than now |
| Forecourt | Pinkish concrete with stains, wheel tracks and patches | Now one even colour |
| Field | Short, dry, patchy grass, bare earth in places | Now too green and even |
| Hedges | Dense small leaves, lightly uneven outline, some yellowish | Now smooth blocks |
| Garden | Round and double-round clipped bushes, rows of small flowering plants, low post lamps | Lamps are missing. Added only where a position can be measured |
| Trees by the field | A close row of dark, dense, rounded broadleaf trees | Now simple balls. **Species not identified** |
| Forecourt cycad | Long, arching, finely divided leaves | Now a few flat triangles |
| People | Shalwar kameez, shirts, jeans, some headscarves, backpacks | General guide for clothing. No person is copied |
| Horizon | Dense city and hills | **Haze and tree outlines only.** The buildings are not verified |

## 3. Asset policy

Approved rule: **original work, or assets that may be both published in a public project and shipped in a game.** If a licence leaves a doubt, the asset stays out.

| Source | Decision | Reason |
|---|---|---|
| Our own Blender models and pictures | **First choice** | Ours |
| [Poly Haven](https://polyhaven.com/license), [ambientCG](https://docs.ambientcg.com/license) | **Yes** | CC0, no conditions |
| Content installed with Unreal 5.9, such as the template's walking animations | **Yes** | The [Unreal licence](../LICENSE-UnrealEngine.txt), sections 1 and 3, covers content supplied with the engine and allows sharing it with the licence text |
| [MPFB / MakeHuman](https://static.makehumancommunity.org/about/license.html) base people | **Yes, core parts only** | Core parts are CC0. Some extra clothing packs are CC BY, so each is checked |
| [Universal Animation Library](https://quaternius.com/packs/universalanimationlibrary.html), free version | **Yes, if needed** | CC0 |
| Fonts under the SIL Open Font License | **Yes** | Free to embed. Licence text included |
| Epic's Game Animation Sample | **No** | Its page is [reported to say "Allow use with AI: No"](https://forums.unrealengine.com/t/using-noai-fab-content-game-animation-sample-mutable-sample-with-an-ai-coding-assistant-during-game-development/2887463), and this project is built with an AI assistant |
| Megascans and other Fab assets | **No** | The files may not be passed on in a public project |
| MetaHuman | **No, for now** | No clear answer found on publishing the character files |
| Mixamo | **No** | The raw files may not be passed on |
| Paid packs, paid AI generation | **No** | Not approved |

**For every outside file** the README records name, author, link, licence, date and place of use. An automatic check compares that list with the files before each commit.

## 4. How it is built safely

- **New level** `L_EDU_Slice01`, copied from `L_EDU_Campus`. **New folder** `Content/EDU/Slice01`.
- `L_EDU_Campus`, the 2017 entrance, the prototype and the template level are not edited. Checksums prove it.
- The new player is a separate version, so the older levels keep theirs.
- Six fixed views are captured before the start and after every package.
- Each package is one local commit and can be undone alone.
- A package that breaks its limit is reduced or removed before the next one begins.

## 5. Work packages

### V0. Baseline

| | |
|---|---|
| **Work** | Copy the level. Set it as the start level for a **test package only**. Build one packaged Mac game and measure it. Capture the six views and three timings |
| **Why first** | All figures so far come from the editor. The finished game may behave differently |
| **Pass** | Package opens in the slice, reaches the field, and is measured three times. The older levels are identical |
| **Risk** | First packaging on this Mac. Xcode is installed, but packaging has not been tried |

### V1. Make room

| | |
|---|---|
| **Work** | Test one setting at a time: ray tracing support off, shadow softness, bounced light, and one of the two suns without shadows |
| **Pass** | At least 1.5 ms of graphics time saved, or the later packages are cut to fit. No visible loss in the six views |
| **Note** | Soft cloudy light may allow cheaper shadows. That is an expectation, not a result |

### V2. Architectural materials

| Surface | Work | Source |
|---|---|---|
| Brick | Fine courses at the measured height, slight colour change per brick, real joint depth, darker rain marks under ledges | Own picture, extended with depth and roughness |
| White panels | Slightly uneven satin metal, dark joints, faint dirt at the lower edges | Own |
| Canopy glass | Blue-green tint, sky reflection, dust. Seen from below it stays light | Own |
| Windows | Dark frames, reflection, pale blinds as in the video. A plain dark room behind, **marked as not modelled** | Own |
| Concrete ledges, steps, planters | Pores, worn edges, light moss where water runs | CC0 base, own masks |
| Edges | 0.5 to 2 cm rounded edges on walls, steps and planters | Blender scripts |

**Pass:** rules V3 to V8 of the quality plan. At least 512 texture pixels per metre within 2 m of the route. All shape checks as good as in Milestone 5.

### V3. Ground and paths

| Surface | Work |
|---|---|
| Forecourt | Pinkish worn concrete, with stains, wheel tracks and patches placed by hand from the overhead view at V1 0:37 |
| Road | Separate darker asphalt. The yellow hump gets worn paint |
| Potted path and stepping stones | Stone edges sink slightly into soil and grass |
| Where walls meet ground | A narrow strip of dirt, fallen leaves or moss |

**Pass:** no repeating pattern visible from the forecourt, field or road. Collision unchanged, so the character walks exactly as before.

### V4. Sky, clouds and light

| | |
|---|---|
| **Default look** | Bright December morning under thin layered cloud, soft shadows |
| **Method A, preferred** | A photographed CC0 sky on a dome, with haze. Low cost, still clouds |
| **Method B, compared** | Unreal's volumetric clouds at low quality. They move, but [cost depends strongly on settings](https://dev.epicgames.com/documentation/en-us/unreal-engine/volumetric-cloud-component-in-unreal-engine) |
| **Sun** | Placed by calculation for Chattogram in late December, about 27° high at 9:00 solar time and 36° at 10:00. The time of filming is not known |
| **Horizon** | Haze and soft tree outlines. No invented city |
| **Exposure** | Fixed range, so the picture does not pump when walking under the canopy |

You see both skies side by side and choose. **Pass:** shadows keep detail, white panels are not burnt out, at most 0.6 ms.

### V5. Plants and landscape

Unreal's new plant generator was considered. It is experimental, its supplied trees are European or generic, and I found no figures for Macs. **Own plants in Blender with CC0 leaf and bark pictures are safer.** Most free CC0 trees are also too heavy: the candidates have 0.3 to 4.8 million triangles each.

| Plant | Work | Limit per plant, close up |
|---|---|---|
| Cycad | Arching stems with fine leaflets, three variants | 15,000 triangles |
| Hedges | Dense leaf shell over a dark core, slightly uneven outline | 8,000 per metre |
| Round potted bushes | Same method, smooth outline, smooth pots | 10,000 |
| Trees, two types | Branches and leaf clusters, three sizes each | 40,000, simpler versions further away |
| Field grass | Dry, patchy ground picture plus short real blades within 15 m of the route | Fades out with distance |
| Flower rows, fallen leaves | Small repeated pieces | 1,000 |

Very slight wind on leaves near the route only, because moving plants force shadows to be redrawn.

**Pass:** no flat facets from 3 m, no popping on the main route, at most 1.5 ms. Species stay marked "not identified" until someone at EDU confirms them.

### Stop A: your visual review

You compare before and after in the six views and walk through it. **Nothing further starts without your approval.**

### V6. Player and movement

| Part | Now | Then |
|---|---|---|
| Figure | Grey test figure | A student in plain local everyday clothes. CC0 body, own clothes |
| Walking | 3.5 m/s | 1.6 m/s walk, 3.5 m/s jog with Shift. Final values by your feel |
| Start, stop, turn | Immediate | Eased start and stop, turning on the spot |
| Feet | Follow the animation only | Feet adapt to steps and slopes. Step length matches the speed |
| Camera | Follows stiffly | Slight, adjustable delay. Never inside a wall. Option to switch the delay off |

Uses the walking set already in the project and tools built into Unreal. A large motion-matching system is not planned: it needs hundreds of recordings and would suit neither the asset policy nor this small slice.

**Pass:** all 40 campus checks on the new level, foot sliding below 3 cm per step, ten automatic walks without getting stuck. **Fallback:** if the clothed student looks wrong, the present figure stays in a neutral version and the movement work is kept.

### V7. Cinematic opening

Thirty seconds, no voice, can be skipped with any key.

| Time | Picture | Purpose |
|---|---|---|
| 0–5 s | Soft clouds. Title in Bangla and English, then "Historical reconstruction, December 2021" | Honest start. Gives the graphics time to settle |
| 5–12 s | Low glide past the cycad towards the white column | First close detail |
| 12–18 s | Slow look upwards into the canopy, light through the glass | The landmark |
| 18–25 s | Along the stepping stones to the field and the EDU letters | Space and garden |
| 25–30 s | The camera settles behind the student and control passes to the player | No cut, no loading |

- The camera stays below 4 m, where the edge of the model cannot be seen.
- The first 13 to 15 seconds after the start have shown slow frames. The title helps to cover them, and they are still measured and reported.
- Birds and wind only, from CC0 or own sound. No music until a licensed piece is chosen.
- The EDU crest is not used. The text "Not an official EDU project" remains until the university decides otherwise.

**Pass:** no frame shows a missing surface or the end of the ground. After the title, no frame over 50 ms in three runs. "Reduce motion" replaces the glides with still views.

### Stop B: your review of the finished slice

### V8. Two students, a pilot

Starts only after your approval at stop B.

| | |
|---|---|
| **Who** | One walks a fixed loop between the forecourt and the field. One stands near the stepping stones and looks around |
| **Look** | Same method as the player: CC0 body, own clothes. Fictional faces, nobody from the videos |
| **Behaviour** | Walk, pause, look, step aside. No conversation, no names |
| **Method** | Simple fixed routes. No crowd system |
| **Measurement** | Three runs with zero, one and two students, same route, same minute |
| **Limit for both** | 0.5 ms graphics, 0.5 ms processor, 150 MB |
| **Pass** | 30 minutes without a blocked path, a collision through a wall or sliding feet. All performance limits still met |
| **If it fails** | They are simplified, then reduced to one, then removed. Building quality is not reduced to keep them |

## 6. Performance limits

**Starting point**, two full-size editor runs: 48.4 and 49.4 FPS on average. The slowest 1% while moving was 30.7 FPS at worst, almost exactly at the limit. **There is no room for anything that adds stutter.**

| Package | Graphics time allowed | Extra memory allowed |
|---|---|---|
| V1 saving | **−1.5 ms** | Saving hoped for |
| V2 and V3 materials and ground | +0.7 ms | 300 MB |
| V4 sky | +0.6 ms | 50 MB |
| V5 plants | +1.5 ms | 200 MB |
| V6 player | +0.3 ms | 100 MB |
| V7 opening | 0 during play | 20 MB |
| **Total before the students** | **+1.6 ms** | **670 MB** |
| V8 two students | +0.5 ms | 150 MB |

These are limits to test against, not predictions.

| Must hold after every package | Limit |
|---|---|
| Average, walking and sprinting | 40 FPS |
| Slowest 1%, walking and sprinting, in each of three runs | 30 FPS |
| Frames over 50 ms after the first 15 seconds | 5 per run at most, none repeating regularly |
| Frames over 100 ms after the first 15 seconds | None |
| Editor memory | 12 GB |
| macOS memory pressure | Never "critical". "Warning" is recorded with its duration and cause |
| Packaged game | Limits set after V0 |

**Order of cuts:** students → grass distance → cloud quality → plant detail → shadow softness. Shape, evidence and stable speed are never cut.

**How it is measured:** full-size picture of about 3024 × 1898, mains power, other large programs closed, same route. Memory is sampled in a separate run. Bad runs are published too.

## 7. Final tests

1. Milestone 5 shape checks, repeated.
2. 40 campus and 19 entrance checks.
3. Six views, before and after, unlabelled, shown to at least five people. At least four of them prefer the new version in five of six views.
4. At least three people who know EDU name the place without labels.
5. A walking video without flicker, popping or floating objects.
6. Three timed runs and one memory run in the editor, and three in the packaged game.
7. Licence list matches the files. Older levels identical.

Tests 3 and 4 need your help. If they cannot be done, the report says "not tested".

## 8. Risks

| Risk | Response |
|---|---|
| The slowest frames are already at the limit | V1 comes first. Each package is measured alone |
| Memory warnings on 18 GB | One level open, other programs closed, 2K pictures instead of 4K except for the sky |
| Own plants look artificial | One cycad and one hedge are finished and judged before the others |
| Fine plants beside plain walls | The whole slice is raised together before stop A |
| The clothed figure looks stiff | Fallback in V6 |
| Wear hides or changes evidence | Wear is a separate layer that can be switched off |
| The download grows too large | At most 150 MB added. GitHub's free plan currently includes [10 GiB of large-file storage](https://docs.github.com/en/billing/concepts/product-billing/git-lfs) |

## 9. Approved downloads

Approved and downloaded on 27 December 2026. Sources, checksums and real sizes, 119 MB in all: [ASSET_DOWNLOADS.md](ASSET_DOWNLOADS.md). The approval covers **this list only**. The sizes below are the earlier estimates.

| File | Use | Size |
|---|---|---|
| Poly Haven `kloofendal_overcast_puresky`, 4K | Default sky: thin layered cloud | 17 MB |
| Poly Haven `kloofendal_38d_partly_cloudy_puresky`, 4K | Sky to compare | 21 MB |
| Poly Haven `concrete_floor_worn_001`, 2K | Forecourt, ledges | 4 MB |
| Poly Haven `asphalt_04`, 2K | Road | 17 MB |
| Poly Haven `concrete_moss`, 2K | Moss | 11 MB |
| Poly Haven `forrest_ground_03`, 2K | Dry soil | 18 MB |
| Poly Haven `leafy_grass`, 2K | Field | 24 MB |
| Poly Haven `leaves_forest_ground`, 2K | Fallen leaves | 20 MB |
| Poly Haven `fern_02`, `shrub_04`, `grass_bermuda_01`, 2K | Leaf and grass pictures, small garden plants | 13 MB |
| **Total** | All CC0 | **About 145 MB** |

**Asked for separately when needed:** one bark and one leaf picture set, the MPFB add-on for Blender, a Bengali screen font, bird and wind sounds, extra animations.

## 10. How it helps the rest of the campus

*First Walk* uses exactly these places. Milestones 6 to 10 stay as planned in the [reconstruction plan](PHASE_5_PLAN.md) and gain a tested set of materials, plants, light and characters.

| Milestone | What it reuses |
|---|---|
| 6. North gate, rest of the field, courts, stage | Asphalt, concrete, field grass, trees, hedges |
| 7. Slide and planted terraces | Planting, moss, concrete edges |
| 8. Roof terrace and amphitheatre | Tiles, brick, railings |
| 9. Monument and hill paths | Trees, soil, leaves, haze |
| 10. Rear buildings | Brick, windows, panels |

After stop B you decide whether the finished look also replaces the present one in `L_EDU_Campus`.

## 11. Who does what

**Claude Code and Unreal MCP:** models, materials, import, placement, light, camera path, tests, measurements, reports and local commits.

**You:** approve the downloads, choose the sky, judge the pictures at stops A and B, try the movement by hand, check the Bangla title, and close other large programs during measurements. Any step in Unreal comes with beginner instructions.

**No push** happens without your approval.
