"""Blender: builds the pieces, renders them through the three solved photo cameras for comparison.
blender -b -P render_check.py -- <solve.json> <outdir> [export]
With "export": also writes one FBX per piece plus manifest.json for build_level.py, and the editable .blend.
With "campus": handles the field zone (../EDU_RealCampus/field_zone.py) and shows the entrance beside it; use field_cameras.json as <solve.json>.
With "2021": handles the December 2021 parts (../EDU_Entrance2021/entrance_2021.py) and shows everything around them; use cameras_2021.json."""
import json, math, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bpy, bmesh
from mathutils import Matrix, Vector
import entrance_geometry as G

args = sys.argv[sys.argv.index("--") + 1:]
solve, out, export = json.load(open(args[0])), args[1], "export" in args
S = G.UNIT_CM / 100.0
NOW, DEST, PIECES = "2021" in args, HERE, G.PIECES
CAMPUS = "campus" in args or NOW
if CAMPUS:
    ENTRANCE = list(G.PIECES); DEST = os.path.join(HERE, "..", "EDU_RealCampus"); sys.path.insert(0, DEST)
    import field_zone as Z
    PIECES, SKIP, BLEND = Z.PIECES, Z.SKIP, "EDU_FieldZone.blend"
    if NOW:
        DEST = os.path.join(HERE, "..", "EDU_Entrance2021"); sys.path.insert(0, DEST)
        import entrance_2021 as Y
        ENTRANCE, PIECES, SKIP, BLEND = ENTRANCE + Z.PIECES, Y.PIECES, Z.SKIP | Y.REPLACED, "EDU_Entrance2021.blend"
    N = len(PIECES); PIECES = PIECES + [p for p in ENTRANCE if p["name"] not in SKIP]
PLANTS = {"leaf", "yellowleaf", "redleaf", "flower"}
COL = dict(white=(.72, .72, .70), white2=(.55, .56, .54), joint=(.2, .2, .2), roofpanel=(.75, .82, .82), brick=(.22, .055, .035), brickplain=(.22, .055, .035),
           black=(.012, .013, .015), granite=(.03, .03, .032), glass=(.02, .035, .04), blind=(.42, .55, .53), steel=(.3, .32, .33), timber=(.25, .10, .05),
           concrete=(.35, .34, .31), forecourt=(.38, .33, .29), asphalt=(.17, .16, .15), redline=(.35, .12, .12), grass=(.07, .16, .03), leaf=(.05, .12, .03),
           leaf2=(.12, .28, .04), paver=(.22, .2, .19), deck=(.3, .2, .14), tread=(.55, .48, .40), lamp=(.8, .75, .5),
           fieldgrass=(.16, .25, .06), dryground=(.3, .24, .13), drygrass=(.22, .23, .08), stone=(.55, .53, .48), kerb=(.72, .72, .70), shutter=(.3, .36, .42), orange=(.6, .2, .05), yellowleaf=(.3, .33, .05),
           redleaf=(.4, .06, .04), flower=(.45, .15, .5), potgreen=(.02, .1, .07), potblue=(.05, .25, .35), potred=(.45, .1, .05), brownstone=(.07, .045, .04), metal=(.5, .53, .54), redpaint=(.6, .03, .03),
           canopyglass=(.22, .42, .44), canopybelow=(.75, .82, .82), blueframe=(.03, .08, .12), terracetile=(.62, .47, .33), whiteblind=(.7, .74, .7), roofconcrete=(.42, .42, .34), roofedge=(.5, .5, .42),
           tankblue=(.02, .06, .1), soil=(.06, .04, .03), hedge=(.16, .16, .05), cycad=(.03, .09, .04), yellowpaint=(.7, .4, .05), terracotta=(.5, .24, .13), orangeleaf=(.6, .28, .04))


def P(q):  # photo axes -> Blender axes; Unreal later flips Y, giving Unreal X = into the building, Unreal Y = along the wall
    return Vector((q[1] * S, -q[0] * S, q[2] * S))


bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
mats = {}
for k, c in COL.items():
    m = bpy.data.materials.new(k); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*c, 1)
    b.inputs["Roughness"].default_value = .1 if k in ("glass", "blind") else .7
    mats[k] = m
