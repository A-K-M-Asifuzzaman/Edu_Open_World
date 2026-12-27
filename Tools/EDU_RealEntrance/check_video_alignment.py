"""Compares the model with corner points marked by hand in two frames of V1 (see Docs/EDU_VIDEO_REFERENCES.md): 0:37 overhead and 0:19.
Only point positions are stored, no footage. Frames were 1112 x 626 px. Run: python3 -B check_video_alignment.py
With "write": also saves video_cameras.json, used by capture.py to take Unreal views from the same positions.
The cameras are solved from CONTROL points, which the 2017 photographs alone had fixed. The stair and planter corners are not used for that."""
import json
import math
import sys
import numpy as np
from scipy.optimize import least_squares
import entrance_geometry as G
from solve_cameras import cam_axes

CONTROL = {"overhead": [((1.53, -6.18, 2.99), (618, 281)), ((-7.2, -4.15, 1.17), (725, 319)), ((11.55, 0, .95), (482, 348)), ((3.46, -7.83, -1.89), (593.5, 269.5)),
                        ((-3.26, -8.11, -2.56), (671.5, 273.5)), ((-3.37, -7.12, -2.57), (671.5, 284)), ((8.5, -7.66, -1.16), (535, 264.5))],
           "0:19": [((1.53, -6.18, 2.99), (728, 241)), ((1.53, -6.18, 2.24), (727, 279)), ((9.5, -1.68, 2.72), (741, 222.5)), ((12.04, -1.68, 2.72), (790, 220)),
                    ((3.46, -7.83, -1.89), (837, 467)), ((8.5, -7.66, -1.16), (922, 387)), ((-7.2, -4.15, 1.17), (264, 408))]}
START = {"overhead": ([5, -1, 62, 0, -1.5, 0, 760], 760), "0:19": ([-11, -14.5, 4.4, .76, -.18, 0, 740], None)}
RIM_N, TOP = (3.33, -6.79, -2.0), -1.12
# corner: (model before 27 Dec correction, model now, {frame: marked pixel})
CORNERS = {
    "planter, north corner": ((3.85, -7.05, -1.87), RIM_N, {"overhead": (593.5, 281)}),
    "stair, far wall at walkway bend": ((10.2, -5.36, -1.12), (*G.FB, TOP), {"overhead": (506, 282.5), "0:19": (891, 358)}),
    "stair, far wall at foot": ((7.7, -2.74, -2.67), (*G.FA, -1.87), {"overhead": (535, 317.5), "0:19": (752, 383)}),
    "stair, near wall at walkway bend": ((9.224, -6.29, -1.17), (*G.NB, -1.17), {"overhead": (518, 271), "0:19": (908, 372)}),
    "stair, near wall at foot": ((6.724, -3.67, -2.72), (*G.NA, -1.93), {"overhead": (547, 311), "0:19": (764, 397)}),
    "kerb return wall, foot": ((5.35, -4.24, -2.29), G.RETURN_FOOT, {"overhead": (571, 314), "0:19": (727, 430)}),
    "end wall at the tall brick wall": (None, (*G.WALL_END, -1.87), {"overhead": (517, 335), "0:19": (737, 367)}),
}


def project(p, X):
    r, u, f = cam_axes(*p[3:6])
    d = np.atleast_2d(np.asarray(X, float)) - p[:3]
    z = d @ f
    return np.c_[556 + p[6] * (d @ r) / z, 313 - p[6] * (d @ u) / z], z


def camera(name):
    X, uv = (np.array(v, float) for v in zip(*CONTROL[name]))
    x0, fixed = START[name]

    def res(p):
        return np.r_[(project(p, X)[0] - uv).ravel(), (p[6] - fixed) * 10 if fixed else 0]  # overhead view cannot fix the lens, so it is assumed
    best = min((least_squares(res, x0[:3] + [yaw] + x0[4:], x_scale=[5, 5, 5, .3, .1, .1, 100], loss="soft_l1", f_scale=2, max_nfev=3000)
                for yaw in ([x0[3]] if not fixed else [0, 1.57, 3.14, -1.57])), key=lambda s: s.cost)
    return best.x, np.linalg.norm(project(best.x, X)[0] - uv, axis=1)


if __name__ == "__main__":
    cams = {}
    for n in CONTROL:
        cams[n], e = camera(n)
        print("%-9s control points: mean %.1f px, max %.1f px" % (n, e.mean(), e.max()))
    if "write" in sys.argv:
        json.dump({n: {"pos": p[:3].tolist(), "axes": [a.tolist() for a in cam_axes(*p[3:6])], "hfov": math.degrees(2 * math.atan(556 / p[6]))} for n, p in cams.items()},
                  open("video_cameras.json", "w"), indent=1)
    now, old = [], []
    for c, (a, b, seen) in CORNERS.items():
        row = []
        for n, uv in seen.items():
            out = []
            for q in (a, b):
                if q is None:
                    out.append(None); continue
                p, z = project(cams[n], q)
                px = float(np.linalg.norm(p[0] - uv))
                out.append((px, px * z[0] / cams[n][6] * G.UNIT_CM / 100))
            old += [out[0][1]] if out[0] else []
            now.append(out[1][1])
            row.append("%s %s -> %.1f px (%.2f m)" % (n, "%.1f px (%.2f m)" % out[0] if out[0] else "missing", *out[1]))
        print("%-34s" % c, " | ".join(row))
    print("average offset: %.2f m before, %.2f m now (metres assume the estimated scale)" % (np.mean(old), np.mean(now)))
    assert max(now) < .4, "a corner is more than 0.4 m from where the video shows it"
