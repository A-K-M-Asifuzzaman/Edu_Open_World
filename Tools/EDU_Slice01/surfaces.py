"""Unreal Editor (Python): materials of the visual upgrade in /Game/EDU/Slice01. No mesh is changed.
    textures(); masters(); instances(); apply('walls') / apply('ground') / apply('walls', undo=True)
apply() only sets overrides on the copies that stand in L_EDU_Slice01; undo clears them again, so every group can be measured and removed alone."""
import os
import shutil
import unreal

ROOT, LEVEL = "/Game/EDU/Slice01", "/Game/EDU/Maps/L_EDU_Slice01"
HERE = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()) + "Tools/EDU_Slice01/textures/"
PH = os.path.expanduser("~/EDUOPENWORLD/AssetDownloads/PolyHaven/")
B = {"__name__": "kit"}
exec(compile(open(HERE + "../../EDU/build_assets.py").read().split("# ---------------------------------------------------------------- mesh kit")[0], "build_assets.py", "exec"), B)
expr, link, output, custom, MEL, EAL, MP = (B[k] for k in ("expr", "link", "output", "custom", "MEL", "EAL", "MP"))
K, AT = unreal.CustomMaterialOutputType, unreal.AssetToolsHelpers.get_asset_tools()
C = lambda *c: unreal.LinearColor(*c, 1)

# ---------------------------------------------------------------- pictures
SETS = {"Lawn": "leafy_grass", "Earth": "forrest_ground_03", "Asphalt": "asphalt_04", "Concrete": "concrete_floor_worn_001", "Moss": "concrete_moss"}


def plain(file, name):
    """Unreal writes the source path into the asset; importing from a neutral folder keeps the home folder's name out of the public project."""
    os.makedirs("/tmp/edu_import", exist_ok=True); return shutil.copy(file, "/tmp/edu_import/" + name + os.path.splitext(file)[1])


def textures(only=None):
    jobs = [(HERE + "T_S01_%s.png" % n, "T_S01_" + n, k) for n, k in (("Brick_D", "D"), ("Brick_N", "N"), ("Brick_ARM", "M"), ("Tile_D", "D"), ("Tile_N", "N"), ("Tile_ARM", "M"), ("Wear", "M"), ("Forecourt_M", "M"))]
    for n, d in SETS.items():
        jobs += [("%s%s/%s_%s_2k.jpg" % (PH, d, d, f), "T_S01_%s_%s" % (n, k), t) for f, k, t in (("diff", "D", "D"), ("nor_dx", "N", "N"), ("arm", "ARM", "M"))]
    for file, name, kind in jobs:
        if only and name not in only: continue
        t = unreal.AssetImportTask()
        for k, v in dict(filename=plain(file, name), destination_path=ROOT + "/Textures", destination_name=name, automated=True, replace_existing=True, save=False).items(): t.set_editor_property(k, v)
        AT.import_asset_tasks([t]); tex = tx(name)
        S = unreal.TextureCompressionSettings
        tex.set_editor_property("compression_settings", {"D": S.TC_DEFAULT, "N": S.TC_NORMALMAP, "M": S.TC_MASKS}[kind])
        tex.set_editor_property("srgb", kind == "D")
        if kind == "N": tex.set_editor_property("flip_green_channel", False)
        EAL.save_loaded_asset(tex)
    return len(jobs)


tx = lambda n: unreal.load_asset(ROOT + "/Textures/T_S01_" + n if not n.startswith("T_S01_") else ROOT + "/Textures/" + n)

# ---------------------------------------------------------------- shared shader pieces
# Every face is flat, so the direction along the wall follows exactly from its normal: no stretching on the block that stands 15 degrees askew.
UV = "float3 a=abs(N); float2 uv = a.z>0.6 ? P.xy : float2(dot(P.xy, normalize(float2(-N.y,N.x)+1e-5)), -P.z); return uv/Size;"
NRM = ("float3 a=abs(N); bool f=a.z>0.6; float3 t=f?float3(1,0,0):normalize(float3(-N.y,N.x,0)+1e-5); float3 b=f?float3(0,1,0):float3(0,0,-1);\n"
       "return normalize(t*T.x*S + b*T.y*S + N*T.z);")
