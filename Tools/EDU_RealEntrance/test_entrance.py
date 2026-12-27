"""Play test for L_EDU_RealEntrance. Runs inside the Unreal Editor:
    ns = {'__name__': 'real'}; exec(open(...).read(), ns); await ns['run'](call_tool, 'walk')
Parts: 'walk' (movement, stairs, collisions) and 'perf' (over five minutes standing, walking and sprinting; every frame timed). Presses real keys in Play In Editor.
Points are in photo units (see entrance_geometry.py); feet heights are compared in centimetres."""
import asyncio
import json
import math
import time

import unreal

APP, FEET = "EditorToolset.EditorAppToolset.", 90.0
HERE = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()) + "Tools/EDU_RealEntrance/"
U = json.load(open(HERE + "manifest.json"))["unit_cm"]

LEVEL = "/Game/EDU/Maps/L_EDU_RealEntrance"                              # ../EDU_RealCampus/test_campus.py reuses this file for its own level

ROUTES = {  # name: (points, feet height at the end, tolerance cm)
    "forecourt to entrance doors": ([(-6, -11), (-4.6, -5.5), (-5.6, -1.2), (-5.6, 1.4)], -2.6, 8),
    "lower stair up to the walkway": ([(5.0, -2.4), (6.7, -2.75), (8.0, -4.1), (9.6, -5.8), (10.9, -6.35)], -1.17, 8),
    "whole stepped walkway, uphill": ([(9.9, -6.2), (12.6, -6.3), (14.8, -6.25), (18.7, -6.0), (22.2, -5.8), (26.4, -5.65)], 1.68, 10),
    "whole stepped walkway, downhill": ([(26.4, -5.65), (22.2, -5.8), (18.7, -6.0), (14.8, -6.25), (10.9, -6.35), (10.0, -6.15)], -1.17, 10),
    "access road, uphill": ([(4, -10.5), (12, -10.5), (30, -10)], 1.73, 14),
    "ramp along the windows": ([(1.0, -2.6), (3.0, -2.2), (4.6, -1.7), (8.8, -.8)], -2.66, 10),
}
WALLS = {  # name: (start, target behind the obstacle, axis, sign, limit in photo units)
    "windows": ((5, -1.2), (5, 3), 1, 1, .1), "brick block": ((-2, -2), (-2, 3), 1, 1, .1), "wing wall": ((-5.5, -2.2), (-10, -2.2), 0, -1, -7.3),
    "free-standing wall": ((10.8, -3), (10.8, 2), 1, 1, -1.6), "kerb wall from road": ((14, -9), (14, -4), 1, 1, -7.3),
    "far kerb": ((14, -11), (14, -16), 1, -1, -12.8), "road top limit": ((34, -9.5), (40, -9.5), 0, 1, 36.6),
    "west limit": ((-20, -10), (-30, -10), 0, -1, -24.0), "south limit": ((-5, -12), (-5, -20), 1, -1, -14.7)}
AREA = None                                                            # x0, x1, y0, y1, step: ground is probed on this grid

STAND = {  # name: (standing point, point looked at)
    "forecourt, facing the canopy": ((-6, -11), (0, -5)), "under the canopy": ((-3, -4), (-5.6, 1)), "at the doors, looking out": ((-5.6, 1), (2, -8)),
    "lower stair landing": ((7.6, -3.8), (0, -5)), "top of the road, whole scene": ((30, -10), (0, -4))}
LAPS = [("sprint", [(-20, -11), (-6, -11), (-4.6, -5.5), (-5.4, -1.6)]), ("walk", ROUTES["lower stair up to the walkway"][0]), ("walk", ROUTES["whole stepped walkway, uphill"][0]),
        ("sprint", ROUTES["whole stepped walkway, downhill"][0]), ("sprint", [(32, -10), (12, -10.5), (2, -10), (-6, -9.5)]), ("walk", ROUTES["ramp along the windows"][0])]


