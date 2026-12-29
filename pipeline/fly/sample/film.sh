cd /home/user/yt-factory; export PLAYWRIGHT_BROWSERS_PATH=/tmp/pwb; rm -rf /tmp/smf; cp -r /tmp/sm /tmp/smf; S=$(date +%s)
python3 pipeline/film.py /tmp/smf /tmp/smf.raw.mov && ffmpeg -y -loglevel error -i /tmp/smf.raw.mov -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.8:level=false -ar 48000 -c:a aac -b:a 320k -movflags +faststart /tmp/smf.mp4 && echo DONE $(( $(date +%s)-S )) s
