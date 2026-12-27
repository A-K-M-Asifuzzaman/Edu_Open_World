"""Hand-marked image points (pixels, full-size originals 3648x2736) in the three 2017 entrance photographs.
Photos: Wikimedia Commons, "Entrance of the East Delta University 01/02/03", Kritzolina, CC BY-SA 4.0."""
P = {}


def add(name, p1=None, p2=None, p3=None):
    P[name] = {k: v for k, v in ((0, p1), (1, p2), (2, p3)) if v}


# Terrace railing: top of rail and foot of each post, p0 at the brick block by the entrance
r1 = [549, 734, 900, 1053, 1192, None, 1440, 1546, 1646, 1740, 1829]
t1 = [1240, 1264, 1283, 1302, 1318, None, 1345, 1356, 1367, 1378, 1387]
b1 = [1374, 1387, 1400, 1413, 1425, None, None, 1451, 1460, 1468, 1473]
r2 = [2060, 2164, 2280, 2406, 2548, 2707, 2887, 3089, 3323]
t2 = [1115, 1111, 1107, 1103, 1097, 1092, 1086, 1078, 1070]
b2 = [1227, 1228, 1231, 1233, 1237, 1239, 1243, 1246, 1249]
r3 = [1831.5, 1871, 1911, 1955, 2001.5, 2051.5, 2104.6]
t3 = [1564.6, 1570, 1575, 1581, 1587, 1594, 1601]
b3 = [1629, 1636, 1644, 1651, 1659, 1668, 1677]
for i in range(11):
    g = lambda r, y: (r[i], y[i]) if i < len(r) and r[i] and y[i] else None
    add("railtop%d" % i, g(r1, t1), g(r2, t2), g(r3, t3))
    add("railfoot%d" % i, g(r1, b1), g(r2, b2), g(r3, b3))
# Window wall: transom and sill at each mullion, m0 at the brick block
m1 = [(530, 1610, 1967), (683, 1612, 1947), (824, 1614, 1937), (955, 1616, 1928), (1078, 1618, 1918), (1198, 1620, None)]
m2 = [(2050, 1418, 1694), (2137, 1426, 1705), (2228, 1435, 1726), (2325, 1445, 1747), (2434, 1456, 1776), (2555, 1469, 1799)]
for i, (a, b) in enumerate(zip(m1, m2)):
    add("transom%d" % i, a[:2], b[:2])
    add("sill%d" % i, (a[0], a[2]) if a[2] else None, (b[0], b[2]))
# Brick block beside the entrance
add("block_tr", (527, 1210), (2065, 1095), (1836, 1555))
add("block_tl", None, (1731.6, 1111), (1697.7, 1541))
add("block_band_l", None, (1716, 1247), (1690, 1621))
# Free-standing brick slab wall (top corners)
add("slab_a", (1967, 1092), (3467, 405), (2120, 1378))
add("slab_c", (2148, 1140), None, (2314.6, 1376))
# Canopy tip and joints between the panels of the long right-hand edge beam
add("tip_top", (1739, 545), (1096, 621), (1263, 1368))
add("tip_bot", (1741, 724), (1095, 793), (1264, 1451))
j2t = [(267, 107), (412, 150), (547, 190), (659, 225), (763, 256), (861, 286), (952, 313), (1039, 340), (1119, 364), (1197, 389), (1270, 412)]
j3t = [(243, 58), (322, 70), (399, 78), (463, 88), (527, 97), (588, 105), (647, 112), (706, 119), (760, 127), (817, 135), (870, 143)]
j2b = [(250, 265), (395, 302), (528, 334), (645, 364), (750, 391)]
j3b = [(236, 137), (314, 146), (391, 155), (456, 163), (520, 171)]
for i, (a, b) in enumerate(zip(j2t, j3t)):
    add("jointtop%d" % i, None, (a[0] + 950, a[1] + 550), (b[0] + 1080, b[1] + 1320))
for i, (a, b) in enumerate(zip(j2b, j3b)):
    add("jointbot%d" % i, None, (a[0] + 950, a[1] + 550), (b[0] + 1080, b[1] + 1320))
# Column axis: soffit, five cladding rings, base
add("col0", (1450, 768), (1209, 852), (1330, 1465))
for i, (a, b) in enumerate((((1425.5, 951), (1225, 1013)), ((1388, 1160), (1246, 1185)), ((1355, 1376), (1263.7, 1353)),
                            ((1320, 1598), (1283, 1518)), ((1285, 1821), (1300, 1676)))):
    add("col%d" % (i + 1), a, b)
add("col6", (1253, 1993), (1315.6, 1782), (1393.8, 1937))
# Left wing (photos 02 and 03 only)
wing = lambda x2, y2, x3, y3: (None, (x2 / 1.35 + 500, y2 / 1.35 + 1050), (x3 / 1.3 + 1080, y3 / 1.3 + 1340))
add("wing_band_corner", *wing(672, 353, 246, 408))
add("wing_band_far", *wing(290, 303, 50, 332))
add("beam_left_foot", *wing(708, 222, 262, 332))
VERTICAL = [("railtop%d" % i, "railfoot%d" % i) for i in range(11)] + [("transom%d" % i, "sill%d" % i) for i in range(6)] + [("tip_top", "tip_bot")]
