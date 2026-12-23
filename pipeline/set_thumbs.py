"""Put our own thumbnails on uploaded videos, Shorts included (YouTube opened Shorts to the API on 3 November 2026).

  python pipeline/set_thumbs.py --channel hockey|all [--wait 300] [--dry-run]

Runs after every publish and by hand (thumbs.yml). For each video of the last two weeks and the coming days whose script
has a "thumbnail": wait until YouTube has finished processing it (before that a Short's picture may be ignored), draw the
picture and send it. state/thumbs-<channel>.json remembers what was sent; a changed drawing is sent again. Whatever goes
wrong is printed and tried again on the next run: a missing thumbnail never stops a video.
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
API = "https://www.googleapis.com"
SPORTS = ["soccer", "baseball", "football", "basketball", "hockey"]


def todo(channel, sent, today):
    scripts = {}
    for f in (ROOT / "content" / channel).glob("*/*.json"):
        doc = json.loads(f.read_text())
        if isinstance(doc, dict) and doc.get("thumbnail"):
            scripts[doc["id"]] = (f, hashlib.sha1(json.dumps(doc["thumbnail"], sort_keys=True).encode()).hexdigest()[:12])
    out = []
    for p in json.loads((ROOT / "state" / "published.json").read_text()):
        if p.get("channel") != channel or p["id"] not in scripts or (today - dt.date.fromisoformat(p["date"])).days > 14:
            continue
        script, look = scripts[p["id"]]
        if sent.get(p["video_id"], {}).get("look") != look:
            out.append((p["video_id"], p["id"], script, look))
    return out


def run(channel, wait, dry):
    import requests
    from thumb import draw, job, save
    from upload import access_token
    cfg = json.loads((ROOT / "channels" / f"{channel}.json").read_text())
    if cfg.get("look") != "hoops" or not cfg.get("ready"):
        return
    book = ROOT / "state" / f"thumbs-{channel}.json"
    sent = json.loads(book.read_text()) if book.exists() else {}
    jobs = todo(channel, sent, dt.datetime.now(dt.timezone.utc).date())
    if not jobs:
        print(f"{channel}: every thumbnail is up to date")
        return
    out = ROOT / "out"
    out.mkdir(exist_ok=True)
    pictures = {}
    for (vid, sid, *_), image in zip(jobs, draw([job(j[2]) for j in jobs])):
        pictures[vid] = out / f"{sid}.jpg"
        save(image, pictures[vid])
        print("drawn", pictures[vid].name, image.size, pictures[vid].stat().st_size // 1024, "KB")
    if dry:
        return
    h = {"Authorization": f"Bearer {access_token(os.environ[cfg['youtube_token_secret']], cfg.get('youtube_client', 'YT'))}"}
    end, waiting = time.time() + wait, {j[0]: j for j in jobs}
    while waiting:
        r = requests.get(f"{API}/youtube/v3/videos", headers=h, timeout=30, params={"part": "processingDetails,status", "id": ",".join(waiting)})
        r.raise_for_status()
        items = {v["id"]: v for v in r.json().get("items", [])}
        for vid in [v for v in waiting if v not in items]:
            print(channel, waiting.pop(vid)[1], vid, "is not on the channel any more")
        for vid, v in items.items():
            state = v.get("processingDetails", {}).get("processingStatus")
            if state == "processing":
                continue
            _, sid, _, look = waiting.pop(vid)
            if state not in ("succeeded", None):
                print(channel, sid, vid, "processing", state)
                continue
            t = requests.post(f"{API}/upload/youtube/v3/thumbnails/set?videoId={vid}", timeout=120,
                              headers={**h, "Content-Type": "image/jpeg"}, data=pictures[vid].read_bytes())
            sizes = {k: (p.get("width"), p.get("height")) for k, p in (t.json().get("items") or [{}])[0].items() if isinstance(p, dict)} if t.ok else t.text[:400]
            print("thumbnail", channel, sid, vid, t.status_code, v["status"].get("privacyStatus"), v["status"].get("publishAt", ""), sizes)
            if t.ok:
                sent[vid] = {"id": sid, "look": look, "at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
                book.write_text(json.dumps(sent, indent=1) + "\n")
        if not waiting:
            break
        if time.time() > end:
            print(channel, "still processing, next run:", ", ".join(j[1] for j in waiting.values()))
            break
        time.sleep(20)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--channel", default="all")
    ap.add_argument("--wait", type=int, default=300)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    for ch in SPORTS if a.channel == "all" else [a.channel]:
        try:
            run(ch, a.wait, a.dry_run)
        except (Exception, SystemExit) as e:  # noqa: BLE001
            print(f"{ch}: thumbnails skipped: {str(e)[:300]}", file=sys.stderr)
