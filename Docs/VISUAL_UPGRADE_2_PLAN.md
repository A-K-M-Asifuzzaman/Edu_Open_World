# Visual upgrade 2: plan

27 December 2026. **Overall plan approved by the owner. Only step A is authorised so far; steps B to E need a separate go-ahead.** It follows [visual upgrade 1](VISUAL_UPGRADE_1.md), which received a conditional pass.

Same place as before: the walk from the entrance to the playing field, in `L_EDU_Slice01`. The reference date stays December 2021. Milestones 6 to 10 do not change.

## 1. The result in one page

| Step | What the player will notice | Your priority |
|---|---|---|
| **A. Foundation** | The game opens in the right place with a double-click. The editor uses less memory | Technical review |
| **B. Landscape** | An open, feathery garden tree. A darker, browner field. No visible edge where the field ends. EDU letters that can be read | 1 to 4 |
| **C. Student** | A student in everyday clothes instead of the grey figure | 5 |
| **D. Surfaces and props** | Finished terrace tiles, stepping stones, railings, windows, shutters, signs and pots | 6 |
| **E. Movement and sound** | Leaves that move slightly, birds, light wind, footsteps | 7 |

Each step is built, measured and committed separately, and can be undone. **Review stops: after A, after B, and at the end.**

**Not included:** crowds, vehicles, changing weather, paid assets, new buildings, interiors, multiplayer, AI.

## 2. Step A: foundation

| Task | Finding | Work | Pass |
|---|---|---|---|
| **Start level** | `GameDefaultMap` in `Config/DefaultEngine.ini` still names Unreal's template level. Tested: with only this setting overridden at launch, the unchanged game opens in the EDU level | Change that one line. The template level itself stays. The editor's own start level can stay too | A newly packaged game opens in the EDU level by double-click, three times out of three. Only then is the starter file retired |
| **Editor memory** | 12.1 GB in play from a fresh start, limit 12 GB, with a macOS warning. Most of it is graphics memory. The packaged game needs only 6 GB | Test one setting at a time: smaller play window, limits for texture and shadow memory, ray tracing data that the project does not use | Below 11.5 GB in play and no warning, in two fresh starts. If that is not possible, the report says so |

## 3. Step B: landscape

### Garden tree

| | |
|---|---|
| **Evidence** | Video 1 at 0:16: a wide, low crown in flat layers. Branches, ground and forecourt can be seen through it |
| **Now** | A dense ball with a dark solid inside |
| **Work** | New tree in Blender with visible main branches, separate flat leaf groups and no solid inside. Feathery leaf shape. Position and trunk collision stay |
| **Pass** | In the 0:16 view, the outline and the share of gaps in the crown are close to the video. Both are measured on the two pictures |
| **Uncertain** | Species, exact height, and the side that the video does not show |

### Field colour

Colour of the field compared with the forecourt next to it, in the 0:16 view. Comparing two neighbouring surfaces removes most of the film's colour grading.

| | Red | Green | Blue |
|---|---|---|---|
| Video | 0.80 | 0.52 | 0.30 |
| Now | 0.91 | 0.75 | 0.38 |

**Work:** mainly less green, slightly darker, greener towards the edges and more worn through the middle, as seen at 0:13 and 0:37.
**Pass:** each value within 15% of the video in this view, and a second check at 0:13. Two views cannot prove the true colour; they only show agreement with this film.

### Edges of the field

| | |
|---|---|
| **Now** | The field and the plain ground behind it are two different surfaces that meet in a straight line. The plain ground is not based on evidence (grade D) |
| **Work** | First read the real edges from both videos and write down what is seen. Then blend the two surfaces, and close the view with planting where the videos show planting |
| **Rule** | Where nothing is known, only neutral trees and bushes are used, marked as an assumption. No invented walls, gates or buildings |
| **Pass** | No straight colour edge from ten checked points on the route |

### EDU letters on the sign

