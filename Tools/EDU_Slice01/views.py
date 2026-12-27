"""Fixed comparison views, taken in play with the game's own settings:  await ns['take'](call_tool, outdir[, names])
Three are the solved positions of the video camera, the others are what the player sees on the route."""
import json
import unreal

HERE = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()) + "Tools/"
C = {"__name__": "cap"}; exec(compile(open(HERE + "EDU_RealEntrance/capture.py").read(), "capture.py", "exec"), C)
CAMS = {k: v for f in ("EDU_RealCampus/field_cameras.json", "EDU_Entrance2021/cameras_2021.json") for k, v in json.load(open(HERE + f)).items()}
# name: (x, y north/west units of 1.45 m, eye height above the ground in cm, look-at x, y, z)
EYES = {"P1 forecourt": (4.5, -11.6, 165, -7.5, -4.5, .3), "P2 brick close": (-13.2, -7.75, 165, -14.6, -4.6, -1.2), "P3 field path": (5.6, -19.6, 165, 1.0, -34, -1.4),
        "P4 garden": (-6.5, -14.9, 165, -16.5, -23.5, -2.6), "P5 to the entrance": (-9.5, -25.0, 165, -8.0, -4.0, .2)}


async def take(call_tool, out, names=None):
    async def go(gw, pc, pawn):
        import asyncio
        GS, M = unreal.GameplayStatics, unreal.MathLibrary
        for a in GS.get_all_actors_with_tag(gw, "PlaceName"): a.set_actor_hidden_in_game(True)
        cam = [a for a in GS.get_all_actors_of_class(gw, unreal.CameraActor) if "PhotoCamera" in a.get_actor_label()][0]
        cc = cam.camera_component; cc.set_mobility(unreal.ComponentMobility.MOVABLE); cc.set_editor_property("aspect_ratio", 16 / 9)
        pawn.set_actor_hidden_in_game(True); pc.set_view_target_with_blend(cam, 0); done = []
        for n in names or ["V1 0:04", "V1 0:10", "V1 0:16"] + list(EYES):
            if n in EYES:
                x, y, h, tx, ty, tz = EYES[n]
                hit = unreal.SystemLibrary.line_trace_single(gw, unreal.Vector(y * 145, x * 145, 0), unreal.Vector(y * 145, x * 145, -900), unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, False, [], unreal.DrawDebugTrace.NONE, True)
                p = hit.to_tuple()[4] + unreal.Vector(0, 0, h)
                rot, fov = M.find_look_at_rotation(p, unreal.Vector(ty * 145, tx * 145, tz * 145)), 80
            else:
                c = CAMS[n]; (x, y, z), (_, u, f) = c["pos"], c["axes"]
                p, rot, fov = unreal.Vector(y * 145, x * 145, z * 145), M.make_rot_from_xz(unreal.Vector(f[1], f[0], f[2]), unreal.Vector(u[1], u[0], u[2])), c["hfov"]
            cam.set_actor_location_and_rotation(p, rot, False, True); cc.set_editor_property("field_of_view", fov)
            await asyncio.sleep(4)
            await C["shoot"](gw, "%s/%s.png" % (out, n.replace(":", "-").replace(" ", "_")), "1600x900")
            done.append(n)
        return done
    return await C["session"](call_tool, go)
