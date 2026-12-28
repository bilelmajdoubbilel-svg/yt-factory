"""Tools for writing sports stories (scenes of "type": "toon"). See SPORTS.md.

  python3 pipeline/story.py check content/hockey/x/ti-x-s1.json ...   tidy, build, and draw a contact sheet per script
  python3 pipeline/story.py queue hockey ti-x-s1=2027-01-04 ...       put finished scripts on their dates
  python3 pipeline/story.py reserve hockey ti-x-s1                 keep finished Shorts for a day that has none
  python3 pipeline/story.py week 2027-01-04                           what every channel has for the 7 days from a Monday

`check` times the story with the channel's recording when there is one, otherwise with the built-in Kokoro voice, so a
new script can be looked at before it is recorded. Sheets land in build/sheets/<id>.png: two stills per shot. A long
video gets several numbered sheets.
"""
import datetime as dt
import glob
import io
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "pipeline"))
import channels  # noqa: E402

CHANNELS = channels.ids()


def one(value):
    return json.dumps(value, ensure_ascii=False)


def tidy(path):
    """Write the script back with one picture item per line, so diffs and edits stay readable."""
    doc = json.load(open(path, encoding="utf-8"))
    if doc.get("recording"):   # record.py owns the layout once a script has a recording
        return doc
    lines = ["{"]
    for key, value in doc.items():
        if key == "sources":
            lines.append(' "sources": [\n  ' + ",\n  ".join(map(one, value)) + "\n ],")
        elif key not in ("scenes", "cast"):
            lines.append(f" {one(key)}: {one(value)},")
    if doc.get("cast"):
        lines.append(' "cast": {\n  ' + ",\n  ".join(f"{one(k)}: {one(v)}" for k, v in doc["cast"].items()) + "\n },")
    scenes = []
    for scene in doc["scenes"]:
        if "shots" not in scene:
            scenes.append("  " + one(scene))
            continue
        shots = []
        for shot in scene["shots"]:
            head = one({k: v for k, v in shot.items() if k != "items"})[1:-1]
            shots.append("    {" + head + ', "items": [\n     ' + ",\n     ".join(map(one, shot.get("items", []))) + "]}")
        extra = {k: v for k, v in scene.items() if k not in ("type", "narration", "shots")}
        more = "".join(f", {one(k)}: {one(v)}" for k, v in extra.items())
        scenes.append('  {"type": "toon", "narration": ' + one(scene["narration"]) + more
                      + ', "shots": [\n' + ",\n".join(shots) + "]}")
    lines.append(' "scenes": [\n' + ",\n".join(scenes) + "\n ]\n}\n")
    text = "\n".join(lines)
    doc = json.loads(text)
    open(path, "w", encoding="utf-8").write(text)
    return doc


def moments(doc, timeline):
    """[time, label] twice per shot (or per scene without shots): a third of the way in, and just before it ends; and the length of every shot."""
    from look_hoops import when
    out, lengths = [], []
    for n, (timed, scene) in enumerate(zip(timeline["scenes"], doc["scenes"])):
        shots = scene.get("shots") or [{}]   # the first basketball stories have hand-drawn scenes without shots
        edges = [0] + [when(s["at"], timed["words"], 0, timed["duration"]) for s in shots[1:]] + [timed["duration"]]
        for k, (a, b) in enumerate(zip(edges, edges[1:])):
            label, start = f"scene {n} shot {k}", timed["start"]
            lengths.append((label, b - a))
            out += [[start + a + (b - a) * .3, label], [start + b - .12, label]] if b - a > 1.3 else [[start + b - .1, label]]
    return out, lengths


