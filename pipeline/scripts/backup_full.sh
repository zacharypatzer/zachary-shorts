#!/bin/bash
# Copy work (no audio) into the GitHub backup and push. usage: backup_full.sh "message" [slug ...]
M=$1; shift
R=/home/claude/zachary-shorts; P=$R/pipeline
cp /home/claude/scripts/verify_sung.py /home/claude/scripts/yt_full_meta.py /home/claude/scripts/backup_full.sh /home/claude/scripts/prep_song.py /home/claude/scripts/thumbs.py $P/scripts/ 2>/dev/null
cp /home/claude/songs/list.tsv $P/songs/list.tsv
mkdir -p $P/full_videos/sched; cp /home/claude/sched/*.json $P/full_videos/sched/ 2>/dev/null
for S in "$@"; do
  mkdir -p $P/songs/$S
  (cd /home/claude/songs/$S && for f in lyrics.txt aligned.json lyrics_final.json words_voc.json words_mix.json ww.json trans_voc.txt trans_mix.txt dur.txt cfg.json loudness.txt distrokid.txt yt_title.txt yt_tags.txt yt_desc.txt fb_post.txt; do [ -f $f ] && cp $f $P/songs/$S/; done)
done
cd $R && git add -A pipeline full && git -c user.name="Zachary Patzer" -c user.email="noreply@anthropic.com" commit -q -m "$M

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01U2xS3YsihPhUneRwuoTsR7" && git -c push.negotiate=true push -q origin HEAD:main 2>&1 | grep -v "negotiation" | tail -2; git status -sb | head -1
