#!/bin/bash
# usage: stage_full.sh SLUG THUMB_REPO_PATH YYYY-MM-DD  -> copy MP4 to repo full/, push, write Metricool payload, print compact JSON
S=$1; T=$2; DAY=$3
TITLE=$(python3 -c "import json;print(json.load(open('/home/claude/songs/$S/cfg.json'))['title'])")
FN=$(python3 -c "import re,sys;t=sys.argv[1];print(re.sub(r'[^A-Za-z0-9]+','_',t.replace(\"'\",'')).strip('_'))" "$TITLE")_Lyric_Video.mp4
[ -f /home/claude/out/$FN ] || { echo "NO VIDEO $FN"; exit 1; }
[ -f /home/claude/zachary-shorts/$T ] || python3 /home/claude/scripts/thumb_from_cover.py /home/claude/songs/$S/cover.png /home/claude/zachary-shorts/$T
cp /home/claude/out/$FN /home/claude/zachary-shorts/full/$FN
python3 /home/claude/scripts/yt_full_meta.py $S $FN $T $DAY >&2 || exit 1
bash /home/claude/scripts/backup_full.sh "Full lyric video: $TITLE ($DAY 7 PM)" $S >&2
gh api repos/zacharypatzer/zachary-shorts/contents/full/$FN --jq '.size' >&2
python3 -c "import json;print(json.dumps(json.load(open('/home/claude/sched/$S.json'))))"