def stills(build, times, first, end, width, size):
    """Draw every tenth of a second from first to end, and photograph the moments in times. -> frames, errors"""
    from PIL import Image, ImageDraw
    from playwright.sync_api import sync_playwright
    errors, frames, height = [], [], width * size[1] // size[0]
    with sync_playwright() as p:
        args = ["--allow-file-access-from-files", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]
        try:
            browser = p.chromium.launch(args=args)
        except Exception:   # Claude's cloud machines keep their own Chromium here
            browser = p.chromium.launch(args=args, executable_path="/opt/pw-browsers/chromium")
        page = browser.new_page(viewport={"width": size[0], "height": size[1]})
        page.on("pageerror", lambda e: errors.append(str(e)[:200]))
        page.goto("file://" + os.path.abspath(build) + "/index.html")
        page.evaluate("Promise.all([...document.fonts].map(f => f.load()))")
        # drawn but not photographed: a bad cue only fails while its item is on screen
        errors += page.evaluate("""([first, end]) => { const bad = {}; HOOPS.quick = true; for (let t = first; t < end; t += .1) {
            try { HOOPS.draw(t); } catch (e) { const m = String(e.message); bad[m] = bad[m] || `${t.toFixed(1)}s ${m}`; } }
            HOOPS.quick = false; return Object.values(bad); }""", [first, end])
        for t, label in times:
            error = page.evaluate("t => { try { HOOPS.draw(t); return ''; } catch (e) { return String(e.stack).slice(0, 200); } }", t)
            if error:
                errors.append(f"{t:.2f}s {error}")
            frame = Image.open(io.BytesIO(page.screenshot(type="jpeg", quality=88))).resize((width, height), Image.LANCZOS)
            ImageDraw.Draw(frame).text((5, 3), label, fill="#fff", stroke_width=2, stroke_fill="#000")
            frames.append(frame)
        browser.close()
    return frames, errors


