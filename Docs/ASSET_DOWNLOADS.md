# Outside assets: download list

11 assets from Poly Haven, downloaded on 27 December 2026 for the [visual upgrade](VISUAL_UPGRADE_PLAN.md). **Seven are now used in Unreal** (see the last column). The original downloads are not in this repository; only the imported Unreal versions are.

- **Source:** Poly Haven's official interface. Every file came from `dl.polyhaven.org`.
- **Licence:** [CC0](https://polyhaven.com/license), stated on the page of every asset on that day. No credit is required; the authors are named anyway.
- **Check:** all 41 files match the size and MD5 checksum published by Poly Haven, and all pictures open correctly.
- **Size:** 119 MB. Less than the 145 MB planned, because one combined picture replaces two separate ones per surface.
- **Version:** Poly Haven gives no version numbers. Its publication date and file code identify the version instead. The full codes, addresses and checksums are in [ASSET_DOWNLOADS.json](ASSET_DOWNLOADS.json).

| Asset | Planned use | Size | Triangles | Published | File code | Authors | Used in Unreal |
|---|---|---|---|---|---|---|---|
| [kloofendal_overcast_puresky](https://polyhaven.com/a/kloofendal_overcast_puresky) | Default sky: thin layered cloud | 4K, 17.0 MB | – | 2023-07-28 | `f3d1fee9ab` | Greg Zaal | Sky of the visual slice |
| [kloofendal_38d_partly_cloudy_puresky](https://polyhaven.com/a/kloofendal_38d_partly_cloudy_puresky) | Sky to compare | 4K, 20.5 MB | – | 2022-11-07 | `6de64489e7` | Greg Zaal, Jarod Guest | Not used: hard sun, the 2021 video shows soft light |
| [concrete_floor_worn_001](https://polyhaven.com/a/concrete_floor_worn_001) | Forecourt, ledges | 2K, 2.7 MB | – | 2021-08-03 | `e3d93fd423` | Dimitrios Savva, Rico Cilliers | Forecourt, walkways, plaster, panels, stone |
| [asphalt_04](https://polyhaven.com/a/asphalt_04) | Road | 2K, 12.9 MB | – | 2023-11-16 | `26e1e0e364` | Jenelle van Heerden, Sergej Majboroda | Road |
| [concrete_moss](https://polyhaven.com/a/concrete_moss) | Moss | 2K, 8.6 MB | – | 2024-10-24 | `06e150cbaa` | Rob Tuytel | Roof edge, tree bark |
| [forrest_ground_03](https://polyhaven.com/a/forrest_ground_03) | Dry soil | 2K, 12.9 MB | – | 2018-12-14 | `c49b32586b` | Rob Tuytel | Bare earth of the field, plant beds |
| [leafy_grass](https://polyhaven.com/a/leafy_grass) | Field | 2K, 17.5 MB | – | 2023-05-27 | `90fd49a21d` | Charlotte Baglioni | Field, lawns, dark inside of bushes |
| [leaves_forest_ground](https://polyhaven.com/a/leaves_forest_ground) | Fallen leaves | 2K, 14.7 MB | – | 2022-06-23 | `97ad42596a` | Dario Barresi, Dimitrios Savva | Not used |
| [fern_02](https://polyhaven.com/a/fern_02) | Garden plants | 2K, 3.4 MB | 6,232 | 2022-05-27 | `36e2a53d7f` | Rob Tuytel, Rico Cilliers | Not used |
| [shrub_04](https://polyhaven.com/a/shrub_04) | Garden plants, leaf pictures | 2K, 4.4 MB | 27,327 | 2024-02-06 | `e2ec49df49` | Rico Cilliers | Leaf picture on all bushes, hedges and trees; its model is not used |
| [grass_bermuda_01](https://polyhaven.com/a/grass_bermuda_01) | Short grass | 2K, 4.8 MB | 941 | 2022-04-15 | `323cb789e5` | Rico Cilliers | Not used: own short grass made instead |

The triangle counts were read from the downloaded files, which can hold a simpler version than the one in Poly Haven's listing (47,813 for the shrub and 223,596 for the grass).

When an asset is first used, the README gets its credit line and the place of use.
