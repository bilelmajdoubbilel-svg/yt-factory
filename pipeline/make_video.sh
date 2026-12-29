#!/usr/bin/env bash
# Usage: pipeline/make_video.sh <script.json> [--render]
# Builds build/<id>/ (voice, scenes, captions), lints it, and optionally renders the MP4.
set -euo pipefail
HERE="$(cd "$(dirname "$0")/.." && pwd)"
if [ -z "${HYPERFRAMES_BROWSER_PATH:-}" ] && [ -x /usr/bin/google-chrome ]; then export HYPERFRAMES_BROWSER_PATH=/usr/bin/google-chrome; fi
SCRIPT="$1"; shift || true
ID=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))['id'])" "$SCRIPT")
CH=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))['channel'])" "$SCRIPT")
B="$HERE/build/$ID"
rm -rf "$B"; mkdir -p "$B"
python3 "$HERE/pipeline/voice.py" "$SCRIPT" "$B"
# a channel with its own look ("look": "<name>" in channels/<id>.json) composes with pipeline/look_<name>.py
LOOK=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1])).get('look',''))" "$HERE/channels/$CH.json")
if [ -n "$LOOK" ]; then
  python3 "$HERE/pipeline/look_$LOOK.py" "$SCRIPT" "$B" "$HERE/channels/$CH.json"
else
  python3 "$HERE/pipeline/compose.py" "$SCRIPT" "$B" "$HERE/channels/$CH.json"
fi
cd "$B"
if [ ! -f sounds.json ]; then   # pictures drawn by our own engine are filmed by film.py, which stops on any drawing error
  npx --prefix "$HERE" hyperframes check --json > check.json 2>/dev/null || true
  python3 "$HERE/pipeline/lint_report.py" check.json
fi
if [[ "${1:-}" == "--render" ]]; then
  mkdir -p "$HERE/out"
  RAW=raw.mov; [ -f sounds.json ] || RAW=raw.mp4
  if [ -f sounds.json ]; then
    if ! python3 "$HERE/pipeline/film.py" . "$HERE/out/$ID.raw.mov"; then
      [ -f fly.json ] || exit 1      # the 3D flights are an extra: when they cannot be drawn, the same video is made without them
      echo "filming again without 3D flights"
      cd "$HERE" && rm -rf "$B/fly" "$B/fly.json" && NO_FLY=1 python3 "$HERE/pipeline/look_$LOOK.py" "$SCRIPT" "$B" "$HERE/channels/$CH.json" && cd "$B"
      python3 "$HERE/pipeline/film.py" . "$HERE/out/$ID.raw.mov"
    fi
  else npx --prefix "$HERE" hyperframes render --quality looks --output "$HERE/out/$ID.raw.mp4" --quiet; fi
  # loudness to about -14 LUFS, true peak -1.5 dB (YouTube/Shorts friendly)
  # loudness: -14 LUFS as on YouTube. A short film full of hard effects comes out of loudnorm up to 2 dB too quiet, so it is measured and lifted by what is missing (at most 3 dB)
  LEVEL="loudnorm=I=-14:TP=-1.5:LRA=11"; LIMIT="alimiter=limit=0.8:level=false"
  GOT=$(ffmpeg -hide_banner -nostats -i "$HERE/out/$ID.$RAW" -vn -af "$LEVEL,$LIMIT,ebur128" -f null - 2>&1 </dev/null | awk '/ I: /{v=$2} END{print v}')
  LIFT=$(awk -v g="${GOT:--14}" 'BEGIN{l=-14-g; print (l>0.4 && l<20) ? (l>3 ? 3 : l) : 0}')
  ffmpeg -y -loglevel error -i "$HERE/out/$ID.$RAW" -c:v copy -af "$LEVEL,volume=${LIFT}dB,$LIMIT" -ar 48000 -c:a aac -b:a 320k -movflags +faststart "$HERE/out/$ID.mp4"
  rm -f "$HERE/out/$ID.$RAW"
  cp captions.srt "$HERE/out/$ID.srt"
  echo "rendered $HERE/out/$ID.mp4"
fi
