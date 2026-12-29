"""The cartoon look of the five sports channels: "look": "hoops" in channels/<id>.json.

    python pipeline/look_hoops.py <script.json> <build_dir> <channel.json>     # compose step, after voice.py

The pictures are drawn by assets/hoops/engine.js (one canvas, a pure function of time). This file prepares its data,
the captions, the sound effects and the music. A scene with "shots" is drawn by assets/hoops/toon.js from the script
alone (how to write one: SPORTS.md); other scene types are listed at the top of engine.js or live in a story file.
channels/<id>.json "toon" gives a channel its own colours, fonts, host and drawing style: {"theme", "display", "text", "host", "style"}.
"""
import json
import os
import random
import re
import shutil
import sys
import zlib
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
SIZE = {"short": (1080, 1920), "long": (1920, 1080)}      # what engine.js calls TALL and WIDE
SR = 44100
MOODS = {"tension": ["music-energetic-jazz-funk.mp3", "music-funky-house.mp3"],
         "drive": ["music-energetic-22s.mp3", "music-funky-house.mp3"], "vintage": ["music-energetic-jazz-funk.mp3", "music-lofi-lobby.mp3"],
         "cold": ["music-tension-22s.mp3", "music-funky-house.mp3", "music-tension-soft.mp3"], "bright": ["music-happy-clap-17s.mp3", "music-energetic-jazz-funk.mp3"]}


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
    n = int(.4 * SR)
    t = np.arange(n) / SR
    crack = _band(rng.normal(size=n), 900, 7000) * np.exp(-t / .012) + .8 * np.sin(2 * np.pi * 1180 * t) * np.exp(-t / .03) + .6 * np.sin(2 * np.pi * 620 * t) * np.exp(-t / .045)
    kick = np.sin(2 * np.pi * (150 * t - 130 * t * t)) * np.exp(-t / .06) + .7 * _band(rng.normal(size=n), 300, 2600) * np.exp(-t / .018)
    puck = _band(rng.normal(size=n), 1200, 8000) * np.exp(-t / .01) + .7 * np.sin(2 * np.pi * 420 * t) * np.exp(-t / .04)
    n = int(.7 * SR)
    t = np.arange(n) / SR
    whistle = np.sin(2 * np.pi * (2850 * t + 9 * np.sin(2 * np.pi * 38 * t))) * np.minimum(1, t / .02) * np.minimum(1, (.7 - t) / .08) + .2 * _band(rng.normal(size=n), 2000, 6000) * np.minimum(1, (.7 - t) / .1)
    ring = (np.sin(2 * np.pi * 1320 * t) + .8 * np.sin(2 * np.pi * 1660 * t)) * (.55 + .45 * np.sign(np.sin(2 * np.pi * 21 * t))) * np.minimum(1, (.7 - t) / .15)
    skate = _band(rng.normal(size=n), 2500, 9000) * np.sin(np.pi * t / .7) ** 2
    boom = np.sin(2 * np.pi * (70 * t - 30 * t * t)) * np.exp(-t / .16) + .5 * _band(rng.normal(size=n), 100, 1800) * np.exp(-t / .12)
    for name, x in dict(swish=swish, clank=clank, bounce=bounce, crowd=crowd, crack=crack, kick=kick, puck=puck, whistle=whistle, ring=ring, skate=skate, boom=boom).items():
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
    }.get(sc.get("type"), [])


CUE = re.compile(r"^(.*?)(?:#(\d+))?([+-][\d.]+)?$")


def when(v, words, s0, s1):
    """The same time words as toon.js: a number from the start of the shot, or "word", "word#2", "word+.2", "end-.3"."""
    if isinstance(v, (int, float)):
        return s0 + v
    if not re.search(r"[+-][\d.]+$", v):
        w = next((w for w in words if norm(w["text"]) == norm(v)), None)
        if w:
            return w["start"] - .05
    name, n, off = CUE.match(v).groups()
    off = float(off or 0)
    if name in ("end", "start"):
        return (s1 if name == "end" else s0) + off
    hits = [w for w in words if norm(w["text"]) == norm(name)]
    if len(hits) < int(n or 1):
        raise SystemExit(f"cue '{v}' is not a word of: {' '.join(w['text'] for w in words)}")
    return hits[int(n or 1) - 1]["start"] - .05 + off


