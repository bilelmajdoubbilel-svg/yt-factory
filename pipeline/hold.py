"""Take uploaded videos that are not out yet off their schedule: they stay on the channel, private, and never go public by themselves.

  python pipeline/hold.py [--dry-run]

state/held.json lists them: [{"video_id": ..., "id": ..., "channel": ..., "why": ...}]. An item gets "held" (a time) once YouTube
shows the video as private without a publish time. Used when a newer version of a scheduled video takes its slot. Nothing is
ever deleted, and a video that is already public is left alone.
"""
import datetime as dt
import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
API = "https://www.googleapis.com/youtube/v3/videos"
BOOK = ROOT / "state" / "held.json"
KEEP = ("selfDeclaredMadeForKids", "embeddable", "license", "publicStatsViewable", "containsSyntheticMedia")


def main():
    import requests
    from upload import access_token
    book, failed = json.loads(BOOK.read_text()), False
    for x in book:
        if x.get("held"):
            continue
        cfg = json.loads((ROOT / "channels" / f"{x['channel']}.json").read_text())
        h = {"Authorization": f"Bearer {access_token(os.environ[cfg['youtube_token_secret']], cfg.get('youtube_client', 'YT'))}"}

        def status():
            r = requests.get(API, headers=h, timeout=30, params={"part": "status", "id": x["video_id"]})
            r.raise_for_status()
            items = r.json().get("items", [])
            return items[0]["status"] if items else None
        now = status()
        print(x["channel"], x["id"], {k: (now or {}).get(k) for k in ("privacyStatus", "publishAt")})
        if not now or now["privacyStatus"] != "private":
            print("  not on YouTube or already public: left alone")
            failed = True
            continue
        if "--dry-run" in sys.argv:
            continue
        if now.get("publishAt"):
            r = requests.put(f"{API}?part=status", headers=h, timeout=30, json={
                "id": x["video_id"], "status": {"privacyStatus": "private", **{k: now[k] for k in KEEP if k in now}}})
            if not r.ok:
                print("  refused:", r.status_code, r.text[:300])
                failed = True
                continue
            for _ in range(6):  # YouTube shows the old time for some seconds after the change
                time.sleep(5)
                now = status()
                if now and not now.get("publishAt"):
                    break
        if now and now["privacyStatus"] == "private" and not now.get("publishAt"):
            x["held"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
            print("  off the schedule")
        else:
            print("  still scheduled:", now)
            failed = True
    BOOK.write_text(json.dumps(book, indent=1) + "\n")
    return not failed


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
