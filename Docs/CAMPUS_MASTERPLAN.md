# EDU campus masterplan

27 December 2026. **An estimate from video, not a survey.** The overall scale may be wrong by about 7%.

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
| 11 | Two-storey block | Clear | Estimated from the east front only | V1 0:07, 0:37 |
| 12 | Canopy | Clear | Estimated; shown flat here, sloped in the entrance model | V1 0:10; 2017 photos |
| 13, 14 | Metal-roof halls | Inferred | Placeholder, 7 m | V2 2:40, 4:55 |
| 15 | Guard house | Clear | Estimated | V1 0:10, 0:13 |
| 16 | Basketball half court | Clear, official size assumed | Placeholder | V2 2:56 |
| 17 | Badminton court | Clear, official size assumed | Placeholder | V2 2:56 |
| 18 | Green platform | Clear | Placeholder | V2 1:04, 2:56 |
| 19 | White stepped platform | Clear | Placeholder; steps not counted | V2 2:56 |
| 20 | Covered stage | Inferred | Placeholder, 6 m | V2 0:51, 2:56 |
| 21 | Slide and side stairs | Clear | Placeholder; drawn flat on top of the hill, slope not measured | V1 0:22; V2 2:05 |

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

| Zone | Content | Ready to build? |
|---|---|---|
| **1** | **Field, guard house, EDU letters, garden, potted path, EDU sign** | **Built for review, see [CAMPUS_ZONE_1_FIELD.md](CAMPUS_ZONE_1_FIELD.md)** |
| 2 | Courts, both platforms, covered stage | Yes, after solving one more camera for heights |
| 3 | Slide, side stairs, hill, language monument | Partly; the hill needs heights |
| 4 | Roof terrace and amphitheatre | Shape yes, heights no |
| 5 | Two-storey block and halls | East side only; needs photos of the rest |

**Levels in Unreal.** One ordinary level is enough at this size. I would move to streamed sub-levels, one per zone, when memory or frame rate calls for it. World Partition is meant for much larger maps.