STEPS = {"papercut": 12, "clay": 15, "pixel": 12, "rubberhose": 12}   # styles that move in steps, like paper or clay moved by hand (fps in styles.js)


def flights(script, tl, build, wide, style=None):
    """Shots with "fly" (pipeline/fly): real 3D pictures that film.py has drawn before it films. Returns [{name, t0, t1, n}]."""
    if os.environ.get("NO_FLY"):                             # second try after the flights could not be drawn (make_video.sh)
        if any(s.get("fly") for spec in script["scenes"] for s in spec.get("shots", [])):
            raise SystemExit("this script has flights written into it: without them it would be empty")
        return []
    out, jobs = [], []
    for spec, sc in zip(script["scenes"], tl["scenes"]):
        shots = spec.get("shots", [])
        at = [0.0 if i == 0 else when(s["at"], sc["words"], 0, sc["duration"]) for i, s in enumerate(shots)] + [sc["duration"]]
        for i, s in enumerate(shots):
            if not s.get("fly"):
                continue
            sys.path.insert(0, str(ROOT / "pipeline" / "fly"))
            import fly
            f = {"name": f"{sc['id']}-{i}", "t0": round(sc["start"] + at[i], 3), "t1": round(sc["start"] + at[i + 1], 3)}
            if style in STEPS:
                f["fps"] = STEPS[style]
            f["n"] = int((f["t1"] - f["t0"]) * f.get("fps", fly.FPS)) + 2
            jobs.append({**f, **({"size": [384, 216] if wide else [216, 384]} if style == "pixel" else {}), "spec": fly.spec(s["fly"], at[i + 1] - at[i], lambda w, a=at[i], b=at[i + 1], sc=sc: when(w, sc["words"], a, b) - a)})
            sc["data"]["shots"][i]["fly"] = f["name"]
            out.append(f)
        for i, s in enumerate(shots):                        # a cutaway inside a shot: the picture changes for a moment, the shot goes on underneath
            o = s.get("over")
            if not o:
                continue
            sys.path.insert(0, str(ROOT / "pipeline" / "fly"))
            import fly
            f = {"name": f"{sc['id']}-{i}o", "t0": round(sc["start"] + o["t0"], 3), "t1": round(sc["start"] + o["t1"], 3)}
            if style in STEPS:
                f["fps"] = STEPS[style]
            f["n"] = int((f["t1"] - f["t0"]) * f.get("fps", fly.FPS)) + 2
            jobs.append({**f, **({"size": [384, 216] if wide else [216, 384]} if style == "pixel" else {}), "spec": fly.spec(o["fly"], o["t1"] - o["t0"])})
            sc["data"]["shots"][i]["over"] = {**o, "fly": f["name"]}
            out.append(f)
    if jobs:
        (build / "fly.json").write_text(json.dumps({"size": [1920, 1080] if wide else [1080, 1920], "flights": jobs}, indent=1))
    return out


KIT = ROOT / "assets" / "sfx-kit"     # wyzowl/sfx-kit (CC0): every sound comes with the moment inside it that belongs on the picture
WHOOSH = ["whoosh-medium-medium", "whoosh-medium-soft", "whoosh-fast-medium", "swipe-slow-firm"]


def kit_sounds(script, tl, total):
    """What the whole film adds: a rise into the turn and a hit on it, and air pulled back into the first picture at the end."""
    out, turn = [(total, "reverse-whoosh-long-soft", .8)], script.get("turn")
    if turn:
        t = tl["scenes"][turn]["start"]
        out += [(t, "riser-2s-soft", .8), (t, "boom-hit-medium", 1)]
    return out


