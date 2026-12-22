"""Airball Archives look (basketball): "look": "hoops" in channels/basketball.json.

    python pipeline/look_hoops.py <script.json> <build_dir> <channel.json>     # compose step, after voice.py

The pictures are drawn by assets/hoops/engine.js (one canvas, a pure function of time). This file prepares its data,
the captions, the sound effects and the music. Scene types and their data are listed at the top of engine.js.
"""
import json
import shutil
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "looks"))
sys.path.insert(0, str(HERE))
import compose as C  # noqa: E402
import mapminutes as M  # noqa: E402  (its music bed, loudness and effect-level helpers)

ROOT = HERE.parent
A = ROOT / "assets" / "hoops"
W, H = 1080, 1920
SR = 44100
MOODS = {"tension": ["music-energetic-jazz-funk.mp3", "music-funky-house.mp3"]}


def norm(w):
    return "".join(c for c in w.lower() if c.isalnum() or c == "%")


# ------------------------------------------------------------------ effects made here (no licence needed)
def _env(n, a, r):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / r)


def _band(x, lo, hi):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, len(x))


def make_sfx(out):
    rng = np.random.default_rng(7)
    n = int(.55 * SR)
    swish = _band(rng.normal(size=n), 1800, 9000) * _env(n, .03, .11) + .5 * _band(rng.normal(size=n), 700, 2500) * _env(n, .05, .08)
    n = int(.8 * SR)
    t = np.arange(n) / SR
    clank = sum(a * np.sin(2 * np.pi * f * t + p) * np.exp(-t / d) for f, a, d, p in
                [(312, 1, .16, 0), (587, .8, .22, 1), (941, .7, .18, 2), (1520, .45, .12, .5), (2380, .3, .07, 1.5)])
    clank += _band(rng.normal(size=n), 200, 3000) * np.exp(-t / .012) * 1.6
    n = int(.35 * SR)
    t = np.arange(n) / SR
    bounce = np.sin(2 * np.pi * (95 * t - 40 * t * t)) * np.exp(-t / .07) + _band(rng.normal(size=n), 100, 900) * np.exp(-t / .015)
    n = int(2.6 * SR)
    t = np.arange(n) / SR
    crowd = sum(_band(rng.normal(size=n), lo, hi) * g * (1 + .25 * np.sin(2 * np.pi * r * t)) for lo, hi, g, r in
                [(300, 900, 1, 3.1), (900, 2200, .8, 4.3), (2200, 4200, .25, 5.7)]) * np.minimum(1, t / .25) * np.exp(-np.maximum(0, t - .7) / .7)
    for name, x in dict(swish=swish, clank=clank, bounce=bounce, crowd=crowd).items():
        sf.write(out / f"{name}.wav", (x / np.max(np.abs(x)) * .8).astype(np.float32), SR)


# effects per scene type: (file, cue word or None, offset, volume). A file with "cc0:" comes from assets/sfx-cc0
def plan(sc):
    d = sc.get("data") or {}
    pct = lambda k: f"{d.get(k)}%"
    if "sfx" in sc:      # a story with its own scenes lists its own effects in the script
        return [tuple(x) for x in sc["sfx"]]
    return {
        "hook": [("crowd", None, 0, .20), ("cc0:impact-soft-1", None, .02, .5), ("cc0:whoosh-short", "secret", -.2, .3), ("cc0:stamp-thud", "secret", .24, .6), ("cc0:whoosh-soft", "And", -.12, .3)],
        "tall": [("cc0:whoosh-soft", None, 0, .22), ("cc0:pop-1", "over", .25, .35), ("clank", "awful", .87, .34), ("bounce", "awful", 1.75, .3), ("cc0:error-buzz-soft", "One", .55, .28)],
        "under": [("cc0:whoosh-soft", "kids", .0, .25), ("cc0:whoosh-soft", "underhand", .15, .25), ("swish", "shot", 1.62, .55)],
        "rise": [("swish", None, .42, .5), ("crowd", None, .5, .16), ("cc0:success-chime", pct("to"), .5, .3), ("cc0:whoosh-soft", "night", -.35, .25), ("cc0:success-bell", str(d.get("made")), .2, .25)],
        "fall": [("cc0:disappear", "stopped", -.2, .3), ("cc0:impact-soft-2", pct("to"), .1, .8), ("cc0:downlifter-2s", "Years", 0, .2)],
        "quote": [("cc0:page-turn", None, .05, .5), ("cc0:pencil-write", "know", -.1, .3)],
        "choice": [("cc0:whoosh-short", None, 0, .3), ("cc0:pop-1", None, .4, .35), ("cc0:pop-2", None, .6, .35), ("cc0:pop-1", "Would", .02, .3)],
    }.get(sc["type"], [])


