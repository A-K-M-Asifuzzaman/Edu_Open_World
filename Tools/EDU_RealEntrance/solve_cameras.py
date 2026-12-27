"""Recovers the three camera positions and 3D points of the EDU entrance from the photographs.
World axes: X along the window wall (away from the entrance), Y into the building, Z up. Scale is set at the end."""
import json
import math
import sys
import numpy as np
from scipy.optimize import least_squares
from photo_points import P, VERTICAL

F0, CX, CY = 6.1 / 7.44 * 3648, 1824.0, 1368.0          # Canon G11, 6.1 mm lens, 7.44 mm wide sensor
names = [n for n in P if len(P[n]) >= 2]
idx = {n: i for i, n in enumerate(names)}
obs = [(c, idx[n], *uv) for n in names for c, uv in P[n].items()]
C, I = np.array([o[0] for o in obs]), np.array([o[1] for o in obs])
UV = np.array([o[2:] for o in obs], float)
vert = [(idx[a], idx[b]) for a, b in VERTICAL if a in idx and b in idx]


def cam_axes(yaw, pitch, roll):
    f = np.array([math.sin(yaw) * math.cos(pitch), math.cos(yaw) * math.cos(pitch), math.sin(pitch)])
    r = np.array([math.cos(yaw), -math.sin(yaw), 0.0])
    u = np.cross(r, f)
    return r * math.cos(roll) + u * math.sin(roll), u * math.cos(roll) - r * math.sin(roll), f


def project(cam, X, f, k):
    r, u, fw = cam_axes(*cam[3:6])
    d = X - cam[:3]
    z = d @ fw
    z = np.where(z > .05, z, .05)
    x, y = d @ r / z, -(d @ u) / z
    s = 1 + k * (x * x + y * y)
    return np.stack([CX + f * x * s, CY + f * y * s], -1)


def rail_pose(cam_i, f=F0):
    """Starting pose from the railing alone: equal post spacing 1.0, rail height 0.85."""
    pts, uv = [], []
    for i in range(11):
        for n, z in (("railtop%d" % i, .85), ("railfoot%d" % i, 0)):
            if cam_i in P[n]:
                pts.append((i, 0, z)); uv.append(P[n][cam_i])
    pts, uv = np.array(pts, float), np.array(uv, float)
    best = None
    for x in (-6, -2, 3, 8, 14):
        for y in (-5, -12, -22):
            for z in (-3, 0, 3):
                for yaw in (-1.0, -.4, .2, .8):
                    s = least_squares(lambda p: ((project(p, pts, f, 0) - uv) / 5).ravel(), [x, y, z, yaw, 0, 0], loss="soft_l1", max_nfev=60)
                    if s.x[1] < 0 and (best is None or s.cost < best.cost):
                        best = s
    return best.x, best.cost


def solve():
    cams = []
    for c in range(3):
        p, cost = rail_pose(c)
        cams.append(p); print("start pose", c + 1, np.round(p, 2), "cost %.2f" % cost)
    X0 = np.zeros((len(names), 3))
    for i, n in enumerate(names):                                  # triangulate from the starting poses
        A, b = [], []
        for c, (u, v) in P[n].items():
            r, up, fw = cam_axes(*cams[c][3:6])
            d = fw + r * (u - CX) / F0 - up * (v - CY) / F0
            d /= np.linalg.norm(d); M = np.eye(3) - np.outer(d, d)
            A.append(M); b.append(M @ cams[c][:3])
        X0[i] = np.linalg.lstsq(np.vstack(A), np.hstack(b), rcond=None)[0]
    rail = [i for n, i in idx.items() if n.startswith("rail")]

    def unpack(p):
        return p[:18].reshape(3, 6), p[18] * F0, p[19], p[20:].reshape(-1, 3)

    def resid(p):
        cam, f, k, X = unpack(p)
        out = [((project(cam[c], X[I[C == c]], f, k) - UV[C == c]) / 3).ravel() for c in range(3)]     # 3 px marking error
        out.append([(p[18] - 1) / .02, k / .06])
        out.append(np.concatenate([(X[a, :2] - X[b, :2]) / .03 for a, b in vert]))                       # posts are vertical
        top = [idx["railtop%d" % i] for i in range(9)]; foot = [idx["railfoot%d" % i] for i in range(9) if "railfoot%d" % i in idx]
        out.append(np.diff(X[top, 0], 2) / .04)                                                          # even post spacing
        out.append((X[top, 1]) / .03); out.append((X[top, 2] - .85) / .03 * 1.0)                         # straight, level rail
        out.append((X[foot, 2] - X[foot, 2].mean()) / .03)
        out.append([(X[idx["railtop0"], 0]) / .001, (X[idx["railtop8"], 0] - 8) / .001])                 # fixes position and scale
        return np.concatenate([np.ravel(o) for o in out])

    s = least_squares(resid, np.concatenate([np.ravel(cams), [1, 0], X0.ravel()]), loss="soft_l1", max_nfev=400, x_scale="jac")
    cam, f, k, X = unpack(s.x)
    return cam, f, k, X, s


if __name__ == "__main__":
    cam, f, k, X, s = solve()
    print("focal px %.0f (expected %.0f)  distortion %.3f" % (f, F0, k))
    e = np.concatenate([np.linalg.norm(project(cam[c], X[I[C == c]], f, k) - UV[C == c], axis=1) for c in range(3)])
    lab = [(names[i], c + 1) for c in range(3) for i in I[C == c]]
    print("reprojection error px: median %.1f, 90%% %.1f, max %.1f" % (np.median(e), np.percentile(e, 90), e.max()))
    for j in np.argsort(-e)[:10]:
        print("   worst", lab[j], round(e[j], 1))
    for n in names:
        if not n.startswith(("rail", "joint")) or n in ("railtop0", "railfoot0", "railtop8", "jointtop0", "jointtop5", "jointtop10"):
            print("%-18s %s" % (n, np.round(X[idx[n]], 2)))
    for c in cam:
        print("camera", np.round(c[:3], 2), "deg", np.round(np.degrees(c[3:]), 1))
    json.dump({"f": f, "k": k, "cams": cam.tolist(), "points": {n: X[i].tolist() for n, i in idx.items()}}, open(sys.argv[1], "w"), indent=1)