def sheet(build, times, end, out, cols=8, width=240, size=(1080, 1920), page=0, parts=1):
    """Contact sheets of at most `page` stills each (0: one sheet). -> the files, the errors"""
    from PIL import Image
    step = -(-len(times) // parts)
    groups = [times[i:i + step] for i in range(0, len(times), step)]
    edges = [0] + [g[0][0] for g in groups[1:]] + [end]
    with ThreadPoolExecutor(parts) as pool:   # one browser per part
        done = list(pool.map(lambda j: stills(build, groups[j], edges[j], edges[j + 1], width, size), range(len(groups))))
    frames, errors = [f for fs, _ in done for f in fs], [e for _, es in done for e in es]
    os.makedirs(os.path.dirname(out), exist_ok=True)
    height, files, page = width * size[1] // size[0], [], page or len(frames)
    for at in range(0, len(frames), page):
        part = frames[at:at + page]
        canvas = Image.new("RGB", (cols * (width + 6), -(-len(part) // cols) * (height + 6)), "#888")
        for i, frame in enumerate(part):
            canvas.paste(frame, ((i % cols) * (width + 6), (i // cols) * (height + 6)))
        files.append(out if len(frames) <= page else f"{out[:-4]}-{at // page + 1}.png")
        canvas.save(files[-1])
    return files, list(dict.fromkeys(errors))


def check(path):
    doc = tidy(path)
    build = os.path.join(ROOT, "build", doc["id"])
    subprocess.run(["rm", "-rf", build], check=True)
    os.makedirs(build)
    channel = os.path.join(ROOT, "channels", doc["channel"] + ".json")
    for step in (["voice.py", path, build], ["look_hoops.py", path, build, channel]):
        run = subprocess.run([sys.executable, os.path.join(ROOT, "pipeline", step[0]), *step[1:]], cwd=ROOT,
                             capture_output=True, text=True)
        if run.returncode:
            return f"FAILED {doc['id']} in {step[0]}: " + (run.stderr or run.stdout).strip()[-500:]
    timeline = json.load(open(os.path.join(build, "timeline.json"), encoding="utf-8"))
    times, lengths = moments(doc, timeline)
    out = os.path.join(ROOT, "build", "sheets", doc["id"] + ".png")
    last = timeline["scenes"][-1]
    seconds = last["start"] + last["duration"]
    if doc["format"] == "short":
        files, errors = sheet(build, times, seconds, out)
        note = " TOO LONG, cut it under 50 s" if seconds > 50 else ""
    else:
        files, errors = sheet(build, times, seconds, out, cols=4, width=480, size=(1920, 1080), page=44, parts=3)
        note = "" if 330 <= seconds <= 510 else " aim for 6 to 8 minutes"
        note += "".join(f"\n   {label} lasts {s:.1f} s, {'split it' if s > 8.5 else 'too quick to read'}" for label, s in lengths if s > 8.5 or s < 1)
    note += "" if doc.get("thumbnail") else " NO THUMBNAIL yet"
    return f"{'ERRORS' if errors else 'ok'} {doc['id']}: {seconds:.1f} s, {len(times)} stills, {' '.join(files)}{note}" + "".join("\n   " + e for e in errors)


def shelved(name):
    """Stories that are finished but stay off the channels: too close to a rule or to what advertisers avoid."""
    why = json.load(open(os.path.join(ROOT, "state", "shelf.json"), encoding="utf-8")).get(name)
    if why:
        sys.exit(f"{name} is on the shelf ({why}), see YOUTUBE_RULES.md")


def queue(channel, pairs):
    path = os.path.join(ROOT, "content", channel, "queue.json")
    items = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else []
    for pair in pairs:
        name, date = pair.split("=")
        dt.date.fromisoformat(date)
        shelved(name)
        found = glob.glob(os.path.join(ROOT, "content", channel, "*", name + ".json"))
        if len(found) != 1:
            sys.exit(f"{name}: found {len(found)} scripts")
        script = os.path.relpath(found[0], ROOT)
        kind = "short" if json.load(open(found[0], encoding="utf-8"))["format"] == "short" else "long"
        out = [i for i in items if i.get("stand_in") and i["date"] == date and i["kind"] == kind and i["script"] != script]
        items = [i for i in items if i["script"] != script and i not in out] + [{"script": script, "kind": kind, "date": date}]
        for i in out:   # the news is here: its stand-in goes back to the reserve
            reserve(channel, [os.path.splitext(os.path.basename(i["script"]))[0]])
    items.sort(key=lambda i: (i["date"], i["kind"]))
    with open(path, "w", encoding="utf-8") as f:
        f.write(json.dumps(items, indent=1) + "\n")
    print(channel, len(items), "items")


def reserve(channel, names):
    """Finished Shorts without a date: pipeline/publish.py takes the first one when a day of the plan has no Short."""
    path = os.path.join(ROOT, "content", channel, "reserve.json")
    items = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else []
    for name in names:
        shelved(name)
        found = glob.glob(os.path.join(ROOT, "content", channel, "*", name + ".json"))
        if len(found) != 1:
            sys.exit(f"{name}: found {len(found)} scripts")
        script = os.path.relpath(found[0], ROOT)
        items = [i for i in items if i != script] + [script]
    with open(path, "w", encoding="utf-8") as f:
        f.write(json.dumps(items, indent=1) + "\n")
    print(channel, len(items), "in the reserve")


def week(monday):
    first = dt.date.fromisoformat(monday)
    for channel in CHANNELS:
        items = json.load(open(os.path.join(ROOT, "content", channel, "queue.json"), encoding="utf-8"))
        for i in range(7):
            day = (first + dt.timedelta(i)).isoformat()
            due = [x for x in items if x["date"] == day]
            for item in due or [None]:
                if item is None:
                    print(f"{day} {channel:10} -- NOTHING QUEUED")
                    continue
                doc = json.load(open(os.path.join(ROOT, item["script"]), encoding="utf-8"))
                voiced = glob.glob(os.path.join(ROOT, item["script"][:-5] + ".*.mp3"))
                print(f"{day} {channel:10} {item['kind']:5} {'recorded' if voiced else 'no voice yet':12} {doc['title']}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    command, rest = sys.argv[1], sys.argv[2:]
    if command == "check":
        with ThreadPoolExecutor(2) as pool:   # more at once is slower: each one runs a voice model and a browser
            for line in pool.map(check, rest):
                print(line, flush=True)
    elif command == "queue":
        queue(rest[0], rest[1:])
    elif command == "reserve":
        reserve(rest[0], rest[1:])
    elif command == "week":
        week(rest[0])
    else:
        sys.exit(__doc__)
