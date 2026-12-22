# 2027 story-beat Shorts (started Dec 21, 2026)
**Making or scheduling one? Follow `pipeline/NEW_SHORTS_GUIDE.md`. What's already used: `LEDGER.tsv`. This file is the history and reasons.**

Zachary's direction for 2027: quality over quantity. One strong Short a day instead of three, in a NEW clip style, built to every current rule and QC check.
**Status: version 1 was replaced by version 2 below, the approved style.**

- Why: viewers hold ~4 s then drop at 4-9 s; the old quick-hook kept one hook and one picture until about second 11.
- Style: one true moment told in 3-4 beats. On-screen text changes with each lyric line (~every 3 s), opens close and cold, turns warm when the story turns, loops. Only his portrait and the song's cover art. No b-roll, no sound effects.
- The text must tell the whole story with the sound off. A "Stage 4 survivor, 4 years clear" tag stays up from frame 1 so it can't read as dark.
- No reused payoffs ("Still here", "3 bells rung", "Send this to someone who needs it"). Each caption ends with an easy question.
- Tool: `scripts/make_story_beats.py CFG.json` (configs here), then `norm_short.sh`, then `qc_extra/final_check.py --short`.

## Version 2: "story scene" (Dec 21, 2026, afternoon)
Zachary said the first sample was a strong improvement but needs far more intrigue, since fewer posts must each carry more weight.
**Status: he said S01b is "way better at keeping the attention" (Dec 21), so this is the 2027 style. Current schedule: `sched_log.tsv`.**
- Fixes to v1: headline and lyric told two stories at once; the hook gave away the ending; first 6 s was one picture.
- Rules: (1) the hook is a question or unfinished moment, never the outcome; (2) every card answers the last one and opens a new question, about every 3 s; (3) ONE text track, the sung words are the big type; (4) the picture acts out the lyric (hat shadow leans in, light arrives with Mama, hat tips, shadow backs away); (5) one line people would repeat ("Tired ain't the same as giving up").
- Uses only his portrait + matte, its own background, and a drawn shadow. No b-roll, AI video or sound effects.
- Tool: `scripts/make_story_scene.py CFG.json` (config `S01b_one_question.json`); audio `S01b_audio.py` (one uncut stretch, 98.80-117.93, whine notched). Then norm_short.sh, final_check.py --short.
- S02 (v3, Dec 21): a match burns down beside him for exactly 12 seconds with a countdown (`match`, `timer`), goes out at 0:00, and the warmth stays and fills the room. Audio `S02_audio.py` = one uncut stretch, 28.98-44.86, of the Drive MP3 (id in CATALOG.md) saved as rm.mp3.
- **No jumps (his note, Dec 21: the jump at 6 seconds wasn't smooth).** Use ONE uncut stretch of the song, never two parts joined, and one continuous camera move with no hard cuts (`punch: []`, no repeated times in the key lists). Check with `scripts/qc_extra/smooth_check.py video.mp4`: only planned changes may stand out.
- **Voice from the first quarter second.** Never open on a leftover word or a quiet spot; check loudness in 0.25 s steps.
- **No repeated visual idea (his rule, Dec 21).** Each Short gets its own picture idea taken from its own song, so followers don't tire of it. Before making one, check this list and pick something not used lately:
  - hat shadow behind him: S01b Take a Number only
  - match burning down + countdown: S02 Remember Me When I'm Gone
  - roadside speed sign reading 1, leaves pass him: S03 A Mile An Hour (`scene_mile.py`)
  - a night passing in the hospital window with a running clock: S04 Lion's Heart (`scene_window.py`)
  - phone call screen at 2 a.m., lines word for word from Book 1 Ch 3: B01 Real Life Happens (`scene_call.py`)
  - dark kitchen, the lamp comes on and shows the fridge drawings: S05 Who You Stay For (`scene_kitchen.py`, song 181.0-195.0)
  - the whole picture nods and the room warms with each nod, hook "Nod if you've been through something": S06 Just a Nod (`scene_nod.py`, song 51.42-63.78)
  - wind chime that goes still on "My wife was", Book 2 Ch 3: B02 Things Break (`scene_chime.py`, music Living in the Echo 0-16.3)
  - kid's crayon drawing that draws itself, Book 3 Ch 3: B03 Figuring Things Out (`scene_crayon.py`, music Just a Nod 107.6-124.1)
- **Sound-off check, who is talking:** if the words belong to somebody else (a widower, a caller), don't put Zachary's face next to them, and label the speakers, so nobody thinks it happened to him.

## Posting plan from Jan 1, 2027 (Zachary's call, Dec 21, 2026)
- 2 Shorts a day, each for a different audience, 9 AM and 3 PM PT (his windows were 8-9 AM and 2-3 PM; the later hour in each scored higher on YouTube and Instagram in Metricool), plus the full song at 7 PM.
- Mon / Wed / Fri: 9 AM song Short + 3 PM book Short, so each of the 3 books gets one a week. Tue / Thu / Sat / Sun: 2 song Shorts.
- Old-style Shorts only hold a spot until a new-style one replaces them; extras go to draft, never deleted.
- Week 1 set up in Metricool Dec 21 (log: `sched_log.tsv`). **Jan 8-31 still has the old 3-a-day schedule and needs the same change.** 7 PM full songs end Jan 12. Only 9 book Shorts exist for 13 January book days: 4 more needed.

## Building the rest (Zachary's go-ahead, Dec 21): replace EVERY old Short, songs and books, with the new style
- 7 PM full songs: only new ones when he decides to add one. Nothing gets refilled after Jan 12.
- Scene Shorts: `scene_cover.py` splits a song's vertical cover into the scene and his cut-out; `story_text.py` = shared text and encoder; `story_audio.py` = one uncut stretch, whine notched. Audio comes from the Drive MP3 (ids in CATALOG.md).
- Book Shorts: use real lines from the book (EPUBs on his private "Real Life Series Files" page; never put manuscripts in this repo). Music under them is an instrumental stretch, so no sung words fight the text.
- S03 (Jan 5 9 AM), S04 (Jan 6 9 AM), B01 (Jan 6 3 PM) approved and scheduled Dec 21; the old posts in those spots are drafts.
- S05, S06, B02, B03 approved and scheduled Dec 21 (B03 Jan 1 3 PM, B02 Jan 4 3 PM, S06 Jan 5 3 PM, S05 Jan 7 9 AM); the old posts are drafts.

## What's left (update this as you go)
1. Week 1 is done: all 14 Shorts are new style (Dec 21). S07-S11 share `scripts/scene_kit.py`; their configs come from `s27/make_cfg_s07_s11.py`, which pulls word times straight from the song's timed lyrics (copy it for the next batch).
2. January is finished (Dec 21): 62 Shorts, 2 a day, all scheduled. Next is February.
3. January has all 13 book Shorts (B01-B13). Each used its own light; the list is in NEW_SHORTS_GUIDE.md.
4. Ideas not built yet: hallway lights and a night nurse's rounds (Floor of Shadows); "I'm fine" typed and erased on a phone; the screen dimming like a 2% battery (Two Percent); "I love you, and I'm proud of who you are" (Remember Me When I'm Gone, 201-207 s).
