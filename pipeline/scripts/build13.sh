#!/bin/bash
# rebuild backed-up songs: cover from out/, prep, render, qc
cd /home/claude
while read -r S C; do
  D=songs/$S; cd /home/claude/$D
  [ -f stereo44.wav ] || ffmpeg -nostdin -v error -y -i src.mp3 -ar 44100 -ac 2 stereo44.wav
  if [ ! -f cover.png ]; then
    if [ "$C" = GEN ]; then cp -n /home/claude/zachary-shorts/pipeline/drive_versions/scenes/$S.jpg scene_src.jpg; mkdir -p /home/claude/covers; SLUG=$S python3 /home/claude/scripts/cover_generic.py /home/claude/covers/x4_$S.png > cover.log 2>&1; cp /home/claude/covers/x4_$S.png cover.png
    else python3 -c "from PIL import Image;Image.open('/home/claude/out/$C').convert('RGB').save('cover.png')"; fi
  fi
  UPL=/home/claude/$D python3 /home/claude/scripts/prep_song.py $S > prep.log 2>&1
  rm -f video.ok; bash /home/claude/scripts/render_song.sh $S
  mkdir -p /tmp/qc/$S; cd /home/claude; QC_DIR=/tmp/qc/$S python3 scripts/qc.py $S > $D/qc.log 2>&1
  echo "$S DONE $(date +%H:%M:%S) $(cat $D/video.ok 2>/dev/null)" >> /home/claude/build13.log
done < /home/claude/build13.txt
echo ALLDONE >> /home/claude/build13.log
