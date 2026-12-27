"""Unreal Editor (Python): builds L_EDU_Campus = a copy of the entrance level plus the field zone, and L_EDU_Blockout (grey masterplan).
    make_level(); import_assets(); build()        then import_blockout(); build_blockout() with L_EDU_Blockout open
The entrance level itself is never changed. Re-running replaces only actors tagged EDU_FieldZone / EDU_Blockout."""
import json
import math
import unreal

HERE = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()) + "Tools/"
E = {"__name__": "entrance"}                                           # reuse the entrance builder: importer, materials, units
exec(compile(open(HERE + "EDU_RealEntrance/build_level.py").read(), "build_level.py", "exec"), E)
Z = {"__name__": "zone", "__file__": HERE + "EDU_RealCampus/field_zone.py"}
exec(compile(open(Z["__file__"]).read(), "field_zone.py", "exec"), Z)
V, R, EAL, U, pos = E["V"], E["R"], E["EAL"], E["U"], E["pos"]
ENTRANCE, LEVEL, BLOCKOUT = E["LEVEL"], "/Game/EDU/Maps/L_EDU_Campus", "/Game/EDU/Maps/L_EDU_Blockout"
ROOT, TAG = "/Game/EDU/Campus", "EDU_FieldZone"
DATA = json.load(open(HERE + "EDU_RealCampus/manifest.json"))
REPLACED = {"Ground_Surroundings", "InvisibleLimit_0", "InvisibleLimit_1", "ContextTree_8", "ContextTree_9"}  # entrance filler that stood in this zone


def actors():
    return unreal.get_editor_subsystem(unreal.EditorActorSubsystem)


def need(level):
    now = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world().get_outermost().get_name()
    if now != level:
        raise RuntimeError("Open %s first; refusing to touch %s" % (level, now))


def make_level():
    ls = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
    if not EAL.does_asset_exist(LEVEL):
        ls.new_level_from_template(LEVEL, ENTRANCE)
    else:
        ls.load_level(LEVEL)
    need(LEVEL)
    return LEVEL


def materials():
    E["ROOT"] = ROOT
    m = E["material"]
    M = dict(
        fieldgrass=m("FieldGrass", "Grass", (1.4, .82, 1.15), TileSize=260, Roughness=.95, MacroVariation=.2),
        drygrass=m("DryGrass", "Grass", (2.0, .92, 1.6), TileSize=230, Roughness=.95, MacroVariation=.2),
        dryground=m("BareGround", "Grass", (2.8, 1.08, 2.7), TileSize=210, Roughness=.98, MacroVariation=.2),
        stone=m("PavingStone", "Concrete", (.66, .63, .57), TileSize=150, Roughness=.85),
        shutter=m("RollerShutter", None, (.17, .21, .25), Roughness=.5, Metallic=.3), orange=m("OrangeDoor", None, (.55, .16, .03), Roughness=.6),
        yellowleaf=m("YellowHedge", "Grass", (1.6, 1.15, .9), TileSize=80, Roughness=.9, NormalStrength=2.0, MacroVariation=.15),
        redleaf=m("RedLeaf", None, (.28, .035, .025), Roughness=.7), flower=m("PurpleFlower", None, (.42, .13, .45), Roughness=.7),
        potgreen=m("PotGreen", None, (.012, .07, .05), Roughness=.5), potblue=m("PotBlue", None, (.03, .11, .15), Roughness=.5), potred=m("PotRed", None, (.20, .065, .04), Roughness=.6),
        brownstone=m("BrownStone", "Concrete", (.13, .085, .07), TileSize=240, Roughness=.35, NormalStrength=.2), metal=m("SignMetal", None, (.45, .49, .50), Roughness=.3, Metallic=.7),
        redpaint=m("PoleRed", None, (.45, .02, .02), Roughness=.6))
    E["ROOT"] = "/Game/EDU/RealEntrance"                                # the rest are the entrance's own materials, used unchanged
    for k, a in dict(brick="Brick", white="PaintedPanel", kerb="PaintedKerb", joint="PanelJoint", black="BlackFrame", glass="DarkGlass", steel="GreySteel", timber="HandrailTimber",
                     concrete="Concrete", grass="Grass", leaf="Shrub").items():
        M[k] = unreal.load_asset(E["ROOT"] + "/Materials/MI_REAL_" + a)
    return M


def solid(mesh):
    mesh.get_editor_property("body_setup").set_editor_property("collision_trace_flag", unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE)


