"""Lays out the CONCEPTUAL EDU campus in L_EDU_Prototype. Runs inside the Unreal Editor (Python).
This is an invented layout for gameplay prototyping. It is NOT a survey of East Delta University.
Re-running replaces only actors carrying the EDU_Generated tag. Units: cm. +X = from the gate into campus."""
import math
import random
import unreal

LEVEL = "/Game/EDU/Maps/L_EDU_Prototype"
TAG = "EDU_Generated"
AS = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
CUBE = unreal.load_asset("/Engine/BasicShapes/Cube")
V, R = unreal.Vector, unreal.Rotator
count = {}


def mat(n):
    a = unreal.load_asset("/Game/EDU/Materials/MI_EDU_" + n)
    if not a:
        raise RuntimeError("missing material " + n)
    return a


def mesh(n):
    a = unreal.load_asset("/Game/EDU/Meshes/SM_EDU_" + n)
    if not a:
        raise RuntimeError("missing mesh " + n)
    return a


def tidy(a, label, folder):
    count[label] = count.get(label, 0) + 1
    a.set_actor_label("EDU_%s_%03d" % (label, count[label]))
    a.set_folder_path("EDU/" + folder)
    a.set_editor_property("tags", [TAG])
    return a


def place(name, x, y, z=0, yaw=0, scale=1.0, folder="Props", label=None):
    a = AS.spawn_actor_from_class(unreal.StaticMeshActor, V(x, y, z), R(roll=0, pitch=0, yaw=yaw))
    a.static_mesh_component.set_static_mesh(mesh(name))
    a.set_actor_scale3d(V(scale, scale, scale))
    return tidy(a, label or name, folder)


