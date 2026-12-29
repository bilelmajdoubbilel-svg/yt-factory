# real.sh: rebuild the sample with its real voice into /tmp/sm
cd /home/user/yt-factory; python3 /tmp/w/smp/make.py >/dev/null; python3 pipeline/look_hoops.py content/hockey/coward/ti-coward-s1.json /tmp/sm /tmp/w/ch-hockey.json 2>&1 | grep -v Warn | tail -${1:-2}
