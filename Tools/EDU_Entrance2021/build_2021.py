"""Unreal Editor (Python): puts the December 2021 parts into L_EDU_Campus. Run build_campus_level.py first when starting from nothing.
    import_assets(); build()      New assets go to /Game/EDU/Entrance2021. The 2017 level and /Game/EDU/RealEntrance are only read, never changed.
Re-running replaces only actors tagged EDU_Entrance2021 and the copied 2017 actors listed in entrance_2021.REPLACED."""
import json
import unreal

HERE = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()) + "Tools/"
C = {"__name__": "campus"}
exec(compile(open(HERE + "EDU_RealCampus/build_campus_level.py").read(), "build_campus_level.py", "exec"), C)
Y = {"__name__": "y2021", "__file__": HERE + "EDU_Entrance2021/entrance_2021.py"}
exec(compile(open(Y["__file__"]).read(), "entrance_2021.py", "exec"), Y)
E, V, EAL, LEVEL = C["E"], C["V"], C["EAL"], C["LEVEL"]
ROOT, TAG = "/Game/EDU/Entrance2021", "EDU_Entrance2021"
DATA = json.load(open(HERE + "EDU_Entrance2021/manifest.json"))


def materials():
    m = E["material"]
    E["material"] = lambda n, *_, **__: unreal.load_asset("/Game/EDU/Campus/Materials/MI_REAL_" + n)
    M = C["materials"]()                                                # shared materials are loaded, never re-saved
    E["material"], E["ROOT"] = m, ROOT
    M.update(
        canopyglass=m("CanopyGlass", None, (.10, .235, .25), Roughness=.16, Specular=.8), canopybelow=m("CanopyGlassBelow", None, (.62, .72, .72), Roughness=.4, Glow=.55),
        blueframe=m("BlueFrame", None, (.016, .042, .062), Roughness=.4), terracetile=m("TerraceTile", "Paver", (.95, .70, .47), TileSize=150, Roughness=.8, NormalStrength=.4),
        whiteblind=m("WhiteBlind", None, (.62, .66, .62), Roughness=.6), roofconcrete=m("RoofConcrete", "Concrete", (.44, .44, .36), TileSize=520, Roughness=.95, MacroVariation=.3),
        roofedge=m("RoofEdge", "Concrete", (.50, .50, .43), TileSize=300, Roughness=.9, MacroVariation=.2), tankblue=m("TankBlue", None, (.012, .035, .06), Roughness=.45),
        soil=m("Soil", "Grass", (1.0, .5, .9), TileSize=160, Roughness=1.0),
        hedge=m("ClippedHedge", "Grass", (1.4, .72, .5), TileSize=70, Roughness=.9, NormalStrength=2.0, MacroVariation=.25), cycad=m("Cycad", None, (.035, .085, .035), two_sided=True, Roughness=.5, Glow=0),
        yellowpaint=m("YellowPaint", None, (.62, .33, .035), Roughness=.85), terracotta=m("TerracottaTile", "Paver", (.62, .33, .21), TileSize=120, Roughness=.8), orangeleaf=m("OrangeLeaf", None, (.5, .23, .03), two_sided=True, Roughness=.6, Glow=0))
    # only for 2017 parts that stay: their copies in the campus level get these colours, the 2017 assets keep theirs
    M.update(plaster=m("WhitePlaster", "Concrete", (.80, .80, .765), TileSize=420, Roughness=.75, NormalStrength=.15, MacroVariation=.05),
             forecourt=m("WornForecourt", "Concrete", (.60, .47, .37), TileSize=380, Roughness=.92, MacroVariation=.3))
    E["ROOT"] = "/Game/EDU/RealEntrance"
    for k, a in dict(white2="PaintedSoffit", blind="BlindBehindGlass", granite="BlackStone", paver="EntrancePaving", brickplain="Brick").items():
        M[k] = unreal.load_asset(E["ROOT"] + "/Materials/MI_REAL_" + a)
    return M


def recolour():
    """December 2021 colours on the 2017 parts that stay, as overrides on the campus level's own copies."""
    load = lambda n: unreal.load_asset(ROOT + "/Materials/MI_REAL_" + n)
    swap = {("Planter_Island", "Kerb_Wall", "Kerb_ReturnWall", "Walkway_LowerWalls", "Walkway_FarWall", "Walkway_NearWall", "RoadWall_Extension"): ("WhitePlaster", ("PaintedKerb", "Concrete", "PaintedPanel")),
            ("Ground_Forecourt",): ("WornForecourt", None), ("Facade_TerraceFloor",): ("TerraceTile", None), ("Facade_Fascia", "Facade_WindowFrames"): ("BlueFrame", None)}
    n = 0
    for a in C["actors"]().get_all_level_actors():
        for names, (mat, only) in swap.items():
            if a.get_actor_label() in names:
                c = a.static_mesh_component
                for i, s in enumerate(c.static_mesh.static_materials):
                    if not only or s.material_interface.get_name().replace("MI_REAL_", "") in only:
                        c.set_material(i, load(mat)); n += 1
    return n