def slab(material, x0, x1, y0, y1, z0, z1, folder, label, shadow=True):
    a = AS.spawn_actor_from_class(unreal.StaticMeshActor, V((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))
    c = a.static_mesh_component
    c.set_static_mesh(CUBE)
    a.set_actor_scale3d(V((x1 - x0) / 100, (y1 - y0) / 100, (z1 - z0) / 100))
    c.set_material(0, mat(material))
    if not shadow:
        c.set_editor_property("cast_shadow", False)
    return tidy(a, label, folder)


def text(s, x, y, z, yaw, size, folder="Signage", color=(255, 255, 255)):
    """Text reads correctly for someone looking along the opposite of its yaw direction."""
    a = AS.spawn_actor_from_class(unreal.TextRenderActor, V(x, y, z), R(roll=0, pitch=0, yaw=yaw))
    t = a.text_render
    t.set_text(s)
    t.set_world_size(size)
    t.set_text_render_color(unreal.Color(r=color[0], g=color[1], b=color[2], a=255))
    t.set_horizontal_alignment(unreal.HorizTextAligment.EHTA_CENTER)
    t.set_vertical_alignment(unreal.VerticalTextAligment.EVRTA_TEXT_CENTER)
    t.set_editor_property("cast_shadow", False)
    return tidy(a, "Text", folder)


def sign(lines, x, y, z=0, yaw=0, sizes=None, folder="Signage"):
    """Board whose front faces -X at yaw 0; same text on the back."""
    place("SignBoard", x, y, z, yaw, folder=folder)
    fx, fy = -math.cos(math.radians(yaw)), -math.sin(math.radians(yaw))
    n = len(lines)
    for i, s in enumerate(lines):
        h = z + 155 + (n - 1) * 15 - i * 30
        for k in (1, -1):
            text(s, x + k * fx * 5, y + k * fy * 5, h, yaw + (180 if k == 1 else 0), (sizes or [20] * n)[i], folder)


# ---------------------------------------------------------------- areas
def ground():
    f = "Ground"
    slab("Grass", -9000, 21000, -14000, 14000, -100, 0, f, "Grass", False)
    # Public road, main drive, cross road, parking
    slab("Asphalt", -1500, -500, -7000, 7000, -20, 3, f, "PublicRoad", False)
    slab("Asphalt", -500, 3200, -350, 350, -20, 3, f, "MainDrive", False)
    slab("Asphalt", 3200, 3900, -4300, 4300, -20, 3, f, "CrossRoad", False)
    slab("Asphalt", 1900, 3200, -4300, -2700, -20, 3, f, "Parking", False)
    for i in range(24):
        y = -6900 + i * 600
        slab("RoadPaint", -1007, -993, y, y + 300, 2, 4, f, "LaneMark", False)
    for i in range(6):
        x = 250 + i * 480
        slab("RoadPaint", x, x + 220, -6, 6, 2, 4, f, "LaneMark", False)
    for i in range(6):
        slab("RoadPaint", 2050, 2600, -4250 + i * 300, -4240 + i * 300, 2, 4, f, "ParkingLine", False)
    for i in range(7):
        y = -300 + i * 95
        slab("RoadPaint", 3270, 3830, y, y + 45, 2, 4, f, "Crosswalk", False)
    # Sidewalks (12 cm kerb) either side of the drive and the road
    for s in (-1, 1):
        a, b = sorted((s * 350, s * 380))
        slab("Concrete", 90, 3200, a, b, -20, 16, f, "Kerb", False)
        a, b = sorted((s * 380, s * 700))
        slab("Paver", 90, 3200, a, b, -20, 15, f, "Sidewalk", False)
        a, b = sorted((s * 560, s * 7000))
        slab("Paver", -500, -80, a, b, -20, 15, f, "Sidewalk", False)
        a, b = sorted((s * 560, s * 720))
        slab("Paver", -80, 90, a, b, -20, 15, f, "Sidewalk", False)
    slab("Paver", 3900, 7700, -2000, 2000, -20, 15, f, "Plaza", False)
    # Paths: amphitheatre, garden, around the building
    slab("Paver", 4100, 6700, 2000, 3500, -20, 15, f, "AmphiFloor", False)
    slab("Paver", 5250, 5550, -4500, -2000, -20, 15, f, "GardenPath", False)
    slab("Paver", 4100, 5250, -3400, -3100, -20, 15, f, "GardenPath", False)
    slab("Paver", 5550, 6700, -3400, -3100, -20, 15, f, "GardenPath", False)
    for s in (-1, 1):
        a, b = sorted((s * 3150, s * 3500))
        slab("Paver", 7300, 10300, a, b, -20, 15, f, "BuildingPath", False)
        a, b = sorted((s * 2000, s * 3500))
        slab("Paver", 7300, 7700, a, b, -20, 15, f, "BuildingPath", False)
    slab("Paver", 9950, 10300, -3150, 3150, -20, 15, f, "BuildingPath", False)


def boundary():
    f = "Boundary"
    for s in (-1, 1):
        for i in range(8):                                       # front railing
            place("FenceBay", 0, s * (1070 + i * 500), 0, 0 if s < 0 else 180, folder=f)
        for i in range(24):                                      # side walls
            place("WallBay", 250 + i * 500, s * 4820, 0, 90, folder=f)
    for i in range(19):
        place("WallBay", 12000, -4500 + i * 500, 0, 0, folder=f)
    for s in (-1, 1):                                            # close the rear corners
        a, b = sorted((s * 4740, s * 4835))
        slab("Brick", 11976, 12024, a, b, 0, 245, f, "Corner")
    # Invisible walls so nobody can walk out of the playable area
    for n, b in enumerate(((-1700, -1650, -5000, 5000), (-1700, 60, -5050, -5000), (-1700, 60, 5000, 5050),
                           (0, 60, -5050, -4830), (0, 60, 4830, 5050))):
        a = slab("Concrete", *b, 0, 600, f, "InvisibleWall", False)
        a.static_mesh_component.set_visibility(False)
        a.set_actor_hidden_in_game(True)


def gate():
    f = "Gate"
    place("Gate", 0, 0, folder=f)
    place("GateLeaf", 62, 398, 0, -80, folder=f)
    place("GateLeaf", 62, -398, 0, -100, folder=f)
    place("GuardBooth", 420, 1000, 0, folder=f)
    slab("Paver", 200, 640, 700, 1230, -20, 15, f, "BoothPad", False)
    text("EAST DELTA UNIVERSITY", -44, 0, 516, 180, 58, f)
    text("CHATTOGRAM, BANGLADESH", -44, 0, 473, 180, 22, f)
    text("EAST DELTA UNIVERSITY", 44, 0, 508, 0, 58, f)
    sign(["CONCEPTUAL PROTOTYPE", "Not an accurate model", "of the EDU campus"], -260, 880, 15, 0, [17, 17, 17])


def building():
    f = "AcademicBuilding"
    B = f + "/Facade"
    slab("Concrete", 7700, 9950, -3150, 3150, -20, 90, f, "Plinth")
    slab("Paver", 7200, 7700, -800, 800, -20, 90, f, "EntranceLanding")
    place("Stairs_1600", 7060, 0, 15, folder=f)
    # 1:12 step-free ramp climbing towards the landing
    place("Ramp_900", 7580, -1700, 15, 90, folder=f)
    # Cores
    slab("Plaster", 8230, 9770, -2990, 2990, 90, 450, f, "CoreGround")
    slab("Plaster", 7830, 9770, -2990, 2990, 450, 1890, f, "CoreUpper")
    slab("Concrete", 7750, 8260, -3000, 3000, 430, 452, f, "VerandahCeiling")
    # Ground floor: recessed verandah, entrance in the middle two bays
    for i in range(10):
        y = -2700 + i * 600
        place("EntranceBay" if i in (4, 5) else "GroundBay", 8200, y, 90, folder=B)
        for lvl in range(4):
            place("FacadeBay", 7800, y, 450 + lvl * 360, folder=B)
        for lvl in range(5):
            place("FacadeBay", 9800, y, 90 + lvl * 360, 180, folder=B)
    for i in range(11):
        y = max(-2965, min(2965, -3000 + i * 600))
        slab("Concrete", 7790, 7840, y - 25, y + 25, 90, 450, f, "VerandahColumn")
    # Brick end walls with a perforated (jali) stairwell strip
    for s in (-1, 1):
        for lvl in range(5):
            z, x0 = 90 + lvl * 360, 8200 if lvl == 0 else 7800
            a, b = sorted((s * 2990, s * 3022))
            slab("Brick", x0, 8600, a, b, z + 30, z + 360, f, "EndWall")
            slab("Brick", 9200, 9800, a, b, z + 30, z + 360, f, "EndWall")
            a, b = sorted((s * 2990, s * 3045))
            slab("Concrete", x0 - 20, 9840, a, b, z, z + 30, f, "FloorBand")
            place("JaliBay", 8900, s * 3012, z, 90 if s < 0 else -90, folder=B)
    # Roof
    slab("Concrete", 7700, 9880, -3080, 3080, 1890, 1925, f, "Roof")
    for x0, x1, y0, y1 in ((7720, 7750, -3060, 3060), (9830, 9860, -3060, 3060), (7750, 9830, -3060, -3030), (7750, 9830, 3030, 3060)):
        slab("Plaster", x0, x1, y0, y1, 1925, 2020, f, "Parapet")
    slab("Brick", 8500, 9300, 900, 1700, 1925, 2250, f, "RoofStairHead")
    slab("Concrete", 8450, 9350, 850, 1750, 2250, 2275, f, "RoofStairHead")
    slab("Plaster", 8700, 9100, -1700, -1200, 1980, 2180, f, "WaterTank")
    # Entrance canopy
    slab("Plaster", 7150, 7800, -860, 860, 480, 540, f, "Canopy")
    slab("Wood", 7160, 7790, -850, 850, 474, 481, f, "CanopySoffit")
    for y in (-760, -270, 270, 760):
        slab("Brick", 7215, 7275, y - 30, y + 30, 90, 476, f, "CanopyColumn")
    text("ACADEMIC BUILDING", 7146, 0, 510, 180, 46, f, (40, 40, 44))


def plaza():
    f = "Plaza"
    place("Flagpole", 4900, 0, 15, folder=f)
    for s in (-1, 1):
        for x in (4350, 5350, 6350):
            place("TreeSeat", x, s * 1350, 15, folder=f)
            place("Tree_Shade", x, s * 1350, 40, yaw=x % 360 + 90 * s, scale=0.85, folder=f)
        for x in (4850, 5850):
            place("Planter", x, s * 1350, 15, 90, folder=f)
        for x in (5400, 5900, 6400):
            place("Bench", x, s * 620, 15, 90 * s, folder=f)
        for x in (3980,):
            for i in range(5):
                place("Bollard", x, s * (420 + i * 180), 15, folder=f)
        place("Planter", 7450, s * 2150, 15, 90, folder=f)


def amphitheatre():
    f = "Amphitheatre"
    slab("Concrete", 4700, 6100, 2350, 3000, -20, 60, f, "Stage")
    place("Stairs_300", 4595, 2675, 15, 0, folder=f)
    slab("Concrete", 4665, 4700, 2525, 2825, -20, 60, f, "StageStep")
    place("StageCanopy", 5400, 2675, 60, folder=f)
    for k in range(4):
        slab("Concrete", 4100, 6700, 3500 + 100 * k, 3600 + 100 * k, -20, 15 + 45 * (k + 1), f, "Tier")
        for x in (4700, 6100):
            slab("Paver", x - 75, x + 75, 3450 + 100 * k, 3500 + 100 * k, -20, 15 + 45 * k + 22.5, f, "TierStep")
    slab("Brick", 4100, 6700, 3900, 3925, -20, 295, f, "TierGuard")          # stops people walking off the back
    slab("SignBlue", 5000, 5800, 2336, 2345, 436, 500, f, "TheatreSign")
    text("OPEN-AIR THEATRE", 5400, 2333, 468, -90, 44, f)


def garden():
    f = "Garden"
    rnd = random.Random(7)
    for x, y in ((4650, -2550), (6150, -2550), (4650, -3950), (6150, -3950)):
        place("TreeSeat", x, y, 0, folder=f)
        place("Tree_Shade", x, y, 25, rnd.uniform(0, 360), 1.0, folder=f)
    for x in (4300, 5000, 5800, 6500):
        place("Bench", x, -3070 if x % 200 else -3430, 0, 90 if x % 200 else -90, folder=f)
    for x0 in (4250, 5700):
        for i in range(3):
            place("Hedge", x0 + 160 + i * 300, -4480, 0, 90, folder=f)
    for y in (-2700, -3700, -4200):
        for x in (5190, 5610):
            place("Hedge", x, y, 0, folder=f)


def trees():
    f, rnd = "Trees", random.Random(11)
    for x in range(800, 3100, 600):                              # palms along the drive
        for s in (-1, 1):
            place("Palm", x, s * 820, 0, rnd.uniform(0, 360), rnd.uniform(.9, 1.08), f)
    for i in range(12):                                          # tall trees inside the side walls
        for s in (-1, 1):
            x = 600 + i * 980
            if s < 0 and 1700 < x < 4000:
                continue
            place("Tree_Tall", x + rnd.uniform(-90, 90), s * (4560 + rnd.uniform(-60, 60)), 0, rnd.uniform(0, 360), rnd.uniform(.85, 1.15), f)
    for i in range(9):                                           # rear wall
        place("Tree_Shade" if i % 2 else "Tree_Tall", 11350 + rnd.uniform(-150, 150), -4000 + i * 1000, 0, rnd.uniform(0, 360), rnd.uniform(.9, 1.2), f)
    for x, y in ((1300, 1900), (2300, 2600), (1000, 3200), (2500, 1500), (1000, -1800), (2200, -1700), (1200, -3500), (2400, 3700)):
        place("Tree_Shade", x, y, 0, rnd.uniform(0, 360), rnd.uniform(.95, 1.2), f)
    for y in range(-6300, 6400, 1400):                           # far side of the public road
        place("Tree_Shade", -2050 + rnd.uniform(-80, 80), y, 0, rnd.uniform(0, 360), rnd.uniform(1, 1.25), f)


def lights_and_signs():
    f = "StreetFurniture"
    for x in (300, 1200, 2100, 3000):
        for s in (-1, 1):
            place("StreetLight", x - 100, s * 660, 15, -90 * s, folder=f)
    for x in (4100, 5800, 7000):
        for s in (-1, 1):
            place("StreetLight", x, s * 1880, 15, -90 * s, folder=f)
    for y in (-3800, -2400, 2600, 4000):
        place("StreetLight", 3960, y, 0, 180, folder=f)
    sign(["ACADEMIC BUILDING", "Straight ahead"], 3080, 560, 15, 0, [19, 15])
    sign(["OPEN-AIR THEATRE", "This way"], 4180, 1930, 15, 0, [19, 15])
    sign(["GARDEN", "This way"], 5130, -1930, 15, 0, [24, 15])
    sign(["PARKING"], 3150, -2600, 0, 180, [30])


def backdrop():
    """Plain distant blocks so the horizon reads as a city instead of an empty plain."""
    rnd, f = random.Random(3), "Backdrop"
    for i in range(20):
        a = math.radians(-100 + i * 200 / 19)
        d = rnd.uniform(9500, 12000)
        x, y = 6000 + d * math.cos(a), d * math.sin(a) * 1.05
        w, l, h = rnd.uniform(900, 1700), rnd.uniform(900, 1700), rnd.uniform(1300, 3300)
        slab(rnd.choice(("Plaster", "Concrete")), x - w / 2, x + w / 2, y - l / 2, y + l / 2, -20, h, f, "CityBlock", False)


def lighting():
    f = "Lighting"
    sun = AS.spawn_actor_from_class(unreal.DirectionalLight, V(0, 0, 2500), R(roll=0, pitch=-43, yaw=38))
    c = sun.light_component
    c.set_mobility(unreal.ComponentMobility.MOVABLE)
    c.set_editor_property("intensity", 9.0)
    c.set_editor_property("use_temperature", True)
    c.set_editor_property("temperature", 5600.0)
    c.set_editor_property("atmosphere_sun_light", True)
    c.set_editor_property("dynamic_shadow_distance_movable_light", 14000.0)
    tidy(sun, "Sun", f)
    tidy(AS.spawn_actor_from_class(unreal.SkyAtmosphere, V(0, 0, 0)), "SkyAtmosphere", f)
    sky = AS.spawn_actor_from_class(unreal.SkyLight, V(0, 0, 2700))
    sky.light_component.set_mobility(unreal.ComponentMobility.MOVABLE)
    sky.light_component.set_editor_property("real_time_capture", True)
    tidy(sky, "SkyLight", f)
    fog = AS.spawn_actor_from_class(unreal.ExponentialHeightFog, V(0, 0, 0))
    fog.component.set_editor_property("fog_density", 0.014)
    fog.component.set_editor_property("fog_height_falloff", 0.12)
    tidy(fog, "Fog", f)
    pp = AS.spawn_actor_from_class(unreal.PostProcessVolume, V(0, 0, 0))
    pp.set_editor_property("unbound", True)
    s = pp.get_editor_property("settings")
    for k, v in (("bloom_intensity", 0.25), ("vignette_intensity", 0.15), ("motion_blur_amount", 0.0),
                 ("auto_exposure_speed_up", 6.0), ("auto_exposure_speed_down", 4.0)):
        s.set_editor_property("override_" + k, True)
        s.set_editor_property(k, v)
    pp.set_editor_property("settings", s)
    tidy(pp, "PostProcess", f)


def spawn():
    tidy(AS.spawn_actor_from_class(unreal.PlayerStart, V(-420, 0, 100), R(roll=0, pitch=0, yaw=0)), "PlayerStart", "Gameplay")


def build():
    world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    if world.get_outermost().get_name() != LEVEL:
        raise RuntimeError("Open %s first; refusing to touch %s" % (LEVEL, world.get_outermost().get_name()))
    old = [a for a in AS.get_all_level_actors() if a.actor_has_tag(TAG)]
    if old:
        AS.destroy_actors(old)
    for fn in (ground, boundary, gate, building, plaza, amphitheatre, garden, trees, lights_and_signs, backdrop, lighting, spawn):
        fn()
    gm = unreal.load_object(None, "/Game/EDU/Blueprints/BP_EDU_GameMode.BP_EDU_GameMode_C")
    world.get_world_settings().set_editor_property("default_game_mode", gm)
    AS.select_nothing()
    return {"removed": len(old), "placed": sum(count.values()), "by_type": count}
