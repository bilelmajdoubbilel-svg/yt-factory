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
import re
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


VOICE = -17.9      # LUFS of the voice of hb-kobe-s1, the film the owner made the standard: every voice is brought to it, so effects and music sit under it as they do there
EFFECTS = -18.0    # dB: the loudest third of a second all effects together may have, a little under the voice. 49 falling cans once made 49 thuds, 14 dB over it
TWICE = 0.07       # seconds: the same effect again within this time is not heard as a second one, only as louder


def loudness(path):
    log = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True, stdin=subprocess.DEVNULL).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1])


def held(x, most, block=480, span=33):
    """The effects with their loudest moments turned down to `most` dB. The gain moves slowly (a third of a second), so nothing pumps."""
    n = len(x) // block
    if not n:
        return x
    power = np.convolve((x[:n * block] ** 2).reshape(n, -1).mean(1), np.ones(span) / span, "same")
    gain = np.minimum(1, 10 ** (most / 20) / np.sqrt(power + 1e-12))
    gain = np.array([gain[max(0, k - span // 2):k + span // 2 + 1].min() for k in range(n)])          # the whole hit is turned down, not only its middle
    gain = np.convolve(np.pad(gain, span // 2, "edge"), np.ones(span) / span, "valid")
    x[:] *= np.interp(np.arange(len(x)), np.arange(n) * block + block / 2, gain).astype(np.float32)[:, None]
    return x


def mix(build, out):
    """Voice, music and effects of sounds.json on one track."""
    s = json.loads((build / "sounds.json").read_text())
    size = int(s["total"] * SR) + SR
    track, effects, kept, last = np.zeros((size, 2), np.float32), np.zeros((size, 2), np.float32), {}, {}
    voice = next((src for _, _, src, _ in s["clips"] if src.endswith("/voice.wav")), None)
    lift = 10 ** (min(6.0, max(-6.0, VOICE - loudness(build / voice))) / 20) if voice else 1
    for start, length, src, vol in sorted(s["clips"], key=lambda c: c[0]):
        main = src.endswith(("/voice.wav", "/music.wav"))        # the music is written to fit under the voice (score.py), so both move together
        if not main:
            if start - last.get(src, -9) < TWICE:
                continue
            last[src] = start
        if src not in kept:
            kept[src] = pcm(build / src)
        x = kept[src][:int(length * SR)]
        at = int(start * SR)
        x = x[:size - at]
        (track if main else effects)[at:at + len(x)] += x * (vol * lift if main else vol)
    track = (track + held(effects, EFFECTS))[:int(s["total"] * SR)]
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
