"""Play test for L_EDU_Campus: every entrance check again, plus the field zone. Runs inside the Unreal Editor:
    ns = {'__name__': 'real'}; exec(open(...).read(), ns); await ns['run'](call_tool, 'walk')   or 'perf'"""
import unreal

_dir = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()) + "Tools/EDU_RealEntrance/"
T = {"__name__": "entrance_test"}
exec(compile(open(_dir + "test_entrance.py").read(), "test_entrance.py", "exec"), T)
T["LEVEL"] = "/Game/EDU/Maps/L_EDU_Campus"
T["AREA"] = (-23.0, 37.0, -39.8, -7.8, .7)

FIELD = {  # name: (points, feet height at the end, tolerance cm)
    "forecourt, stepping stones, letters bank": ([(-6, -11), (2.6, -13.0), (3.2, -14.6), (5.37, -19.2), (6.9, -23.6)], -1.65, 12),
    "concrete path below the letters": ([(6.9, -24.7), (4.35, -31.9), (1.95, -39)], -1.9, 12),
    "across the field to the garden": ([(0, -36), (-8, -26), (-13.4, -21.5)], -3.06, 12),
    "potted path and steps to the EDU sign": ([(-8, -11), (-13, -11.05), (-19.6, -11.05), (-21.6, -11.1)], -2.6, 12),
    "field to the guard house floor": ([(2, -18), (6.4, -17.4), (8.0, -17.2)], -1.55, 12),
    "field back to the entrance doors": ([(-4, -25), (-5, -13), (-4.6, -5.5), (-5.6, -1.2), (-5.6, 1.4)], -2.6, 12),
}
T["ROUTES"].update(FIELD)
del T["WALLS"]["south limit"]                                          # the field is open now
T["WALLS"].update({
    "guard house pier": ((6, -18.5), (11, -18.5), 0, 1, 8.4), "roller shutter": ((6.5, -20.4), (11, -20.4), 0, 1, 8.95), "letters bank limit": ((6.2, -27), (15, -27), 0, 1, 11.0),
    "south boundary wall": ((-19.5, -30), (-29, -30), 0, -1, -23.5), "east limit of the zone": ((-5, -37), (-5, -46), 1, -1, -40.4), "EDU sign block": ((-19.6, -11.1), (-26, -11.1), 0, -1, -22.05)})
T["STAND"].clear()
T["STAND"].update({
    "forecourt, facing the canopy": ((-6, -11), (0, -5)), "forecourt, facing the field": ((-6, -11), (4, -28)), "middle of the field, facing the entrance": ((-5, -26), (-2, -5)),
    "potted path, facing the sign": ((-12.5, -11), (-22, -11)), "top of the road, whole scene": ((30, -10), (0, -14))})
old = list(T["LAPS"])
T["LAPS"][:] = [("walk", FIELD["forecourt, stepping stones, letters bank"][0]), ("sprint", FIELD["concrete path below the letters"][0]), ("sprint", FIELD["across the field to the garden"][0]),
                ("walk", FIELD["potted path and steps to the EDU sign"][0]), ("sprint", FIELD["field back to the entrance doors"][0])] + old
run = T["run"]
