# EDU Open World

A walkable **historical reconstruction** of the East Delta University (EDU) campus in Khulshi, Chattogram, Bangladesh, made with Unreal Engine 5.9. It aims to show the campus as it looked in about December 2021. Built so far: the entrance and the first part of the field. The complete campus is the goal.

> **Not an official EDU project, and not a survey.** It does not show verified 2026 conditions. Sizes are estimated from photographs and video, and the overall scale may be wrong by about 7%. The separate 2017 entrance level is kept as a record and has [known shape errors](Docs/PHASE_5_PLAN.md#shape-errors-to-correct-first).

![The playing field and EDU letters](Docs/Screenshots/CampusZone1/2_stones_letters.jpg)

## Open it

1. Install [Git LFS](https://git-lfs.com), then clone. Without LFS the 3D files arrive as tiny text placeholders.
2. Open `MyProject.uproject` with Unreal Engine 5.9. The first start builds its caches and can take several minutes.
3. In the Content Browser open `EDU/Maps/L_EDU_Campus` and press **Play**.

**Controls:** W A S D to walk, mouse to look, Left Shift to sprint, Space to jump, Esc to stop.

## Levels

| Level | Content |
|---|---|
| `L_EDU_Campus` | Entrance as in December 2021, plus the first campus zone: field, guard house, EDU letters, garden, potted path, EDU sign |
| `L_EDU_RealEntrance` | The entrance alone, as in 2017 |
| `L_EDU_Blockout` | Grey plan of all 21 campus areas. Coloured areas have placeholder heights |
| `L_EDU_Prototype` | Fictional campus, used to test the controls |

## Documents

- [Entrance, December 2021: evidence, shape check, tests](Docs/ENTRANCE_2021.md)
- [Campus zone 1: what is modelled, evidence, tests](Docs/CAMPUS_ZONE_1_FIELD.md)
- [Phase 5 plan: what is missing and what comes next](Docs/PHASE_5_PLAN.md)
- [Campus masterplan](Docs/CAMPUS_MASTERPLAN.md)
- [Entrance in 2017](Docs/REAL_ENTRANCE_RECONSTRUCTION.md)
- [Product design](Docs/PRODUCT_DESIGN.md), [quality plan](Docs/QUALITY_PLAN.md) and [visual upgrade plan](Docs/VISUAL_UPGRADE_PLAN.md) (plans), [visual upgrade 2](Docs/VISUAL_UPGRADE_2_PLAN.md) (approved, only step A authorised)
- [Visual upgrade, stage 1](Docs/VISUAL_UPGRADE_1.md): entrance to playing field, before and after, measurements, known defects
- [Interior plan](Docs/INTERIOR_PLAN.md) (nothing built yet)
- [Video sources](Docs/EDU_VIDEO_REFERENCES.md)

## Licences and credits

- **Unreal Engine content.** `Content/Characters`, `Content/Input`, `Content/LevelPrototyping`, `Content/ThirdPerson` and the matching external actor folders come from Epic's Third Person template, some of it modified. The character, controller and game mode in `Content/EDU/Blueprints` build on it. **You may use this content only as Licensed Technology under the [Unreal Engine End User License Agreement](LICENSE-UnrealEngine.txt), included here.**
- EDU Open World uses Unreal® Engine. Unreal® is a trademark or registered trademark of Epic Games, Inc. in the United States of America and elsewhere. Unreal® Engine, Copyright 1998 – 2026, Epic Games, Inc. All rights reserved.
- **2017 photographs** by [Kritzolina](https://commons.wikimedia.org/wiki/File:Entrance_of_the_East_Delta_University_01.jpg), Wikimedia Commons, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). They appear, cropped and combined with renders, in the `compare_*`, `outline_*` and `before_after_*` images in `Docs/Screenshots/RealEntrance`. Those images are also CC BY-SA 4.0.
- **Videos** by Riaz Mohammed Films (2021) and Mohammod Mostafa (2022) were studied for positions and appearance. No footage is included.
- **Poly Haven** surfaces, sky and leaf picture, all [CC0](https://polyhaven.com/license), used in `Content/EDU/Slice01` (visual upgrade): `leafy_grass` (Charlotte Baglioni), `forrest_ground_03` and `concrete_moss` (Rob Tuytel), `asphalt_04` (Jenelle van Heerden, Sergej Majboroda), `concrete_floor_worn_001` (Dimitrios Savva, Rico Cilliers), `shrub_04` (Rico Cilliers, leaf picture only) and `kloofendal_overcast_puresky` (Greg Zaal). Details in [Docs/ASSET_DOWNLOADS.md](Docs/ASSET_DOWNLOADS.md).

- **Name sign lettering** drawn with Tiro Bangla by Tiro Typeworks, [SIL Open Font License 1.1](https://openfontlicense.org). The font file is not included.
- **Map facts** © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL.
- **Everything else** (project scripts, meshes, textures) is original work. No licence has been chosen for it yet, so please ask before reusing it.
- The name East Delta University belongs to the university, which has not reviewed or approved this project.
