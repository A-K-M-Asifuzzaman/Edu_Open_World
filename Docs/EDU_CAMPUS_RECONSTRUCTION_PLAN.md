# East Delta University campus: reference and reconstruction plan

Goal: a visually recognisable, evidence-based **historical reconstruction** of the real EDU campus in Khulshi, Chattogram, as it looked in about December 2021. It does not show verified 2026 conditions.
Order of priority: recognisable architecture, then visual realism, then gameplay, then the rest of the campus.

Status on 27 December 2026: a first entrance reconstruction exists ([report](REAL_ENTRANCE_RECONSTRUCTION.md)). Two drone videos now show the whole campus ([video inventory](EDU_VIDEO_REFERENCES.md), [layout proposal](EDU_CAMPUS_LAYOUT_PROPOSAL.md)). References are **not yet sufficient** for detailed modelling beyond the entrance. Section 4 lists what is needed.

## 1. Two maps, one set of gameplay

| | Prototype | Real campus |
|---|---|---|
| Map | `/Game/EDU/Maps/L_EDU_Prototype` | `/Game/EDU/Maps/L_EDU_RealEntrance` (entrance only so far) |
| Purpose | Test controls, collision, lighting and performance | Recreate the real place |
| Layout and buildings | Fictional. Never copied into the real map | Built only from recorded evidence |

**Shared by both maps:** `/Game/EDU/Blueprints` (character, controller, game mode) and `/Game/EDU/Input`. These contain no reference to any building, so campus geometry can change without touching gameplay. A map needs only two things to be playable: `BP_EDU_GameMode` in its World Settings, and a Player Start.

**Replacing parts independently**
- In the prototype, every generated object sits in one Outliner folder per area: Gate, AcademicBuilding, Plaza, Amphitheatre, Garden, Boundary, Trees, StreetFurniture, Signage, Ground, Backdrop, Lighting. The matching code is in `Tools/EDU/build_campus.py`, split by area.
- In the real map, each building will be its own Level Instance with its own asset folder, for example `/Game/EDU/RealEntrance/`. A rough version can then be swapped for a finished one without moving anything else.
- Real map axes, as built: X = west (into the building), Y = north, Z = up, 1 unit = 1 cm. North is approximate.

## 2. Evidence grades

Every object in the real map gets one of these as an actor tag. The grade must describe the least certain part of the object.

| Grade | Meaning |
|---|---|
| A, measured | Measured on site, or taken from drawings supplied by EDU |
| B, observed | Clearly visible in a recorded photograph. Shape and material are known, size is not |
| C, estimated | Scaled from a photo or from map data. The method is written down |
| D, unknown | No evidence. Left out, or shown as a plain grey block |

## 3. What we know today

### Reported by sources
| Fact | Source | Confidence |
|---|---|---|
| Address: Abdullah Al Noman Road, Noman Society, East Nasirabad, Khulshi, Chattogram 4209 | S1 | High: EDU's own website |
| The campus is on hilly ground and has a red-brick exterior | S2 | High: agrees with the photos |
| The library has two storeys | S2 | Medium: one newspaper article |
| Campus outline of about 184 m by 158 m, 14,700 m² (3.6 acres) | S3 | Medium: volunteer-drawn, not surveyed |
| Campus area of 7 acres (2.8 ha) | S4 | **Conflicts with S3.** EDU needs to confirm |
| "East Delta University Road" enters from the north and ends in a small loop; a cafeteria is mapped beside it | S3 | Medium |

### Visible in the entrance photographs of 22 November 2017 (S5 to S7), grade B
- A large white **folded, triangular canopy** clad in flat panels, with a lattice of translucent panels underneath. This is the campus's most recognisable feature.
- One thick, white, **leaning round column** supports its tip. The column stands in a raised, angular, white-edged planter with grass.
- Low, dark red-brown **brick walls with recessed horizontal bands**, and a pale horizontal band at roof-terrace level.
- Large **black-framed windows**, with a café-like room behind them.
- Several dark steps lead to a recessed main entrance under the canopy.
- A tall, free-standing **brick slab wall** beside the glazed room.
- A **stepped walkway climbing the slope**, with white zigzag side walls and a timber-coloured handrail on grey posts.
- A roof terrace with a horizontal-wire railing.
- A **sloping approach road** in pale concrete, turning darker further up the hill, with a red line painted on it.
- Behind the entrance, larger brick buildings with pitched roofs, some of them red.

One interior photograph (S8) shows the library: suspended blue, yellow and red ceiling panels, a black ceiling void, beige floor tiles and wooden bookcases.

### Not known
- Every height, width, column size, brick size, step size and road gradient.
- What has changed since 2017. The photos show building work beside the entrance.
- Which mapped building outline is the entrance building. The outline tagged as the cafeteria is a candidate only.
- The shapes, floor counts and uses of the other buildings.
- The architect, and whether drawings are available.
- Today's boundary, gate, signs, planting and lighting.

## 4. What we need to collect

Ask the EDU administration for written permission before photographing, measuring or publishing a model that uses the EDU name and logo.

### Best single item
Site plan, floor plans, elevations and sections from EDU, or from its architect. PDF or CAD. This would replace most of the measuring below.

