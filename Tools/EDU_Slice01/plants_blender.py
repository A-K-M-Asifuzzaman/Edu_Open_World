"""Plant models of the visual upgrade (own work, leaf picture: Poly Haven shrub_04, CC0). Species are generic look-alikes, not botanically identified.
    blender -b -P Tools/EDU_Slice01/plants_blender.py          writes fbx/SM_S01_*.fbx, metres, base at the origin
Leaves are solid shapes, not see-through cards: cheaper to draw and free of flicker. Normals follow the rounded crown, vertex colour = depth in the plant."""
import math
import os
import random
import bpy
from mathutils import Matrix, Quaternion, Vector, noise

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = HERE + "/fbx"
# leaves in the picture: centre, direction stem -> tip, distance to stem and tip, half width (picture units, v downwards)
LEAVES = [((.173, .213), (.338, -.941), .115, .123, .040), ((.289, .778), (-.053, -.999), .14, .14, .048), ((.432, .805), (-.136, -.991), .125, .107, .055),
          ((.566, .208), (-.096, -.995), .121, .136, .040), ((.596, .784), (-.194, -.981), .099, .105, .045)]
GOLD = math.pi * (3 - math.sqrt(5))


class Mesh:
    def __init__(s, name): s.name, s.v, s.f, s.uv, s.n, s.c, s.m = name, [], [], [], [], [], []

    def add(s, verts, faces, uvs, normals, shade, mat=0):
        k = len(s.v); s.v += verts; s.n += normals; s.uv += uvs; s.c += shade
        s.f += [tuple(i + k for i in f) for f in faces]; s.m += [mat] * len(faces)

    def leaf(s, base, along, up, size, rnd, dome=None, inner=.35, width=1.0, bend=.25, fold=.35, pic=None):
        """One leaf: 8 triangles, folded along the middle rib and bent downwards."""
        (cx, cy), (ax, ay), lb, lt, hw = LEAVES[rnd.randrange(5) if pic is None else pic]
        along = along.normalized(); side = along.cross(up)
        side = side.normalized() if side.length > 1e-4 else along.orthogonal().normalized()
        n = side.cross(along); w = size * hw / (lb + lt) * 1.05 * width; v, uv, sh = [], [], []
        for t, q in ((0, 0), (.38, -1), (.38, 0), (.38, 1), (.70, -1), (.70, 0), (.70, 1), (1, 0)):
            k = q * {.38: .70, .70: .95}.get(t, 0)
            v.append(base + along * (size * t) + side * (w * k) + n * (abs(k) * w * fold - bend * size * t * t))
            d = -lb + (lb + lt) * t; uv.append((cx + ax * d - ay * k * hw, 1 - (cy + ay * d + ax * k * hw))); sh.append(inner + (1 - inner) * t)
        no = n if dome is None else (dome.normalized() * .65 + n * (.35 if n.dot(dome) > 0 else -.35)).normalized()
        s.add(v, [(0, 2, 1), (0, 3, 2), (1, 2, 5, 4), (2, 3, 6, 5), (4, 5, 7), (5, 6, 7)], uv, [no] * 8, sh)

    def clump(s, m, size, n, rnd, dome=None, leaf=.06, cone=1.35, flat=False, inner=.35):
        """Leaves springing from one twig end. m = rotation + position, z = outwards."""
        o, z = m.translation, m.to_3x3()
        for i in range(n):
            a, e = i * GOLD + rnd.uniform(-.3, .3), cone * math.sqrt((i + .5) / n)
            d = Vector((math.sin(e) * math.cos(a), math.sin(e) * math.sin(a), math.cos(e)))
            b = Vector((d.x * size * (.85 if flat else .35), d.y * size * (.85 if flat else .35), d.z * size * (.12 if flat else .25)))
            s.leaf(o + z @ b, z @ (d + Vector((0, 0, .35 if flat else .12))), z @ Vector((0, 0, 1)), leaf * rnd.uniform(.75, 1.2), rnd,
                   dome if dome is not None else z @ (Vector((d.x * .6, d.y * .6, 1))), inner)

    def ball(s, c, r, squash=1.0, mat=0, shade=.05, seg=14, rings=8, uv=(.42, .80), off=0):
        q = [Vector((math.sin(math.pi * j / rings) * math.cos(math.tau * i / seg), math.sin(math.pi * j / rings) * math.sin(math.tau * i / seg), math.cos(math.pi * j / rings))) for j in range(rings + 1) for i in range(seg)]
        v = [c + Vector((d.x, d.y, d.z * squash)) * r * lumpy(d, off) for d in q]
        f = [(j * seg + i, (j + 1) * seg + i, (j + 1) * seg + (i + 1) % seg, j * seg + (i + 1) % seg) for j in range(rings) for i in range(seg)]
        s.add(v, f, [uv] * len(v), [(p - c).normalized() for p in v], [shade] * len(v), mat)

    def tube(s, pts, radii, mat=1, seg=9):
        v, n = [], []
        for i, (p, r) in enumerate(zip(pts, radii)):
            d = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized(); x = d.orthogonal().normalized() if abs(d.z) < .9 else Vector((1, 0, 0)); y = d.cross(x).normalized(); x = y.cross(d)
            for k in range(seg):
                a = math.tau * k / seg; q = x * math.cos(a) + y * math.sin(a); v.append(p + q * r); n.append(q)
        f = [(i * seg + k, i * seg + (k + 1) % seg, (i + 1) * seg + (k + 1) % seg, (i + 1) * seg + k) for i in range(len(pts) - 1) for k in range(seg)]
        s.add(v, f, [(.84, .45)] * len(v), n, [1] * len(v), mat)

    def save(s, slots=("Leaf",)):
        me = bpy.data.meshes.new(s.name); me.from_pydata([tuple(p) for p in s.v], [], s.f)
        for m in slots: me.materials.append(bpy.data.materials.get(m) or bpy.data.materials.new(m))
        me.polygons.foreach_set("material_index", s.m); me.polygons.foreach_set("use_smooth", [True] * len(s.f))
        uv = me.uv_layers.new(name="UVMap"); idx = [l.vertex_index for l in me.loops]
        uv.data.foreach_set("uv", [c for i in idx for c in s.uv[i]])
        col = me.color_attributes.new("Shade", "BYTE_COLOR", "CORNER")
        col.data.foreach_set("color", [c for i in idx for c in (s.c[i], s.c[i], s.c[i], 1)])
        me.normals_split_custom_set([tuple(s.n[i]) for i in idx]); me.validate(clean_customdata=False)
        ob = bpy.data.objects.new(s.name, me); bpy.context.scene.collection.objects.link(ob)
        for o in bpy.context.scene.objects: o.select_set(o is ob)
        bpy.context.view_layer.objects.active = ob; os.makedirs(OUT, exist_ok=True)
        bpy.ops.export_scene.fbx(filepath="%s/%s.fbx" % (OUT, s.name), use_selection=True, object_types={"MESH"}, mesh_smooth_type="OFF", colors_type="LINEAR", bake_anim=False, apply_scale_options="FBX_SCALE_ALL")
        print("PLANT", s.name, len(s.v), "points", sum(len(f) - 2 for f in s.f), "triangles", [round(q, 2) for q in ob.dimensions])
        assert all(math.isfinite(c) for p in s.v for c in p)


