"""Reads every plant position out of the existing generators, unchanged:  python3 -B Tools/EDU_Slice01/record_plants.py
Writes plants.json (units of 1.45 m, X north, Y west, Z up). The new foliage is dressed onto exactly these shapes."""
import collections
import functools
import json
import os
import re
import sys
import types

HERE = os.path.dirname(os.path.abspath(__file__))
REC, PIECE = [], [None]


def rec(kind):
    def deco(fn):
        @functools.wraps(fn)
        def go(p, *a, **k):
            if kind == "cycad": REC.append(dict(kind=kind, mat="cycad", piece=p["name"], a=list(a)))
            else: REC.append(dict(kind=kind, mat=a[0], piece=p["name"], a=list(a[1:]) + list(k.values())))
            return fn(p, *a, **k)
        return go
    return deco


def load(folder, name):
    path = os.path.join(HERE, "..", folder, name + ".py")
    src = re.sub(r"\ndef (blob|sprig|tub|hedge|cycad)\(", r"\n@rec('\1')\ndef \1(", open(path).read())
    m = types.ModuleType(name); m.__file__ = path; m.rec = rec; sys.modules[name] = m
    exec(compile(src, path, "exec"), m.__dict__); return m


if __name__ == "__main__":
    sys.path.insert(0, os.path.join(HERE, "..", "EDU_RealEntrance"))
    Z = load("EDU_RealCampus", "field_zone"); E = load("EDU_Entrance2021", "entrance_2021")
    trees = [dict(x=x, y=y, z=(Z.bank_z(x, y) if x > 7 else Z.field_z(x, y)) - .05, kind=k, s=s, yaw=i * 67) for i, (x, y, k, s, g) in enumerate(Z.TREES)]
    json.dump(dict(unit_cm=145, plants=REC, trees=trees), open(HERE + "/plants.json", "w"))
    print(collections.Counter((r["kind"], r["mat"]) for r in REC), len(trees), "trees")
    print(collections.Counter(r["piece"] for r in REC))
    r = [q["a"][3] for q in REC if q["kind"] == "blob"]; print("blob radius", min(r), max(r))
    assert len(REC) > 300 and len(trees) > 5
