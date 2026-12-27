"""Unreal Editor (Python): foliage of the visual upgrade in L_EDU_Slice01.
    assets(); then dress() or dress(undo=True)
The old plant shapes stay where they are as the dark inside of the new plants, so outlines, positions and collision do not change.
Leaves are placed on exactly the shapes recorded in plants.json. Everything new carries the actor tag S01_Foliage."""
import json
import math
import random
import unreal

T = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()) + "Tools/EDU_Slice01/"
S = {"__name__": "surf"}; exec(compile(open(T + "surfaces.py").read(), "surfaces.py", "exec"), S)
ROOT, LEVEL, PH, EAL, MEL, AT, C = (S[k] for k in ("ROOT", "LEVEL", "PH", "EAL", "MEL", "AT", "C"))
TAG, U, V = "S01_Foliage", 145.0, unreal.Vector
MESHES = ["Clump_A", "Clump_B", "Clump_C", "HedgeClump_A", "HedgeClump_B", "Tree_Shade", "Tree_Shade2", "Tree_Tall", "Cycad", "Pot_Narrow", "Pot_Broad", "Grass_A", "Grass_B"]
GOLD = math.pi * (3 - math.sqrt(5))


def leaf_master():
    m = S["Mat"]("M_S01_Leaf"); F1, F3 = S["F1"], S["F3"]
    m.m.set_editor_property("two_sided", True); m.m.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_TWO_SIDED_FOLIAGE); m.m.set_editor_property("tangent_space_normal", True)
    for k in ("used_with_nanite", "used_with_instanced_static_meshes"): m.m.set_editor_property(k, True)
    d = m.e("TextureSampleParameter2D", -1100, parameter_name="Leaf", texture=S["tx"]("Leaf_D")); r, v = m.e("PerInstanceRandom"), m.e("VertexColor")
    col = m.code("float g=dot(D,float3(.3,.59,.11)); float3 c=lerp(g.xxx,D,Sat)*lerp(Tint,Tint2,frac(R*7.3))*(1+(R-.5)*Var); c*=1+.18*sin(P.x*.011+sin(P.y*.007)*2);\n"
                 "return c*lerp(Deep,1,saturate(A));", F3, D=d, R=r, A=v, P=m.P, Sat=m.num("Saturation", 1.15), Tint=m.col("Tint", .62, .78, .42), Tint2=m.col("Tint2", .78, .84, .42), Var=m.num("Variation", .35), Deep=m.num("Depth", .22))
    B = S["B"]; mul = B["expr"](m.m, "Multiply", -300, 400); B["link"](col, mul, "A"); B["link"](m.col("Through", .55, .62, .22), mul, "B")
    m.done(BASE_COLOR=col, SUBSURFACE_COLOR=mul, ROUGHNESS=m.num("Roughness", .62), SPECULAR=m.num("Specular", .22))
    g = S["Mat"]("M_S01_Grass"); r, v = g.e("PerInstanceRandom"), g.e("VertexColor")                     # lit like the ground it stands on, so it does not look like dark sticks
    for k in ("used_with_nanite", "used_with_instanced_static_meshes"): g.m.set_editor_property(k, True)
    g.m.set_editor_property("two_sided", True); w = g.tex("Wear", g.code("return P.xy/Size;", S["F2"], P=g.P, Size=g.num("WearSize", 1500)), "Wear", "M")
    g.done(BASE_COLOR=g.code("float b=frac(sin(dot(floor(P.xy/2.5),float2(12.9,78.2)))*43758.5); return lerp(Tint,Tint2,saturate(b*.6+W.g*.5+W.r-.55))*(.8+.4*frac(b*7+R))*lerp(Deep,1,A);", F3, P=g.P, R=r, W=w, A=v,
           Tint=g.col("Tint", .235, .225, .082), Tint2=g.col("Tint2", .36, .27, .125), Deep=g.num("Depth", .55)), NORMAL=g.code("return normalize(float3(0,0,1)+N*.12);", F3, N=g.N), ROUGHNESS=g.num("Roughness", .9), SPECULAR=g.num("Specular", .1))
    h = S["Mat"]("M_S01_Hidden"); h.m.set_editor_property("blend_mode", unreal.BlendMode.BLEND_MASKED); h.done(OPACITY_MASK=h.num("Show", 0))


