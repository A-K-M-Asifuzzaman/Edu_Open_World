"""Play test for L_EDU_Prototype. Runs inside the Unreal Editor (Python tool, not system python):
    ns = {'__name__': 'edu'}; exec(open(...).read(), ns); await ns['run'](call_tool)
Starts Play In Editor, presses real keys, checks where the character ends up, and stops PIE again."""
import asyncio
import math

import unreal

APP = "EditorToolset.EditorAppToolset."
FEET = 90.0  # capsule half height


async def run(call_tool):
    res = []
    lows = []

    def check(name, ok, info):
        res.append({"test": name, "pass": bool(ok), "info": info})

    world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    assert world.get_path_name().startswith("/Game/EDU/Maps/L_EDU_Prototype"), "Open L_EDU_Prototype first"
    await call_tool(APP + "StartPIE", options={"playMode": "PlayMode_InViewPort", "warmupSeconds": 3})
    try:
        gw = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world()
        pc = unreal.GameplayStatics.get_player_controller(gw, 0)
        pawn = unreal.GameplayStatics.get_player_pawn(gw, 0)

        def loc():
            p = pawn.get_actor_location()
            return [round(p.x), round(p.y), round(p.z - FEET)]

        def speed():
            v = pawn.get_velocity()
            return math.hypot(v.x, v.y)

        async def hold(keys, secs):
            """Hold keys; return (input result, peak ground speed, peak feet height)."""
            t = asyncio.ensure_future(call_tool("InputToolset.InputToolset.ApplyInput", request={
                "entries": [{"key": {"keyName": k}, "value": {"x": v, "y": 0, "z": 0}} for k, v in keys.items()],
                "durationSeconds": secs}))
            top = high = -1e9
            while not t.done():
                top, high = max(top, speed()), max(high, loc()[2])
                lows.append(loc()[2])
                await asyncio.sleep(0.02)
            return t.result(), top, high

        async def goto(x, y, feet, yaw):
            pawn.set_actor_location(unreal.Vector(x, y, feet + FEET + 5), False, True)
            pc.set_control_rotation(unreal.Rotator(roll=0, pitch=-10, yaw=yaw))
            await asyncio.sleep(0.7)

        check("spawn at gate", abs(loc()[0] + 420) < 60 and abs(loc()[1]) < 60 and -5 < loc()[2] < 10,
              [loc(), pawn.get_class().get_name(), pc.get_class().get_name()])

        # WASD: with the camera facing +X, W=+X, S=-X, D=+Y, A=-Y
        for k, axis, sgn in (("W", 0, 1), ("S", 0, -1), ("D", 1, 1), ("A", 1, -1)):
            await goto(4600, 0, 15, 0) if k in "AD" else await goto(1500, 0, 3, 0)
            a = loc()
            _, top, _ = await hold({k: 1}, 1.5)
            b = loc()
            check("walk " + k, (b[axis] - a[axis]) * sgn > 350 and abs(b[1 - axis] - a[1 - axis]) < 40 and 330 < top < 370,
                  {"from": a, "to": b, "speed": round(top)})

        await goto(1500, 0, 3, 0)
        _, top, _ = await hold({"LeftShift": 1, "W": 1}, 2)
        check("sprint with Shift", 670 < top < 730, round(top))
        await asyncio.sleep(0.6)
        _, top, _ = await hold({"W": 1}, 1)
        check("walk speed restored", 330 < top < 370, round(top))

        for key, field in (("MouseX", "yaw"), ("MouseY", "pitch")):
            a = getattr(pc.get_control_rotation(), field)
            r, _, _ = await hold({key: 60}, 0.4)
            b = getattr(pc.get_control_rotation(), field)
            check("mouse look " + field, abs((b - a + 180) % 360 - 180) > 3, [round(a, 1), round(b, 1), str(r)[:300]])

        await goto(1500, 0, 3, 0)
        _, _, high = await hold({"SpaceBar": 1}, 0.8)
        await asyncio.sleep(0.8)
        check("jump and land", high > 60 and loc()[2] < 10, {"peak_cm": high, "after": loc()})

        # name, start (x, y, feet), yaw, seconds, wanted (axis, min, max), wanted feet height
        for name, s, yaw, secs, (ax, lo, hi), z in (
                ("entrance stairs", (6700, 0, 15), 0, 4, (0, 7300, 8300), 90),
                ("step-free ramp", (7580, -1850, 15), 90, 4, (1, -800, 0), 90),
                ("theatre tier steps", (6100, 3300, 15), 90, 3, (1, 3800, 3900), 195),
                ("stage steps", (4350, 2675, 15), 0, 2, (0, 4750, 5300), 60),
                ("kerb onto sidewalk", (1500, 200, 3), 90, 1, (1, 420, 700), 15),
                ("drive onto plaza", (3500, 0, 3), 0, 2.5, (0, 4000, 4900), 15)):
            await goto(*s, yaw)
            await hold({"W": 1}, secs)
            p = loc()
            check(name, lo <= p[ax] <= hi and abs(p[2] - z) <= 6, p)

        # Boundaries: sprint and jump straight at them
        for name, s, yaw, ax, sgn, lim in (
                ("right wall", (3000, 4500, 0), 90, 1, 1, 4840), ("left wall", (4450, -4200, 0), -90, 1, -1, -4840),
                ("rear wall", (11700, 250, 0), 0, 0, 1, 12020), ("front fence", (300, 2200, 0), 180, 0, -1, -30),
                ("road west limit", (-1300, 0, 3), 180, 0, -1, -1700), ("road north limit", (-1000, 4700, 3), 90, 1, 1, 5050),
                ("road south limit", (-1000, -4700, 3), -90, 1, -1, -5050), ("building wall", (8100, -900, 90), 0, 0, 1, 8260)):
            await goto(*s, yaw)
            a = loc()
            await hold({"LeftShift": 1, "W": 1}, 1.5)
            await hold({"LeftShift": 1, "W": 1, "SpaceBar": 1}, 0.6)
            p = loc()
            check("blocked by " + name, (lim - p[ax]) * sgn > 0 and p[2] > -10, {"from": a, "to": p, "limit": lim})

        # One continuous sprint from the gate to the plaza
        await goto(-420, 0, 3, 0)
        await hold({"LeftShift": 1, "W": 1}, 7)
        p = loc()
        check("continuous run gate to plaza", 4000 < p[0] < 4900 and abs(p[2] - 15) < 6, p)
        check("never fell through the ground", min(lows) > -10, min(lows))
    finally:
        await call_tool(APP + "StopPIE")
    return {"passed": sum(r["pass"] for r in res), "total": len(res), "results": res}