def lumpy(d, off):
    """Uneven crown surface: the same bumps for the leaves and for the dark body under them."""
    return 1 + .34 * noise.noise(d * 1.9 + Vector((off * 3.7, 0, 0))) + .16 * noise.noise(d * 4.3 + Vector((0, off * 5.1, 0)))


def place(p, z, roll):
    return Matrix.Translation(p) @ (Vector((0, 0, 1)).rotation_difference(z) @ Quaternion((0, 0, 1), roll)).to_matrix().to_4x4()


def tree(name, lobes, trunk, r0, spacing, seed, squash=.78):
    """Crown = rounded lobes covered with leaf clumps; a dark inner body closes the view through the middle."""
    m, R = Mesh(name), random.Random(seed); top = trunk[-1]
    m.tube(trunk, [r0 * (1.35 if i == 0 else 1 - .42 * i / (len(trunk) - 1)) for i in range(len(trunk))])
    for i, (c, r) in enumerate(lobes):
        mid = (top + c) / 2 + Vector((0, 0, -.12 * r)); m.tube([trunk[-2] if i % 2 else top, mid, c], [r0 * .42, r0 * .27, r0 * .10], seg=6)
        m.ball(c, r * .74, squash, off=i + seed)
        n = int(4 * math.pi * r * r * .85 / spacing ** 2)
        for k in range(n):
            z = 1 - 2 * (k + .5) / n; a = k * GOLD; q = math.sqrt(1 - z * z); d = Vector((q * math.cos(a), q * math.sin(a), z))
            p = c + Vector((d.x, d.y, d.z * squash)) * r * R.uniform(.80, 1.08) * lumpy(d, i + seed)
            if any(j != i and ((p - e).x ** 2 + (p - e).y ** 2 + ((p - e).z / squash) ** 2) < (.80 * s) ** 2 for j, (e, s) in enumerate(lobes)): continue
            if d.z < -.55 and R.random() < .6: continue
            out = (d + Vector((R.uniform(-.4, .4), R.uniform(-.4, .4), R.uniform(-.25, .35)))).normalized()
            m.clump(place(p, out, R.uniform(0, 6.28)), .12, 15, R, dome=(d + Vector((0, 0, .25))), leaf=.13, cone=1.5, inner=.45 + .25 * max(0, d.z))
    m.save(("Leaf", "Bark"))


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    I = Matrix.Identity(4)
    for i in range(3):
        m = Mesh("SM_S01_Clump_" + "ABC"[i]); m.clump(I, .10, 26, random.Random(i), leaf=.062); m.save()
    for i in range(2):
        m = Mesh("SM_S01_HedgeClump_" + "AB"[i]); m.clump(I, .13, 46, random.Random(10 + i), leaf=.042, cone=1.25, flat=True); m.save()
    # trees fill the same outline as the stand-ins they replace (crown 5.3 x 3.4 m at scale 1, trunk 3.3 m)
    V = Vector
    shade = [(V((0, 0, 5.3)), 1.55)] + [(V(((.95 + .85 * (i % 3) / 2) * math.cos(i * 2.4), (.95 + .85 * (i % 3) / 2) * math.sin(i * 2.4), 4.45 + .56 * ((i * 5) % 4) - .2)), .92 + .09 * (i % 4)) for i in range(11)]
    tree("SM_S01_Tree_Shade", shade, [V((0, 0, -.2)), V((.03, .02, 1.2)), V((-.05, .04, 2.4)), V((.02, 0, 3.5))], .19, .205, 1)
    shade2 = [(V((.2, -.1, 5.0)), 1.45)] + [(V(((1.0 + .8 * ((i * 2) % 3) / 2) * math.cos(i * 2.1 + .8), (1.0 + .8 * ((i * 2) % 3) / 2) * math.sin(i * 2.1 + .8), 4.3 + .5 * ((i * 3) % 4))), .85 + .13 * ((i * 7) % 4)) for i in range(10)]
    tree("SM_S01_Tree_Shade2", shade2, [V((0, 0, -.2)), V((-.06, .03, 1.1)), V((.05, -.06, 2.2)), V((.1, 0, 3.4))], .18, .205, 2)
    tall = [(V((.62 * (1 - i / 11) * math.cos(i * 2.4), .62 * (1 - i / 11) * math.sin(i * 2.4), 3.7 + 4.4 * i / 11)), 1.18 - .55 * i / 11) for i in range(12)]
    tree("SM_S01_Tree_Tall", tall, [V((0, 0, -.2)), V((.02, .02, 2)), V((0, 0, 4)), V((0, 0, 7))], .17, .20, 3, .95)

    # cycad: 46 arching fronds with separate narrow leaflets; origin = top of the trunk, frond length 1 m
    m, R = Mesh("SM_S01_Cycad"), random.Random(4)
    for i in range(46):
        a, up, L = i * GOLD, math.radians(8 + 66 * i / 46), R.uniform(.9, 1.08); c, s = math.cos(a), math.sin(a)
        at = lambda t: V((c * L * t * math.cos(up) * 1.08, s * L * t * math.cos(up) * 1.08, L * (math.sin(up) * 1.35 * t - (.25 + .5 * math.sin(up)) * t * t)))
        m.tube([at(t) for t in (0, .33, .66, 1)], [.012, .009, .006, .002], mat=0, seg=4)
        for j in range(30):
            t = .14 + .85 * j / 30; p, d = at(t), (at(min(1, t + .03)) - at(t - .03)).normalized(); side = d.cross(V((0, 0, 1))).normalized(); n = side.cross(d)
            for g in (-1, 1):
                m.leaf(p, side * g * .82 + d * .55 + n * .28, n, .24 * math.sin(math.pi * (.17 + .74 * j / 30)), R, dome=n + V((0, 0, .5)), inner=.55, width=.13, bend=.12, fold=.5, pic=2)
    m.save()

    for name, n, wid, seed in (("SM_S01_Pot_Narrow", 26, .42, 5), ("SM_S01_Pot_Broad", 22, 1.0, 6)):     # radius 1, height 1: stretched to each recorded plant
        m, R = Mesh(name), random.Random(seed)
        for i in range(n):
            a, e = i * GOLD, .18 + 1.0 * (1 - i / n) ** .8; d = V((math.sin(e) * math.cos(a), math.sin(e) * math.sin(a), math.cos(e) * .9))
            m.leaf(V((0, 0, .02 + .35 * i / n)), d, V((0, 0, 1)), R.uniform(.62, .92) if wid < .9 else R.uniform(.45, .62), R, dome=d + V((0, 0, .8)), inner=.35, width=wid, bend=.35, pic=[1, 2, 4][i % 3])
        m.save()

    for k, n in (("A", 1800), ("B", 1000)):                               # short dry field grass, 1 x 1 m
        m, R = Mesh("SM_S01_Grass_" + k), random.Random(ord(k))
        for i in range(n // 4):
            x, y = R.uniform(-.5, .5), R.uniform(-.5, .5)
            for q in range(4):
                a, h, w = R.uniform(0, 6.28), R.uniform(.022, .055), R.uniform(.003, .0055); d, s = V((math.cos(a), math.sin(a), 0)), V((-math.sin(a), math.cos(a), 0)); b = V((x, y, -.005)) + d * R.uniform(0, .025)
                v = [b - s * w, b + s * w, b + d * h * .25 + V((0, 0, h * .62)) - s * w * .8, b + d * h * .25 + V((0, 0, h * .62)) + s * w * .8, b + d * h * .75 + V((0, 0, h))]
                m.add(v, [(0, 1, 3, 2), (2, 3, 4)], [(.29, .22 + .1 * z) for z in (0, 0, .5, .5, 1)], [V((0, 0, 1))] * 5, [.45, .45, .8, .8, 1])
        m.save()


import sys
if "grass" in sys.argv:                                                  # only the grass again:  ... -- grass
    save = Mesh.save; Mesh.save = lambda s, *a: save(s, *a) if "Grass" in s.name else None
main()