def assets():
    t = unreal.AssetImportTask()
    for k, v in dict(filename=S["plain"](PH + "shrub_04/textures/shrub_04_diff_2k.jpg", "T_S01_Leaf_D"), destination_path=ROOT + "/Textures", destination_name="T_S01_Leaf_D", automated=True, replace_existing=True, save=True).items(): t.set_editor_property(k, v)
    AT.import_asset_tasks([t]); leaf_master(); mi = S["mi"]; L = "M_S01_Leaf"
    mi("Leaf", L, Tint=(.42, .60, .27), Tint2=(.58, .68, .29)); mi("LeafDark", L, Tint=(.40, .56, .27), Tint2=(.52, .64, .30)); mi("LeafHedge", L, Tint=(1.25, 1.30, .42), Tint2=(1.6, 1.42, .45)); mi("LeafYellow", L, Tint=(1.5, 1.35, .42), Tint2=(1.15, 1.2, .40))
    mi("LeafRed", L, Tint=(3.6, .45, .38), Tint2=(1.9, .50, .30), Saturation=.3); mi("LeafOrange", L, Tint=(4.6, 2.1, .35), Tint2=(3.4, 1.9, .40), Saturation=.4); mi("LeafFlower", L, Tint=(1.35, .55, 1.5), Tint2=(1.6, .7, 1.6), Saturation=.1)
    mi("LeafCycad", L, Tint=(.40, .62, .30), Tint2=(.46, .66, .30), Specular=.4, Roughness=.45); mi("GrassBlade", "M_S01_Grass", Tint=(.205, .190, .070), Tint2=(.31, .225, .100))
    mi("Core", "M_S01_Surface", "Lawn", TileSize=110, Tint=(.07, .15, .085), Specular=.03, NormalStrength=1.5, MacroVariation=.2, RainMarks=0, Dust=0)
    mi("Bark", "M_S01_Surface", "Moss", TileSize=90, Tint=(.55, .47, .38), Saturation=.6, NormalStrength=1.6, RainMarks=.5, Dust=0); mi("Hidden", "M_S01_Hidden")
    E = {"__name__": "entrance"}; exec(compile(open(T + "../EDU_RealEntrance/build_level.py").read(), "build_level.py", "exec"), E); out = {}
    for n in MESHES:
        a = E["run_import"](T + "fbx/SM_S01_%s.fbx" % n, ROOT + "/Meshes", "SM_S01_" + n)
        for i, s in enumerate(a.static_materials): a.set_material(i, unreal.load_asset(ROOT + "/Materials/MI_S01_" + ("Bark" if "Bark" in str(s.material_slot_name) else "GrassBlade" if "Grass" in n else "LeafCycad" if n == "Cycad" else "LeafDark" if "Tree" in n else "Leaf")))
        ns = a.get_editor_property("nanite_settings"); ns.set_editor_property("enabled", True)
        try: ns.set_editor_property("shape_preservation", unreal.NaniteShapePreservation.PRESERVE_AREA)       # far leaves keep their area instead of thinning out
        except Exception as e: out["preserve"] = str(e)[:120]
        a.set_editor_property("nanite_settings", ns); a.get_editor_property("body_setup").set_editor_property("collision_trace_flag", unreal.CollisionTraceFlag.CTF_USE_SIMPLE_AS_COMPLEX)
        EAL.save_loaded_asset(a, False); b = a.get_bounding_box(); out[n] = [round(b.max.x - b.min.x), round(b.max.y - b.min.y), round(b.max.z - b.min.z)]
    return out


# ---------------------------------------------------------------- positions
def quat(z, roll):
    return unreal.MathLibrary.make_rot_from_zx(z, V(math.cos(roll), math.sin(roll), .01))