def import_assets():
    M, out = materials(), {}
    for p in DATA["pieces"]:
        m = E["run_import"](HERE + "EDU_RealCampus/fbx/%s.fbx" % p["name"], ROOT + "/Meshes", "SM_CAMPUS_" + p["name"])
        for i, s in enumerate(m.static_materials):
            m.set_material(i, M[str(s.material_slot_name).split(".")[0]])
        solid(m)
        EAL.save_loaded_asset(m, False)
        out[p["name"]] = p["triangles"]
    return {"pieces": len(out), "triangles": sum(out.values())}


def placer(tag, root):
    def add(cls, loc, yaw=0, label="", folder="", tags=()):
        a = actors().spawn_actor_from_class(cls, loc, R(roll=0, pitch=0, yaw=yaw))
        a.set_actor_label(label)
        a.set_folder_path(root + "/" + folder)
        a.set_editor_property("tags", [tag] + list(tags))
        return a

    def text(s, loc, yaw, size, folder, color=(255, 255, 255)):
        a = add(unreal.TextRenderActor, loc, yaw, "Text_" + s.replace("\n", " ")[:24], folder)
        t = a.text_render
        t.set_text(s); t.set_world_size(size); t.set_text_render_color(unreal.Color(r=color[0], g=color[1], b=color[2], a=255))
        t.set_horizontal_alignment(unreal.HorizTextAligment.EHTA_CENTER); t.set_vertical_alignment(unreal.VerticalTextAligment.EVRTA_TEXT_CENTER)
        t.set_editor_property("cast_shadow", False)
        t.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
        return a
    return add, text


def build():
    need(LEVEL)
    old = [a for a in actors().get_all_level_actors() if a.actor_has_tag(TAG) or a.get_actor_label() in REPLACED]
    if old:
        actors().destroy_actors(old)
    add, text = placer(TAG, "FieldZone")
    for p in DATA["pieces"]:
        a = add(unreal.StaticMeshActor, V(*p["location_cm"]), 0, p["name"], p["folder"], [E["GRADE"][p["grade"]], p["note"]])
        a.static_mesh_component.set_static_mesh(unreal.load_asset(ROOT + "/Meshes/SM_CAMPUS_" + p["name"]))
    green = unreal.load_asset("/Game/EDU/RealEntrance/Materials/MI_REAL_Shrub")
    for i, (x, y, k, s, g) in enumerate(Z["TREES"]):
        z = Z["bank_z"](x, y) if x > 7 else Z["field_z"](x, y)
        a = add(unreal.StaticMeshActor, pos(x, y, z - .05), i * 67, "Tree_%d" % i, "Trees", [E["GRADE"][g], "Position from the overhead view (B) or approximate (C); species is generic"])
        c = a.static_mesh_component
        c.set_static_mesh(unreal.load_asset("/Game/EDU/Meshes/SM_EDU_Tree_" + k))
        a.set_actor_scale3d(V(s, s, s))
        for j, slot in enumerate(c.static_mesh.static_materials):
            if "ark" not in slot.material_interface.get_name().replace("Dark", ""):
                c.set_material(j, green)

    # Invisible limits: closed line around the zone; the assumed hillside stays out of reach
    cube, far = unreal.load_asset("/Engine/BasicShapes/Cube"), Z["FAR"] + .4
    bank = [(Z["edge"](Z["PATH_N"], y) + 4.3, y) for y in (-21.3, -24.2, -31.9, far)]
    lines = [[(-23.9, 3.2), (-23.9, far), bank[-1]], bank[::-1], [(8.45, -14.2), (8.45, -13.0)]]
    n = 0
    for line in lines:
        for (x0, y0), (x1, y1) in zip(line, line[1:]):
            a = add(unreal.StaticMeshActor, pos((x0 + x1) / 2, (y0 + y1) / 2, 0), math.degrees(math.atan2(x1 - x0, y1 - y0)), "ZoneLimit_%d" % n, "Gameplay")
            c = a.static_mesh_component
            c.set_static_mesh(cube)
            a.set_actor_scale3d(V(math.dist((x0, y0), (x1, y1)) * U / 100 + .3, .3, 18))
            c.set_editor_property("cast_shadow", False)
            c.set_visibility(False)
            a.set_actor_hidden_in_game(True)
            n += 1

    # Words on the stone sign (typeface is a stand-in) and floating place names readable from both sides
    for s, z, size in (("EAST DELTA", -2.02, 62), ("UNIVERSITY", -2.33, 46)):
        text(s, pos(-22.035, -11.15, z), 90, size, "SignPath", (190, 196, 198))
    for x, y, h, s, basis in Z["LABELS"]:
        z = (Z["G"].ground(x, y) if y > -14 else Z["field_z"](x, y)) + h
        yaw = math.degrees(math.atan2(-6 - x, -12.5 - y))              # faces the middle of the forecourt
        b = add(unreal.StaticMeshActor, pos(x, y, z), yaw, "NamePlate_" + s, "Labels", ["PlaceName", basis])
        c = b.static_mesh_component
        c.set_static_mesh(cube); c.set_material(0, unreal.load_asset("/Game/EDU/RealEntrance/Materials/MI_REAL_BlackFrame"))
        b.set_actor_scale3d(V(.04, .27 * len(s) + .5, .72)); c.set_editor_property("cast_shadow", False); c.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
        for k in (0, 180):                                             # a thin dark plate keeps each side from showing through
            t = math.radians(yaw + k)
            a = text(s, pos(x, y, z) + V(math.cos(t) * 4, math.sin(t) * 4, 0), yaw + k, 48, "Labels")
            a.set_editor_property("tags", [TAG, "PlaceName", basis])
    note = add(unreal.Note, pos(-6, -16, -1), 0, "READ_ME_FieldZone", "Gameplay")
    note.set_editor_property("text", "Estimated from two drone videos (2021, 2022). Not measured on site; scale may be wrong by about 7%. See Docs/CAMPUS_ZONE_1_FIELD.md")
    actors().select_nothing()
    return {"removed": len(old), "pieces": len(DATA["pieces"]), "trees": len(Z["TREES"]), "limits": n, "labels": len(Z["LABELS"])}


