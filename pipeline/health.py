"""Is any channel in trouble with YouTube? Looks at every channel and every upload and writes state/health.json.

  python pipeline/health.py [--all] [--dry-run]      (--all: channels that are not "ready" too)

What YouTube tells through the API:
  - a video it took down        status.uploadStatus "rejected" + rejectionReason (inappropriate, termsOfUse, copyright, claim ...)
  - an age limit on a video     contentDetails.contentRating.ytRating
  - a video blocked somewhere   contentDetails.regionRestriction (what a copyright or likeness claim does)
  - a video marked "for kids"   status.madeForKids
  - a channel that lost rights  status.longUploadsStatus "disallowed", or no answer at all
  - a video of state/published.json that is no longer on the channel
Warnings and strikes themselves are shown only in YouTube Studio and in the owner's mail; a video taken down is how they begin.
A take-down puts the channel in state/paused.json: pipeline/publish.py sends nothing to it until the line is removed by hand.
A problem makes the run red, so GitHub mails the owner. Nothing private is printed.
"""
import datetime as dt
import json
import os
import sys
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
import channels  # noqa: E402
from upload import access_token  # noqa: E402

API = "https://www.googleapis.com/youtube/v3"
STATE = ROOT / "state"
MUSIC = ("claim", "copyright")


def get(h, what, **params):
    r = requests.get(f"{API}/{what}", headers=h, params=params, timeout=30)
    r.raise_for_status()
    return r.json()


def uploads(h, playlist):
    page = ""
    while page is not None:
        d = get(h, "playlistItems", part="contentDetails", playlistId=playlist, maxResults=50, **({"pageToken": page} if page else {}))
        yield from (x["contentDetails"]["videoId"] for x in d.get("items", []))
        page = d.get("nextPageToken")


def look(cfg, ours):
    """-> (what to know about this channel, problems, take-downs)"""
    h = {"Authorization": f"Bearer {access_token(os.environ[cfg['youtube_token_secret']], cfg.get('youtube_client', 'YT'))}"}
    items = get(h, "channels", part="status,contentDetails", mine="true").get("items")
    if not items or items[0]["id"] != cfg["youtube_channel_id"]:
        return {"answer": "none"}, ["the channel does not answer"], ["channel"]
    me = items[0]
    problems, down = [], []
    if me["status"].get("longUploadsStatus") == "disallowed":
        problems.append("long uploads are not allowed any more (this happens after a strike)")
    if me["status"].get("madeForKids"):
        problems.append("the whole channel is marked as made for kids")
    try:
        ids = list(uploads(h, me["contentDetails"]["relatedPlaylists"]["uploads"]))
    except requests.HTTPError as e:     # a channel without any upload has no list yet
        if e.response.status_code != 404:
            raise
        ids = []
    seen = {}
    for i in range(0, len(ids), 50):
        for v in get(h, "videos", part="status,contentDetails", id=",".join(ids[i:i + 50])).get("items", []):
            seen[v["id"]] = v
    for vid, v in seen.items():
        s, c, name = v["status"], v.get("contentDetails", {}), ours.get(vid, "another video")
        if s.get("uploadStatus") == "rejected":
            problems.append(f"{vid} ({name}): taken down, reason {s.get('rejectionReason')}")
            down.append(vid)
        elif s.get("uploadStatus") == "failed":
            problems.append(f"{vid} ({name}): the upload failed, {s.get('failureReason')}")
        if c.get("contentRating", {}).get("ytRating"):
            problems.append(f"{vid} ({name}): limited to adults")
        if c.get("regionRestriction"):
            problems.append(f"{vid} ({name}): blocked in some countries")
        if s.get("madeForKids"):
            problems.append(f"{vid} ({name}): marked as made for kids")
    problems += [f"{vid} ({name}): no longer on the channel" for vid, name in ours.items() if vid not in seen]
    return {"answer": "ok", "videos": len(seen), "long_uploads": me["status"].get("longUploadsStatus")}, problems, down


def main():
    book = json.loads((STATE / "published.json").read_text())
    held = json.loads((STATE / "held.json").read_text()) if (STATE / "held.json").exists() else []
    paused_at = STATE / "paused.json"
    paused = json.loads(paused_at.read_text()) if paused_at.exists() else {}
    now, out, bad = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), {}, 0
    for c in channels.ids(only_ready="--all" not in sys.argv):
        cfg = channels.config(c)
        if not cfg.get("youtube_channel_id") or not os.environ.get(cfg["youtube_token_secret"]):
            continue
        ours = {x["video_id"]: x["id"] for x in book + held if x["channel"] == c}
        try:
            facts, problems, down = look(cfg, ours)
        except requests.RequestException as e:
            facts, problems, down = {"answer": "error"}, [f"could not be checked ({getattr(e.response, 'status_code', 'no answer')})"], []
        out[c] = {**facts, "problems": problems}
        print(f"{c}: {facts} " + ("no problem" if not problems else ""))
        for p in problems:
            print(f"::warning::{c}: {p}")
        bad += len(problems)
        if down and c not in paused:
            paused[c] = {"since": now, "why": problems}
            print(f"::error::{c} is paused: nothing more is sent to it until someone has looked")
    if "--dry-run" not in sys.argv:
        (STATE / "health.json").write_text(json.dumps({"checked": now, "channels": out}, indent=1) + "\n")
        paused_at.write_text(json.dumps(paused, indent=1) + "\n")
    return not bad


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