class Out:
    def __init__(s): s.d, s.R = {}, random.Random(5)

    def put(s, mesh, tint, p, z, scale, sz=None, up=False):
        """p in units of 1.45 m (north, west, up), z = direction in the same axes"""
        w = V(z[1], z[0], z[2]); roll = s.R.uniform(0, 6.28)
        rot = unreal.Rotator(roll=0, pitch=0, yaw=math.degrees(roll)) if up else quat(w, roll)
        s.d.setdefault((mesh, tint), []).append(unreal.Transform(V(p[1] * U, p[0] * U, p[2] * U), rot, V(scale, scale, sz or scale)))

    def bush(s, tint, x, y, z, r, h, *_):
        """Leaf clumps over the rounded shape that stands there now: widest at a third of the height."""
        prof = lambda k: math.sqrt(max(0, 1 - ((k - .36) / .64) ** 2)) if k > .36 else .62 + .38 * math.sqrt(k / .36)
        size = min(1.0, max(.42, r / .46)); gap = .088 * size                       # small plants get small leaves
        n = max(6, int((2 * math.pi * r * h * .85 + math.pi * r * r * .5) / gap ** 2))
        for i in range(n):
            k = (i + .5) / n; q = prof(k); a = i * GOLD + s.R.uniform(-.2, .2); e = .04
            slope = (prof(min(1, k + e)) - prof(max(0, k - e))) / (min(1, k + e) - max(0, k - e)) * r / h
            nz = -slope / math.sqrt(1 + slope * slope); nh = math.sqrt(max(0, 1 - nz * nz)); d = s.R.uniform(.93, 1.05)
            j = lambda: s.R.uniform(-.28, .28)
            s.put("Clump_" + "ABC"[i % 3], tint, (x + r * q * d * math.cos(a), y + r * q * d * math.sin(a), z + h * k * d), (nh * math.cos(a) + j(), nh * math.sin(a) + j(), nz + .1 + j()), size * s.R.uniform(.85, 1.25))

    def slab(s, tint, a, b, w, h, gap=.125):
        """Clipped hedge between two points (x, y, z): both sides, top and ends."""
        L = math.dist(a[:2], b[:2]); ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L; nx, ny = -uy, ux
        at = lambda t, c, u: (a[0] + ux * t + nx * c, a[1] + uy * t + ny * c, a[2] + (b[2] - a[2]) * t / L + u)
        j = lambda q=.18: s.R.uniform(-q, q); m = max(1, round(L / gap)); rows, cols = max(1, round(h / gap)), max(1, round(w / gap))
        for i in range(m):
            t = (i + .5) / m * L
            for k in range(rows):
                for g in (-1, 1): s.put("HedgeClump_" + "AB"[(i + k) % 2], tint, at(t + j(.04), g * w * .5, h * (k + .45) / rows), (nx * g + j(), ny * g + j(), .15 + j()), s.R.uniform(.85, 1.1))
            for k in range(cols): s.put("HedgeClump_" + "AB"[(i + k) % 2], tint, at(t + j(.04), w * ((k + .5) / cols - .5), h * .985), (j(.12), j(.12), 1), s.R.uniform(.85, 1.1))
        for t, g in ((0, -1), (L, 1)):
            for k in range(rows):
                for c in range(cols): s.put("HedgeClump_A", tint, at(t, w * ((c + .5) / cols - .5), h * (k + .5) / rows), (ux * g + j(), uy * g + j(), .1), .95)


TINT = dict(leaf="Leaf", hedge="LeafHedge", yellowleaf="LeafYellow", redleaf="LeafRed", orangeleaf="LeafOrange", flower="LeafFlower")


def plants(o):
    D = json.load(open(T + "plants.json")); n = 0
    for q in D["plants"]:
        a, t = q["a"], TINT.get(q["mat"])
        if q["kind"] == "blob": o.bush(t, *a[:5])
        elif q["kind"] == "sprig":
            n += 1; x, y, z, r, h = a[:5]; o.put("Pot_Broad" if t in ("LeafRed", "LeafOrange") or n % 3 == 0 else "Pot_Narrow", t, (x, y, z), (0, 0, 1), r * 1.45 * 1.1, h * 1.45 * 1.05, up=True)
        elif q["kind"] == "cycad":
            x, y, z, r = a[:4]; o.put("Cycad", "LeafCycad", (x, y, z + (a[4] if len(a) > 4 else .3)), (0, 0, 1), r * 1.45, up=True)
        elif q["kind"] == "hedge":
            for p0, p1 in zip(a[0], a[0][1:]): o.slab(t, p0, p1, a[1], a[2])
    return D