F1, F2, F3 = K.CMOT_FLOAT1, K.CMOT_FLOAT2, K.CMOT_FLOAT3


class Mat:
    def __init__(s, name):
        s.path = ROOT + "/Materials/" + name
        if EAL.does_asset_exist(s.path):
            s.m = unreal.load_asset(s.path); MEL.delete_all_material_expressions(s.m)
        else:
            s.m = AT.create_asset(name, ROOT + "/Materials", unreal.Material, unreal.MaterialFactoryNew())
        s.m.set_editor_property("tangent_space_normal", False); s.y = -900
        s.P, s.N = s.e("WorldPosition"), s.e("VertexNormalWS")
    def e(s, cls, x=-1600, **p): s.y += 130; return expr(s.m, cls, x, s.y, **p)
    def num(s, n, v): return s.e("ScalarParameter", parameter_name=n, default_value=v)
    def col(s, n, *c): return s.e("VectorParameter", parameter_name=n, default_value=C(*c))
    def code(s, text, kind, **i): return (s.__setattr__("y", s.y + 130), custom(s.m, -700, s.y, text, i, kind))[1]
    def tex(s, n, uv, t, kind="D"):
        ST = unreal.MaterialSamplerType
        x = s.e("TextureSampleParameter2D", -1100, parameter_name=n, texture=tx(t), sampler_source=unreal.SamplerSourceMode.SSM_WRAP_WORLD_GROUP_SETTINGS,
                sampler_type={"D": ST.SAMPLERTYPE_COLOR, "N": ST.SAMPLERTYPE_NORMAL, "M": ST.SAMPLERTYPE_MASKS}[kind])
        link(uv, x, "UVs"); return x
    def done(s, **o):
        for k, v in o.items(): output(v, getattr(MP, "MP_" + k))
        B["compile_or_fail"](s.m); return s.m


def surface():
    """Walls, floors, painted parts: colour, normal, roughness picture + wear (soft clouds, rain marks on walls, dust near the ground, green tint where water runs)."""
    m = Mat("M_S01_Surface")
    uv = m.code(UV, F2, P=m.P, N=m.N, Size=m.num("TileSize", 200))
    d, n, arm = m.tex("Diffuse", uv, "Brick_D"), m.tex("NormalMap", uv, "Brick_N", "N"), m.tex("ARM", uv, "Brick_ARM", "M")
    wear = m.tex("Wear", m.code(UV, F2, P=m.P, N=m.N, Size=m.num("WearSize", 620)), "Wear", "M")
    look = m.code("float g=dot(D,float3(.3,.59,.11)); float3 c=lerp(1,lerp(g.xxx,D,Sat)/Mean,Pic)*Tint; c*=lerp(1,A.r,AO);\n"
                  "bool wall=abs(N.z)<.6; float st=wall?smoothstep(.52,.95,W.g)*smoothstep(.35,.8,W.r):0;\n"
                  "c*=1+(W.r-.5)*2*Var; c=lerp(c,c*StreakTint,st*Streak);\n"
                  "float low=wall?saturate(1-(P.z-Base)/Height):0; float dust=low*low*saturate(.35+W.b*.9)*Dust; c=lerp(c,DustColor,dust);\n"
                  "float mo=saturate((W.r-.45)*2.2)*(N.z>.6?1:low)*Moss; return lerp(c,c*float3(.55,.72,.34),mo);", F3,
                  D=d, A=arm, W=wear, N=m.N, P=m.P, Tint=m.col("Tint", 1, 1, 1), Sat=m.num("Saturation", 1), Pic=m.num("Picture", 1), Mean=m.num("PictureMean", 1), AO=m.num("Occlusion", .7), Var=m.num("MacroVariation", .08), Streak=m.num("RainMarks", .3),
                  StreakTint=m.col("RainTint", .62, .60, .56), Base=m.num("GroundZ", -440), Height=m.num("DustHeight", 70), Dust=m.num("Dust", .35), DustColor=m.col("DustColor", .30, .24, .185), Moss=m.num("Moss", 0))
    # the picture gives the colour directly; make sure a plain white one is possible for painted parts
    rough = m.code("return saturate(lerp(R0,A.g,Use)+(W.b-.5)*.12+(W.r-.5)*.10);", F1, A=arm, W=wear, R0=m.num("Roughness", .8), Use=m.num("PictureRoughness", 1))
    nn = m.code(NRM, F3, N=m.N, T=n, S=m.num("NormalStrength", 1))
    return m.done(BASE_COLOR=look, ROUGHNESS=rough, NORMAL=nn, SPECULAR=m.num("Specular", .35), METALLIC=m.num("Metallic", 0))


