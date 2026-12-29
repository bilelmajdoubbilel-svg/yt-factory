#!/usr/bin/env bash
# Commits the recordings that are finished so far (record.yml: every 20 minutes, before a long video and at the end).
#   bash pipeline/save_recordings.sh <channel>
cd "$(dirname "$0")/.." || exit 1
git config user.name "yt-factory bot"
git config user.email "actions@users.noreply.github.com"
# a script that has its recording now also gets its own shape (how many scenes), see pipeline/shape.py
python pipeline/shape.py "$1" --write || true
git add -A content
git diff --cached --quiet || git commit -q -m "Record new scripts"
for i in 1 2 3 4 5 6 7 8; do
  git pull -q --rebase --autostash && git push -q && exit 0
  git rebase --abort 2>/dev/null
  sleep $((RANDOM % 25 + 5))
done
exit 1