def boxes(o, Z, G):
    """Hedges that were built as plain boxes: garden, road wall, letters bank, kerb. Same corner points as their generators."""
    f, e, FAR, PN = Z["field_z"], Z["edge"], Z["FAR"], Z["PATH_N"]
    c = [(-14.6, -27.0), (-20.6, -27.1), (-22.0, -16.9), (-14.4, -16.2)]
    for a, b, t, h in ((c[0], c[1], "LeafYellow", .55), (c[1], c[2], "Leaf", .75), (c[2], c[3], "LeafYellow", .55)): o.slab(t, (*a, f(a[0])), (*b, f(b[0])), .4, h)
    y = -29.5
    while y > FAR + .1:
        y1 = max(FAR, y - 1.6); q = lambda v: e(PN, v) + .29
        o.slab("Leaf", (q(y), y, f(e(PN, y), y)), (q(y1), y1, f(e(PN, y1), y1)), .3, .42); o.slab("LeafYellow", (q(y) + .03, y, f(e(PN, y), y) + .42), (q(y1) + .03, y1, f(e(PN, y1), y1) + .42), .36, .16); y = y1
    gr = Z["ground"]; rw = lambda x: -13.23 + (x - 3.65) * .09 - .22                       # road wall, then the hedge behind the far kerb
    xs = Z["span"](3.65, 8.5, 1.2)
    for x0, x1 in zip(xs, xs[1:]): o.slab("Leaf", (x0 + .12, rw(x0 + .12), gr(x0 + .12, -12)), (x1, rw(x1), gr(x1, -12)), .28, .62)
    xs = Z["span"](8.5, 38, 1.5)
    for x0, x1 in zip(xs, xs[1:]): o.slab("Leaf", (x0, -13.19, gr(x0, -12)), (x1, -13.19, gr(x1, -12)), .5, .40, .15)
    R = random.Random(5); x = 8.95                                       # the long kerb: same slope and line; lengths of the single bushes vary by themselves
    zk = lambda v: -1.19 + (v - 8.5) * .153
    while x < 26.6: o.slab("LeafHedge", (x, G["kerb_y"](x) + .31, zk(x)), (x + 1.4, G["kerb_y"](x + 1.4) + .31, zk(x + 1.4)), .36, .33); x += 1.4


def grass(o, Z):
    """Short dry grass on the field, thin where the shader shows bare earth. The same wear picture decides both."""
    n = 0; R = random.Random(9)
    W = json.load(open(T + "wear_small.json")); N = W["n"]; px = W["r"]
    w = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world(); x = -30.0
    while x < 11:
        y = -46.0
        while y < -11:
            u, v = x + R.uniform(-.2, .2), y + R.uniform(-.2, .2); X, Y = v * U, u * U
            wr = px[int(Y / 1500 % 1 * N) * N + int(X / 1500 % 1 * N)] / 255
            r = 1 - math.hypot((X + 24.5 * U) / (9.4 * U), (Y + 6 * U) / (5.6 * U)); bare = .10 + min(1, max(0, r * 1.6 + (wr - .5) * 1.5)) * .85 + (wr - .55) * .75
            garden = -22.2 < u < -14.2 and -27.3 < v < -16.0
            if garden or R.random() < bare * 1.25: y += .62; continue
            z = Z["field_z"](u, v) * U; t = None
            for dx, dy in ((48, 48), (48, -48), (-48, 48), (-48, -48), (0, 0)):                          # the whole square metre must be field: no blades through paving
                h = unreal.SystemLibrary.line_trace_single(w, V(X + dx, Y + dy, z + 150), V(X + dx, Y + dy, z - 150), unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, True, [], unreal.DrawDebugTrace.NONE, True)
                t = h.to_tuple() if h else None; m = t[10].get_material(0) if t and t[0] and t[10] else None
                if not m or m.get_name() != "MI_S01_Field": t = None; break
            if t: o.put("Grass_" + "AB"[bare > .3], "GrassBlade", (u, v, t[5].z / U), (0, 0, 1), R.uniform(.85, 1.15), R.uniform(.7, 1.25) * (1 - .4 * max(0, bare)), up=True); n += 1
            y += .62
        x += .62
    return n


