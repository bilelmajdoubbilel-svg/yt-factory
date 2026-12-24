"""Look at the pictures on the sports channels and put the right cover on a channel.

  python pipeline/channel_art.py                              # which profile picture each channel shows now
  python pipeline/channel_art.py --cover soccer football      # also send assets/channel-art/<id>-cover.png to these channels

On 24 Dec 2026 the football and soccer channels were found with each other's pictures (the videos were right). YouTube
lets the API change the cover but not the profile picture: that one is changed by the owner in YouTube Studio.
Every change first checks that the token really controls the channel named in channels/<id>.json.
"""
import argparse
import io
import json
import os
import sys
from pathlib import Path

import requests
from PIL import Image, ImageChops, ImageStat

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
from upload import access_token, right_channel  # noqa: E402

API = "https://www.googleapis.com"
ART = ROOT / "assets" / "channel-art"
SPORTS = ["soccer", "baseball", "football", "basketball", "hockey"]


def whose(url):
    """-> the channel whose profile picture this is, and how far the picture is from ours (0 = the same)"""
    live = Image.open(io.BytesIO(requests.get(url, timeout=30).content)).convert("RGB").resize((120, 120))
    gap = {}
    for c in SPORTS:
        ours = Image.open(ART / f"{c}-profile.png").convert("RGB").resize((120, 120))
        gap[c] = sum(ImageStat.Stat(ImageChops.difference(live, ours)).mean) / 3
    best = min(gap, key=gap.get)
    return (best if gap[best] < 25 else "another picture"), round(gap[best], 1)


def set_cover(cfg, h):
    with open(ART / f"{cfg['id']}-cover.png", "rb") as f:
        r = requests.post(f"{API}/upload/youtube/v3/channelBanners/insert?uploadType=media",
                          headers={**h, "Content-Type": "image/png"}, data=f, timeout=120)
    if not r.ok:
        return f"cover refused at upload ({r.status_code}) {r.text[:300]}"
    old = requests.get(f"{API}/youtube/v3/channels", params={"part": "brandingSettings", "mine": "true"}, headers=h, timeout=30)
    old.raise_for_status()
    item = old.json()["items"][0]
    branding = item["brandingSettings"]          # sent back whole, so the description and keywords stay as they are
    branding["image"] = {"bannerExternalUrl": r.json()["url"]}
    u = requests.put(f"{API}/youtube/v3/channels?part=brandingSettings", headers=h, timeout=60,
                     json={"id": item["id"], "brandingSettings": branding})
    return "cover changed" if u.ok else f"cover refused ({u.status_code}) {u.text[:300]}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cover", nargs="*", default=[], choices=SPORTS)
    a = ap.parse_args()
    bad = 0
    for c in SPORTS:
        cfg = json.loads((ROOT / "channels" / f"{c}.json").read_text())
        token = access_token(os.environ[cfg["youtube_token_secret"]], cfg.get("youtube_client", "YT"))
        h = {"Authorization": f"Bearer {token}"}
        me = right_channel(cfg, h)
        pic, gap = whose(me["snippet"]["thumbnails"]["medium"]["url"])
        print(f"{c}: {me['snippet']['title']} shows the profile picture of: {pic} (difference {gap})" + ("" if pic == c else "  <-- WRONG"))
        if c in a.cover:
            scopes = requests.get("https://oauth2.googleapis.com/tokeninfo", params={"access_token": token}, timeout=30).json().get("scope", "")
            print("   allowed to:", " ".join(s.rsplit("/", 1)[-1] for s in scopes.split()))
            result = set_cover(cfg, h)
            bad += result != "cover changed"
            print("  ", result)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