def glass():
    """Window glass: dark, reflecting, each pane slightly uneven, dusty towards the lower edge. Nothing behind it is invented."""
    m = Mat("M_S01_Glass")
    w = m.tex("Wear", m.code(UV, F2, P=m.P, N=m.N, Size=m.num("WearSize", 430)), "Wear", "M")
    col = m.code("return lerp(Tint,DustColor,saturate(W.r*.75+W.g*.25-.25)*Dust);", F3, W=w, Tint=m.col("Color", .012, .022, .026), DustColor=m.col("DustColor", .30, .29, .26), Dust=m.num("Dust", .12))
    nn = m.code("float3 t=normalize(float3(-N.y,N.x,0)+1e-5); return normalize(N+(t*(W.r-.5)+cross(N,t)*(W.r-.5)*.6)*S);", F3, N=m.N, W=w, S=m.num("Uneven", .012))
    return m.done(BASE_COLOR=col, NORMAL=nn, ROUGHNESS=m.code("return R0+W.r*.10*D;", F1, W=w, R0=m.num("Roughness", .06), D=m.num("DustRoughness", 1)),
                  SPECULAR=m.num("Specular", .8), METALLIC=m.num("Metallic", 0))


def ground():
    """Two natural grounds blended by their own surface relief, so grass thins out into bare earth instead of ending at a line."""
    m = Mat("M_S01_Ground")
    size = m.num("TileSize", 210)
    uv = m.code("float2 q=P.xy/Size; return q;", F2, P=m.P, Size=size)
    uv2 = m.code("float2 q=P.xy/(Size*1.73); return float2(q.x*.8-q.y*.6,q.x*.6+q.y*.8);", F2, P=m.P, Size=size)     # second scale, turned: hides the repeat
    a, a2, an, am = m.tex("GrassD", uv, "Lawn_D"), m.tex("GrassD2", uv2, "Lawn_D"), m.tex("GrassN", uv, "Lawn_N", "N"), m.tex("GrassARM", uv, "Lawn_ARM", "M")
    b, bn, bm = m.tex("EarthD", uv2, "Earth_D"), m.tex("EarthN", uv2, "Earth_N", "N"), m.tex("EarthARM", uv2, "Earth_ARM", "M")
    w = m.tex("Wear", m.code("return P.xy/Size;", F2, P=m.P, Size=m.num("WearSize", 1500)), "Wear", "M")
    k = m.code("float2 q=(P.xy-Centre.xy)/max(Radius.xy,1); float r=1-length(q);                    // worn middle of the field\n"
               "float e=saturate(Bare + saturate(r*1.6+(W.r-.5)*1.5)*Middle + (W.r-.55)*Patch);\n"
               "float h=dot(A,float3(.33,.33,.33))*2.2; return smoothstep(-.22,.22,e*1.3-.15-h*.55*(1-e)+(W.b-.5)*.22);", F1,
               P=m.P, W=w, A=a, Centre=m.col("Centre", 0, 0, 0), Radius=m.col("Radius", 1, 1, 0), Bare=m.num("Bare", .2), Middle=m.num("Middle", 0), Patch=m.num("Patches", .8))
    col = m.code("float3 g=lerp(A,A2,.35+.3*W.b)*GrassTint; g=lerp(g,g*DryTint,saturate((W.g*.5+W.r-.55)*1.6)*Dry); float3 s=B*EarthTint; return lerp(g,s,K)*(.9+.2*W.r);", F3,
                 A=a, A2=a2, B=b, W=w, K=k, GrassTint=m.col("GrassTint", 1, 1, 1), DryTint=m.col("DryTint", 1.55, 1.15, .75), Dry=m.num("Dry", .5), EarthTint=m.col("EarthTint", 1, 1, 1))
    nn = m.code("float3 t=lerp(A,B,K); return normalize(float3(1,0,0)*t.x*S+float3(0,1,0)*t.y*S+N*t.z);", F3, A=an, B=bn, K=k, N=m.N, S=m.num("NormalStrength", 1))
    ro = m.code("return lerp(A.g,B.g,K);", F1, A=am, B=bm, K=k)
    return m.done(BASE_COLOR=col, NORMAL=nn, ROUGHNESS=ro, SPECULAR=m.num("Specular", .2))


