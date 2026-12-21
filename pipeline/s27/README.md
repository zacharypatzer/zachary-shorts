# 2027 story-beat Shorts (started Dec 21, 2026)
Zachary's direction for 2027: quality over quantity. One strong Short a day instead of three, in a NEW clip style, built to every current rule and QC check.
**Status: sample 1 sent to him for approval Dec 21. Nothing scheduled. The January queue (3 a day) is unchanged until he approves the style.**

- Why: viewers hold ~4 s then drop at 4-9 s; the old quick-hook kept one hook and one picture until about second 11.
- Style: one true moment told in 3-4 beats. On-screen text changes with each lyric line (~every 3 s), opens close and cold, turns warm when the story turns, loops. Only his portrait and the song's cover art. No b-roll, no sound effects.
- The text must tell the whole story with the sound off. A "Stage 4 survivor, 4 years clear" tag stays up from frame 1 so it can't read as dark.
- No reused payoffs ("Still here", "3 bells rung", "Send this to someone who needs it"). Each caption ends with an easy question.
- Tool: `scripts/make_story_beats.py CFG.json` (configs here), then `norm_short.sh`, then `qc_extra/final_check.py --short`.