def shot_sounds(shots, sc, kit=False):
    """Sounds that follow from the picture: a cut, a stamp, a thing that pops up or drops, plus each item's own "snd"."""
    out, words, d = [], sc["words"], sc["duration"]
    at = [0.0 if i == 0 else when(s["at"], words, 0, d) for i, s in enumerate(shots)]
    if any(b <= a for a, b in zip(at, at[1:])):
        raise SystemExit(f"{sc['id']}: shots are not in the order of the words: {at}")
    for i, s in enumerate(shots):
        s0, s1 = at[i], at[i + 1] if i + 1 < len(shots) else d
        out.append(("cut", s0, 0))
        if kit and s.get("fly") and s1 - s0 > 1.3:           # the camera flies: slow air, strongest in the middle of the way
            out.append(("kit:whoosh-slow-soft", (s0 + s1) / 2, .8))
        if s.get("over"):
            out += [("cut", s["over"]["t0"], 0), ("cut", s["over"]["t1"], 0)] + ([("kit:whoosh-slow-soft", (s["over"]["t0"] + s["over"]["t1"]) / 2, .8)] if kit else [])
        for snd in s.get("snd", []):
            name, t, vol = (snd + [0, .4])[:3] if len(snd) < 3 else snd
            out.append((name, when(t, words, s0, s1), vol))
        for kind, o in ((x[0], x[1] if len(x) > 1 else {}) for x in s.get("items", [])):
            t = when(o.get("at", 0), words, s0, s1)
            if o.get("snd"):
                snd = o["snd"] if isinstance(o["snd"], list) else [o["snd"]]
                out.append((snd[0], t + (snd[1] if len(snd) > 1 else 0), snd[2] if len(snd) > 2 else .4))
            elif kind == "stamp":
                out.append(("cc0:stamp-thud", t + .02, .5))
            elif kit and o.get("pop"):
                big = kind == "text"
                out.append(("kit:data-number-land" if big and any(c.isdigit() for c in str(o.get("s"))) else "kit:impact-medium-soft" if big else "kit:pop-large-in", t, 1))
            elif o.get("pop"):
                out.append(("cc0:pop-1" if len(out) % 2 else "cc0:pop-2", t, .26))
            elif o.get("drop"):
                out.append(("cc0:impact-soft-2", t + .32, .5))
    return out


def wardrobe(script):
    """Who can appear: the shared outfits of assets/hoops/cast.json plus the script's own ({"base": <a shared one>, ...})."""
    cast = json.loads((A / "cast.json").read_text())
    for name, o in script.get("cast", {}).items():
        o = {"base": o} if isinstance(o, str) else o
        if o.get("base") and o["base"] not in cast:
            raise SystemExit(f"cast {name}: no outfit called {o['base']}")
        cast[name] = {**cast.get(o.get("base"), {}), **o}
    dress(script, cast)
    return cast


PLAIN = ("num", "chest", "suit", "tie", "crest", "buttons", "vstripes", "hstripes", "band", "sash", "apron", "gown", "scarf", "pads", "fat", "top", "gloveN", "gloveF", "hat2")


