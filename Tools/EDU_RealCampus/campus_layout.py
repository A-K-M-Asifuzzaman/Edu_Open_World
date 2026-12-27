"""Preliminary plan of the real EDU campus. Metres, x = east, y = north, origin = front corner of the brick block
beside the main entrance (model X=0, Y=0 in ../EDU_RealEntrance). Traced from video frames, see Docs/EDU_CAMPUS_LAYOUT_PROPOSAL.md.
Scale is the ESTIMATED 1.45 m per photo unit. Run: python3 campus_layout.py out.png"""
import sys

# name, confidence, kind, outline. V = seen in several independent views, P = position or size inferred, S = guess
SHAPES = [
    ("Wooded hill with garden path", "P", "wood", [(21, 24), (47, 9.5), (62, 6), (100, 9), (108, 32), (75, 48), (40, 50), (18, 47)]),
    ("Playing field", "V", "grass", [(21, -29), (59, -28), (78, -26), (78, 3), (59, 5), (45, 7), (34.7, 10.7), (20.5, 5.2), (19, -17)]),
    ("Courts, paved", "V", "paved", [(78, -29), (98, -29), (98, 4), (78, 4)]),
    ("Road (slopes down to the south)", "V", "road", [(16.8, 52.8), (18.4, 14.7), (11.1, 13.9), (7.7, 51.4)]),
    ("Forecourt", "V", "paved", [(18.4, 14.7), (20.5, 5.2), (20.9, -17), (11.1, -17), (6.4, -6), (5.5, 2), (6, 7.8), (11.1, 13.9)]),
    ("Walkway, stairs, landings", "V", "paved2", [(11, 12.8), (9.5, 26.8), (9.2, 39), (7.2, 39), (7.5, 26.8), (8, 15.5), (4, 11.2), (5, 9.7)]),
    ("Paved strip with potted plants", "V", "paved2", [(18, -17), (13, -17), (13, -27), (18, -27)]),
    ("Lower grass with planters", "P", "wood", [(6, 20.5), (6.5, 50), (-17, 48), (-18, 20.8)]),
    ("Amphitheatre", "V", "paved2", [(-5.2, 19.4), (-6.4, 10.3), (-13.9, 3.0), (-16.7, 2.7), (-18.1, 19.1)]),
    ("Roof terrace above window wall", "V", "terrace", [(0.1, 17.1), (0.5, -0.4), (-7.7, -2.7), (-9.9, 4.4), (-5.2, 9.3), (-5.0, 16.7)]),
    ("Two-storey block (flat roof)", "V", "bldg", [(-10.6, -0.9), (-6.7, -13.4), (2.2, -12.1), (6.4, -31.4), (-10.8, -31.1), (-18.5, -3.0)]),
    ("Canopy", "V", "canopy", [(9.2, 2.1), (6.0, -10.4), (-6.7, -13.3), (-9.7, -3.1)]),
    ("Metal-roof hall 1", "P", "hall", [(-19.5, -3.1), (-13.0, -26.9), (-27, -30), (-33, -6)]),
    ("Metal-roof hall 2", "P", "hall", [(-34, -6), (-28, -30), (-50, -35), (-56, -11)]),
    ("Guard house (green roof)", "V", "bldg", [(29.7, 22.4), (30.7, 12.8), (21.2, 12.1), (20.6, 21.3)]),
    ("Basketball half court 14 x 15", "V", "blue", [(94.3, -25.8), (80.1, -26.0), (79.9, -10.7), (94.2, -10.5)]),
    ("Badminton 13.4 x 6.1", "V", "blue", [(93.8, -6.4), (80.5, -6.3), (80.5, -0.4), (93.7, -0.4)]),
    ("Green platform", "V", "green", [(77.6, -5.2), (59.5, -5.2), (59.4, 2.8), (77.8, 3.1)]),
    ("White stepped platform", "V", "white", [(77.5, -28.8), (57.5, -28.5), (57.7, -20.6), (76.9, -20.4)]),
    ("Covered stage", "P", "white", [(115, -27), (100, -25), (97.5, 4), (115.4, 3)]),
    ("Slide and side stairs", "V", "slide", [(76.5, 6), (80, 6), (80, 24), (76.5, 24)]),
]
MARKS = [("Gate", "V", 12.3, 52.2), ("EDU letters on bank", "V", 36, 13), ("Language monument", "P", 45, 20), ("EDU stone sign on steps", "V", 15.5, -30), ("Speed hump", "V", 14.8, 14)]
FILL = dict(wood="#9dbf8d", grass="#c9e2a8", paved="#e6ddcf", paved2="#f3ead9", road="#a9abb0", terrace="#f0cda6", bldg="#cf7a5d", canopy="#a8cbd6",
            hall="#a66a62", blue="#7fc4ea", green="#6fd49b", white="#fbfbfb", slide="#8fdcd8")