def forecourt():
    """Worn concrete of the entrance court: joints, tyre marks, dust and patches from a hand-placed map (x north -24.5..9.5, y west -15..2, units of 1.45 m)."""
    m = Mat("M_S01_Forecourt")
    uv = m.code("return P.xy/Size;", F2, P=m.P, Size=m.num("TileSize", 260))
    d, n, arm = m.tex("Diffuse", uv, "Concrete_D"), m.tex("NormalMap", uv, "Concrete_N", "N"), m.tex("ARM", uv, "Concrete_ARM", "M")
    w = m.tex("Wear", m.code("return P.xy/Size;", F2, P=m.P, Size=m.num("WearSize", 900)), "Wear", "M")
    q = m.tex("Map", m.code("return saturate(float2((P.y/145+24.5)/34,(P.x/145+15)/17));", F2, P=m.P), "Forecourt_M", "M")
    col = m.code("float g=dot(D,float3(.33,.34,.33))/.18; float3 c=Tint*lerp(1,g,Grain)*(1+(W.r-.5)*Var);\n"
                 "c=lerp(c,DustColor,Q.g*.75*Dust); c*=1-Q.r*Marks; float j=smoothstep(.12,.3,Q.b)*(1-smoothstep(.45,.6,Q.b)); float p=smoothstep(.6,.72,Q.b);\n"
                 "c*=1-j*.35; return lerp(c,c*float3(1.13,1.12,1.10),p);", F3, D=d, W=w, Q=q, Tint=m.col("Tint", .40, .305, .235), Grain=m.num("Grain", .45), Var=m.num("MacroVariation", .3),
                 Dust=m.num("Dust", .8), DustColor=m.col("DustColor", .44, .35, .27), Marks=m.num("TyreMarks", .55))
    nn = m.code("return normalize(float3(1,0,0)*T.x*S+float3(0,1,0)*T.y*S+N*T.z);", F3, N=m.N, T=n, S=m.num("NormalStrength", .7))
    return m.done(BASE_COLOR=col, NORMAL=nn, ROUGHNESS=m.code("return saturate(lerp(.92,A.g,.4)-Q.r*.18);", F1, A=arm, Q=q), SPECULAR=m.num("Specular", .3))


def masters():
    return [f().get_name() for f in (surface, glass, ground, forecourt)]


