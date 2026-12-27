"""Unreal Editor (Python): bright layered cloud and soft daylight for L_EDU_Slice01.
    assets(); then light() or light(undo=True)
Sky picture: Poly Haven kloofendal_overcast_puresky (CC0). It is only a look: the real weather of the filming day is known from the videos, not the sky itself.
The horizon hills are haze and trees without buildings, because no building there is verified."""
import json
import math
import random
import unreal

T = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()) + "Tools/EDU_Slice01/"
S = {"__name__": "surf"}; exec(compile(open(T + "surfaces.py").read(), "surfaces.py", "exec"), S)
ROOT, LEVEL, PH, EAL, MEL, AT, C = (S[k] for k in ("ROOT", "LEVEL", "PH", "EAL", "MEL", "AT", "C"))
TAG, V = "S01_Sky", unreal.Vector
SUN_IN_PICTURE = 209.0                                                  # brightest direction of the picture in degrees, measured with the picture file
SUN = dict(pitch=-52, yaw=38)                                          # same direction as in Milestone 5, slightly higher
KEEP = T + "light_before.json"


def assets():
    t = unreal.AssetImportTask()
    for k, v in dict(filename=S["plain"](T + "textures/T_S01_Sky.exr", "T_S01_Sky"), destination_path=ROOT + "/Textures", destination_name="T_S01_Sky", automated=True, replace_existing=True, save=False).items(): t.set_editor_property(k, v)
    AT.import_asset_tasks([t]); tex = unreal.load_asset(ROOT + "/Textures/T_S01_Sky"); out = [tex.get_class().get_name()]
    tex.set_editor_property("srgb", False); tex.set_editor_property("compression_settings", unreal.TextureCompressionSettings.TC_HDR_COMPRESSED); tex.set_editor_property("mip_gen_settings", unreal.TextureMipGenSettings.TMGS_NO_MIPMAPS)
    tex.set_editor_property("address_y", unreal.TextureAddress.TA_CLAMP); EAL.save_loaded_asset(tex)
    m = S["Mat"]("M_S01_Sky"); m.m.set_editor_property("tangent_space_normal", True); m.m.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_UNLIT); m.m.set_editor_property("two_sided", True); m.m.set_editor_property("is_sky", True)
    cam = m.e("CameraPositionWS"); F1, F2, F3 = S["F1"], S["F2"], S["F3"]
    uv = m.code("float3 d=normalize(P-Cam); float a=(atan2(d.y,d.x)/6.2831853)+Turn; return float2(frac(a),acos(clamp(d.z,-.02,1))/3.14159265);", F2, P=m.P, Cam=cam, Turn=m.num("Turn", 0))
    x = m.e("TextureSampleParameter2D", -1100, parameter_name="Sky", texture=tex, sampler_type=unreal.MaterialSamplerType.SAMPLERTYPE_LINEAR_COLOR, mip_value_mode=unreal.TextureMipValueMode.TMVM_MIP_LEVEL)
    S["B"]["link"](uv, x, "UVs"); S["B"]["link"](m.e("Constant", r=0), x, "Level")
    col = m.code("float g=dot(D,float3(.3,.59,.11)); float3 c=lerp(g.xxx,D,Sat); c=Mid*pow(max(c/Mid,1e-4),Contrast)*Tint*Bright;\n"
                 "float3 d=normalize(P-Cam); return lerp(Haze*Bright*Mid,c,smoothstep(-.02,.34,d.z)*HazeKeep+1-HazeKeep);", F3,
                 D=x, P=m.P, Cam=cam, Sat=m.num("Saturation", 1.0), Mid=m.num("Middle", 1.0), Contrast=m.num("Contrast", 1.8), Tint=m.col("Tint", 1, 1, 1), Bright=m.num("Brightness", 2.5), Haze=m.col("Haze", 1.42, 1.50, 1.58), HazeKeep=m.num("HazeAmount", .85))
    m.done(EMISSIVE_COLOR=col); S["mi"]("Sky", "M_S01_Sky")
    m = S["Mat"]("M_S01_Horizon"); m.m.set_editor_property("tangent_space_normal", True); m.m.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_UNLIT); m.m.set_editor_property("two_sided", True)
    w = m.tex("Wear", m.code("float2 a=float2(atan2(P.y,P.x)*R/900,P.z/900); return P.z<-1850?P.xy/2300:a;", F2, P=m.P, R=m.num("Radius", 30000)), "Wear", "M")
    w2 = m.tex("Wear2", m.code("return float2(atan2(P.y,P.x)*R/5300+.37,P.z/7100+P.x*1e-5);", F2, P=m.P, R=m.num("Radius2", 30000)), "Wear", "M")
    m.done(EMISSIVE_COLOR=m.code("float3 g=Green*(.35+.9*W.b*W.r+.75*W2.r)*lerp(1,float3(1.25,1.12,.8),W2.b); return lerp(g,Haze,saturate(Far+saturate(1-(P.z+400)/3500)*.06));", F3, W=w, W2=w2, P=m.P, Green=m.col("Green", .085, .135, .07), Haze=m.col("Haze", 1.0, 1.12, 1.22), Far=m.num("Far", .1)))
    E = {"__name__": "entrance"}; exec(compile(open(T + "../EDU_RealEntrance/build_level.py").read(), "build_level.py", "exec"), E); EAL.save_loaded_asset(E["run_import"](T + "fbx/SM_S01_Horizon.fbx", ROOT + "/Meshes", "SM_S01_Horizon"))
    for n, _, _, _, far in HILLS: S["mi"](n, "M_S01_Horizon", Far=far)
    return out