def main(script_path, build_dir, channel_path):
    script = json.loads(Path(script_path).read_text())
    build = Path(build_dir)
    tl = json.loads((build / "timeline.json").read_text())
    assets = build / "assets"
    (assets / "sfx").mkdir(parents=True, exist_ok=True)
    (assets / "fonts").mkdir(exist_ok=True)
    shutil.copy(ROOT / "node_modules" / "gsap" / "dist" / "gsap.min.js", assets / "gsap.min.js")
    for f in ("engine.js", "host.png"):
        shutil.copy(A / f, assets / f)
    for f in ("hoops-display.woff2", "hoops-text.woff2"):
        shutil.copy(A / "fonts" / f, assets / "fonts" / f)
    story = script.get("story")
    if story:
        shutil.copy(A / "stories" / f"{story}.js", assets / "story.js")
    make_sfx(assets / "sfx")
    total = round(tl["total"] + .15, 3)
    for spec, sc in zip(script["scenes"], tl["scenes"]):
        sc["data"] = spec.get("data", {})
    tl["scenes"][-1]["duration"] = round(total - tl["scenes"][-1]["start"], 3)
    groups = C.caption_groups(tl, 3, 15)
    data = {"scenes": tl["scenes"], "captions": groups, "total": total}
    (build / "captions.srt").write_text(C.srt(C.caption_groups(tl, 8, 46)))
    M.MOODS.update(MOODS)
    music = M.build_music(script, assets, total, tl)
    clips = []
    for spec, sc in zip(script["scenes"], tl["scenes"]):
        for name, word, off, vol in plan(spec):
            t0 = 0 if word is None else next((w["start"] for w in sc["words"] if norm(w["text"]) == norm(word)), None)
            if t0 is None:
                raise SystemExit(f"sound cue '{word}' not in scene {sc['id']}")
            if name.startswith("cc0:"):
                name = name[4:]
                shutil.copy(M.SFX / f"{name}.wav", assets / "sfx" / f"{name}.wav")
            st = max(0, sc["start"] + t0 + off)
            clips.append((round(st, 3), round(min(sf.info(assets / "sfx" / f"{name}.wav").duration, total - st - .02), 3), name, vol))
    clips.sort()
    ends, audio = [], []
    for k, (st, du, name, vol) in enumerate(clips):      # one track per overlapping sound
        trk = next((i for i, e in enumerate(ends) if e <= st), len(ends))
        ends[trk:trk + 1] = [st + du]
        audio.append(f'<audio id="fx{k}" class="clip" data-start="{st}" data-duration="{du}" data-track-index="{10 + trk}" data-volume="{vol}" src="assets/sfx/{name}.wav"></audio>')
    (build / "index.html").write_text(f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="assets/gsap.min.js"></script>
    <script src="assets/engine.js"></script>{chr(10) + '    <script src="assets/story.js"></script>' if story else ""}
    <style>
      @font-face {{ font-family:'HoopsDisplay'; src:url('assets/fonts/hoops-display.woff2') format('woff2'); }}
      @font-face {{ font-family:'HoopsText'; src:url('assets/fonts/hoops-text.woff2') format('woff2'); }}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ margin:0; width:{W}px; height:{H}px; overflow:hidden; background:#160A44; }}
      #root {{ position:relative; width:100%; height:100%; }}
      #stage {{ position:absolute; left:0; top:0; width:{W}px; height:{H}px; }}
      #host {{ position:absolute; left:0; top:0; width:4px; height:4px; opacity:0; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="{W}" data-height="{H}">
      <img id="host" src="assets/host.png" alt="" />
      <canvas id="stage" width="{W}" height="{H}"></canvas>
      <audio id="vo" class="clip" data-start="0" data-duration="{tl["total"]}" data-track-index="3" data-volume="1" src="assets/voice.wav"></audio>
      <audio id="bed" class="clip" data-start="0" data-duration="{total}" data-track-index="4" data-volume="1" src="assets/music.wav"></audio>
      {chr(10).join("      " + a for a in audio)}
    </div>
    <script>
      const DATA = {json.dumps(data)};
      HOOPS.init(document.getElementById("stage"), DATA, document.getElementById("host"));
      const clock = {{ _t: 0, get t() {{ return this._t; }}, set t(v) {{ this._t = v; HOOPS.draw(v); }} }};
      const tl = gsap.timeline({{ paused: true }});
      tl.fromTo(clock, {{ t: 0 }}, {{ t: DATA.total, duration: DATA.total, ease: "none" }}, 0);
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
      HOOPS.draw(0);
      Promise.all([document.fonts.load("40px HoopsDisplay"), document.fonts.load("40px HoopsText"), document.getElementById("host").decode()]).then(() => HOOPS.draw(clock._t));
    </script>
  </body>
</html>
''')
    (build / "hyperframes.json").write_text(json.dumps({"paths": {"blocks": "compositions", "assets": "assets"}}, indent=1))
    (build / "meta.json").write_text(json.dumps({"id": script["id"], "name": script["title"]}, indent=1))
    print(f"hoops: {len(tl['scenes'])} scenes, {len(clips)} effects, {total:.1f}s, music={music}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