# ---------------------------------------------------------------- in the level
CORES = {"Shrub", "YellowHedge", "ClippedHedge"}
HIDE = {"BananaLeaf", "Cycad", "RedLeaf", "OrangeLeaf", "PurpleFlower"}


def dress(undo=False, with_grass=True):
    act = unreal.get_editor_subsystem(unreal.EditorActorSubsystem); w = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    if w.get_outermost().get_name() != LEVEL: raise RuntimeError("Open %s first" % LEVEL)
    alla = act.get_all_level_actors(); old = [a for a in alla if a.actor_has_tag(TAG)]
    if old: act.destroy_actors(old)
    trees = [a for a in alla if isinstance(a, unreal.StaticMeshActor) and a.static_mesh_component.static_mesh and a.static_mesh_component.static_mesh.get_name().startswith("SM_EDU_Tree_")]
    for a in trees: a.static_mesh_component.set_visibility(undo); a.static_mesh_component.set_editor_property("hidden_in_game", not undo)
    S["GROUPS"]["plants"] = dict({k: "Core" for k in CORES}, **{k: "Hidden" for k in HIDE}); done = {"swapped": S["apply"]("plants", undo)[0], "trees": len(trees), "removed": len(old)}
    if undo: return done
    Z = {"__name__": "zone", "__file__": T + "../EDU_RealCampus/field_zone.py"}; exec(compile(open(Z["__file__"]).read(), "field_zone.py", "exec"), Z)
    o = Out(); plants(o); boxes(o, Z, vars(Z["G"]))
    if with_grass: done["grass"] = grass(o, Z)
    for i, a in enumerate(trees):
        k = a.static_mesh_component.static_mesh.get_name().split("_")[-1]; m = "Tree_Tall" if k == "Tall" else "Tree_Shade" + ("2" if i % 2 else "")
        o.d.setdefault((m, "LeafDark"), []).append(a.get_actor_transform())
    sub, lib = unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem), unreal.SubobjectDataBlueprintFunctionLibrary
    for (mesh, tint), tr in o.d.items():
        a = act.spawn_actor_from_class(unreal.Actor, V(0, 0, 0)); a.set_actor_label("Foliage_%s_%s" % (mesh, tint)); a.set_folder_path("Foliage"); a.set_editor_property("tags", [TAG])
        h = sub.k2_gather_subobject_data_for_instance(a)[0]; new, _ = sub.add_new_subobject(unreal.AddNewSubobjectParams(parent_handle=h, new_class=unreal.InstancedStaticMeshComponent, blueprint_context=None))
        c = lib.get_object(sub.k2_find_subobject_data_from_handle(new)); sm = unreal.load_asset(ROOT + "/Meshes/SM_S01_" + mesh); c.set_static_mesh(sm); c.set_mobility(unreal.ComponentMobility.STATIC)
        for i, s in enumerate(sm.static_materials):
            if "Bark" not in str(s.material_slot_name): c.set_material(i, unreal.load_asset(ROOT + "/Materials/MI_S01_" + tint))
        c.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION); tree = mesh.startswith("Tree")
        for k, v in dict(visible_in_ray_tracing=False, affect_distance_field_lighting=tree, affect_dynamic_indirect_lighting=tree, can_ever_affect_navigation=False, receives_decals=False).items(): c.set_editor_property(k, v)
        if "Clump" in mesh or mesh.startswith("Grass"): c.set_editor_property("cast_shadow", False)            # the solid shape inside every bush and hedge casts its shadow already
        if mesh.startswith("Grass"): c.set_cull_distances(2200, 3000)
        c.add_instances(tr, False, True); done["%s/%s" % (mesh, tint)] = c.get_instance_count()
    return done
