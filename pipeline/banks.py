"""Recorded instruments for the music (assets/banks.json): fetches the files a channel's band can use into models/banks.

    python pipeline/banks.py <channel>     what this channel needs (nothing when its music does not use recordings)
    python pipeline/banks.py --keep DIR    every file, for our own copy in the release (keep-banks.yml)

Our own release comes first, the place each file was found second. A file with another SHA-256 than the one written down is thrown away.
Without a file the band plays the General MIDI sound instead, so nothing here can stop a video."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIST = json.loads((ROOT / "assets" / "banks.json").read_text())
OURS = "https://github.com/bilelmajdoubbilel-svg/yt-factory/releases/download/sound-banks-v1/"


def good(path, name):
    return path.exists() and hashlib.sha256(path.read_bytes()).hexdigest() == LIST[name]["sha256"]


def fetch(name, home, urls):
    home.mkdir(parents=True, exist_ok=True)
    path = home / name
    for url in urls:
        if good(path, name):
            return True
        if url.endswith(".tar.xz"):
            subprocess.run(f"curl -sSfL --retry 3 --max-time 200 '{url}' | tar xJO --wildcards '*.sf2' > '{path}'", shell=True)
        elif url:
            subprocess.run(["curl", "-sSfL", "--retry", "3", "--max-time", "200", "-o", str(path), url])
    if good(path, name):
        return True
    path.unlink(missing_ok=True)
    return False


def needed(channel):
    sys.path.insert(0, str(ROOT / "pipeline"))
    import score
    look = json.loads((ROOT / "channels" / f"{channel}.json").read_text()).get("toon", {})
    band = score.BANDS.get((look.get("music") or {}).get("band"))
    return sorted(score.files(band)) if band and look.get("real") else []


if __name__ == "__main__":
    if sys.argv[1] == "--keep":
        bad = [n for n in LIST if not fetch(n, Path(sys.argv[2]), [LIST[n]["from"]])]
        sys.exit(f"not fetched: {bad}" if bad else 0)
    for n in needed(sys.argv[1]):
        print(n, "ready" if fetch(n, ROOT / "models" / "banks", [OURS + n, LIST[n]["from"]]) else "MISSING: the General MIDI sound plays instead")
