"""Builds the EDU materials and modular meshes in /Game/EDU. Runs inside the Unreal Editor (Python).
Conceptual kit only: sizes are generic, NOT measured from the real East Delta University campus.
Units: 1 = 1 cm. Mesh pivots sit at ground level. Facade pieces face -X (towards the gate)."""
import math
import random
import unreal

ROOT = "/Game/EDU"
MAT, MESH, TEX = ROOT + "/Materials", ROOT + "/Meshes", ROOT + "/Textures"
EAL, MEL = unreal.EditorAssetLibrary, unreal.MaterialEditingLibrary
MP = unreal.MaterialProperty


def load(path):
    return unreal.load_asset(path) if EAL.does_asset_exist(path) else None


# ---------------------------------------------------------------- materials
def new_material(name):
    return unreal.AssetToolsHelpers.get_asset_tools().create_asset(name, MAT, unreal.Material, unreal.MaterialFactoryNew())


def expr(m, cls, x, y, **props):
    e = MEL.create_material_expression(m, getattr(unreal, "MaterialExpression" + cls), x, y)
    for k, v in props.items():
        e.set_editor_property(k, v)
    return e


def link(a, b, pin, out=""):
    if not MEL.connect_material_expressions(a, out, b, pin):
        raise RuntimeError("cannot connect %s -> %s.%s" % (a.get_name(), b.get_name(), pin))


def output(e, prop, out=""):
    if not MEL.connect_material_property(e, out, prop):
        raise RuntimeError("cannot connect %s to %s" % (e.get_name(), prop))


def compile_or_fail(m):
    errors = [str(e) for e in MEL.recompile_material(m)]
    if errors:
        raise RuntimeError("%s: %s" % (m.get_name(), errors))
    EAL.save_loaded_asset(m)


def custom(m, x, y, code, inputs, kind):
    e = expr(m, "Custom", x, y, code=code, output_type=kind, description="EDU")
    pins = []
    for n in inputs:
        p = unreal.CustomInput()
        p.set_editor_property("input_name", n)
        pins.append(p)
    e.set_editor_property("inputs", pins)
    for n, src in inputs.items():
        link(src, e, n)
    return e


def master_tile():
    """Box-projected world-space tiling: one diffuse + one normal sample, no UVs needed on any mesh."""
    m = load(MAT + "/M_EDU_WorldTile")
    if m:
        return m
    m = new_material("M_EDU_WorldTile")
    m.set_editor_property("tangent_space_normal", False)
    K = unreal.CustomMaterialOutputType
    pos, nrm = expr(m, "WorldPosition", -1400, 0), expr(m, "VertexNormalWS", -1400, 200)
    size = expr(m, "ScalarParameter", -1400, 350, parameter_name="TileSize", default_value=100.0)
    uv = custom(m, -1100, 0,
                "float3 a = abs(N);\n"
                "float2 uv = a.z > 0.6 ? P.xy : (a.x > a.y ? float2(P.y, -P.z) : float2(P.x, -P.z));\n"
                "return uv / Size;", {"P": pos, "N": nrm, "Size": size}, K.CMOT_FLOAT2)
    d = expr(m, "TextureSampleParameter2D", -800, -100, parameter_name="Diffuse", texture=load(TEX + "/T_EDU_Concrete_D"))
    n = expr(m, "TextureSampleParameter2D", -800, 250, parameter_name="NormalMap", texture=load(TEX + "/T_EDU_Concrete_N"),
             sampler_type=unreal.MaterialSamplerType.SAMPLERTYPE_NORMAL)
    link(uv, d, "UVs")
    link(uv, n, "UVs")
    tint = expr(m, "VectorParameter", -800, -350, parameter_name="Tint", default_value=unreal.LinearColor(1, 1, 1, 1))
    macro_s = expr(m, "ScalarParameter", -1100, -350, parameter_name="MacroVariation", default_value=0.06)
    macro = custom(m, -800, -550,
                   "float a = sin(P.x*.0031 + sin(P.y*.0017)*2) + sin(P.y*.0043 + sin(P.x*.0023)*2) + sin((P.x+P.y)*.0009);\n"
                   "return 1 + a / 3 * S;", {"P": pos, "S": macro_s}, K.CMOT_FLOAT1)
    m1, m2 = expr(m, "Multiply", -450, -200), expr(m, "Multiply", -250, -200)
    link(d, m1, "A", "RGB")
    link(tint, m1, "B")
    link(m1, m2, "A")
    link(macro, m2, "B")
    output(m2, MP.MP_BASE_COLOR)
    strength = expr(m, "ScalarParameter", -800, 550, parameter_name="NormalStrength", default_value=1.0)
    wn = custom(m, -450, 250,
                "float3 a = abs(N);\n"
                "float3 t = a.z > 0.6 ? float3(1,0,0) : (a.x > a.y ? float3(0,1,0) : float3(1,0,0));\n"
                "float3 b = a.z > 0.6 ? float3(0,1,0) : float3(0,0,-1);\n"
                "return normalize(t * T.x * S + b * T.y * S + N * T.z);",
                {"N": nrm, "T": n, "S": strength}, K.CMOT_FLOAT3)
    output(wn, MP.MP_NORMAL)
    output(expr(m, "ScalarParameter", -450, 50, parameter_name="Roughness", default_value=0.8), MP.MP_ROUGHNESS)
    compile_or_fail(m)
    return m