def stats(dts):
    """Frame times in seconds -> summary. The 1% low is the average rate of the slowest 1% of frames."""
    d = sorted(dts, reverse=True)
    n = max(1, len(d) // 100)
    return {"frames": len(d), "seconds": round(sum(d), 1), "average_fps": round(len(d) / sum(d), 1), "median_fps": round(1 / d[len(d) // 2], 1),
            "low_1pct_fps": round(n / sum(d[:n]), 1), "slowest_ms": round(d[0] * 1000), "over_50ms": sum(x > .05 for x in d), "over_100ms": sum(x > .1 for x in d)}


async def run(call_tool, part="walk"):
    res, lows, path = [], [], []
    world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    assert world.get_path_name().startswith(LEVEL), "Open %s first" % LEVEL
    await call_tool(APP + "StartPIE", options={"playMode": "PlayMode_InViewPort", "warmupSeconds": 3})
    try:
        gw = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world()
        pc = unreal.GameplayStatics.get_player_controller(gw, 0)
        pawn = unreal.GameplayStatics.get_player_pawn(gw, 0)

        def at():
            p = pawn.get_actor_location()
            return [round(p.y / U, 2), round(p.x / U, 2), round((p.z - FEET) / U, 3)]

        def floor(x, y, top):
            hit = unreal.SystemLibrary.line_trace_single(gw, unreal.Vector(y * U, x * U, top * U), unreal.Vector(y * U, x * U, -900),
                                                         unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, False, [pawn], unreal.DrawDebugTrace.NONE, True)
            return hit.to_tuple()[4].z / U if hit else None

        def face(x, y):
            p = at()
            pc.set_control_rotation(unreal.Rotator(roll=0, pitch=-8, yaw=math.degrees(math.atan2(x - p[0], y - p[1]))))

        frames, label = [], [None]

        async def follow(pts, sprint=False, top=1.6, extra=0.6):
            """Teleport to the first point, then hold W and steer through the rest. Returns (end, mean fps, worst 0.5 s fps, top speed)."""
            z = floor(*pts[0], top)
            pawn.set_actor_location(unreal.Vector(pts[0][1] * U, pts[0][0] * U, z * U + FEET + 5), False, True)
            face(*pts[1])
            await asyncio.sleep(0.8)
            v = 700 if sprint else 350
            secs = sum(math.dist(a, b) for a, b in zip(pts, pts[1:])) * U / v * 1.12 + extra
            keys = ["W"] + (["LeftShift"] if sprint else [])
            t = asyncio.ensure_future(call_tool("InputToolset.InputToolset.ApplyInput", request={
                "entries": [{"key": {"keyName": k}, "value": {"x": 1, "y": 0, "z": 0}} for k in keys], "durationSeconds": secs}))
            label[0] = "sprint" if sprint else "walk"
            i, fast, marks = 1, 0, [(unreal.SystemLibrary.get_frame_count(), asyncio.get_event_loop().time())]
            done = None
            while not t.done():
                p = at()
                lows.append(p[2])
                path.append(p[:2])
                vel = pawn.get_velocity()
                fast = max(fast, math.hypot(vel.x, vel.y))
                if i < len(pts):
                    if math.dist(p[:2], pts[i]) < .3:
                        i += 1
                        if i == len(pts):
                            done = p
                    else:
                        face(*pts[i])
                now = asyncio.get_event_loop().time()
                if now - marks[-1][1] >= .5:
                    marks.append((unreal.SystemLibrary.get_frame_count(), now))
                await asyncio.sleep(0)
            label[0] = None
            f = [(b[0] - a[0]) / (b[1] - a[1]) for a, b in zip(marks, marks[1:])]
            mean = (marks[-1][0] - marks[0][0]) / max(.01, marks[-1][1] - marks[0][1])
            return done or at(), bool(done), round(mean, 1), round(min(f or [0]), 1), round(fast)

        def check(name, ok, info):
            res.append({"test": name, "pass": bool(ok), "info": info})

        if part == "walk":
            p = at()
            check("spawn on forecourt", math.dist(p[:2], (-6, -11.2)) < .5 and abs(p[2] - floor(p[0], p[1], 0)) < .05,
                  [p, pawn.get_class().get_name(), pc.get_class().get_name()])
            for n, (pts, z, tol) in ROUTES.items():
                e, ok, fps, low, v = await follow(pts, top=-.6 if "doors" in n or "windows" in n else 2.3)
                check(n, ok and abs(e[2] - z) * U <= tol, {"reached": e, "arrived": ok, "expected_z": z, "speed": v, "fps": fps, "lowest_fps": low})
            if AREA:
                x0, x1, y0, y1, d = AREA
                pts = [(x0 + i * d, y0 + j * d) for i in range(int((x1 - x0) / d) + 1) for j in range(int((y1 - y0) / d) + 1)]
                holes = [[round(x, 1), round(y, 1)] for x, y in pts if floor(x, y, 3.6) is None]             # starts above the highest ground
                check("no holes in the ground", not holes, {"points": len(pts), "holes": holes[:12], "count": len(holes)})
            for n, (a, b, ax, sgn, lim) in WALLS.items():
                e, _, _, _, _ = await follow([a, b], sprint=True, top=2.3 if a[0] > 8 else -.6)
                p = at()
                check("blocked by " + n, (lim - p[ax]) * sgn > 0, {"end": p, "limit": lim})
            path.clear()
            await follow([(.1, -7), (.1, -3)], sprint=True, top=-1)
            near = min(math.dist(q, (.16, -4.77)) for q in path)
            check("column is solid (character slides around it)", near > .5, {"closest_to_axis": round(near, 2), "column_radius": .34})
            pawn.set_actor_location(unreal.Vector(-11 * U, -6 * U, floor(-6, -11, -.6) * U + FEET + 5), False, True)
            await asyncio.sleep(1)
            z0, up = pawn.get_actor_location().z, 0
            t = asyncio.ensure_future(call_tool("InputToolset.InputToolset.ApplyInput", request={"entries": [{"key": {"keyName": "SpaceBar"}, "value": {"x": 1, "y": 0, "z": 0}}], "durationSeconds": .4}))
            end = asyncio.get_event_loop().time() + 2.5
            while asyncio.get_event_loop().time() < end or not t.done():
                up = max(up, pawn.get_actor_location().z - z0)
                await asyncio.sleep(0)
            check("jump and land", up > 60 and abs(pawn.get_actor_location().z - z0) < 8, {"height_cm": round(up), "camera_follows": round((pc.player_camera_manager.get_camera_location() - pawn.get_actor_location()).length())})
            check("never fell through the ground", min(lows) > -3.4, min(lows))
        else:
            last = [time.perf_counter()]

            def frame(_):                                                  # own clock: the engine's frame time stops at 125 ms
                now = time.perf_counter()
                frames.append((label[0], now - last[0]))
                last[0] = now
            tick = unreal.register_slate_post_tick_callback(frame)
            try:
                for n, (a, b) in STAND.items():
                    pawn.set_actor_location(unreal.Vector(a[1] * U, a[0] * U, floor(*a, 2.3 if a[0] > 8 else -.6) * U + FEET + 5), False, True)
                    face(*b)
                    await asyncio.sleep(2)
                    label[0] = n
                    await asyncio.sleep(12)
                    label[0] = None
                t0, lap, missed = asyncio.get_event_loop().time(), 0, []
                while asyncio.get_event_loop().time() - t0 < 260:
                    kind, pts = LAPS[lap % len(LAPS)]
                    e, ok, _, _, v = await follow(pts, kind == "sprint", top=2.3 if pts[0][0] > 8 else -.6)
                    missed += [] if ok else [[lap % len(LAPS), e]]
                    lap += 1
            finally:
                unreal.unregister_slate_post_tick_callback(tick)
            for n in list(STAND) + ["walk", "sprint"]:
                d = [t for k, t in frames if k == n]
                check(n, stats(d)["average_fps"] >= 30, stats(d))
            check("all timed frames together", True, stats([t for k, t in frames if k]))
            check("every route finished", not missed, {"routes": lap, "missed": missed, "whole_session_seconds": round(sum(t for _, t in frames), 1)})
    finally:
        await call_tool(APP + "StopPIE")
    return {"passed": sum(r["pass"] for r in res), "total": len(res), "results": res}