manifest = []
for p in PIECES:
    bm, names = bmesh.new(), []
    for s in p["solids"]:
        if s[1] not in names: names.append(s[1])
        mi = names.index(s[1])
        if s[0] == "hull":
            vs = [bm.verts.new(P(q)) for q in s[2]]
            r = bmesh.ops.convex_hull(bm, input=vs, use_existing_faces=False)
            fs = [f for f in r["geom"] if isinstance(f, bmesh.types.BMFace)]
            loose = [v for v in vs if v.is_valid and not v.link_faces]
            bmesh.ops.delete(bm, geom=loose, context="VERTS")
            bmesh.ops.recalc_face_normals(bm, faces=fs)
        else:
            vs = [bm.verts.new(P(q)) for q in s[2]]
            fs = [bm.faces.new([vs[i] for i in f]) for f in s[3]]
            if s[1] != "leaf2":
                for f in fs:
                    f.normal_update()
                    if f.normal.z < 0: f.normal_flip()
        for f in fs:
            f.material_index = mi
            f.smooth = True
    bmesh.ops.dissolve_limit(bm, angle_limit=math.radians(.5), verts=bm.verts, edges=bm.edges, delimit={"MATERIAL"})
    xs = [v.co for v in bm.verts]
    piv = Vector([(min(c[i] for c in xs) + max(c[i] for c in xs)) / 2 for i in (0, 1)] + [min(c[2] for c in xs)])
    bmesh.ops.translate(bm, verts=bm.verts, vec=-piv)
    me = bpy.data.meshes.new(p["name"]); bm.to_mesh(me); bm.free()
    for n in names: me.materials.append(mats[n])
    ob = bpy.data.objects.new(p["name"], me); ob.location = piv
    sc.collection.objects.link(ob)
    bpy.context.view_layer.objects.active = ob
    if any(s[0] == "hull" for s in p["solids"]) and "tread" not in names and p["name"] not in ("Banana_Plant", "Entrance_Steps", "E21_Hall_Steps", "E21_Hall_Floor", "E21_Hall_Ramp", "E21_SpeedHump") and not PLANTS & set(names):  # a 45 degree bevel on a step blocks the character
        bv = ob.modifiers.new("Bevel", "BEVEL"); bv.width = .008; bv.segments = 1; bv.limit_method = "ANGLE"; bv.angle_limit = math.radians(40)
    me.set_sharp_from_angle(angle=math.radians(75 if PLANTS & set(names) else 30))
    manifest.append(dict(name=p["name"], folder=p["folder"], grade=p["grade"], note=p["note"], materials=names,
                         location_cm=[piv.x * 100, -piv.y * 100, piv.z * 100]))
bpy.context.view_layer.update()

if export:
    if CAMPUS: manifest = manifest[:N]
    fd = os.path.join(DEST, "fbx"); os.makedirs(fd, exist_ok=True)
    tris = 0
    for ob, m in zip([o for o in sc.objects if o.type == "MESH"], manifest):
        loc = ob.location.copy(); ob.location = (0, 0, 0)
        for o in sc.objects: o.select_set(o is ob)
        bpy.context.view_layer.objects.active = ob
        ev = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); ev.calc_loop_triangles(); m["triangles"] = len(ev.loop_triangles); tris += m["triangles"]
        bpy.ops.export_scene.fbx(filepath=os.path.join(fd, ob.name + ".fbx"), use_selection=True, object_types={"MESH"}, use_mesh_modifiers=True,
                                 mesh_smooth_type="FACE", add_leaf_bones=False, bake_anim=False, apply_scale_options="FBX_SCALE_ALL")
        ob.location = loc
    json.dump(dict(unit_cm=G.UNIT_CM, pieces=manifest), open(os.path.join(DEST, "manifest.json"), "w"), indent=1)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(DEST, BLEND if CAMPUS else "EDU_RealEntrance.blend"), compress=True)
    print("EXPORTED", len(manifest), "pieces", tris, "triangles")

w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (.75, .78, .85, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .9
sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); sun.data.energy = 1.5; sun.data.angle = .3
sun.rotation_euler = (math.radians(50), 0, math.radians(200)); sc.collection.objects.link(sun)
sc.render.engine = "BLENDER_EEVEE"; sc.render.resolution_x, sc.render.resolution_y = 1500, 1125
sc.view_settings.view_transform = "Standard"; sc.render.image_settings.file_format = "JPEG"
if CAMPUS: sc.render.resolution_x, sc.render.resolution_y = 1112, 626
for i, (x, y, z, axes, hfov) in enumerate([(*c["pos"], c["axes"], c["hfov"]) for c in solve.values()] if CAMPUS else
                                         [(*c[:3], a, None) for c, a in zip(solve["cams"], solve["axes"])]):
    cam = bpy.data.objects.new("PhotoCam%d" % (i + 1), bpy.data.cameras.new("c")); sc.collection.objects.link(cam)
    cam.data.sensor_width = 36; cam.data.lens = 18 / math.tan(math.radians(hfov / 2)) if CAMPUS else solve["f"] / 3648 * 36; cam.data.clip_end = 500
    r, up, f = [Vector(a) for a in axes]
    R = Matrix([P(r) / S, P(up) / S, -P(f) / S]).transposed()
    cam.matrix_world = Matrix.Translation(P((x, y, z))) @ R.to_4x4()
    sc.camera = cam; sc.render.filepath = os.path.join(out, "model%d.jpg" % (i + 1)); bpy.ops.render.render(write_still=True)
