"""Screenshots of L_EDU_RealEntrance in Play In Editor. await ns['photos'](call_tool, outdir) matches the three photo positions;
await ns['walks'](call_tool, outdir) takes player-eye views."""
import asyncio
import math
import unreal

APP = "EditorToolset.EditorAppToolset."


async def shoot(gw, path, size):
    unreal.SystemLibrary.execute_console_command(gw, 'HighResShot %s filename="%s"' % (size, path))
    await asyncio.sleep(3)


async def session(call_tool, fn):
    await call_tool(APP + "StartPIE", options={"playMode": "PlayMode_InViewPort", "warmupSeconds": 3})
    try:
        gw = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world()
        return await fn(gw, unreal.GameplayStatics.get_player_controller(gw, 0), unreal.GameplayStatics.get_player_pawn(gw, 0))
    finally:
        await call_tool(APP + "StopPIE")


async def photos(call_tool, out):
    async def go(gw, pc, pawn):
        pawn.set_actor_hidden_in_game(True)
        done = []
        for a in sorted(unreal.GameplayStatics.get_all_actors_of_class(gw, unreal.CameraActor), key=lambda a: a.get_actor_label()):
            if "PhotoCamera" in a.get_actor_label():
                pc.set_view_target_with_blend(a, 0)
                await asyncio.sleep(3)
                await shoot(gw, "%s/%s.png" % (out, a.get_actor_label()), "1500x1125")
                done.append(a.get_actor_label())
        return done
    return await session(call_tool, go)


async def walks(call_tool, out, views):
    """views: name -> (x, y, z photo units of feet, yaw, pitch)"""
    import_u = 145.0

    async def go(gw, pc, pawn):
        for n, (x, y, z, yaw, pitch) in views.items():
            pawn.set_actor_location(unreal.Vector(y * import_u, x * import_u, z * import_u + 95), False, True)
            pc.set_control_rotation(unreal.Rotator(roll=0, pitch=pitch, yaw=yaw))
            await asyncio.sleep(3)
            await shoot(gw, "%s/%s.png" % (out, n), "1600x900")
        return list(views)
    return await session(call_tool, go)


async def matching(call_tool, out, cams):
    """Views from the solved video camera positions. cams = contents of video_cameras.json"""
    async def go(gw, pc, pawn):
        pawn.set_actor_hidden_in_game(True)
        for a in unreal.GameplayStatics.get_all_actors_with_tag(gw, "PlaceName"):      # campus level only: name plates are not part of the campus
            a.set_actor_hidden_in_game(True)
        cam = [a for a in unreal.GameplayStatics.get_all_actors_of_class(gw, unreal.CameraActor) if "PhotoCamera" in a.get_actor_label()][0]  # Play copy: the level is not changed
        cam.camera_component.set_mobility(unreal.ComponentMobility.MOVABLE)
        for n, c in cams.items():
            (x, y, z), (_, u, f) = c["pos"], c["axes"]
            cam.set_actor_location_and_rotation(unreal.Vector(y * 145, x * 145, z * 145), unreal.MathLibrary.make_rot_from_xz(unreal.Vector(f[1], f[0], f[2]), unreal.Vector(u[1], u[0], u[2])), False, True)
            cam.camera_component.set_editor_property("field_of_view", c["hfov"])
            cam.camera_component.set_editor_property("aspect_ratio", 16 / 9)
            pc.set_view_target_with_blend(cam, 0)
            await asyncio.sleep(3)
            await shoot(gw, "%s/video_%s.png" % (out, n.replace(":", "-")), "1600x900")
        return list(cams)
    return await session(call_tool, go)
