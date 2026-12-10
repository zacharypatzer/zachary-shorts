#!/bin/bash
# stage (render-wait, push MP4 + Metricool payload) the remaining Drive songs, one date each
D=20
for S in d_cancer_fighter d_cancer_fighters_blueprint d_quality_over_quantity d_words_unspoken d_empty_out_the_cup d_man_behind_the_scenes d_strangers_anchor d_beacon_of_hope d_patzer_pro_files d_just_remember_my_name d_bloodline_endures d_even_if_we_fall d_bleeding_the_same d_bleeding_the_same_red d_the_ink_is_setting d_intertwined_motivational_minds d_maze_made_the_man d_true_strength d_lone_wolf_rising d_a_new_god_rises; do
  DAY=$(date -d "2026-12-01 + $((D-1)) days" +%F)
  until grep -q "^$S DONE" /home/claude/build13.log; do sleep 10; done
  bash /home/claude/scripts/next.sh $S $DAY > /home/claude/sched/$S.compact.json 2>>/home/claude/stage_rest.log && echo "$DAY $S STAGED" >> /home/claude/stage_rest.log || echo "$DAY $S FAILED" >> /home/claude/stage_rest.log
  D=$((D+1))
done
echo STAGE_ALL_DONE >> /home/claude/stage_rest.log
