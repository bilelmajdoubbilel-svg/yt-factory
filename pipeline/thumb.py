"""Thumbnails for the five sports channels, drawn with the same cartoon engine as the videos (assets/hoops/thumb.js).

  python3 pipeline/thumb.py sheet out.png content/*/*/*-s1.json    draw many, plus the size a phone shows
  python3 pipeline/thumb.py sheet out.png --wide <script> ...       the same pictures in the long-video shape

A script says what is on its picture in "thumbnail": {"words": [["LOST!", "red"]], "items": [...]}; SPORTS.md has the rules.
look_hoops.thumbnail() is what the robot calls: a Short gets 1080x1920, a long video 1280x720, as a JPEG under 2 MB.
"""
import io
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / "assets" / "hoops"
sys.path.insert(0, str(ROOT / "pipeline"))


def page_html(jobs, style=None):
    """One page that can draw every job of one drawing style; fonts differ per channel, so each job loads its own display font first."""
    new = "".join(f'<script src="{(A / f).as_uri()}"></script>' for f in ("three.min.js", "world.js", "styles.js")) + f"<script>STYLES.use({json.dumps(style)});</script>" if style else ""
    return f"""<!doctype html><meta charset="utf-8"><style>body{{margin:0;background:#000}}canvas{{display:block}}</style>
{new}<script src="{(A / 'engine.js').as_uri()}"></script><script src="{(A / 'toon.js').as_uri()}"></script><script src="{(A / 'thumb.js').as_uri()}"></script>
<canvas id="c"></canvas><script>
const JOBS = {json.dumps(jobs)};
async function run(i) {{
  const j = JOBS[i], c = document.getElementById('c'); [c.width, c.height] = j.size; document.fonts.clear();
  for (const [n, u] of [['HoopsDisplay', j.display], ['HoopsText', j.text]]) {{ const f = new FontFace(n, `url(${{u}})`); await f.load(); document.fonts.add(f); }}
  const host = new Image(); host.src = j.host; await host.decode();
  THUMB(c, j, host); return true;
}}</script>"""


def job(script_path, wide=None):
    from look_hoops import expand, wardrobe
    script = json.loads(Path(script_path).read_text())
    look = json.loads((ROOT / "channels" / f"{script['channel']}.json").read_text()).get("toon", {})
    if not script.get("thumbnail"):
        raise SystemExit(f"{script['id']}: no \"thumbnail\" in the script")
    cast = wardrobe(script)
    thumb = expand(script["thumbnail"], cast)
    thumb["back"] = expand({"items": thumb["back"]}, cast)["items"] if thumb.get("back") else None
    people = [o for kind, o in thumb["items"] if kind == "man"]
    for o in people:        # a bigger head than in the video: the face has to read on a phone
        o.setdefault("hs", 1.55 if len(people) < 2 else 1.38)
        o.setdefault("sh", 0)
    if isinstance(thumb.get("place"), str):
        thumb["place"] = expand({"bg": thumb["place"], "items": []}, cast)["bg"]
    wide = script["format"] != "short" if wide is None else wide
    return {"id": script["id"], "thumb": thumb, "cast": cast, "theme": look.get("theme", {}), "style": look.get("style"), "size": [1280, 720] if wide else [1080, 1920],
            "display": (A / "fonts" / look.get("display", "hoops-display.woff2")).as_uri(),
            "text": (A / "fonts" / look.get("text", "hoops-text.woff2")).as_uri(), "host": (A / look.get("host", "host.png")).as_uri()}


def draw(jobs):
    """-> one PIL image per job"""
    from PIL import Image
    from playwright.sync_api import sync_playwright
    out = [None] * len(jobs)
    with sync_playwright() as p, tempfile.TemporaryDirectory() as tmp:
        args = ["--allow-file-access-from-files", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]
        try:
            browser = p.chromium.launch(args=args)
        except Exception:   # Claude's cloud machines keep their own Chromium here
            browser = p.chromium.launch(args=args, executable_path="/opt/pw-browsers/chromium")
        for style in dict.fromkeys(j.get("style") for j in jobs):
            mine = [i for i, j in enumerate(jobs) if j.get("style") == style]
            page = browser.new_page(viewport={"width": 1280, "height": 1920})
            index = Path(tmp) / f"{style}.html"
            index.write_text(page_html([jobs[i] for i in mine], style))
            page.goto(index.as_uri())
            for n, i in enumerate(mine):
                try:
                    page.evaluate("run", n)
                except Exception as e:  # noqa: BLE001
                    raise SystemExit(f"{jobs[i]['id']}: {str(e)[:400]}")
                out[i] = Image.open(io.BytesIO(page.locator("#c").screenshot(type="png"))).convert("RGB")
            page.close()
        browser.close()
    return out


def save(image, path):
    """JPEG under 2 MB, YouTube's old and strictest limit."""
    for quality in (94, 88, 80, 70):
        image.save(path, "JPEG", quality=quality, subsampling=0)
        if Path(path).stat().st_size < 1_950_000:
            break


def sheet(out, paths, wide=None, cols=7):
    from PIL import Image
    images = draw([job(p, wide) for p in paths])
    w = 270 if images[0].height > images[0].width else 480
    h = round(images[0].height * w / images[0].width)
    small = (round(w * .39), round(h * .39))        # about what a list on a phone shows
    cell = (w + 10, h + small[1] + 20)
    rows = (len(images) + cols - 1) // cols
    canvas = Image.new("RGB", (cols * cell[0], rows * cell[1]), "#F2F2F2")
    for i, im in enumerate(images):
        x, y = (i % cols) * cell[0], (i // cols) * cell[1]
        canvas.paste(im.resize((w, h), Image.LANCZOS), (x, y))
        canvas.paste(im.resize(small, Image.LANCZOS), (x, y + h + 6))
    canvas.save(out)
    print(out, canvas.size, len(images))


if __name__ == "__main__":
    if len(sys.argv) < 4 or sys.argv[1] != "sheet":
        sys.exit(__doc__)
    rest = sys.argv[3:]
    sheet(sys.argv[2], [p for p in rest if p != "--wide"], True if "--wide" in rest else None)