HILLS = [("HillsNear", 2.6, 1.7, 0, .02), ("HillsMiddle", 4.6, 3.0, 130, .16), ("HillsFar", 9.0, 6.2, 250, .40)]          # name, radius and height scale, turn, haze


PROPS = {"SoftSun": ("light_component", dict(intensity=1.75, light_source_angle=7.0, temperature=6000.0, shadow_amount=.85)), "SkyLight": ("light_component", dict(intensity=.72, real_time_capture=True)),
         "Haze": ("component", dict(fog_density=.012, fog_height_falloff=.05, start_distance=4000.0, fog_max_opacity=.75))}


def light(undo=False, **mi):
    act = unreal.get_editor_subsystem(unreal.EditorActorSubsystem); w = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    if w.get_outermost().get_name() != LEVEL: raise RuntimeError("Open %s first" % LEVEL)
    alla = act.get_all_level_actors(); old = [a for a in alla if a.actor_has_tag(TAG)]
    if old: act.destroy_actors(old)
    by = {a.get_actor_label(): a for a in act.get_all_level_actors()}; out = {}
    import os
    if not os.path.exists(KEEP):                                         # what stood there before, for undo
        json.dump({n: {k: getattr(by[n], c).get_editor_property(k) for k in p} for n, (c, p) in PROPS.items()}, open(KEEP, "w"), indent=1)
    before = json.load(open(KEEP))
    for n, (c, p) in PROPS.items():
        for k, v in (before[n] if undo else p).items(): getattr(by[n], c).set_editor_property(k, v)
    by["SoftSun"].set_actor_rotation(unreal.Rotator(roll=0, pitch=-46 if undo else SUN["pitch"], yaw=SUN["yaw"]), False)
    for n in ("SkySun", "SkyAtmosphere"):                                # the picture replaces the calculated sky; two sky systems at once cost time for nothing
        a = by.get(n) or [q for q in alla if isinstance(q, unreal.SkyAtmosphere)][0]
        for c in a.get_components_by_class(unreal.SceneComponent): c.set_visibility(undo)
    if undo: return "undone"
    dome = act.spawn_actor_from_class(unreal.StaticMeshActor, V(0, 0, -400)); dome.set_actor_label("S01_SkyDome"); dome.set_folder_path("Lighting"); dome.set_editor_property("tags", [TAG])
    c = dome.static_mesh_component; c.set_mobility(unreal.ComponentMobility.MOVABLE); c.set_static_mesh(unreal.load_asset("/Engine/BasicShapes/Sphere")); dome.set_actor_scale3d(V(9000, 9000, 9000))
    c.set_material(0, unreal.load_asset(ROOT + "/Materials/MI_S01_Sky")); c.set_collision_profile_name("NoCollision")
    for k, v in dict(cast_shadow=False, visible_in_ray_tracing=False, affect_distance_field_lighting=False, affect_dynamic_indirect_lighting=False).items(): c.set_editor_property(k, v)
    for n, q, h, yaw, _ in HILLS:
        a = act.spawn_actor_from_class(unreal.StaticMeshActor, V(-2000, 0, -500), unreal.Rotator(0, 0, yaw)); a.set_actor_label("S01_" + n); a.set_folder_path("Lighting"); a.set_editor_property("tags", [TAG]); a.set_actor_scale3d(V(q, q, h))
        k = a.static_mesh_component; k.set_static_mesh(unreal.load_asset(ROOT + "/Meshes/SM_S01_Horizon")); k.set_material(0, unreal.load_asset(ROOT + "/Materials/MI_S01_" + n)); k.set_collision_profile_name("NoCollision")
        for p, x in dict(cast_shadow=False, visible_in_ray_tracing=False, affect_distance_field_lighting=False, affect_dynamic_indirect_lighting=False).items(): k.set_editor_property(p, x)
    # sun direction in the world: the light shines along yaw, so the bright spot stands opposite
    turn = (SUN_IN_PICTURE - (SUN["yaw"] + 180)) / 360.0; S["mi"]("Sky", "M_S01_Sky", Turn=turn % 1, **mi)
    return {"turn": turn % 1, "actors": len(act.get_all_level_actors())}
