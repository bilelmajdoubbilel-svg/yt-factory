"""Which channels the robot looks after, read from channels/<id>.json so a new channel is added in one place.

Every cartoon channel ("look": "hoops") that is not retired counts, in the order of its daily posting time.
A channel with "ready": false is recorded and can be drawn, but nothing is sent to YouTube for it.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def config(channel):
    return json.loads((ROOT / "channels" / f"{channel}.json").read_text())


def ids(only_ready=False):
    found = [config(f.stem) for f in (ROOT / "channels").glob("*.json")]
    keep = [c for c in found if c.get("look") == "hoops" and not c.get("retired") and (c.get("ready") or not only_ready)]
    return [c["id"] for c in sorted(keep, key=lambda c: (c["publish_local"]["short"], c["id"]))]
