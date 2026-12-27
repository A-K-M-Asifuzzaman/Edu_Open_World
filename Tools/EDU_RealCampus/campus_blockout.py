"""Blender: editable grey blockout of the whole campus from campus_layout.py, one object per area, lined up with the entrance model.
blender -b -P campus_blockout.py -- [preview.png]     writes EDU_Campus_Blockout.blend, blockout_fbx/*.fbx and blockout.json
Colour shows what may be trusted: grey = outline seen clearly and height estimated; blue = outline seen clearly, height is a PLACEHOLDER;
orange = outline inferred, height is a PLACEHOLDER. Metres, 1.45 m per photo unit ESTIMATED. Not a survey."""
import json
import math
import os
import sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bpy, bmesh
from mathutils import Vector
import campus_layout as L
import field_zone as F
import entrance_geometry as G

U = G.UNIT_CM / 100
field = lambda n: F.field_z(n / U) * U
road = lambda n: G.table(n / U, G.ROAD) * U
flat = lambda z: (lambda n: z)
# name: (bottom, top) as functions of metres north; "est" = from the solved cameras, None = placeholder
H = {"Playing field": (field, field, "est"), "Road (slopes down to the south)": (road, road, "est"), "Forecourt": (road, road, "est"),
     "Walkway, stairs, landings": (road, lambda n: road(n) + .5, "est"), "Paved strip with potted plants": (field, field, "est"),
     "Roof terrace above window wall": (flat(-4.4), flat(.3), "est"), "Two-storey block (flat roof)": (flat(-4.5), flat(2.9), "est"),
     "Canopy": (flat(2.2), flat(3.2), "est"), "Guard house (green roof)": (flat(-2.3), flat(.45), "est"),
     "Wooded hill with garden path": (field, lambda n: field(n) + 6, None), "Lower grass with planters": (flat(-4.5), flat(-4.4), None), "Amphitheatre": (flat(-4.5), flat(-3.0), None),
     "Metal-roof hall 1": (flat(-4.5), flat(2.5), None), "Metal-roof hall 2": (flat(-4.5), flat(2.5), None), "Covered stage": (flat(-4.4), flat(1.6), None),
     "Basketball half court 14 x 15": (flat(-4.4), flat(-4.15), None), "Badminton 13.4 x 6.1": (flat(-4.4), flat(-4.15), None), "Green platform": (field, lambda n: field(n) + .4, None),
     "White stepped platform": (field, lambda n: field(n) + .4, None), "Slide and side stairs": (field, lambda n: field(n) + 6.3, None)}
LOW = (flat(-4.44), flat(-4.25), None)                                 # paved courts: level not measured
COL = {"Known": (.55, .56, .57), "HeightPlaceholder": (.35, .5, .68), "OutlineInferred": (.85, .5, .2)}


def main(preview=None):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc, mats, out = bpy.context.scene, {}, []
    for k, c in COL.items():
        m = bpy.data.materials.new(k); m.use_nodes = True; m.diffuse_color = (*c, 1)
        m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*c, 1); mats[k] = m
    os.makedirs(os.path.join(HERE, "blockout_fbx"), exist_ok=True)
    for i, (name, grade, kind, pts) in enumerate(L.SHAPES, 1):
        lo, hi, src = H.get(name, LOW)
        k = "OutlineInferred" if grade != "V" else "Known" if src else "HeightPlaceholder"
        bm = bmesh.new()
        co = lambda e, n, z: Vector((-e, -n, z))                       # same axes as the entrance pieces
        a = [bm.verts.new(co(e, n, lo(n) - .3)) for e, n in pts]
        b = [bm.verts.new(co(e, n, hi(n))) for e, n in pts]
        bm.faces.new(a); bm.faces.new(b)
        for j in range(len(pts)):
            q = (j + 1) % len(pts); bm.faces.new((a[j], a[q], b[q], b[j]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bmesh.ops.triangulate(bm, faces=bm.faces)
        vs = [v.co for v in bm.verts]
        piv = Vector([(min(v[c] for v in vs) + max(v[c] for v in vs)) / 2 for c in (0, 1)] + [min(v[2] for v in vs)])
        bmesh.ops.translate(bm, verts=bm.verts, vec=-piv)
        safe = "%02d_%s" % (i, "".join(c if c.isalnum() else "_" for c in name.split("(")[0].strip()))
        me = bpy.data.meshes.new(safe); bm.to_mesh(me); bm.free(); me.materials.append(mats[k])
        ob = bpy.data.objects.new(safe, me); sc.collection.objects.link(ob)
        ob["outline"] = {"V": "seen clearly in several views", "P": "inferred"}[grade]; ob["height"] = "estimated from solved cameras" if src else "PLACEHOLDER, not measured"
        for o in sc.objects: o.select_set(o is ob)
        bpy.ops.export_scene.fbx(filepath=os.path.join(HERE, "blockout_fbx", safe + ".fbx"), use_selection=True, object_types={"MESH"}, mesh_smooth_type="FACE", bake_anim=False, apply_scale_options="FBX_SCALE_ALL")
        ob.location = piv
        out.append(dict(name=safe, title=name, material=k, outline=ob["outline"], height=ob["height"], location_cm=[piv.x * 100, -piv.y * 100, piv.z * 100],
                        label_cm=[-sum(p[0] for p in pts) / len(pts) * 100, sum(p[1] for p in pts) / len(pts) * 100, max(v[2] for v in vs) * 100 + 250]))
    json.dump(out, open(os.path.join(HERE, "blockout.json"), "w"), indent=1)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "EDU_Campus_Blockout.blend"), compress=True)
    print("BLOCKOUT", len(out), {k: sum(o["material"] == k for o in out) for k in COL})
    if preview:
        cam = bpy.data.objects.new("cam", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam
        cam.data.type = "ORTHO"; cam.data.ortho_scale = 205; cam.data.clip_end = 1000
        eye, look = Vector((-30 - 60, 200, 170)), Vector((-31, -8, 0))   # from the south, slightly east
        cam.location = eye; cam.rotation_euler = (look - eye).to_track_quat("-Z", "Y").to_euler()
        sc.render.engine = "BLENDER_WORKBENCH"; sc.display.shading.light = "STUDIO"; sc.display.shading.show_object_outline = True; sc.display.shading.show_cavity = True
        w = bpy.data.worlds.new("w"); w.color = (.9, .92, .94); sc.world = w; sc.view_settings.view_transform = "Standard"
        for i, (name, *_, pts) in enumerate(L.SHAPES, 1):
            o = out[i - 1]; t = bpy.data.curves.new("t%d" % i, "FONT"); t.body = str(i); t.size = 4.2; t.align_x = t.align_y = "CENTER"; t.extrude = .05
            ob = bpy.data.objects.new("t%d" % i, t); m = bpy.data.materials.get("ink") or bpy.data.materials.new("ink"); m.diffuse_color = (.02, .02, .02, 1); t.materials.append(m)
            ob.location = (o["label_cm"][0] / 100, -o["label_cm"][1] / 100, o["label_cm"][2] / 100 - 1 + (4 if i in (3, 21) else 0)); ob.rotation_euler = cam.rotation_euler; ob.show_in_front = True; sc.collection.objects.link(ob)
        sc.render.resolution_x, sc.render.resolution_y = 1800, 1050; sc.render.filepath = preview; bpy.ops.render.render(write_still=True)


main(*sys.argv[sys.argv.index("--") + 1:][:1])