def dress(script, cast):
    """Give every person of a story an own haircut and own clothes, so nobody looks like the next one. What a script says itself always wins.

    The choice hangs on the story's id: the same story always gets the same people. Stories from before 1965 wear shirts, waistcoats and partings."""
    years = [int(y) for sc in script["scenes"] for y in re.findall(r"\b(1[0-9]{3}|20[0-9]{2})\b", str(sc.get("when") or (sc.get("data") or {}).get("when") or ""))]
    old = bool(years) and min(years) < 1965
    pick = random.Random(zlib.crc32(script["id"].encode()))

    def bag(things):                                      # like drawing from a bag: every kind once before any comes twice
        left = []
        while True:
            left = left or pick.sample(things, len(things))
            yield left.pop()
    men, women, tops = bag([0, 4, 1, 0] if old else [0, 1, 2, 3, 4, 5, 6]), bag(["", "bun", "locks"] if old else ["", "bun", "pony", "bob", "locks"]), \
        bag(["shirt", "vest", ""] if old else ["hoodie", "jacket", "shirt", "stripes", "vest", "knit", "pocket", ""])
    shots = [set(re.findall(r'"([\w-]+)"', json.dumps(x.get("items", [])))) for sc in script["scenes"] for x in sc.get("shots", [])]
    known = []                                            # (name, what they look like, hair, clothes) of everybody dressed so far
    for name, o in script.get("cast", {}).items():
        base, c = (o if isinstance(o, str) else o.get("base")), cast[name]
        own = o if isinstance(o, dict) else {}
        if c.get("hair") or c.get("long") or c.get("gown"):
            continue
        me = (base == "woman", c.get("skin"), c.get("hairc"), c.get("c1"))
        # the same skin and hair, and never in one picture together (or the same shirt too): the same person, younger or in other clothes
        twin = next((k for k in known if k[1][:3] == me[:3] and (k[1] == me or not any({name, k[0]} <= x for x in shots))), None)
        hair = top = None
        if base == "woman" and "hat" not in own:
            hair = twin[2] if twin and twin[2] is not None else next(women)
            c.update({"bun": {"hat": "bun"}, "locks": {"hat": None, "long": 2}, "pony": {"hat": None, "back2": "pony"}, "bob": {"hat": None, "back2": "bob"}}.get(hair, {}))
        elif base != "woman" and c.get("hat") in (None, "", "headset") and "hv" not in own:
            calm = bool(c.get("suit") or c.get("hairc") == 5)  # no spikes over a suit or on grey hair
            hair = c["hv"] = twin[2] if twin and twin[2] is not None else next(h for h in men if not calm or h in (0, 1, 2, 4))
        if base in ("man", "man2", "woman") and "leg" not in own and not any(c.get(k) for k in PLAIN):
            top = c["top"] = twin[3] if twin and twin[1] == me and twin[3] is not None else next(tops)
        known.append((name, me, hair, top))


PLACE_WORDS = {"snow": ("snow", 1), "window": ("window", 260), "panels": ("panels", 1), "lockers": ("lockers", "#4A6FA0"), "outdoor": ("outdoor", 1),
               "flash": ("flash", 1), "empty": ("empty", 1), **{t: ("time", t) for t in ("day", "dusk", "night", "grey", "morning")}}


def expand(shot, cast):
    """Short forms: "bg": "gridiron snow grey" and ["suit", {...}] for ["man", {"who": "suit", ...}]."""
    shot = dict(shot)
    if isinstance(shot.get("bg"), str) and " " in shot["bg"]:
        place, *words = shot["bg"].split()
        shot["bg"] = {"place": place, **dict(PLACE_WORDS[w] for w in words)}
    items = []
    for kind, *rest in shot.get("items", []):
        o = dict(rest[0]) if rest else {}
        if kind in cast:
            kind, o = "man", {"who": kind, **o}
        for key in ("view", "a", "b"):
            if isinstance(o.get(key), dict) and "items" in o[key]:
                o[key] = expand(o[key], cast)
        items.append([kind, expand(o, cast) if kind == "group" else o])
    shot["items"] = items
    return shot


def thumbnail(script_path, channel_path, out):
    """What thumbnail.py calls: the drawing lives in thumb.py and assets/hoops/thumb.js."""
    import thumb
    thumb.save(thumb.draw([thumb.job(script_path)])[0], out)
    print("thumbnail", out)


def styled(style, add=None):
    """The script tags of a drawing style: the 3D library, the places, the styles, and which one this channel uses (add: changes to it)."""
    if not style:
        return ""
    return "".join(f'    <script src="assets/{f}"></script>\n' for f in ("three.min.js", "world.js", "styles.js")) + f'    <script>window.HOOPS_ADD = {json.dumps(add or {})}; STYLES.use({json.dumps(style)});</script>\n'


