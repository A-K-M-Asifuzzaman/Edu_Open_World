"""Ring of tree-covered hills for the horizon, radius 100 m, height about 6 m; no buildings, because none there is verified.
blender -b -P Tools/EDU_Slice01/horizon_blender.py"""
import math, os, random
import bpy
R, n = random.Random(12), 2880
hill = [(R.randint(2, 26), R.uniform(0, 6.28)) for _ in range(12)]; crown = [(R.randint(90, 700), R.uniform(0, 6.28)) for _ in range(26)]
top = []
for i in range(n):
    a = i / n * 2 * math.pi
    h = 3.0 + sum(math.sin(k * a + p) / (k ** .55) for k, p in hill) * .8; c = sum(abs(math.sin(k * a / 2 + p)) * (120 / k) ** .5 for k, p in crown) / 26
    top.append(max(1.2, h) + 1.5 * c)
v = [(100 * math.cos(i / n * 2 * math.pi), 100 * math.sin(i / n * 2 * math.pi), z) for z0 in (0, 1) for i in range(n) for z in [top[i] if z0 else -8]]
f = [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)]
v.append((0, 0, -8)); f += [(len(v) - 1, (i + 1) % n, i) for i in range(n)]      # ground between the campus and the hills
bpy.ops.wm.read_factory_settings(use_empty=True); m = bpy.data.meshes.new("SM_S01_Horizon"); m.from_pydata(v, [], f); m.materials.append(bpy.data.materials.new("Hills")); m.uv_layers.new(name="UV0")
o = bpy.data.objects.new("SM_S01_Horizon", m); bpy.context.collection.objects.link(o); o.select_set(True)
bpy.ops.export_scene.fbx(filepath=os.path.dirname(os.path.abspath(__file__)) + "/fbx/SM_S01_Horizon.fbx", use_selection=True, bake_anim=False, add_leaf_bones=False, mesh_smooth_type="FACE")
print("HORIZON", len(f), min(top), max(top))
