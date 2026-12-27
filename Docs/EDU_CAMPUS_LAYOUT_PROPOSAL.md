# EDU campus: source-backed layout proposal

27 December 2026. **For review. Nothing here has been checked on site, and no building beyond the entrance area has been modelled.**

Sources V1 and V2 are listed with timestamps in [EDU_VIDEO_REFERENCES.md](EDU_VIDEO_REFERENCES.md). S1–S8 are in [EDU_CAMPUS_RECONSTRUCTION_PLAN.md](EDU_CAMPUS_RECONSTRUCTION_PLAN.md).

## 1. Preliminary plan

![Preliminary campus plan](EDU_Campus_Layout_Preliminary.png)

The main buildings stand on the west side, and a sports field, courts and covered stage stretch to the east. The road enters at the north gate and runs downhill to a forecourt between them. A wooded hill rises along the north-east side.

The plan is drawn by `Tools/EDU_RealCampus/campus_layout.py`, so any position can be corrected in one place. Surrounding buildings are left out on purpose.

## 2. How it was worked out

1. **Overhead shot, V1 0:37.** The camera position was solved using 11 points of the entrance model, which had been built only from the 2017 ground photographs.
2. **Everything on the ground in that shot** was then traced into the model's coordinates, allowing for the sloping road.
3. **The courts and platforms** were traced from the overhead shot at V2 2:56 and placed using V2 1:04, where the canopy and courts appear together.
4. **North** comes from the direction of the campus road in OpenStreetMap (S3), and should be right to within about 5°.
5. **The metal-roof halls** use the overhead shot for their near edge. Their depth comes from oblique views and OpenStreetMap, so it is less certain.

**Does the entrance model agree with the aerial view?** The parts fixed by the 2017 photographs do. Two parts did not, and were corrected on 27 December 2026.

| Point | Difference when first compared | Now |
|---|---|---|
| Canopy tip, canopy left corner, terrace end | 0.1–0.2 m | Unchanged |
| Planter, three of four corners; road kerb corner | 0.2–0.3 m | Unchanged |
| Lower stair and its walls | 0.6–1.1 m | 0.1–0.2 m |
| Planter, north corner | 0.9 m | Fitted to this view |

The corrected corners were placed using the aerial view, so their small remaining difference is not independent proof. The details are in the [entrance report](REAL_ENTRANCE_RECONSTRUCTION.md). The planter may also have been rebuilt after 2017.

## 3. Scale: still an estimate

The entrance model uses 1.45 m per photo unit. **No distance on this campus is verified.**

| Check | Result, metres per unit | Strength |
|---|---|---|
| Brick courses, railing height, people (2017 photos) | 1.38–1.69 | Weak: assumes typical sizes |
| Terrace-to-flat-roof length against OpenStreetMap outlines | about 1.48 | Fair: outlines drawn by volunteers |
| Parked cars in V1 0:37, taken as about 4.5 m | about 1.5 | Weak |
| Court markings, linked to the entrance through V2 1:04 | 1.38–1.58 | Weak: depends on the lens and ground height assumed |

All are compatible with 1.45, but the true figure could be about 7% either way. **One tape measurement at the entrance would settle it.**

The courts have better scale of their own. The badminton court (official size 13.4 × 6.1 m) and basketball half court (15 × 14 m) give scales within about 4% of each other, so sizes near the courts should be good to about 5%, if the courts were painted to official size.

## 4. Campus features

- **Verified:** clearly visible in at least two separate shots or sources. This covers existence, form and relative position, not size.
- **Probable:** visible, but its size, extent or exact place is inferred.
- **Speculative:** a guess from indirect signs.

| Feature | Status | Evidence |
|---|---|---|
| Triangular white canopy with a glass-panel top and one leaning column | Verified | S5–S7, V1 0:01–0:46, V2 0:46, 5:40 |
| Triangular planter around the column, now with a cycad and clipped hedge | Verified | V1 0:07, 0:46; V2 0:46 |
| Two-storey brick block with a flat concrete roof, south of the canopy | Verified | V1 0:07, 0:37; V2 2:40 |
| Window wall with a tiled roof terrace above | Verified | S5–S7, V1 0:37, V2 5:00 |
| Tall free-standing brick wall, with a short return making an L in plan | Verified; the return is new information | V1 0:35, V2 5:20 |
| Stepped walkway beside the road | Verified | S5–S7, V1 0:19, V2 1:16 |
| Road from a gate in the north, sloping down to a yellow-striped speed hump | Verified | S3, V1 0:37, V2 1:16 |
| Curved amphitheatre behind the terrace, stairs between them | Verified | V1 0:34, V2 5:00 |
| Playing field with a stepping-stone path | Verified | V1 0:13, V2 1:04 |
| Small brick building with a planted roof, beside the road | Verified; its use is not | V1 0:13, V2 1:16 |
| White EDU letters on a grass bank | Verified | V1 0:13, V2 0:36 |
| Stone EDU sign on steps at the south end of the forecourt | Verified | V1 0:28, 0:46; V2 2:51 |
| Basketball half court and badminton court, painted blue | Verified | V2 0:56, 1:04, 2:56 |
| Green platform with benches; white stepped platform | Verified; purpose unknown | V2 1:04, 2:10, 2:56 |
| Covered stage with a white tent roof and coloured back wall | Verified | V2 0:51, 1:55, 2:56 |
| Pale blue slide with side stairs and an EDU sign | Verified | V1 0:22, V2 2:05 |
| Language monument on the wooded hill | Verified; position probable | V2 0:36, 1:16, 4:00 |
| Metal-roofed brick halls to the west | Verified; extents probable | V2 2:40, 4:55, 5:20; S3 |
| Lawn with white planters, north-west of the amphitheatre | Probable campus land | V1 0:37, V2 5:20 |
| Hall with a wide staircase, library, café | Verified inside; where they sit in the building is probable | V1 0:52–1:24, V2 0:06–1:45, 3:35 |
| Orange-roofed building by the gate | Speculative: may not belong to EDU | V1 0:37 |
| Site boundary | Unknown | S3 and S4 disagree on area |