def cutter(names, seed, kit=False):
    """The sound of a cut: one of the channel's own few, never the same twice in a row, all equally loud, loudest on the cut."""
    r, last, facts = random.Random(seed), None, {}
    if kit:
        k = 0

        def air():
            nonlocal k
            k += 1
            return f"kit:{WHOOSH[(k + r.randrange(2)) % len(WHOOSH)]}", 0, 1
        return air
    for n in names:
        x, rate = sf.read(M.SFX / f"{n}.wav", always_2d=True)
        k = int(.05 * rate)
        loud = [float(np.sqrt(np.mean(x[i:i + k] ** 2))) for i in range(0, max(1, len(x) - k), k)]
        facts[n] = (min(.4, int(np.argmax(loud)) * .05), min(.6, 10 ** (-31.5 / 20) / max(loud)))

    def pick():
        nonlocal last
        last = r.choice([n for n in names if n != last] or names)
        return f"cc0:{last}", *facts[last]
    return pick


def own_piece(script, cfg, assets, total, tl):
    """The piece score.py writes for this video, when the channel has a band. A script may name the scene of the "turn"."""
    import score
    if not cfg.get("band") or not score.ready():
        return None
    starts, long = [s["start"] for s in tl["scenes"]], script["format"] != "short"
    if long:
        starts = [0.0] + [t for t, s in zip(starts, script["scenes"]) if s.get("chapter") and t > 8]
    return score.write(cfg["band"], script["id"], starts, total, assets / "music.wav", long, script.get("turn"), assets / "voice.wav")


