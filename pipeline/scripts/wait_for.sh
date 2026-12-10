#!/bin/bash
# wait until SLUG appears as DONE in build13.log (max ~9.5 min)
for i in $(seq 1 114); do grep -q "^$1 DONE" /home/claude/build13.log && { grep "^$1 DONE" /home/claude/build13.log; tail -1 /home/claude/songs/$1/qc.log 2>/dev/null; grep -o "size.*" /home/claude/songs/$1/qc.log | head -1; exit 0; }; sleep 5; done; echo "still rendering $1"; tail -1 /home/claude/songs/$1/render.log