| | |
|---|---|
| **Evidence** | Video 1 at 0:28: bright, brushed metal letters on a dark block |
| **Finding** | A rough reading of that picture puts size and position within about 5% of the model. The problem is mainly the dull grey metal in front of grey-green hills |
| **Work** | Check size and position properly first. Then brushed metal that reflects the sky, lighter edges, and darker trees behind the sign as at 0:28 |
| **Pass** | Readable from the forecourt at normal game size. No glow and no outline, because the real sign shows none |

## 4. Step C: the student

| | |
|---|---|
| **Body** | MPFB / MakeHuman core parts, CC0. This route is already allowed by the [asset policy](VISUAL_UPGRADE_PLAN.md) |
| **Clothes** | Made for this project: plain shirt, trousers, shoes, small backpack. No EDU logo, because there is no permission |
| **Face** | Fictional. Nobody from the videos |
| **Movement** | Unreal's existing walking set, adjusted to the new body. Walking speed is chosen by your feel |
| **Not used** | MetaHuman, because publishing its files in a public project is still unclear. Paid characters |
| **Pass** | All 40 campus checks. No clothes cutting through the body while walking, sprinting or jumping. Feet slide less than 3 cm per step |
| **If it looks wrong** | The grey figure stays until a better one is ready |

This is the riskiest step. Believable clothing is hard to make, so a still picture of the student is shown to you before it goes into the game.

## 5. Step D: surfaces and props

| Item | Work |
|---|---|
| Terrace tiles | Square pale tiles as seen from above at 0:34 |
| Stepping stones | Rough concrete, uneven edges, grass growing over the rims |
| Railings | Correct thickness, metal posts, brown handrail |
| Windows | Clean frames, reflection, blinds. The rooms behind stay dark and are marked as not modelled |
| Shutters, pots, tanks, pole | Better materials, small wear marks |
| Name sign | Cleaner lettering. The crest stays out until EDU gives permission |
| Walls and steps | Slightly rounded edges, left over from upgrade 1. Outer shape unchanged, proven by the shape check |

## 6. Step E: movement and sound

| Item | Work | Limit |
|---|---|---|
| Leaves | Slight sway on nearby trees, hedges and palms | Switched off if it costs more than 0.5 ms |
| Sky | Stays still for now | – |
| Sound | Quiet birds, light wind, footsteps for grass, concrete and tiles. Volume control and mute | CC0 or own recordings only |

Sounds are not chosen yet. A list with sources and licences comes to you before any download.

## 7. Limits

Packaged game, same walk, three runs, as in upgrade 1.

| | Upgrade 1 | Limit for upgrade 2 |
|---|---|---|
| Average | 51 FPS | 45 or more |
| Slowest 1% | 42 FPS | 35 or more, in every run |
| Frames over 50 ms after the start | 0 | 0 |
| Game memory | 6.0 GB | 6.5 GB |
| Editor memory in play | 12.1 GB | 12 GB, aim 11.5 GB |

These are stricter than the project's 30 FPS, because students and campus life still have to fit in later. The new tree may save time, since the plants are the most expensive part now. That is a hope until measured. **If a limit is missed:** leaf sway goes first, then grass distance, then plant detail.

## 8. Better than the reference game: how to find out

The goal is a better student experience than the reference game. Pictures cannot show that. After step E:

1. Record five minutes of real play, without cuts.
2. At least five people play both, on similar computers, and score the same questions: finding the way, recognising the place, comfort of movement, smoothness, and wish to go on.
3. At least three of them know the EDU campus.

Until that is done, no claim is made. This test needs your help to find the people.

## 9. Order and approvals

| Order | Step | Needs from you |
|---|---|---|
| 1 | A. Foundation, then **stop for review** | Approved |
| 2 | B. Landscape, then **stop for review** | Included in the plan |
| 3 | C. Student | Approval to download the free MPFB add-on for Blender, and your view on the look of the student |
| 4 | D. Surfaces and props | Possibly one or two more CC0 surfaces, listed first |
| 5 | E. Movement and sound, then **stop for review** | Approval of the sound list |

**Recommended first step:** A. It is small, fixes the start level for good, and makes room in memory before anything is added.