### Photographs, entrance area first
Take them on a bright overcast day, at the normal 1x lens, with location turned on. Do not use portrait mode, filters or ultra-wide.

1. The approach from the public road, one photo every 5 m, looking forward. Then repeat the walk looking back.
2. The canopy from the front, both sides, both front corners, directly below, and from the terrace.
3. The leaning column: full height, the top joint, the base and the planter.
4. Every entrance wall, straight on. Overlap each photo with the last by about two thirds.
5. The main door, steps, signs and logo, straight on.
6. The stepped walkway from the bottom, the top and the side.
7. The view from the entrance in all directions, one photo every 30 degrees.
8. Close-ups from about 1 m, straight on and in shade: brick, pale band, canopy panel, road, planter edge, step, floor tile, handrail. Put a ruler in each photo.
9. The same viewpoints as S5 to S7, to show what has changed since 2017.
10. The planting: each tree and shrub type, with one full view and one leaf close-up.

Avoid close-ups of people and vehicle number plates.

### Measurements, with a tape or laser measure
| Item | Why it matters |
|---|---|
| One brick, plus the height of 10 courses including mortar | Lets us scale heights from any photo by counting courses |
| Canopy: height at the tip and at the building, and length of each edge | The landmark shape |
| Column: circumference, and how far the top is offset from the base | Its lean and thickness |
| Main opening: width and height | Human scale |
| One step: depth, height and count | Collision and scale |
| Glazed wall: total width, and one window panel | Rhythm of the front |
| Brick slab wall: width, thickness and height | Second landmark |
| Road: width, and height gained over a measured 10 m | The slope |
| Distance from the column to the building, the road edge and the stepped walkway | Ties everything together |

An iPhone Pro or iPad Pro with LiDAR can scan the entrance and capture many of these at once. Still tape-measure at least three long distances to check the scan.

## 5. Stages

| Stage | Work | Move on when |
|---|---|---|
| 0. Prototype | Test movement, collision and performance in the fictional map | Tests pass and the milestone is accepted |
| 1. References | Permission, photographs, measurements, drawings | Photo items 1 to 6 and the first five measurements are in hand |
| 2. Grey entrance | Plain grey canopy, column, walls, steps, road slope and planter in `L_EDU_RealEntrance` | It lines up with S5 to S7 from the same camera positions, and measured sizes match within 5% |
| 3. Finished entrance | Real materials, glazing, signs, planting and light | People who know EDU recognise it without being told, and it holds 30 FPS |
| 4. Surroundings | Approach road, stepped walkway, neighbouring fronts | Same checks as stage 3 |
| 5. Rest of campus | One building at a time | Each building has its own references first |

A rough stage 2 model could start from the 2017 photographs alone. All of its sizes would be grade C, and it would be rebuilt once measurements arrive.

## 6. Sources

| ID | Source | Terms | How we use it |
|---|---|---|---|
| S1 | [EDU website](https://www.eastdelta.edu.bd/) | All rights reserved | Facts only |
| S2 | [The Daily Star, 29 October 2022](https://www.thedailystar.net/supplements/private-universities-chattogram/news/how-east-delta-university-changing-the-higher-education-landscape-3155831) | All rights reserved | Facts only |
| S3 | OpenStreetMap: [campus outline](https://www.openstreetmap.org/way/1484151201), [road](https://www.openstreetmap.org/way/612500140), [cafeteria](https://www.openstreetmap.org/way/516382450). Read 27 December 2026 | ODbL 1.0. Credit "© OpenStreetMap contributors" | Rough positions, grade C |
| S4 | [Wikipedia: East Delta University](https://en.wikipedia.org/wiki/East_Delta_University) | CC BY-SA 4.0 | Facts to be checked |
| S5 | [Entrance 01](https://commons.wikimedia.org/wiki/File:Entrance_of_the_East_Delta_University_01.jpg), by Kritzolina, 2017 | CC BY-SA 4.0 | Visual reference |
| S6 | [Entrance 02](https://commons.wikimedia.org/wiki/File:Entrance_of_the_East_Delta_University_02.jpg), by Kritzolina, 2017 | CC BY-SA 4.0 | Visual reference |
| S7 | [Entrance 03](https://commons.wikimedia.org/wiki/File:Entrance_of_the_East_Delta_University_03.jpg), by Kritzolina, 2017 | CC BY-SA 4.0 | Visual reference |
| S8 | [Library](https://commons.wikimedia.org/wiki/File:East_Delta_University,_library.jpg), by Kritzolina, 2017 | CC BY-SA 4.0 | Visual reference |

Rules for sources
- No source photograph is copied into the game or used as a texture. Surface textures come from our own photos or are made from scratch.
- Photos found on Facebook, Google Maps or the EDU website may be looked at, but not copied or traced without permission.
- The EDU name and logo need EDU's approval before anything is published.
- Add a row to this table before using any new source.

## 7. What is real in the prototype

Nothing in its layout. The gate, five-storey building, plaza, open-air theatre, garden, parking, fences and flat ground are all invented for testing. The only real things in it are the university's name and city on the signs. The use of red brick happens to match the real campus, but the brick itself is not a match. A notice at the prototype's gate says that it is conceptual.
