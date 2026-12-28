"""Look at the pictures on the channels, and put the right cover and "about" text on a channel.

  python pipeline/channel_art.py                              # which profile picture each channel shows now
  python pipeline/channel_art.py --cover soccer football      # also send assets/channel-art/<id>-cover.png to these channels
  python pipeline/channel_art.py --about chess                # also write channels/<id>.json "about" and tags on the channel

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
import channels  # noqa: E402
from upload import access_token, right_channel  # noqa: E402

API = "https://www.googleapis.com"
ART = ROOT / "assets" / "channel-art"
CHANNELS = channels.ids()


def whose(url):
    """-> the channel whose profile picture this is, and how far the picture is from ours (0 = the same)"""
    live = Image.open(io.BytesIO(requests.get(url, timeout=30).content)).convert("RGB").resize((120, 120))
    gap = {}
    for c in CHANNELS:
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


def set_about(cfg, h):
    """The channel's description and keywords, from channels/<id>.json. The title and the picture stay the owner's."""
    old = requests.get(f"{API}/youtube/v3/channels", params={"part": "brandingSettings", "mine": "true"}, headers=h, timeout=30)
    old.raise_for_status()
    item = old.json()["items"][0]
    branding = item["brandingSettings"]
    branding.setdefault("channel", {}).update(description=cfg["about"], keywords=" ".join(f'"{t}"' for t in cfg.get("default_tags", [])))
    u = requests.put(f"{API}/youtube/v3/channels?part=brandingSettings", headers=h, timeout=60,
                     json={"id": item["id"], "brandingSettings": branding})
    return "about text changed" if u.ok else f"about text refused ({u.status_code}) {u.text[:300]}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cover", nargs="*", default=[], choices=CHANNELS)
    ap.add_argument("--about", nargs="*", default=[], choices=CHANNELS)
    a = ap.parse_args()
    bad = 0
    for c in CHANNELS:
        cfg = channels.config(c)
        if not cfg.get("youtube_channel_id") or not os.environ.get(cfg["youtube_token_secret"]):
            print(f"{c}: not connected yet")
            continue
        token = access_token(os.environ[cfg["youtube_token_secret"]], cfg.get("youtube_client", "YT"))
        h = {"Authorization": f"Bearer {token}"}
        me = right_channel(cfg, h)
        pic, gap = whose(me["snippet"]["thumbnails"]["medium"]["url"])
        print(f"{c}: {me['snippet']['title']} shows the profile picture of: {pic} (difference {gap})" + ("" if pic == c else "  <-- WRONG"))
        now = requests.get(f"{API}/youtube/v3/channels", params={"part": "brandingSettings", "mine": "true"}, headers=h, timeout=30).json()["items"][0]["brandingSettings"]
        text = now.get("channel", {}).get("description", "")
        print(f"   cover: {'yes' if now.get('image', {}).get('bannerExternalUrl') else 'NONE'}; about text: {'ours' if text == cfg.get('about') else repr(text[:160])}")
        if c in a.cover:
            scopes = requests.get("https://oauth2.googleapis.com/tokeninfo", params={"access_token": token}, timeout=30).json().get("scope", "")
            print("   allowed to:", " ".join(s.rsplit("/", 1)[-1] for s in scopes.split()))
            result = set_cover(cfg, h)
            bad += result != "cover changed"
            print("  ", result)
        if c in a.about:
            result = set_about(cfg, h)
            bad += result != "about text changed"
            print("  ", result)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