def area(p):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1]))) / 2


def draw(out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    fig, ax = plt.subplots(figsize=(19, 11.5))
    edge = dict(V=("#222", "-", 1.6), P=("#c2410c", "--", 1.8), S=("#7c3aed", ":", 2))
    for i, (n, g, k, p) in enumerate(SHAPES, 1):
        c, ls, lw = edge[g]
        ax.fill(*zip(*p), facecolor=FILL[k], edgecolor=c, linestyle=ls, linewidth=lw, alpha=.92, zorder=i)
        cx, cy = sum(q[0] for q in p) / len(p), sum(q[1] for q in p) / len(p)
        ax.text(cx, cy, str(i), ha="center", va="center", fontsize=11, weight="bold", zorder=99, bbox=dict(boxstyle="circle,pad=.22", fc="white", ec=c, lw=1.2))
    for n, g, x, y in MARKS:
        ax.plot(x, y, "v", color=edge[g][0], ms=9, zorder=100)
        ax.annotate(n, (x, y), xytext=(6, 7), textcoords="offset points", fontsize=10, zorder=100, bbox=dict(fc="white", ec="none", alpha=.8, pad=1))
    ax.set_aspect("equal"); ax.set_xlim(-62, 122); ax.set_ylim(-46, 60); ax.grid(alpha=.25)
    ax.set_xlabel("metres east of the entrance block corner (estimated scale)"); ax.set_ylabel("metres north (estimated scale)")
    ax.annotate("N", xy=(-54, 44), xytext=(-54, 55), ha="center", fontsize=15, weight="bold", arrowprops=dict(arrowstyle="<-", lw=2.5))
    ax.plot([-58, -38], [-42, -42], color="k", lw=4); ax.text(-48, -40.5, "about 20 m", ha="center", fontsize=11)
    key = [Line2D([], [], color=edge[g][0], ls=edge[g][1], lw=2, label=t) for g, t in (("V", "Seen clearly in several views"), ("P", "Exists, but size or position inferred"))]
    key += [Line2D([], [], ls="", label=f"{i}  {n}") for i, (n, *_) in enumerate(SHAPES, 1)]
    ax.legend(handles=key, loc="upper left", bbox_to_anchor=(1.005, 1), fontsize=10.5, frameon=False, handlelength=2.2)
    ax.set_title("EDU campus: preliminary layout from 2021 and 2022 drone video. Not a survey: do not read exact distances from it.", fontsize=13, loc="left")
    fig.savefig(out, dpi=110, bbox_inches="tight")


if __name__ == "__main__":
    size = {n: area(p) for n, _, _, p in SHAPES}
    assert abs(size["Basketball half court 14 x 15"] - 210) < 15 and abs(size["Badminton 13.4 x 6.1"] - 81.7) < 6, "court sizes no longer match the standards"
    print("ok", len(SHAPES), "shapes")
    if len(sys.argv) > 1:
        draw(sys.argv[1])
