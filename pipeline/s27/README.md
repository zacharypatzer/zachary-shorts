# 2027 story-beat Shorts (started Dec 21, 2026)
Zachary's direction for 2027: quality over quantity. One strong Short a day instead of three, in a NEW clip style, built to every current rule and QC check.
**Status: sample 1 sent to him for approval Dec 21. Nothing scheduled. The January queue (3 a day) is unchanged until he approves the style.**

- Why: viewers hold ~4 s then drop at 4-9 s; the old quick-hook kept one hook and one picture until about second 11.
- Style: one true moment told in 3-4 beats. On-screen text changes with each lyric line (~every 3 s), opens close and cold, turns warm when the story turns, loops. Only his portrait and the song's cover art. No b-roll, no sound effects.
- The text must tell the whole story with the sound off. A "Stage 4 survivor, 4 years clear" tag stays up from frame 1 so it can't read as dark.
- No reused payoffs ("Still here", "3 bells rung", "Send this to someone who needs it"). Each caption ends with an easy question.
- Tool: `scripts/make_story_beats.py CFG.json` (configs here), then `norm_short.sh`, then `qc_extra/final_check.py --short`.

## Version 2: "story scene" (Dec 21, 2026, afternoon)
Zachary said the first sample was a strong improvement but needs far more intrigue, since fewer posts must each carry more weight.
**Status: he said S01b is "way better at keeping the attention" (Dec 21), so this is the 2027 style. S02 (Remember Me When I'm Gone, "12 more seconds") made the same day, waiting on his OK. Nothing scheduled; January queue unchanged.**
- Fixes to v1: headline and lyric told two stories at once; the hook gave away the ending; first 6 s was one picture.
- Rules: (1) the hook is a question or unfinished moment, never the outcome; (2) every card answers the last one and opens a new question, about every 3 s; (3) ONE text track, the sung words are the big type; (4) the picture acts out the lyric (hat shadow leans in, light arrives with Mama, hat tips, shadow backs away); (5) one line people would repeat ("Tired ain't the same as giving up").
- Uses only his portrait + matte, its own background, and a drawn shadow. No b-roll, AI video or sound effects.
- Tool: `scripts/make_story_scene.py CFG.json` (config `S01b_one_question.json`); audio cut `S01b_audio.py` (removes exactly 2 bars, 6.455 s, and notches the 12.8/15 kHz whine). Then norm_short.sh, final_check.py --short.
- S02 options in the tool: `figure: light` (a person made of light instead of the hat shadow), `timer` (a real countdown that ends on the last sung word), own colours. Audio `S02_audio.py` uses the Drive MP3 (id in CATALOG.md) saved as rm.mp3 and joins 26.84-35.8 to 201.3-207.05.
- Each new Short gets its own idea, colours and figure, so they don't start to look alike.
