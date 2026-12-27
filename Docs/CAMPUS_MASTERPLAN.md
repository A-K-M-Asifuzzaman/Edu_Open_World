# EDU campus masterplan

**Historical reconstruction.** Reference date: December 2021. It does not show verified 2026 conditions.

27 December 2026. An estimate from video, not a survey. **The overall scale is unverified and may be wrong by about 7%.**

Evidence and timestamps: [EDU_VIDEO_REFERENCES.md](EDU_VIDEO_REFERENCES.md). How the plan was traced: [EDU_CAMPUS_LAYOUT_PROPOSAL.md](EDU_CAMPUS_LAYOUT_PROPOSAL.md).

## The 3D blockout

![Blockout seen from the south](EDU_Campus_Blockout_Preview.png)

| Colour | Outline | Height | Areas |
|---|---|---|---|
| Grey | Seen clearly in several views | Estimated from solved camera views | 9 |
| Blue | Seen clearly in several views | **Placeholder** | 7 |
| Orange | **Inferred** | **Placeholder** | 5 |

- **To edit it:** open `Tools/EDU_RealCampus/EDU_Campus_Blockout.blend` in Blender, or the level `L_EDU_Blockout` in Unreal. Each area is a separate object.
- **To change it for good:** correct the outline in `campus_layout.py` or the height in `campus_blockout.py`, then run the script again.

## What is built

![Status of the 21 areas](PHASE_5_STATUS.png)

The picture shows the state before Milestone 5. Since then areas 11 and 12 have their December 2021 shape: [ENTRANCE_2021.md](ENTRANCE_2021.md).

## The 21 areas

Area numbers match the picture. "Placeholder" means the number was picked only so the block is visible.

| # | Area | Outline | Height | Main evidence |
|---|---|---|---|---|
| 1 | Wooded hill with garden path | Inferred | Placeholder, 6 m | V1 1:28; V2 1:16, 4:15 |
| 2 | Playing field | Clear | Estimated; falls about 2 m from the letters bank to the south | V1 0:13, 0:37 |
| 3 | Courts, paved | Clear | Placeholder, level with the field | V2 1:04, 2:56 |
| 4 | Road | Clear | Estimated, 15% slope | V1 0:19, 0:37; 2017 photos |
| 5 | Forecourt | Clear | Estimated | V1 0:10, 0:37; 2017 photos |
| 6 | Walkway, stairs, landings | Clear | Estimated; steps not shown in the blockout | V1 0:19; 2017 photos |
| 7 | Paved strip with potted plants | Clear | Estimated | V1 0:28, 0:37 |
| 8 | Lower grass with planters | Inferred | Placeholder | V1 0:37; V2 5:20 |
| 9 | Amphitheatre | Clear | Placeholder; the bowl is not shaped | V1 0:34; V2 5:00 |
| 10 | Roof terrace above the window wall | Clear | Estimated | V1 0:37; V2 5:00 |
| 11 | Two-storey block | Clear, L-shaped. Corrected in the campus level; the 2017 level keeps the wrong rectangle | Estimated from the east front only | V1 0:07, 0:34, 0:37 |
| 12 | Canopy | Clear. Corrected in the campus level; the 2017 level keeps a rear corner about 9 m out of place | Estimated; shown flat here, sloped in the entrance model | V1 0:10, 0:34, 0:37; 2017 photos |
| 13, 14 | Metal-roof halls | Inferred | Placeholder, 7 m | V2 2:40, 4:55 |
| 15 | Guard house | Clear | Estimated | V1 0:10, 0:13 |
| 16 | Basketball half court | Clear, official size assumed | Placeholder | V2 2:56 |
| 17 | Badminton court | Clear, official size assumed | Placeholder | V2 2:56 |
| 18 | Green platform | Clear | Placeholder | V2 1:04, 2:56 |
| 19 | White stepped platform | Clear | Placeholder; steps not counted | V2 2:56 |
| 20 | Covered stage | Inferred | Placeholder, 6 m | V2 0:51, 2:56 |
| 21 | Slide and side stairs | Clear | Placeholder; drawn flat on top of the hill, slope not measured | V1 0:22; V2 2:05 |

## Features added after the review

Real features seen in the videos that the 21 areas leave out. Milestones are explained in [PHASE_5_PLAN.md](PHASE_5_PLAN.md).

| ID | Feature | Seen in | Built? | Milestone |
|---|---|---|---|---|
| F1 | North gate | V1 0:37; V2 1:08–1:16 | No | 6 |
| F2 | Yellow speed hump | V1 0:07–0:19, 0:37; V2 0:46 | Yes | 5 |
| F3 | Lower terrace in front of the two-storey block, with pots and a railing | V1 0:07, 0:37; V2 0:46 | Yes | 5 |
| F4 | Hedge beds between the motorbike parking and the potted strip | V1 0:37; V2 0:46 | Yes | 5 |
| F5 | Tiled passage and stair between the amphitheatre and the two-storey block | V1 0:34, 0:37 | No | 8 |
| F6 | Planted terraces, brick edges and striped wall beside the slide | V1 0:22; V2 2:05 | No | 7 |
| F7 | Green pergola, "EDU" letters and small pool at the slide | V1 0:22 | No | 7 |
| F8 | Hill paths and the language monument | V1 0:22; V2 0:36, 4:00–4:20 | No | 9 |
| F9 | Court fence, basketball hoop and floodlight tower | V2 0:51–0:56 | No | 6 |
| F10 | Curved white "East Delta University" wall and steps at the stage | V2 0:51, 1:55–2:00 | No | 6 |
| F11 | East end of the path below the EDU letters | V1 0:13, partly | Built only to the edge of the level | 6 |
| F12 | Tiled upper terrace with palms | V1 0:49 | No. Its place on the plan is unknown | Unplaced |
| F13 | Orange-roofed building and car park beside the gate | V1 0:37 | No. They may not belong to EDU | Not planned |
| F14 | Cafeteria, as a place on the plan | OpenStreetMap; V1 1:20 | No. Its position is not confirmed | Later |
| F15 | Site boundary | – | Unknown | Unknown |
| F16 | EDU letters, garden, EDU sign, south boundary wall | V1 0:13, 0:28, 0:37, 0:40 | Yes, with zone 1 | Done |

## Levels and routes

- **Highest point of the road:** the north gate. The road drops about 8 m to the forecourt in the model.
- **Main route:** gate, road, speed hump, forecourt, then either the main entrance or the field.
- **Field routes:** stepping stones to the EDU letters, a concrete path eastwards below the bank, and a potted path south to the EDU sign.
- **Hill routes:** a paving-stone path near the language monument and stairs beside the slide. Where they start and end is not known.
- **Amphitheatre:** reached by stairs from the roof terrace. The step count is not known.

## What is still uncertain

1. The scale. One tape measurement of the window wall would settle it.
2. The site boundary. OpenStreetMap suggests 3.6 acres and Wikipedia 7.
3. All blue and orange heights, above all the hill, the halls and the stage.
4. The south and west sides of the main buildings.
5. Anything that changed after August 2022.

## Order of work

Built for review: zone 1, [CAMPUS_ZONE_1_FIELD.md](CAMPUS_ZONE_1_FIELD.md), and the December 2021 entrance, [ENTRANCE_2021.md](ENTRANCE_2021.md). The status of every area, the features this list leaves out and the order of the next milestones are in [PHASE_5_PLAN.md](PHASE_5_PLAN.md).

**Levels in Unreal.** One ordinary level is enough at this size. I would move to streamed sub-levels, one per zone, when memory or frame rate calls for it. World Partition is meant for much larger maps.
