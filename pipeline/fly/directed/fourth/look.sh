#!/bin/bash
# look.sh name...  : two stills of every shot
cd /home/user/yt-factory
declare -A F=([coke]=business/eight-thousand-angry-calls-a-day/bo-coke-s2 [google]=business/he-could-buy-google/bo-google-s2 [chair]=chess/two-dead-flies-in-the-lamp/mr-chair-s2 [jeans]=chess/thrown-out-for-his-trousers/mr-jeans-s2 [job]=sportsgames/he-sent-his-game-results-to-a-real-club/bc-job-s2 [quit]=sportsgames/he-rage-quit-and-lost-his-sponsor/bc-quit-s2)
for n in "$@"; do (PS=${PS_:-.3,.75} TS=1 W=150 timeout 170 python3 /tmp/directed/see.py /tmp/chk/d7/$n.png 1 content/${F[$n]}.json </dev/null >/tmp/chk/d7/$n.log 2>&1; head -c 300 /tmp/chk/d7/$n.log; python3 /tmp/directed/cut.py /tmp/chk/d7/$n.png /tmp/chk/d7/$n- >/dev/null; python3 -c "import json;print('$n',round(json.load(open('/tmp/see/$(basename ${F[$n]})/timeline.json'))['total'],1))") & done; wait