def main(script_path, build_dir, channel_path):
    script = json.loads(Path(script_path).read_text())
    look = json.loads(Path(channel_path).read_text()).get("toon", {})
    wide = script["format"] != "short"
    W, H = SIZE["long" if wide else "short"]
    build = Path(build_dir)
    tl = json.loads((build / "timeline.json").read_text())
    assets = build / "assets"
    (assets / "sfx").mkdir(parents=True, exist_ok=True)
    (assets / "fonts").mkdir(exist_ok=True)
    shutil.copy(ROOT / "node_modules" / "gsap" / "dist" / "gsap.min.js", assets / "gsap.min.js")
    shutil.copy(A / "engine.js", assets / "engine.js")
    style = look.get("style")            # a drawing style of assets/hoops/styles.js, with the 3D places of world.js; none: the first flat look
    if style:
        for f in ("three.min.js", "world.js", "styles.js"):
            shutil.copy(A / f, assets / f)
    shutil.copy(A / look.get("host", "host.png"), assets / "host.png")
    for f, name in (("hoops-display.woff2", "display"), ("hoops-text.woff2", "text")):
        shutil.copy(A / "fonts" / look.get(name, f), assets / "fonts" / f)
    story = script.get("story") or ("toon" if any("shots" in s for s in script["scenes"]) else None)
    if story:
        shutil.copy(A / "toon.js" if story == "toon" else A / "stories" / f"{story}.js", assets / "story.js")
    make_sfx(assets / "sfx")
    total = round(tl["total"] + .15, 3)
    if script.get("fly", look.get("fly")) and not os.environ.get("NO_FLY"):       # real 3D flights into the places of the story (pipeline/fly/auto.py)
        sys.path.insert(0, str(ROOT / "pipeline" / "fly"))
        import auto
        for i, amount, side in auto.money(script, tl, wardrobe(script)):
            print(f"  money in scene {i + 1}: {amount} as a pile of dollar bills, {side} m wide")
        for i, sport, way, cut in auto.add(script, tl, wardrobe(script)):
            print(f"  flight in scene {i + 1}: {sport}, {way}, {cut} s")
    for spec, sc in zip(script["scenes"], tl["scenes"]):
        sc["data"] = {"shots": [expand(x, wardrobe(script)) for x in spec["shots"]], **({"when": spec["when"]} if spec.get("when") else {})} if "shots" in spec else spec.get("data", {})
        sc["type"] = "toon" if "shots" in spec else sc.get("type", spec.get("type"))
    words = (script.get("thumbnail") or {}).get("words")
    if not wide and words and "shots" in script["scenes"][0] and script.get("hook") != 0:   # "hook": 0 in a script opens without them
        tl["scenes"][0]["data"]["hook"] = [w if isinstance(w, list) else [w, "white"] for w in words]
    tl["scenes"][-1]["duration"] = round(total - tl["scenes"][-1]["start"], 3)
    few = {**look.get("draw", {}), **script.get("draw", {})}.get("cap")     # [words, letters, size]: fewer and bigger words at a time
    groups = C.caption_groups(tl, *((7, 40) if wide else few[:2] if few else (3, 15)))
    data = {"scenes": tl["scenes"], "captions": groups, "total": total, "cast": wardrobe(script), "theme": look.get("theme", {}), "wide": wide, "id": script["id"]}
    data["flights"] = flights(script, tl, build, wide, style)
    (build / "captions.srt").write_text(C.srt(C.caption_groups(tl, 8, 46)))
    music = own_piece(script, look.get("music") or {}, assets, total, tl)
    if music:
        import score
        about = music.about
    else:
        M.MOODS.update(MOODS)
        about = M.build_music(dict(script, own_music=look.get("music")), assets, total, tl)
    kit = json.loads((KIT / "sounds.json").read_text()) if script.get("kit", look.get("kit")) else {}
    clips, stings, cut = [], [], cutter(look.get("cuts") or ["whoosh-soft", "whoosh-short"], script["id"], kit)

    def put(t, n, v):                    # a sound of the kit: its own moment lands on t, some way under the voice
        f = kit[n]
        shutil.copy(KIT / f"{n}.wav", assets / "sfx" / f"{n}.wav")
        st = t - f["at"]
        if st >= 0:
            clips.append((round(st, 3), round(min(f["dur"], total - st - .02), 3), n, round(min(1, v * 10 ** ((f["under"] - 4) / 20)), 3)))
    for t, n, v in kit_sounds(script, tl, total) if kit else []:
        put(t, n, v)
    for spec, sc in zip(script["scenes"], tl["scenes"]):
        cues = [(n, None, t, v) for n, t, v in shot_sounds(spec["shots"], sc, kit)] if "shots" in spec else plan(spec)
        for name, word, off, vol in cues:
            t0 = 0 if word is None else next((w["start"] for w in sc["words"] if norm(w["text"]) == norm(word)), None)
            if t0 is None:
                raise SystemExit(f"sound cue '{word}' not in scene {sc['id']}")
            if name == "cut":
                name, lead, vol = cut()
                off -= lead
            if music and score.STINGS.get(name):
                stings.append((max(0, sc["start"] + t0 + off), name, vol))
                continue
            if name.startswith("kit:"):
                put(sc["start"] + t0 + off, name[4:], vol)
                continue
            if name.startswith("cc0:"):
                name = name[4:]
                shutil.copy(M.SFX / f"{name}.wav", assets / "sfx" / f"{name}.wav")
            st = max(0, sc["start"] + t0 + off)
            clips.append((round(st, 3), round(min(sf.info(assets / "sfx" / f"{name}.wav").duration, total - st - .02), 3), name, vol))
    if stings:
        score.stings(music, stings, total, assets / "sfx" / "stings.wav")
        clips.append((0, total, "stings", 1))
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
{styled(style, {**look.get('draw', {}), **(script.get('draw') or {})})}    <script src="assets/engine.js"></script>{chr(10) + '    <script src="assets/story.js"></script>' if story else ""}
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
    sounds = [(0, tl["total"], "assets/voice.wav", 1), (0, total, "assets/music.wav", 1)] + [(st, du, f"assets/sfx/{name}.wav", vol) for st, du, name, vol in clips]
    (build / "sounds.json").write_text(json.dumps({"total": total, "size": [W, H], "clips": sounds}))      # for film.py
    (build / "hyperframes.json").write_text(json.dumps({"paths": {"blocks": "compositions", "assets": "assets"}}, indent=1))
    (build / "meta.json").write_text(json.dumps({"id": script["id"], "name": script["title"]}, indent=1))
    print(f"hoops: {len(tl['scenes'])} scenes, {len(clips)} effects, {total:.1f}s, music={about}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
