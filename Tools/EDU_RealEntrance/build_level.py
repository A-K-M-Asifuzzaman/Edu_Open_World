"""Imports the Blender pieces and lays out L_EDU_RealEntrance. Runs inside the Unreal Editor (Python).
import_assets() then build(). Re-running replaces only actors tagged EDU_RealEntrance.
Unreal X = into the building, Y = along the window wall (uphill), Z = up. 1 unit = 1 cm."""
import json
import math
import unreal

ROOT = "/Game/EDU/RealEntrance"
LEVEL = "/Game/EDU/Maps/L_EDU_RealEntrance"
TAG = "EDU_RealEntrance"
HERE = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()) + "Tools/EDU_RealEntrance/"
EAL, MEL = unreal.EditorAssetLibrary, unreal.MaterialEditingLibrary
AT = unreal.AssetToolsHelpers.get_asset_tools()
V, R = unreal.Vector, unreal.Rotator
DATA = json.load(open(HERE + "manifest.json"))
U = DATA["unit_cm"]
GRADE = {"B": "Evidence_B_FromPhotos", "C": "Evidence_C_Estimated", "D": "Evidence_D_NotVisible"}


def material(name, tex=None, color=(1, 1, 1), diffuse=None, two_sided=False, **scalars):
    path = ROOT + "/Materials/MI_REAL_" + name
    mi = unreal.load_asset(path) if EAL.does_asset_exist(path) else AT.create_asset(
        "MI_REAL_" + name, ROOT + "/Materials", unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
    MEL.set_material_instance_parent(mi, unreal.load_asset("/Game/EDU/Materials/" + ("M_EDU_WorldTile" if tex else "M_EDU_Solid")))
    if tex:
        MEL.set_material_instance_texture_parameter_value(mi, "Diffuse", unreal.load_asset(diffuse or "/Game/EDU/Textures/T_EDU_%s_D" % tex))
        MEL.set_material_instance_texture_parameter_value(mi, "NormalMap", unreal.load_asset("/Game/EDU/Textures/T_EDU_%s_N" % tex))
    MEL.set_material_instance_vector_parameter_value(mi, "Tint" if tex else "Color", unreal.LinearColor(*color, 1))
    for k, v in scalars.items():
        MEL.set_material_instance_scalar_parameter_value(mi, k, v)
    if two_sided:
        o = mi.get_editor_property("base_property_overrides")
        o.set_editor_property("override_two_sided", True)
        o.set_editor_property("two_sided", True)
        mi.set_editor_property("base_property_overrides", o)
    MEL.update_material_instance(mi)
    EAL.save_loaded_asset(mi)
    return mi


def materials():
    b = ROOT + "/Textures/T_REAL_Brick_D"
    if not EAL.does_asset_exist(b):
        run_import(HERE + "textures/T_REAL_Brick_D.png", ROOT + "/Textures", "T_REAL_Brick_D")
    brick = material("Brick", "Brick", (.86, .92, .88), b, TileSize=94, Roughness=.88, NormalStrength=1.2)
    return dict(
        brick=brick, brickplain=brick,
        white=material("PaintedPanel", None, (.76, .765, .75), Roughness=.5),
        white2=material("PaintedSoffit", None, (.70, .71, .68), Roughness=.55),
        kerb=material("PaintedKerb", "Concrete", (.60, .60, .585), TileSize=420, Roughness=.75, NormalStrength=.2, MacroVariation=.08),
        joint=material("PanelJoint", None, (.25, .245, .23), Roughness=.8),
        roofpanel=material("TranslucentRoof", None, (.62, .70, .70), Roughness=.35, Glow=.3),
        black=material("BlackFrame", None, (.012, .013, .015), Roughness=.45),
        granite=material("BlackStone", "Concrete", (.055, .055, .06), TileSize=200, Roughness=.5, NormalStrength=.5),
        glass=material("DarkGlass", None, (.012, .02, .023), Roughness=.05, Specular=1.0),
        blind=material("BlindBehindGlass", None, (.33, .45, .43), Roughness=.12, Specular=.9),
        steel=material("GreySteel", None, (.27, .30, .32), Roughness=.45, Metallic=.3),
        timber=material("HandrailTimber", None, (.20, .075, .035), Roughness=.5),
        concrete=material("Concrete", "Concrete", (.40, .39, .36), TileSize=260, Roughness=.88, MacroVariation=.12),
        forecourt=material("ForecourtConcrete", "Concrete", (.47, .415, .37), TileSize=420, Roughness=.9, MacroVariation=.14),
        asphalt=material("RoadSurface", "Asphalt", (1.75, 1.68, 1.6), TileSize=300, Roughness=.95, NormalStrength=.3, MacroVariation=.1),
        redline=material("RedPaint", None, (.30, .11, .105), Roughness=.9),
        grass=material("Grass", "Grass", (.55, .62, .42), TileSize=230, Roughness=.95, MacroVariation=.14),
        leaf=material("Shrub", "Grass", (.34, .42, .28), TileSize=90, Roughness=.9, NormalStrength=2.0, MacroVariation=.15),
        leaf2=material("BananaLeaf", None, (.10, .22, .03), two_sided=True, Roughness=.5, Glow=0),
        paver=material("EntrancePaving", "Paver", (.36, .33, .31), TileSize=120, Roughness=.7),
        deck=material("TimberDeck", None, (.23, .15, .10), Roughness=.8),
        tread=material("WalkwayPaving", "Concrete", (.62, .55, .46), TileSize=300, Roughness=.85),
        lamp=material("LampGlass", None, (.8, .72, .5), Roughness=.4))


def run_import(file, folder, name):
    t = unreal.AssetImportTask()
    for k, v in dict(filename=file, destination_path=folder, destination_name=name, automated=True, replace_existing=True, save=False).items():
        t.set_editor_property(k, v)
    if file.endswith(".fbx"):
        o = unreal.FbxImportUI()
        for k, v in dict(import_mesh=True, import_as_skeletal=False, import_materials=False, import_textures=False, import_animations=False).items():
            o.set_editor_property(k, v)
        d = o.static_mesh_import_data
        for k, v in dict(combine_meshes=True, auto_generate_collision=False, generate_lightmap_u_vs=False,
                         normal_import_method=unreal.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS).items():
            d.set_editor_property(k, v)
        t.set_editor_property("options", o)
    AT.import_asset_tasks([t])
    a = unreal.load_asset(folder + "/" + name)
    if not a:
        raise RuntimeError("import failed: " + file)
    return a


def assign(m, p, M):
    for i, s in enumerate(m.static_materials):
        k = str(s.material_slot_name).split(".")[0]
        m.set_material(i, M["kerb" if k == "white" and p["folder"] in ("Walkway", "Planters") else k])


def reassign_materials():
    """Re-applies materials to already imported meshes."""
    M = materials()
    for p in DATA["pieces"]:
        m = unreal.load_asset(ROOT + "/Meshes/SM_REAL_" + p["name"])
        assign(m, p, M)
        EAL.save_loaded_asset(m, False)


def import_assets(first=0, last=999):
    M, out = materials(), {}
    for p in DATA["pieces"][first:last]:
        m = run_import(HERE + "fbx/%s.fbx" % p["name"], ROOT + "/Meshes", "SM_REAL_" + p["name"])
        assign(m, p, M)
        m.get_editor_property("body_setup").set_editor_property("collision_trace_flag", unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE)
        EAL.save_loaded_asset(m, False)
        e = m.get_bounding_box()
        out[p["name"]] = [round(e.max.x - e.min.x), round(e.max.y - e.min.y), round(e.max.z - e.min.z)]
    return out


def pos(x, y, z):
    """Photo units to Unreal centimetres."""
    return V(y * U, x * U, z * U)


def build(solve_file=None):
    AS = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    if world.get_outermost().get_name() != LEVEL:
        raise RuntimeError("Open %s first; refusing to touch %s" % (LEVEL, world.get_outermost().get_name()))
    old = [a for a in AS.get_all_level_actors() if a.actor_has_tag(TAG)]
    if old:
        AS.destroy_actors(old)
    n = [0]

    def add(cls, loc, rot=None, label="", folder="", tags=()):
        a = AS.spawn_actor_from_class(cls, loc, rot or R(roll=0, pitch=0, yaw=0))
        a.set_actor_label(label)
        a.set_folder_path("RealEntrance/" + folder)
        a.set_editor_property("tags", [TAG] + list(tags))
        n[0] += 1
        return a

    for p in DATA["pieces"]:
        a = add(unreal.StaticMeshActor, V(*p["location_cm"]), None, p["name"], p["folder"], [GRADE[p["grade"]], p["note"]])
        a.static_mesh_component.set_static_mesh(unreal.load_asset(ROOT + "/Meshes/SM_REAL_" + p["name"]))

    # Context trees beyond the site: reused prototype meshes, not surveyed (grade D)
    for i, (x, y, k, s) in enumerate(((-31, -4, "Shade", 1.5), (-35, -9, "Shade", 1.7), (-29, 5, "Tall", 1.5), (-38, 1, "Shade", 1.8), (-33, -17, "Shade", 1.4),
                                      (-40, -13, "Tall", 1.7), (-20, 13, "Shade", 1.5), (27, 9, "Tall", .9), (5, -30, "Shade", 1.4), (-8, -33, "Shade", 1.6))):
        a = add(unreal.StaticMeshActor, pos(x, y, -3.1 if x < 8 else 1.2), R(roll=0, pitch=0, yaw=i * 67), "ContextTree_%d" % i, "Context", [GRADE["D"]])
        a.static_mesh_component.set_static_mesh(unreal.load_asset("/Game/EDU/Meshes/SM_EDU_Tree_" + k))
        a.set_actor_scale3d(V(s, s, s))
        for j, slot in enumerate(a.static_mesh_component.static_mesh.static_materials):   # plain green: no flowering trees in the photos
            if "ark" not in slot.material_interface.get_name().replace("Dark", ""):
                a.static_mesh_component.set_material(j, unreal.load_asset(ROOT + "/Materials/MI_REAL_Shrub"))

    # Invisible limits so nobody can walk off the modelled area
    cube = unreal.load_asset("/Engine/BasicShapes/Cube")
    for i, (x0, x1, y0, y1) in enumerate(((-24, -23.8, -15, 3), (-24, 37, -14.6, -14.4), (27.05, 27.25, -7.3, -4.9), (36.5, 36.7, -15, 0), (-24, -19.2, 3, 3.2),
                                          (12.1, 36.7, -1.65, -1.5), (26.9, 36.7, -6.45, -6.3), (8.4, 36.7, -12.95, -12.75))):
        a = add(unreal.StaticMeshActor, pos((x0 + x1) / 2, (y0 + y1) / 2, 0), None, "InvisibleLimit_%d" % i, "Gameplay")
        a.static_mesh_component.set_static_mesh(cube)
        a.set_actor_scale3d(V((y1 - y0) * U / 100, (x1 - x0) * U / 100, 18))
        a.static_mesh_component.set_editor_property("cast_shadow", False)
        a.static_mesh_component.set_visibility(False)
        a.set_actor_hidden_in_game(True)

    # Hazy November dusk: weak low sun behind the building and mostly soft sky light, as in the photographs
    # "SkySun" only colours the sky (it is on a lighting channel no mesh uses); "SoftSun" gives the faint direct light.
    sky_only = unreal.LightingChannels()
    sky_only.set_editor_property("channel0", False)
    sky_only.set_editor_property("channel2", True)
    for name, props in (("SkySun", dict(intensity=6.0, atmosphere_sun_light=True, cast_shadows=False, lighting_channels=sky_only,
                                        atmosphere_sun_disk_color_scale=unreal.LinearColor(0, 0, 0, 1))),
                        ("SoftSun", dict(intensity=.45, atmosphere_sun_light=False, light_source_angle=8.0, use_temperature=True, temperature=5000.0,
                                         dynamic_shadow_distance_movable_light=9000.0))):
        c = add(unreal.DirectionalLight, V(0, 0, 1500), R(roll=0, pitch=-13, yaw=140), name, "Lighting").light_component
        c.set_mobility(unreal.ComponentMobility.MOVABLE)
        for k, v in props.items():
            c.set_editor_property(k, v)
    add(unreal.SkyAtmosphere, V(0, 0, 0), None, "SkyAtmosphere", "Lighting")
    sky = add(unreal.SkyLight, V(0, 0, 1500), None, "SkyLight", "Lighting").light_component
    sky.set_mobility(unreal.ComponentMobility.MOVABLE)
    sky.set_editor_property("real_time_capture", True)
    sky.set_editor_property("intensity", 1.3)
    fog = add(unreal.ExponentialHeightFog, V(0, 0, -400), None, "Haze", "Lighting").component
    fog.set_editor_property("fog_density", .012)
    fog.set_editor_property("fog_height_falloff", .05)
    pp = add(unreal.PostProcessVolume, V(0, 0, 0), None, "PostProcess", "Lighting")
    pp.set_editor_property("unbound", True)
    s = pp.get_editor_property("settings")
    for k, v in (("bloom_intensity", .2), ("vignette_intensity", .1), ("motion_blur_amount", 0.0), ("auto_exposure_bias", .7), ("white_temp", 8600.0), ("auto_exposure_speed_up", 6.0), ("auto_exposure_speed_down", 4.0)):
        s.set_editor_property("override_" + k, True)
        s.set_editor_property(k, v)
    pp.set_editor_property("settings", s)

    add(unreal.PlayerStart, pos(-6.0, -11.2, -2.98) + V(0, 0, 100), R(roll=0, pitch=0, yaw=35), "PlayerStart", "Gameplay")
    note = add(unreal.Note, pos(-6, -11.2, -1), None, "READ_ME_EvidenceNote", "Gameplay")
    note.set_editor_property("text", "Estimated reconstruction from three photographs taken 22 Nov 2017 (Kritzolina, Wikimedia Commons, CC BY-SA 4.0), "
                             "with the lower stair and planter corrected from a December 2021 video. "
                             "Not measured on site. Scale %.0f cm per railing-post spacing is an estimate. See Docs/REAL_ENTRANCE_RECONSTRUCTION.md" % U)

    if solve_file:                                                    # cameras standing where the photographer stood
        S = json.load(open(solve_file))
        for i, (cam, (r, u, f)) in enumerate(zip(S["cams"], S["axes"])):
            fw, up = V(f[1], f[0], f[2]), V(u[1], u[0], u[2])
            a = add(unreal.CameraActor, pos(*cam[:3]), unreal.MathLibrary.make_rot_from_xz(fw, up), "PhotoCamera_%d" % (i + 1), "PhotoCameras")
            cc = a.camera_component
            cc.set_editor_property("field_of_view", math.degrees(2 * math.atan(1824 / S["f"])))
            cc.set_editor_property("aspect_ratio", 4 / 3)
            cc.set_editor_property("constrain_aspect_ratio", True)
    gm = unreal.load_object(None, "/Game/EDU/Blueprints/BP_EDU_GameMode.BP_EDU_GameMode_C")
    world.get_world_settings().set_editor_property("default_game_mode", gm)
    AS.select_nothing()
    return {"removed": len(old), "placed": n[0]}