def import_blockout():
    out = json.load(open(HERE + "EDU_RealCampus/blockout.json"))
    E["ROOT"] = ROOT + "/Blockout"
    col = {"Known": (.42, .43, .44), "HeightPlaceholder": (.22, .36, .52), "OutlineInferred": (.72, .36, .1)}
    M = {k: E["material"]("Blockout" + k, None, c, Roughness=.9) for k, c in col.items()}
    for o in out:
        m = E["run_import"](HERE + "EDU_RealCampus/blockout_fbx/%s.fbx" % o["name"], ROOT + "/Blockout", "SM_BLOCK_" + o["name"])
        m.set_material(0, M[o["material"]])
        solid(m)
        EAL.save_loaded_asset(m, False)
    ls = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
    ls.load_level(BLOCKOUT) if EAL.does_asset_exist(BLOCKOUT) else ls.new_level(BLOCKOUT)
    return len(out)


def build_blockout():
    need(BLOCKOUT)
    old = [a for a in actors().get_all_level_actors() if a.actor_has_tag("EDU_Blockout")]
    if old:
        actors().destroy_actors(old)
    add, text = placer("EDU_Blockout", "Blockout")
    out = json.load(open(HERE + "EDU_RealCampus/blockout.json"))
    for o in out:
        a = add(unreal.StaticMeshActor, V(*o["location_cm"]), 0, o["name"], "Areas", ["Outline: " + o["outline"], "Height: " + o["height"]])
        a.static_mesh_component.set_static_mesh(unreal.load_asset(ROOT + "/Blockout/SM_BLOCK_" + o["name"]))
        for k in (0, 180):
            text(o["title"] + ("" if o["material"] == "Known" else "\n(height placeholder)"), V(*o["label_cm"]), 90 + k, 170, "Names")
    sun = add(unreal.DirectionalLight, V(0, 0, 3000), 60, "Sun", "Lighting").light_component
    sun.set_mobility(unreal.ComponentMobility.MOVABLE); sun.set_editor_property("intensity", 4)
    sun.get_owner().set_actor_rotation(R(roll=0, pitch=-50, yaw=60), False)
    add(unreal.SkyAtmosphere, V(0, 0, 0), 0, "Sky", "Lighting")
    sky = add(unreal.SkyLight, V(0, 0, 3000), 0, "SkyLight", "Lighting").light_component
    sky.set_mobility(unreal.ComponentMobility.MOVABLE); sky.set_editor_property("real_time_capture", True)
    add(unreal.PlayerStart, V(-1500, -900, -200), 0, "PlayerStart", "Gameplay")
    gm = unreal.load_object(None, "/Game/EDU/Blueprints/BP_EDU_GameMode.BP_EDU_GameMode_C")
    unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world().get_world_settings().set_editor_property("default_game_mode", gm)
    actors().select_nothing()
    return {"areas": len(out)}