# ---------------------------------------------------------------- settings per surface
def mi(name, parent, pics=None, **p):
    path = ROOT + "/Materials/MI_S01_" + name
    i = unreal.load_asset(path) if EAL.does_asset_exist(path) else AT.create_asset("MI_S01_" + name, ROOT + "/Materials", unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
    MEL.clear_all_material_instance_parameters(i); MEL.set_material_instance_parent(i, unreal.load_asset(ROOT + "/Materials/" + parent))
    if pics:
        for k, s in (("Diffuse", "D"), ("NormalMap", "N"), ("ARM", "ARM")): MEL.set_material_instance_texture_parameter_value(i, k, tx("%s_%s" % (pics, s)))
    for k, v in p.items():
        (MEL.set_material_instance_vector_parameter_value(i, k, C(*v)) if isinstance(v, tuple) else MEL.set_material_instance_scalar_parameter_value(i, k, v))
    MEL.update_material_instance(i); EAL.save_loaded_asset(i); return i


def instances():
    s = "M_S01_Surface"; con = dict(pics="Concrete", TileSize=240, Saturation=.15)
    mi("Brick", s, "Brick", TileSize=200, NormalStrength=.8, MacroVariation=.09, RainMarks=.35, Dust=.35)
    mi("Panel", s, Tint=(.84, .85, .84), Picture=.05, PictureMean=.2, NormalStrength=.02, PictureRoughness=.15, Roughness=.42, Occlusion=.1, MacroVariation=.045, RainMarks=.30, Dust=.0, RainTint=(.74, .73, .69), **con)
    mi("Plaster", s, Tint=(.78, .77, .73), Picture=.3, PictureMean=.2, NormalStrength=.15, PictureRoughness=.3, Roughness=.8, Occlusion=.2, MacroVariation=.09, RainMarks=.75, Dust=.75, DustHeight=55, Moss=.35, **con)
    mi("Concrete", s, Tint=(1.9, 1.82, 1.65), NormalStrength=.6, RainMarks=.6, Dust=.4, MacroVariation=.14, Moss=.35, **con)
    mi("RoofConcrete", s, "Moss", TileSize=300, Tint=(1.15, 1.15, 1.1), Saturation=.5, NormalStrength=.7, MacroVariation=.25, RainMarks=.6)
    mi("Granite", s, Tint=(.33, .33, .35), NormalStrength=.25, PictureRoughness=.35, Roughness=.38, MacroVariation=.12, RainMarks=.2, Dust=.55, Specular=.5, **con)
    mi("EntranceTile", s, "Tile", TileSize=240, MacroVariation=.1, RainMarks=0, Dust=0, Specular=.5)
    mi("Glass", "M_S01_Glass", Dust=.05, Uneven=.004, DustRoughness=.35)
    mi("CanopyGlass", "M_S01_Glass", Color=(.10, .17, .18), Dust=.35, Uneven=.006, Roughness=.12)
    mi("Asphalt", s, "Asphalt", TileSize=300, Tint=(.72, .69, .65), Saturation=.6, NormalStrength=.8, MacroVariation=.10, RainMarks=0, Dust=0)
    mi("Forecourt", "M_S01_Forecourt")
    g = "M_S01_Ground"
    mi("Field", g, Bare=.10, Middle=.85, Patches=.75, Centre=(-24.5 * 145, -6 * 145, 0), Radius=(9.4 * 145, 5.6 * 145, 0), Dry=.55, DryTint=(1.10, .80, .55), GrassTint=(.64, .67, .47), EarthTint=(.70, .62, .47))
    mi("Lawn", g, Bare=.03, Patches=.25, Dry=.12, GrassTint=(.42, .60, .34))
    mi("Soil", g, Bare=.95, Patches=.3, EarthTint=(.72, .62, .52))


# old material (name in the level now) -> new one
GROUPS = {
    "walls": {"Brick": "Brick", "PaintedPanel": "Panel", "PaintedSoffit": "Panel", "WhitePlaster": "Plaster", "PaintedKerb": "Plaster", "Concrete": "Concrete", "WalkwayPaving": "Concrete", "EntrancePaving": "EntranceTile",
              "RoofConcrete": "RoofConcrete", "RoofEdge": "Concrete", "BlackStone": "Granite", "DarkGlass": "Glass", "CanopyGlass": "CanopyGlass"},
    "ground": {"WornForecourt": "Forecourt", "ForecourtConcrete": "Forecourt", "RoadSurface": "Asphalt", "FieldGrass": "Field", "DryGrass": "Field", "BareGround": "Field", "Grass": "Lawn", "Soil": "Soil"}}


def apply(group, undo=False):
    """Swaps materials on the placed copies. The original name is kept as a tag on the component, so undo restores exactly what was there."""
    w = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    if w.get_outermost().get_name() != LEVEL: raise RuntimeError("Open %s first" % LEVEL)
    G, n, left = GROUPS[group], 0, {}
    for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors():
        for c in a.get_components_by_class(unreal.StaticMeshComponent):
            tags = [str(t) for t in c.component_tags]
            for i in range(c.get_num_materials()):
                m = c.get_material(i)
                if not m: continue
                mark, old = "S01|%s|%d|" % (group, i), [t for t in tags if t.startswith("S01|%s|%d|" % (group, i))]
                if undo:
                    if old: c.set_material(i, unreal.load_asset(old[0].split("|")[3])); tags.remove(old[0]); n += 1
                    continue
                key = m.get_name().split("_", 2)[-1]
                if m.get_name().startswith("MI_REAL_") and key in G:
                    tags.append(mark + m.get_path_name()); c.set_material(i, unreal.load_asset(ROOT + "/Materials/MI_S01_" + G[key])); n += 1
                elif not m.get_name().startswith("MI_S01"): left[m.get_name()] = left.get(m.get_name(), 0) + 1
            c.set_editor_property("component_tags", tags)
    return n, left