def master_solid():
    m = load(MAT + "/M_EDU_Solid")
    if m:
        return m
    m = new_material("M_EDU_Solid")
    col = expr(m, "VectorParameter", -600, -100, parameter_name="Color", default_value=unreal.LinearColor(.5, .5, .5, 1))
    output(col, MP.MP_BASE_COLOR)
    for i, (name, val, prop) in enumerate([("Metallic", 0.0, MP.MP_METALLIC), ("Specular", 0.5, MP.MP_SPECULAR),
                                           ("Roughness", 0.5, MP.MP_ROUGHNESS)]):
        output(expr(m, "ScalarParameter", -600, 100 + 100 * i, parameter_name=name, default_value=val), prop)
    glow = expr(m, "ScalarParameter", -600, 420, parameter_name="Glow", default_value=0.0)
    mul = expr(m, "Multiply", -300, 380)
    link(col, mul, "A")
    link(glow, mul, "B")
    output(mul, MP.MP_EMISSIVE_COLOR)
    compile_or_fail(m)
    return m


def instance(name, parent, tex=None, color=None, two_sided=False, **scalars):
    mi = load(MAT + "/" + name)
    if not mi:
        mi = unreal.AssetToolsHelpers.get_asset_tools().create_asset(
            name, MAT, unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
    MEL.set_material_instance_parent(mi, parent)
    if tex:
        MEL.set_material_instance_texture_parameter_value(mi, "Diffuse", load(TEX + "/T_EDU_%s_D" % tex))
        MEL.set_material_instance_texture_parameter_value(mi, "NormalMap", load(TEX + "/T_EDU_%s_N" % tex))
    if color:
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


def build_materials():
    t, s = master_tile(), master_solid()
    return {
        "brick": instance("MI_EDU_Brick", t, "Brick", (.72, .66, .64), TileSize=100, Roughness=0.86),
        "concrete": instance("MI_EDU_Concrete", t, "Concrete", (.44, .44, .43), TileSize=300, Roughness=0.8),
        "plaster": instance("MI_EDU_Plaster", t, "Concrete", (.66, .62, .54), TileSize=400, Roughness=0.72, NormalStrength=0.4),
        "paver": instance("MI_EDU_Paver", t, "Paver", (.56, .55, .54), TileSize=120, Roughness=0.82),
        "asphalt": instance("MI_EDU_Asphalt", t, "Asphalt", (.52, .56, .62), TileSize=250, Roughness=0.9),
        "grass": instance("MI_EDU_Grass", t, "Grass", (.62, .52, .5), TileSize=260, Roughness=0.95, MacroVariation=0.12),
        "leaf": instance("MI_EDU_Leaf", t, "Grass", (.42, .42, .32), TileSize=110, Roughness=0.85, NormalStrength=2.0, MacroVariation=0.15),
        "leaf2": instance("MI_EDU_LeafDark", t, "Grass", (.26, .33, .3), TileSize=100, Roughness=0.85, NormalStrength=2.0, MacroVariation=0.15),
        "frond": instance("MI_EDU_Frond", s, None, (.07, .14, .03), True, Roughness=0.6, Glow=0.12),
        "bark": instance("MI_EDU_Bark", t, "Concrete", (.17, .125, .09), TileSize=70, Roughness=0.95, NormalStrength=2.0),
        "flower": instance("MI_EDU_Flower", s, None, (.65, .06, .05), Roughness=0.7),
        "glass": instance("MI_EDU_Glass", s, None, (.018, .04, .05), Roughness=0.08, Specular=1.0),
        "metal": instance("MI_EDU_MetalDark", s, None, (.045, .05, .055), Metallic=0.7, Roughness=0.42),
        "steel": instance("MI_EDU_Steel", s, None, (.56, .57, .58), Metallic=1.0, Roughness=0.35),
        "wood": instance("MI_EDU_Wood", s, None, (.13, .06, .028), Roughness=0.62),
        "white": instance("MI_EDU_RoadPaint", s, None, (.72, .72, .70), Roughness=0.75),
        "lamp": instance("MI_EDU_LampLens", s, None, (.95, .92, .82), Roughness=0.4, Glow=0.6),
        "signblue": instance("MI_EDU_SignBlue", s, None, (.02, .07, .2), Roughness=0.45),
        "flaggreen": instance("MI_EDU_FlagGreen", s, None, (0, .145, .085), True, Roughness=0.8),
        "flagred": instance("MI_EDU_FlagRed", s, None, (.91, .023, .03), True, Roughness=0.8),
    }


# ---------------------------------------------------------------- mesh kit
GP, GN, GC = unreal.GeometryScript_Primitives, unreal.GeometryScript_Normals, unreal.GeometryScript_Collision


def xf(x=0, y=0, z=0, pitch=0, yaw=0, roll=0):
    return unreal.Transform(unreal.Vector(x, y, z), unreal.Rotator(roll=roll, pitch=pitch, yaw=yaw), unreal.Vector(1, 1, 1))


def buffers(verts, normals, tris):
    b = unreal.GeometryScriptSimpleMeshBuffers()
    b.set_editor_property("vertices", [unreal.Vector(*v) for v in verts])
    b.set_editor_property("normals", [unreal.Vector(*n) for n in normals])
    b.set_editor_property("uv0", [unreal.Vector2D(v[0] / 100 + v[2] / 173, v[1] / 100 + v[2] / 100) for v in verts])
    b.set_editor_property("triangles", [unreal.IntVector(*t) for t in tris])
    return b


def ico(sub):
    t = (1 + 5 ** .5) / 2
    v = [(-1, t, 0), (1, t, 0), (-1, -t, 0), (1, -t, 0), (0, -1, t), (0, 1, t), (0, -1, -t), (0, 1, -t),
         (t, 0, -1), (t, 0, 1), (-t, 0, -1), (-t, 0, 1)]
    f = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8),
         (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    unit = lambda p: tuple(c / math.sqrt(sum(q * q for q in p)) for c in p)
    v = [unit(p) for p in v]
    for _ in range(sub):
        cache, g = {}, []

        def mid(a, b):
            k = (min(a, b), max(a, b))
            if k not in cache:
                v.append(unit(tuple(p + q for p, q in zip(v[a], v[b]))))
                cache[k] = len(v) - 1
            return cache[k]
        for a, b, c in f:
            x, y, z = mid(a, b), mid(b, c), mid(c, a)
            g += [(a, x, z), (b, y, x), (c, z, y), (x, y, z)]
        f = g
    return v, f


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def detect_flip():
    """Ask the engine which winding it treats as outward instead of assuming it."""
    v, f = ico(0)
    m = unreal.DynamicMesh()
    unreal.GeometryScript_MeshEdits.append_buffers_to_mesh(m, buffers(v, v, f), 0)
    vals = unreal.GeometryScript_MeshQueries.get_mesh_volume_area(m)
    nums = [x for x in vals if isinstance(x, float)] if isinstance(vals, tuple) else [vals]
    return min(nums) < 0


FLIP = detect_flip()


class Kit:
    def __init__(self, name, mats):
        self.name, self.slots = name, list(mats)
        self.mesh, self.col = unreal.DynamicMesh(), unreal.DynamicMesh()

    def _add(self, fn, mat, collide, *a):
        o = unreal.GeometryScriptPrimitiveOptions()
        o.set_editor_property("material_id", self.slots.index(mat))
        fn(self.mesh, o, *a)
        if collide:
            fn(self.col, o, *a)
        return self

    def box(self, mat, x0, x1, y0, y1, z0, z1, collide=True):
        return self._add(GP.append_box, mat, collide, xf((x0 + x1) / 2, (y0 + y1) / 2, z0), x1 - x0, y1 - y0, z1 - z0)

    def rbox(self, mat, x, y, z, dx, dy, dz, pitch=0, yaw=0, roll=0, collide=False):
        return self._add(GP.append_box, mat, collide, xf(x, y, z, pitch, yaw, roll), dx, dy, dz)

    def cyl(self, mat, x, y, z, r, h, r2=None, steps=10, collide=True, pitch=0, yaw=0):
        return self._add(GP.append_cone, mat, collide, xf(x, y, z, pitch, yaw), r, r if r2 is None else r2, h, steps, 0)

    def raw(self, mat, verts, normals, tris, collide=False):
        if FLIP:
            tris = [(a, c, b) for a, b, c in tris]
        for m in [self.mesh] + ([self.col] if collide else []):
            unreal.GeometryScript_MeshEdits.append_buffers_to_mesh(m, buffers(verts, normals, tris), self.slots.index(mat))
        return self

    def blob(self, mat, x, y, z, r, squash=0.8, seed=0, sub=2, rough=0.16):
        rnd = random.Random(seed)
        w = [(rnd.uniform(2, 5.5), rnd.uniform(2, 5.5), rnd.uniform(2, 5.5), rnd.uniform(0, 6)) for _ in range(4)]
        v, f = ico(sub)
        p = []
        for a, b, c in v:
            k = r * (1 + rough * sum(math.sin(a * i + b * j + c * l + q) for i, j, l, q in w) / 2)
            p.append((a * k, b * k, c * k * squash))
        n = [[0, 0, 0] for _ in p]
        for t in f:
            e = cross([q - s for q, s in zip(p[t[1]], p[t[0]])], [q - s for q, s in zip(p[t[2]], p[t[0]])])
            for i in t:
                n[i] = [q + s for q, s in zip(n[i], e)]
        out = []
        for q, s in zip(n, p):
            l = math.sqrt(sum(c * c for c in q)) or 1
            sign = 1 if sum(c * d for c, d in zip(q, s)) >= 0 else -1
            out.append(tuple(sign * c / l for c in q))
        return self.raw(mat, [(a + x, b + y, c + z) for a, b, c in p], out, f)

    def wedge(self, mat, length, width, rise):
        """Ramp climbing along +X from z=0 to z=rise."""
        L, w, h = length, width / 2, rise
        s = math.hypot(L, h)
        faces = [([(0, -w, 0), (L, -w, h), (L, w, h), (0, w, 0)], (-h / s, 0, L / s)),
                 ([(0, -w, 0), (0, w, 0), (L, w, 0), (L, -w, 0)], (0, 0, -1)),
                 ([(L, -w, 0), (L, w, 0), (L, w, h), (L, -w, h)], (1, 0, 0)),
                 ([(0, -w, 0), (L, -w, 0), (L, -w, h)], (0, -1, 0)),
                 ([(0, w, 0), (L, w, h), (L, w, 0)], (0, 1, 0))]
        v, n, t = [], [], []
        for pts, nn in faces:
            b = len(v)
            v += pts
            n += [nn] * len(pts)
            for i in range(1, len(pts) - 1):
                a = (b, b + i, b + i + 1)
                c = cross([q - r for q, r in zip(v[a[1]], v[a[0]])], [q - r for q, r in zip(v[a[2]], v[a[0]])])
                t.append(a if sum(q * r for q, r in zip(c, nn)) > 0 else (a[0], a[2], a[1]))
        # Collision uses shared corners so it forms ONE solid wedge instead of a thin plate per face
        cv = [(0, -w, 0), (0, w, 0), (L, -w, 0), (L, w, 0), (L, -w, h), (L, w, h)]
        ct = [(0, 1, 3), (0, 3, 2), (0, 4, 5), (0, 5, 1), (2, 3, 5), (2, 5, 4), (0, 2, 4), (1, 5, 3)]
        unreal.GeometryScript_MeshEdits.append_buffers_to_mesh(self.col, buffers(cv, [(0, 0, 1)] * 6, ct), 0)
        return self.raw(mat, v, n, t)

    def frond(self, mat, z, yaw, length, up, droop, width):
        ca, sa = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
        v, n, t, seg = [], [], [], 7
        for i in range(seg + 1):
            u = i / seg
            d, h = length * u, z + up * math.sin(u * 2.0) - droop * u * u
            w = width * math.sin(math.pi * min(1, 0.12 + u * 0.88)) + 2
            for side, dz in ((-1, -w * .45), (0, 0), (1, -w * .45)):
                v.append((d * ca - side * w * sa, d * sa + side * w * ca, h + dz))
                n.append((-side * .4 * sa, side * .4 * ca, .9))
            if i:
                b = i * 3
                for k in (0, 1):
                    t += [(b + k - 3, b + k - 2, b + k), (b + k - 2, b + k + 1, b + k)]
        return self.raw(mat, v, n, t)

    def save(self, mats):
        path = MESH + "/" + self.name
        sm = load(path)
        if not sm:
            o = unreal.GeometryScriptCreateNewStaticMeshAssetOptions()
            o.set_editor_property("enable_recompute_normals", False)
            o.set_editor_property("enable_recompute_tangents", True)
            sm = [r for r in unreal.GeometryScript_NewAssetUtils.create_new_static_mesh_asset_from_mesh(self.mesh, path, o)
                  if isinstance(r, unreal.StaticMesh)][0]
        c = unreal.GeometryScriptCopyMeshToAssetOptions()
        c.set_editor_property("enable_recompute_normals", False)
        c.set_editor_property("enable_recompute_tangents", True)
        c.set_editor_property("replace_materials", True)
        c.set_editor_property("new_materials", [mats[s] for s in self.slots])
        c.set_editor_property("new_material_slot_names", self.slots)
        unreal.GeometryScript_AssetUtils.copy_mesh_to_static_mesh(self.mesh, sm, c, unreal.GeometryScriptMeshWriteLOD())
        k = unreal.GeometryScriptCollisionFromMeshOptions()
        k.set_editor_property("method", unreal.GeometryScriptCollisionGenerationMethod.CONVEX_HULLS)
        k.set_editor_property("max_convex_hulls_per_mesh", 1)
        k.set_editor_property("simplify_hulls", False)
        k.set_editor_property("remove_fully_contained_shapes", False)
        if unreal.GeometryScript_MeshQueries.get_num_triangle_i_ds(self.col) > 0:
            GC.set_static_mesh_collision_from_mesh(self.col, sm, k, unreal.GeometryScriptSetStaticMeshCollisionOptions())
        EAL.save_loaded_asset(sm)
        return self.name, sm.get_num_triangles(0), len(self.slots)


def facade(k, fins=True, sill=120):
    k.box("concrete", -60 if fins else -5, 40, -300, 300, 0, 30)
    for s in (-1, 1):
        k.box("concrete", -20, 40, min(s * 300, s * 280), max(s * 300, s * 280), 30, 360)
        if fins:
            k.box("plaster", -58, 0, s * 140 - 6, s * 140 + 6, 30, 360, False)
    k.box("brick", 0, 24, -280, 280, 30, sill)
    k.box("glass", 16, 22, -280, 280, sill, 330)
    k.box("concrete", 0, 24, -280, 280, 330, 360)
    for y in (-277, -93, 93, 277):
        k.box("metal", 8, 24, y - 3, y + 3, sill, 330, False)
    k.box("metal", 8, 24, -280, 280, 262, 267, False)
    return k


def build_meshes(M):
    out = []
    done = lambda k: out.append(k.save(M))
    std = ("concrete", "plaster", "brick", "glass", "metal")

    done(facade(Kit("SM_EDU_FacadeBay", std)))
    done(facade(Kit("SM_EDU_GroundBay", ("concrete", "brick", "glass", "metal")), fins=False, sill=100))

    k = Kit("SM_EDU_EntranceBay", ("concrete", "glass", "metal", "steel"))
    k.box("concrete", -5, 40, -300, 300, 330, 360)
    for s in (-1, 1):
        k.box("concrete", -20, 40, min(s * 300, s * 280), max(s * 300, s * 280), 0, 330)
    k.box("glass", 14, 20, -280, 280, 0, 330)
    for y in (-277, -187, -93, 0, 93, 187, 277):
        k.box("metal", 6, 24, y - 3, y + 3, 0, 330, False)
    k.box("metal", 6, 24, -280, 280, 235, 243, False)
    for y in (-12, 12, 175, -175):
        k.box("steel", 0, 4, y - 2, y + 2, 80, 150, False)
    done(k)

    k = Kit("SM_EDU_JaliBay", ("concrete", "brick"))
    k.box("concrete", -10, 30, -300, 300, 0, 30)
    for i in range(16):
        y = -300 + i * 40 - 6 * (i == 15) + 6 * (i == 0)
        k.box("brick", 0, 20, y - 6, y + 6, 30, 360, False)
    for i in range(1, 9):
        k.box("brick", 2, 18, -300, 300, 30 + i * 37, 40 + i * 37, False)
    k.col = unreal.DynamicMesh()
    GP.append_box(k.col, unreal.GeometryScriptPrimitiveOptions(), xf(10, 0, 0), 40, 600, 360)
    done(k)

    # Stairs climb along +X. The slab they lead to forms the last riser.
    for name, width, steps in (("SM_EDU_Stairs_1600", 1600, 4), ("SM_EDU_Stairs_300", 300, 2)):
        k = Kit(name, ("concrete", "steel"))
        for i in range(steps):
            k.box("concrete", i * 35, steps * 35, -width / 2, width / 2, 0, 15 * (i + 1))
        if width > 400:
            for s in (-1, 1):
                for x, z in ((5, 15), (steps * 35 - 5, 15 * steps)):
                    k.cyl("steel", x, s * (width / 2 - 15), z, 2.5, 90, collide=False)
                L = steps * 35 - 10
                a = math.degrees(math.atan2(15 * steps - 15, L))
                k.rbox("steel", 5 + L / 2, s * (width / 2 - 15), 15 + 90 + (15 * steps - 15) / 2, math.hypot(L, 15 * steps - 15) + 10, 5, 5, pitch=a)
        done(k)

    k = Kit("SM_EDU_Ramp_900", ("concrete", "steel"))
    k.wedge("concrete", 900, 200, 75)
    a = math.degrees(math.atan2(75, 900))
    for s in (-1, 1):
        for i in range(7):
            x = 10 + i * 146
            k.cyl("steel", x, s * 94, x / 12, 2.5, 90, collide=False)
        for h in (50, 90):
            k.rbox("steel", 450, s * 94, 37.5 + h, 890, 5, 5, pitch=a)
    done(k)

    k = Kit("SM_EDU_WallBay", ("brick", "concrete"))
    k.box("concrete", -14, 14, -250, 250, 0, 25)
    k.box("brick", -10, 10, -250, 250, 25, 210)
    k.box("concrete", -16, 16, -250, 250, 210, 222)
    k.box("brick", -24, 24, -274, -226, 0, 245)
    k.box("concrete", -30, 30, -280, -220, 245, 258)
    done(k)

    k = Kit("SM_EDU_FenceBay", ("brick", "concrete", "metal"))
    k.box("brick", -10, 10, -250, 250, 0, 70)
    k.box("concrete", -16, 16, -250, 250, 70, 80)
    k.box("brick", -24, 24, -274, -226, 0, 245)
    k.box("concrete", -30, 30, -280, -220, 245, 258)
    for z in (95, 215):
        k.box("metal", -3, 3, -226, 226, z, z + 5, False)
    for i in range(24):
        y = -222 + i * 19.3
        k.box("metal", -1.5, 1.5, y - 1.5, y + 1.5, 80, 232, False)
    GP.append_box(k.col, unreal.GeometryScriptPrimitiveOptions(), xf(0, 0, 80), 6, 456, 150)
    done(k)

    # Gate: 8 m vehicle opening with a 2 m pedestrian opening on each side.
    k = Kit("SM_EDU_Gate", ("brick", "concrete", "signblue", "plaster"))
    for s in (-1, 1):
        k.box("brick", -60, 60, s * 460 - 60, s * 460 + 60, 0, 560)
        k.box("concrete", -70, 70, s * 460 - 70, s * 460 + 70, 0, 40)
        k.box("brick", -45, 45, s * 765 - 45, s * 765 + 45, 0, 330)
        k.box("concrete", -55, 55, s * 765 - 55, s * 765 + 55, 330, 348)
        k.box("concrete", -40, 40, min(s * 520, s * 720), max(s * 520, s * 720), 270, 300)
    k.box("concrete", -80, 80, -560, 560, 560, 590)
    k.box("signblue", -42, 42, -400, 400, 455, 560)
    k.box("plaster", -50, 50, -400, 400, 440, 455)
    done(k)

    k = Kit("SM_EDU_GateLeaf", ("metal",))
    k.box("metal", -3, 3, 0, 385, 12, 20)
    k.box("metal", -3, 3, 0, 385, 205, 213)
    k.box("metal", -3, 3, 0, 385, 100, 106, False)
    for i in range(20):
        y = 4 + i * 19.8
        k.box("metal", -2, 2, y - 2, y + 2, 12, 225, False)
    k.col = unreal.DynamicMesh()
    GP.append_box(k.col, unreal.GeometryScriptPrimitiveOptions(), xf(0, 192, 0), 8, 385, 225)
    done(k)

    k = Kit("SM_EDU_GuardBooth", ("brick", "glass", "concrete", "metal"))
    k.box("concrete", -150, 150, -150, 150, 0, 15)
    k.box("brick", -130, 130, -130, 130, 15, 110)
    k.box("glass", -126, 126, -126, 126, 110, 230)
    for sx in (-1, 1):
        for sy in (-1, 1):
            k.box("metal", sx * 126 - 6, sx * 126 + 6, sy * 126 - 6, sy * 126 + 6, 110, 230, False)
    k.box("concrete", -175, 175, -175, 175, 230, 252)
    done(k)

    # Stylised low-poly trees; only the trunk collides so the camera and player are not blocked by leaves.
    k = Kit("SM_EDU_Tree_Shade", ("bark", "leaf", "flower"))
    k.cyl("bark", 0, 0, -10, 24, 330, 15)
    for i, (p, y) in enumerate(((38, 20), (42, 140), (36, 260))):
        k.cyl("bark", 0, 0, 250, 11, 210, 5, 7, False, pitch=-p, yaw=y)
    k.blob("leaf", 0, 0, 520, 175, 0.75, seed=1, rough=0.22)
    for i in range(11):
        a, ring = i * 2.4, 95 + 85 * (i % 3) / 2
        k.blob("leaf", ring * math.cos(a), ring * math.sin(a), 440 + 62 * ((i * 5) % 4) - ring * .2, 88 + 9 * (i % 4), 0.78,
               seed=i + 2, sub=2 if i % 2 else 1, rough=0.26)
    for i in range(9):
        a = i * 2.4
        k.blob("flower", 150 * math.cos(a), 150 * math.sin(a), 600 + 40 * math.sin(i * 1.7), 30, 0.7, 50 + i, 1, 0.3)
    done(k)

    k = Kit("SM_EDU_Tree_Tall", ("bark", "leaf2"))
    k.cyl("bark", 0, 0, -10, 20, 420, 11)
    for i in range(12):
        a, t = i * 2.4, i / 11
        ring = 62 * (1 - t)
        k.blob("leaf2", ring * math.cos(a), ring * math.sin(a), 370 + 440 * t, 118 - 55 * t, 0.95, seed=20 + i, sub=2 if i % 3 == 0 else 1, rough=0.26)
    done(k)

    k = Kit("SM_EDU_Palm", ("bark", "frond"))
    k.cyl("bark", 0, 0, -10, 21, 90, 16)
    k.cyl("bark", 0, 0, 80, 16, 660, 11)
    k.cyl("frond", 0, 0, 735, 13, 80, 8, 8, False)
    for i in range(13):
        k.frond("frond", 800, i * 137.5, 300 + 25 * (i % 3), 110 - 45 * (i % 2), 150 + 60 * (i % 3), 38)
    done(k)

    k = Kit("SM_EDU_Hedge", ("leaf2",))
    for i in range(4):
        k.blob("leaf2", 0, -112 + i * 75, 38, 52, 0.85, 30 + i, 1, 0.12)
    GP.append_box(k.col, unreal.GeometryScriptPrimitiveOptions(), xf(0, 0, 0), 70, 300, 75)
    done(k)

    k = Kit("SM_EDU_Planter", ("concrete", "leaf", "flower"))
    k.box("concrete", -60, 60, -150, 150, 0, 48)
    for i in range(4):
        k.blob("leaf", 0, -105 + i * 70, 62, 45, 0.75, 40 + i, 1)
    for i in range(10):
        k.blob("flower", 26 * math.sin(i * 2.1), -120 + i * 26, 92, 8, 0.8, 70 + i, 0)
    done(k)

    # Square seat-height planter for a shade tree.
    k = Kit("SM_EDU_TreeSeat", ("concrete", "wood", "grass"))
    for x0, x1, y0, y1 in ((-160, 160, -160, -115), (-160, 160, 115, 160), (-160, -115, -115, 115), (115, 160, -115, 115)):
        k.box("concrete", x0, x1, y0, y1, 0, 40)
        k.box("wood", x0 + 2, x1 - 2, y0 + 2, y1 - 2, 40, 45)
    k.box("grass", -115, 115, -115, 115, 0, 34)
    done(k)

    k = Kit("SM_EDU_Bench", ("wood", "metal"))
    for i in range(4):
        k.box("wood", -22 + i * 11.5, -12.5 + i * 11.5, -90, 90, 42, 46, False)
    for i in range(3):
        k.rbox("wood", 27 + i * 3, 0, 56 + i * 12, 3, 180, 9.5, pitch=-14)
    for y in (-70, 70):
        k.box("metal", -20, -15, y - 3, y + 3, 0, 42, False)
        k.box("metal", 18, 23, y - 3, y + 3, 0, 42, False)
        k.box("metal", -20, 23, y - 3, y + 3, 37, 42, False)
        k.rbox("metal", 29, y, 40, 4, 6, 50, pitch=-14)
    GP.append_box(k.col, unreal.GeometryScriptPrimitiveOptions(), xf(5, 0, 0), 56, 180, 46)
    GP.append_box(k.col, unreal.GeometryScriptPrimitiveOptions(), xf(31, 0, 46), 10, 180, 44)
    done(k)

    # Lamp arm reaches along +X.
    k = Kit("SM_EDU_StreetLight", ("metal", "lamp", "concrete"))
    k.cyl("concrete", 0, 0, 0, 20, 18)
    k.cyl("metal", 0, 0, 18, 8, 520, 5)
    k.box("metal", 0, 120, -4, 4, 520, 528, False)
    k.box("metal", 70, 135, -13, 13, 512, 522, False)
    k.box("lamp", 74, 131, -10, 10, 509, 512, False)
    done(k)

    k = Kit("SM_EDU_SignBoard", ("metal", "signblue"))
    for y in (-95, 95):
        k.box("metal", -4, 4, y - 4, y + 4, 0, 210)
    k.box("signblue", -4, 4, -120, 120, 95, 215)
    done(k)

    k = Kit("SM_EDU_Bollard", ("steel", "metal"))
    k.cyl("metal", 0, 0, 0, 9, 75)
    k.cyl("steel", 0, 0, 75, 9.5, 10)
    done(k)

    # Bangladesh flag: 10:6, disc radius = length/5, disc centre 9/20 from the hoist.
    k = Kit("SM_EDU_Flagpole", ("steel", "flaggreen", "flagred", "concrete"))
    k.box("concrete", -120, 120, -120, 120, 0, 30)
    k.box("concrete", -80, 80, -80, 80, 30, 60)
    k.cyl("steel", 0, 0, 60, 6, 900, 4)
    k.box("flaggreen", -1, 1, 6, 256, 800, 950, False)
    k._add(GP.append_cylinder, "flagred", False, xf(0, 6 + 112.5, 875, 90, 0, 0), 50, 4, 28, 0, True, unreal.GeometryScriptPrimitiveOriginMode.CENTER)
    done(k)

    k = Kit("SM_EDU_StageCanopy", ("metal", "plaster", "wood"))
    for x in (-650, 650):
        for y in (-240, 240):
            k.cyl("metal", x, y, 0, 10, 390, 10)
    k.box("plaster", -740, 740, -330, 330, 390, 412)
    k.box("wood", -730, 730, -320, 320, 384, 390, False)
    done(k)
    return out
