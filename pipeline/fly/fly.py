"""Flying shots: real 3D pictures of a stadium, its town and its crowd for a scene of a Short or a long video.

A shot of a script asks for one with "fly" instead of "bg" (its texts and signs are drawn on top as always):

    {"fly": {"sport": "soccer", "era": "old", "cam": [[0, -190,135,235, 0,0,0, 36], [1, -60,40,90, 0,0,0, 40]]}, "items": [...]}

cam      [moment, eye x y z, looks at x y z, view angle (degrees), roll]   metres, 0,0,0 is the middle of the field, y is up
moment   0 to 1 = part of the shot, or a word of the scene ("horse", "horse+.2")
sport    soccer | football | baseball (home plate at 0,50) | basketball | hockey (both in a hall) | city (streets, towers and traffic)
         stage (a games hall: two desks of five and a cup) | chess (a board with pieces as high as houses, a square is 10 metres)
         cash (a pile of one-dollar bills, "amount": how many, true to size: a million is a cube of one metre, a billion one of ten)
fen      the position on the chess board, white at the bottom: "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR"     light, dark, white, black, table  its colours
era      new | old (about 1900 to 1950)      time  day | night
man      [[x, z, turn in degrees, "#colour", arms up 0/1]]  somebody standing there      tall  height of a city's highest towers
col1, col2  colours of the two teams          full  0..1 how full the stands are     field  people standing on the field (0 to 40000)
flood    [[moment, 0..1]]  how far the people have come over the field      stream  people walking to the gate outside
horse    [[moment, x, z]]  a rider on a white horse     clear  [[moment, metres]]  the free circle round the horse
cheer    [[moment, 0..1]]  how many jump and wave       wave   laps per second of a stadium wave
low      1 = a town of low houses, gardens and trees in place of the skyline (sport city)
towers, roof, flags, town (radius in metres, 0 none), sunaz, sunel, sun, sky, haze, fog, near: see fly.cpp

look_hoops.py writes the wishes into <build>/fly.json, film.py has them drawn before it films. Everything runs on the processor
with our own fly.cpp, so it needs nothing but a C++ compiler, which GitHub's machines have.
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
FPS = 30
TRACKS = {"cam", "flood", "clear", "cheer", "horse"}


def binary():
    """The renderer, compiled once for this version of fly.cpp."""
    src = HERE / "fly.cpp"
    out = Path(os.environ.get("FLY_CACHE") or Path.home() / ".cache" / "yt-factory") / f"fly-{hashlib.sha256(src.read_bytes()).hexdigest()[:12]}"
    if not out.exists():
        out.parent.mkdir(parents=True, exist_ok=True)
        cc = shutil.which("clang++") or shutil.which("g++") or shutil.which("c++")
        if not cc:
            raise SystemExit("flying shots need a C++ compiler (clang++ or g++)")
        tmp = out.with_suffix(f".{os.getpid()}")
        subprocess.run([cc, "-O3", "-march=native", "-ffast-math", "-std=c++20", str(src), "-o", str(tmp)], check=True)
        tmp.replace(out)
    return out


def spec(fly, length, cue=None):
    """The lines fly.cpp reads. length: seconds of the shot; cue: word -> second of the shot."""
    lines = []
    for k, v in fly.items():
        if k in TRACKS:
            for row in v if isinstance(v[0], list) else [[0, *v]]:
                t = cue(row[0]) if isinstance(row[0], str) else row[0] * length
                lines.append((k, t, " ".join(f"{x:g}" for x in row[1:])))
        elif k == "man":
            lines += [(k, None, " ".join(str(x) for x in row)) for row in v]
        else:
            lines.append((k, None, str(int(v) if isinstance(v, bool) else v)))
    for k in TRACKS:
        t = [x[1] for x in lines if x[0] == k]
        if t != sorted(t):
            raise SystemExit(f"fly: the moments of {k} are not in order: {t}")
    return "\n".join(f"{k} {v}" if t is None else f"{k} {t:.4f} {v}" for k, t, v in lines) + "\n"


def draw(text, folder, size, first, last, fps=FPS):
    """Frames first..last-1 as folder/0000.jpg ..."""
    folder.mkdir(parents=True, exist_ok=True)
    s = folder / "spec.txt"
    s.write_text(text)
    w, h = size
    with subprocess.Popen([str(binary()), str(s), str(w), str(h), str(first), str(last - first), str(fps)], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL) as p:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-i", "-", "-vf", "scale=out_range=pc,format=yuvj444p",
                        "-c:v", "mjpeg", "-q:v", "2", "-start_number", str(first), str(folder / "%04d.jpg")], stdin=p.stdout, check=True)
    if p.returncode:
        raise SystemExit(f"fly.cpp stopped with {p.returncode}")


def render(build, jobs=None):
    """Every flying shot of a build folder, several pieces at a time."""
    build, t0 = Path(build), time.time()
    d = json.loads((build / "fly.json").read_text())
    jobs = jobs or os.cpu_count() or 4
    binary()
    parts = []
    for f in d["flights"]:
        n, step = f["n"], max(4, -(-f["n"] // jobs))
        parts += [(f, build / "fly" / f["name"] / f"p{a}", build / "fly" / f["name"], a, min(n, a + step)) for a in range(0, n, step)]

    def one(p):
        f, tmp, home, a, b = p
        draw(f["spec"], tmp, f.get("size", d["size"]), a, b, f.get("fps", FPS))
        for j in tmp.glob("*.jpg"):
            j.replace(home / j.name)
        shutil.rmtree(tmp)
    with ThreadPoolExecutor(jobs) as pool:
        list(pool.map(one, parts))
    for f in d["flights"]:
        got = len(list((build / "fly" / f["name"]).glob("*.jpg")))
        if got != f["n"]:
            raise SystemExit(f"flying shot {f['name']}: {got} pictures instead of {f['n']}")
    print(f"flying shots: {sum(f['n'] for f in d['flights'])} pictures in {time.time() - t0:.0f} s")


if __name__ == "__main__":
    render(sys.argv[1])