### Changes seen between sources
- **2017 to 2021:** the open ground around the entrance was landscaped, the banana plant was replaced by a cycad, and the yellow hump appeared. The red line painted on the road in 2017 is not visible in the overhead shot.
- **2021 to 2022:** the blue conference banner on the tall brick wall was removed.
- **After August 2022:** unknown.

**Decision for you:** the entrance level shows 2017. I suggest moving it to 2021–2022, because that is the only period for which we can see the whole campus.

## 5. Uncertain dimensions

Ranges use the possible scale of 1.35–1.55 m per unit. Every value is grade C, estimated.

| Dimension | Estimate | Range |
|---|---|---|
| Canopy tip above forecourt | 8.1 m | 7.6–8.7 |
| Canopy edge depth | 1.1 m | 1.0–1.2 |
| Column length / base diameter / top diameter | 6.9 / 1.0 / 0.6 m | ±7% |
| Column lean | 9.9° | does not depend on scale |
| Window wall length | 14.8 m | 13.7–15.8 |
| Tall brick wall, height above grass / width | 6.7 / 3.7 m | ±7% |
| Terrace edge above the window court | 4.5 m | 4.2–4.8 |
| Road slope | 15% | does not depend on scale; 2017 photos only |
| Walkway climb | 6.4 m | 5.9–6.8 |
| Gate to speed hump | 38 m | 33–43 |
| Canopy tip to the near edge of the courts | 69 m | 60–80 |
| Basketball / badminton paint | 15 × 14 / 13.4 × 6.1 m | official sizes, assumed |
| Green platform | 18 × 8 m | ±10% |
| Flat-roof block, longest side | 29 m | 26–33 |
| Hall roof sizes and all roof heights | not measured | – |
| Hill height, field slope, amphitheatre depth | not measured | – |

## 6. What is still missing

**Measurements, most useful first**
1. Length of the window wall, end to end. This one number fixes the scale of the entrance.
2. Canopy tip to the ground, and column circumference at the base.
3. Speed hump to the gate, and the width of the road.
4. Speed hump to the edge of the blue courts.
5. One brick, and the height of ten brick courses.
6. One stair step, and the number of steps in each walkway flight.
7. Outside length and width of each main building.

**Photographs.** A phone is enough. Overlap each photo with the last by about two thirds.
1. All sides of the two-storey block, especially south and west. The videos barely show them.
2. The metal-roofed halls from ground level.
3. The walkway and lower stair from the bottom, the top and the side.
4. Below the canopy, looking up, and where it meets both buildings.
5. The amphitheatre from its stage and from its top row.
6. Close-ups, straight on, with a ruler: brick, pale band, canopy panel, paving, terrace tile.
7. Anything that has changed since August 2022.

**From EDU or the filmmakers**
- A site plan and floor plans. This would replace most of the list above.
- Written permission to use the EDU name, logo and campus likeness if the project is ever published.
- Original video files, with permission to keep stills.

## 7. Proposed order of work

Each area stays a separate set of assets, so it can be replaced without touching the others or the gameplay.

| Step | Area | Ready? |
|---|---|---|
| 1 | **Finish the entrance:** L-shaped wall, glass-panel canopy top, 2021–2022 planting. The lower stair and planter corner are already corrected | Yes, after your review |
| 2 | **Grey layout of the whole campus** from this plan, in its own level: simple blocks, road, field, slopes | Yes, as grey blocks only |
| 3 | Terrace and amphitheatre | Shape yes, heights no |
| 4 | Two-storey block | East side yes, south and west need photos |
| 5 | Field, courts, platforms, stage, EDU letters | Yes for form; heights estimated |
| 6 | Metal-roofed halls | Needs ground photos |
| 7 | Hill, garden path, slide, monument | Partly; hill height unknown |
| 8 | Interiors | Not started, by agreement |

**Performance:** the project's target is a stable 30 FPS on the M3 Pro. Grey blocks come first so frame rate can be measured before any detail is added. Trees are likely to be the main cost.
