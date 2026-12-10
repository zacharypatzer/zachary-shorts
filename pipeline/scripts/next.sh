#!/bin/bash
# usage: next.sh SLUG YYYY-MM-DD -> wait for render, stage, print compact payload
S=$1; DAY=$2
bash /home/claude/scripts/wait_for.sh $S >&2 || exit 1
grep -q "^$S DONE.*VIDEO_DONE" /home/claude/build13.log || { echo "NOT READY $S" >&2; exit 1; }
TITLE=$(python3 -c "import json;print(json.load(open('/home/claude/songs/$S/cfg.json'))['title'])")
B=$(python3 -c "import re,sys;t=sys.argv[1];print(re.sub(r'[^A-Za-z0-9]+','_',t.replace(\"'\",'')).strip('_'))" "$TITLE")
bash /home/claude/scripts/stage_full.sh $S pipeline/out/${B}_Thumbnail.jpg $DAY
