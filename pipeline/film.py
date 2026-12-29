"""Film a build folder of the hoops look: draw every frame in Chromium, several at a time, and mix the sound.

    python pipeline/film.py <build_dir> <out.mov|out.mp4> [--fps 30] [--jobs 4]

The page draws one canvas as a pure function of time (HOOPS.draw), so the film can be cut into parts that are drawn side
by side and joined without a new encode. Three times faster than photographing the page. The sounds come from
sounds.json, written by look_hoops.py.
"""
import argparse
import base64
import json
import os
import subprocess
import sys
import tempfile
import time
from multiprocessing import get_context
from pathlib import Path

import numpy as np

SR = 48000
# without a graphics card: the 2D canvas must be painted by the processor itself. With the GPU switched on, GitHub's machines imitated one for every stroke
# and needed 3 seconds for a picture instead of half a second. SwiftShader stays for the 3D backdrops (WebGL). The pictures are the same to the last pixel.
ARGS = ["--allow-file-access-from-files", "--disable-gpu", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"]


def browser(p):
    try:
        return p.chromium.launch(args=ARGS)
    except Exception:   # Claude's cloud machines keep their own Chromium here
        return p.chromium.launch(args=ARGS, executable_path="/opt/pw-browsers/chromium")


PAGE = None      # every worker opens one browser and keeps it for all its parts


def stage(build, size):
    global PAGE
    if PAGE is None:
        from multiprocessing.util import Finalize
        from playwright.sync_api import sync_playwright
        p = sync_playwright().start()
        b = browser(p)
        PAGE = b.new_page(viewport={"width": size[0], "height": size[1]})
        PAGE.goto("file://" + os.path.abspath(build) + "/index.html")
        PAGE.evaluate("Promise.all([...document.fonts].map(f => f.load()).concat(document.getElementById('host').decode()))")
        Finalize(None, lambda: (b.close(), p.stop()), exitpriority=10)
    return PAGE


def part(job):
    """Draw the frames [first, last) into one silent video file."""
    build, out, first, last, fps, size = job
    page = stage(build, size)
    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "mjpeg", "-framerate", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
                            "-vf", "scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                            "-g", str(fps * 2), "-threads", "2", out], stdin=subprocess.PIPE)
    for n in range(first, last):
        jpg = page.evaluate("async t => { await HOOPS.prep(t); HOOPS.draw(t); return document.getElementById('stage').toDataURL('image/jpeg', .95); }", n / fps)
        enc.stdin.write(base64.b64decode(jpg[23:]))
    enc.stdin.close()
    if enc.wait():
        raise SystemExit(f"encoder failed on frames {first}-{last}")
    return out


def pcm(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(path), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2)


def mix(build, out):
    """Voice, music and effects of sounds.json on one track."""
    s = json.loads((build / "sounds.json").read_text())
    track, kept = np.zeros((int(s["total"] * SR) + SR, 2), np.float32), {}
    for start, length, src, vol in s["clips"]:
        if src not in kept:
            kept[src] = pcm(build / src)
        x = kept[src][:int(length * SR)]
        at = int(start * SR)
        x = x[:len(track) - at]
        track[at:at + len(x)] += x * vol
    track = track[:int(s["total"] * SR)]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-", "-c:a", "pcm_f32le", str(out)], input=track.tobytes(), check=True)
    return s["total"], s["size"]


def main():
    a = argparse.ArgumentParser()
    a.add_argument("build")
    a.add_argument("out")
    a.add_argument("--fps", type=int, default=30)
    a.add_argument("--jobs", type=int, default=os.cpu_count() or 4)
    a = a.parse_args()
    build, t0 = Path(a.build), time.time()
    if (build / "fly.json").exists():      # flying shots first: real 3D pictures (pipeline/fly)
        sys.path.insert(0, str(Path(__file__).resolve().parent / "fly"))
        import fly
        fly.render(build, a.jobs)
    with tempfile.TemporaryDirectory(dir=build) as tmp:
        tmp = Path(tmp).resolve()
        total, size = mix(build, tmp / "sound.wav")
        frames = round(total * a.fps)
        pieces = max(a.jobs, min(a.jobs * 6, frames // 60))      # some scenes take three times as long as others: small parts keep every worker busy to the end
        cuts = [round(frames * i / pieces) for i in range(pieces + 1)]
        jobs = [(a.build, str(tmp / f"{i}.mp4"), f, l, a.fps, size) for i, (f, l) in enumerate(zip(cuts, cuts[1:])) if l > f]
        with get_context("spawn").Pool(min(a.jobs, len(jobs))) as pool:
            files = pool.map(part, jobs, 1)
            pool.close()
            pool.join()
        (tmp / "list.txt").write_text("".join(f"file '{f}'\n" for f in files))
        # a .mov keeps the sound uncompressed: compressed here and again after the loudness step, single hits came out 2 to 3 dB over the limit
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(tmp / "list.txt"), "-i", str(tmp / "sound.wav"), "-c:v", "copy", *(["-c:a", "pcm_f32le"] if a.out.endswith(".mov") else ["-c:a", "aac", "-b:a", "256k"]), "-movflags", "+faststart", "-shortest", a.out], check=True)
    print(f"film: {frames} frames in {time.time() - t0:.0f} s")


if __name__ == "__main__":
    sys.exit(main())
