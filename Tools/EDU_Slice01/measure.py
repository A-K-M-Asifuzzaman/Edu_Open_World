"""Timed walk in the packaged game:  python3 -B Tools/EDU_Slice01/measure.py <MyProject.app> <label> [runs] [extra game arguments ...]
Same route every time (sprinting, then walking), full screen size, about a minute. Prints average, 1% low (mean of the slowest 1% of frames) and slow frames,
separately for the first 15 seconds, and samples the memory of the game while it runs. Results go to Saved/EDU_Measure/<label>_<n>.json."""
import csv
import glob
import json
import os
import re
import subprocess
import sys
import time

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
BOX = os.path.expanduser("~/Library/Containers/com.YourCompany.MyProjectGame/Data/Library/")
CSV = BOX + "Application Support/Epic/MyProject/Saved/Profiling/CSV"
OUT, SIZE = ROOT + "/Saved/EDU_Measure", "3024x1898"


def stats(ms):
    s = sorted(ms, reverse=True); n = max(1, len(s) // 100)
    return dict(frames=len(s), avg_fps=round(1000 * len(s) / sum(s), 1), low1_fps=round(1000 * n / sum(s[:n]), 1), max_ms=round(s[0], 1),
                over33=sum(v > 33.4 for v in s), over50=sum(v > 50 for v in s), over100=sum(v > 100 for v in s))


def analyse(path):
    rows = list(csv.reader(open(path, errors="replace")))
    head = rows[0]
    col = {k: head.index(k) for k in ("FrameTime", "GameThreadTime", "RenderThreadTime", "GPUTime") if k in head}
    data = []
    for r in rows[1:]:
        try: data.append({k: float(r[i]) for k, i in col.items()})
        except (ValueError, IndexError): continue                       # event-only rows and the closing metadata line
    t, late, first, walk, run = 0, [], [], [], []
    for d in data:
        t += d["FrameTime"] / 1000
        (first if t < 15 else late).append(d["FrameTime"])
        if t >= 15: (run if t < 42 else walk).append(d["FrameTime"])
    out = dict(seconds=round(t, 1), first15=stats(first), rest=stats(late), walking=stats(walk), sprinting=stats(run))
    for k in col: out["mean_" + k] = round(sum(d[k] for d in data) / len(data), 2)
    return out


def footprint(pid):
    o = subprocess.run(["footprint", "-p", str(pid)], capture_output=True, text=True).stdout
    m = re.search(r"Footprint:\s*([\d.]+)\s*(KB|MB|GB)", o)
    return round(float(m[1]) * {"KB": 1 / 1048576, "MB": 1 / 1024, "GB": 1}[m[2]], 2) if m else None


def one(app, label, extra):
    old = set(glob.glob(CSV + "/*.csv")); mem, level = [], []
    p = subprocess.Popen([app + "/Contents/MacOS/MyProject", "/Game/EDU/Maps/" + next((e[4:] for e in extra if e.startswith("map=")), "L_EDU_Slice01"), "-EDUTimed", "-windowed", "-ResX=3024", "-ResY=1898", "-ExecCmds=r.SetRes %swf" % SIZE,
                          "-log", "-nosound"] + [e for e in extra if not e.startswith("map=")], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    end = time.time() + 150
    while p.poll() is None and time.time() < end:
        time.sleep(3); f = footprint(p.pid)
        if f: mem.append(f)
        level.append(int(subprocess.run(["sysctl", "-n", "kern.memorystatus_vm_pressure_level"], capture_output=True, text=True).stdout or 0))
    if p.poll() is None: p.terminate(); raise SystemExit("The game did not close by itself")
    new = sorted(set(glob.glob(CSV + "/*.csv")) - old)
    if not new: raise SystemExit("No measurement file was written")
    log = open(BOX + "Logs/MyProject/MyProject.log", errors="replace").read()
    shots = sorted(glob.glob(BOX + "Application Support/Epic/MyProject/Saved/Screenshots/Mac/*.png"), key=os.path.getmtime)
    px = re.findall(r"pixel\w+: (\d+)", subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", shots[-1]], capture_output=True, text=True).stdout) if shots else []
    r = dict(label=label, picture="x".join(px), args=extra, **analyse(new[-1]), memory_gb=max(mem or [0]), pressure=max(level or [0]), laps=int((re.findall(r"laps: (\d+)", log) or [-1])[-1]),
             errors=len(re.findall(r"Error: ", log)))
    return r


if __name__ == "__main__":
    app, label, n = os.path.abspath(sys.argv[1]), sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 1
    os.makedirs(OUT, exist_ok=True)
    for i in range(n):
        r = one(app, label, sys.argv[4:])
        json.dump(r, open("%s/%s_%d.json" % (OUT, label, i + 1), "w"), indent=1)
        print(label, i + 1, "avg %(avg_fps)s  1%%low %(low1_fps)s  max %(max_ms)s ms  >33:%(over33)d >50:%(over50)d >100:%(over100)d" % r["rest"],
              "| walk", r["walking"]["avg_fps"], r["walking"]["low1_fps"], "| sprint", r["sprinting"]["avg_fps"], r["sprinting"]["low1_fps"],
              "| first 15 s: avg %(avg_fps)s max %(max_ms)s >50:%(over50)d >100:%(over100)d" % r["first15"],
              "| GPU %s game %s render %s" % tuple(r.get("mean_" + k) for k in ("GPUTime", "GameThreadTime", "RenderThreadTime")), "|", r["picture"], "| mem", r["memory_gb"], "pressure", r["pressure"], "laps", r["laps"], "errors", r["errors"], flush=True)
        time.sleep(10)