def daylight():
    """Soft light under a bright cloudy sky, as in the footage. Direction and strength are chosen by eye. Campus level only."""
    out = []
    for a in C["actors"]().get_all_level_actors():
        n = a.get_actor_label()
        if n in ("SoftSun", "SkySun"):
            a.set_actor_rotation(unreal.Rotator(roll=0, pitch=-46, yaw=38), False)
            if n == "SoftSun":
                for k, v in dict(intensity=.9, light_source_angle=20.0, temperature=6200.0).items(): a.light_component.set_editor_property(k, v)
            else: a.light_component.set_editor_property("intensity", 10.0)
        elif n == "SkyLight": a.light_component.set_editor_property("intensity", 1.05)
        elif n == "Haze":
            for k, v in dict(fog_density=.03, fog_height_falloff=.02, start_distance=6000.0).items(): a.component.set_editor_property(k, v)
        elif isinstance(a, unreal.SkyAtmosphere):
            a.get_component_by_class(unreal.SkyAtmosphereComponent).set_editor_property("mie_scattering_scale", .05)   # milky, cloudy-looking sky
        elif isinstance(a, unreal.PostProcessVolume):
            s = a.settings
            for k, v in dict(white_temp=7300.0, auto_exposure_bias=.25).items(): s.set_editor_property(k, v)
            a.settings = s
        else: continue
        out.append(n)
    return out


def name_sign(add):
    """Bengali name of the university as seen on the building; crest left out. Delete the actor E21_Name_Lettering to hide it."""
    tex, mat = ROOT + "/Textures/T_E21_NameSign", ROOT + "/Materials/M_E21_NameSign"
    if not EAL.does_asset_exist(tex):
        E["run_import"](HERE + "EDU_Entrance2021/textures/T_E21_NameSign.png", ROOT + "/Textures", "T_E21_NameSign")
    if not EAL.does_asset_exist(mat):
        L = unreal.MaterialEditingLibrary
        m = E["AT"].create_asset("M_E21_NameSign", ROOT + "/Materials", unreal.Material, unreal.MaterialFactoryNew())
        t = L.create_material_expression(m, unreal.MaterialExpressionTextureSample, -400, 0)
        t.set_editor_property("texture", unreal.load_asset(tex))
        L.connect_material_property(t, "RGB", unreal.MaterialProperty.MP_BASE_COLOR)
        r = L.create_material_expression(m, unreal.MaterialExpressionConstant, -400, 300); r.set_editor_property("r", .8)
        L.connect_material_property(r, "", unreal.MaterialProperty.MP_ROUGHNESS)
        L.recompile_material(m); EAL.save_loaded_asset(m)
    a = add(unreal.StaticMeshActor, C["pos"](2.23, -.127, -.315), 0, "E21_Name_Lettering", "Signs", [E["GRADE"]["B"], "Name seen in V1 0:07; typeface is a stand-in, crest left out"])
    a.set_actor_rotation(unreal.MathLibrary.make_rot_from_xy(V(0, 1, 0), V(0, 0, -1)), False)
    c = a.static_mesh_component
    c.set_static_mesh(unreal.load_asset("/Engine/BasicShapes/Plane")); c.set_material(0, unreal.load_asset(mat))
    c.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION); a.set_actor_scale3d(V(1.56 * 1.45, 1.48 * 1.45, 1))


def import_assets(only=None):
    M, tris = materials(), 0
    for p in DATA["pieces"]:
        if only and p["name"] not in only: continue
        m = E["run_import"](HERE + "EDU_Entrance2021/fbx/%s.fbx" % p["name"], ROOT + "/Meshes", "SM_" + p["name"])
        for i, s in enumerate(m.static_materials):
            m.set_material(i, M[str(s.material_slot_name).split(".")[0]])
        C["solid"](m)
        EAL.save_loaded_asset(m, False)
        tris += p["triangles"]
    return {"pieces": len(DATA["pieces"]), "triangles": tris}


def build():
    C["need"](LEVEL)
    acts = C["actors"]()
    old = [a for a in acts.get_all_level_actors() if a.actor_has_tag(TAG) or (a.get_actor_label() in Y["REPLACED"] and (a.actor_has_tag("EDU_RealEntrance") or a.actor_has_tag("EDU_FieldZone")))]
    if old:
        acts.destroy_actors(old)
    add, text = C["placer"](TAG, "Entrance2021")
    for p in DATA["pieces"]:
        a = add(unreal.StaticMeshActor, V(*p["location_cm"]), 0, p["name"], p["folder"], [E["GRADE"][p["grade"]], p["note"]])
        c = a.static_mesh_component
        c.set_static_mesh(unreal.load_asset(ROOT + "/Meshes/SM_" + p["name"]))
        if p["name"] in ("E21_Cycads", "E21_Terrace_Pots", "E21_Roof_Pots"): c.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
    name_sign(add)
    n, lit = recolour(), daylight()
    acts.select_nothing()
    return {"removed": len(old), "pieces": len(DATA["pieces"]), "recoloured": n, "lights": lit}
