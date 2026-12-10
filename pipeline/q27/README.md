# 2027 Shorts (started Nov 30, 2026)

Zachary asked for a fresh 2027 set "for maximum stats off all info we have". January 2027 is built here; Feb/Mar follow the same way once January's numbers are in.

## What the numbers said (Metricool, posts Oct 21 - Nov 27, 2026; raw data in `stats/ig_history_oct21_nov27.json`)
Instagram brings most views. Average Instagram views per post:
- 3 PM quick-hook (face cover, big hook, payoff line): **137** (29 posts)
  - payoff "That was 4 years ago. STILL HERE.": 163; "Stage 4 Hodgkin's. 3 BELLS RUNG.": 169; "Send this to someone WHO NEEDS IT.": 110
- 5:30 PM lyric Shorts: 69 (37 posts). 12 PM story Shorts: 77 (21). Book posts: 53 (15).
- Biggest post by far: the real bell-ringing video (Oct 23): 1,618 IG + 1,352 YouTube + 331 TikTok.
- YouTube's best: "When I'm gone, do this one thing for me" 996, "My family could only see me through a screen" 862.
- Winning hooks are specific true moments from his life (chemo chair, family through a screen, the bell). Generic advice hooks ("Call the friend who went quiet") did worst.
- Songs by average views (all slots): We Die Before We Quit 176, Remember Me When I'm Gone 150, Floor of Shadows 142, Lion's Heart 124, Take a Number 122, My Word Won't Die 120, Living in the Echo 109.

## January plan (all built with the quick-hook engine, his face cover, hook from frame 1)
- **12 PM story** (`N` cuts): newer songs, as he asked: Two Percent, The Sunrise Kind, Lost It in the Paperwork, People Rebuild, Just a Nod first, then the other newer songs. 10-20 s.
- **3 PM quick hook** (`Q`): 10-15 s, all songs rotating.
- **5:30 PM** (`T`): top songs first (Remember Me, Take a Number, Living in the Echo, each about weekly), then everything rotates. 12-25 s.
- **7 PM books** (`BK`, Wed + Sat): 3-beat book "scene" Shorts (his best book format), rotating the 3 books. On Jan 2 and 6 they skip YouTube because the 7 PM full lyric videos run there.
- Payoffs mostly "STILL HERE" / "3 BELLS RUNG" (the two best); "Send this" only on grief/caregiver songs.

## Files
- `plan.py` hooks and clips. `resolve.py` finds each clip in the timed lyrics and checks hook/heading word counts and lengths -> `cuts.json`.
- `schedule.py` dates (no song twice a day, never the same song in a slot within 7 days) -> `days.json`.
- `render.py` renders to `shorts/q27/` (+ `_cover.jpg`), audio normalized with `norm_short.sh`.
- `gen_posts.py` captions + Metricool payloads -> `posts.json`; `book_posts.json` for the 7 PM books (`books/*.json` = book_scene.py configs).
- `qc.py` checks every post against the 15-item list -> `QC.md`. `sched_log.tsv` = Metricool ids.
- Audio for songs with no full video in the repo came from his Drive backup (kept outside the repo; the repo is public).
- Older song covers need `qh/covers4x/` (4x ESRGAN, gitignored): `for f in qh/covers/*.jpg; do python3 scripts/esrgan.py $f qh/covers4x/$(basename $f .jpg).png; done`.

## For February / March
1. Pull January's numbers per post (IGRE*, TKPO*, YTVP*), rank hooks/songs/slots.
2. Write new cuts in `plan.py` (keep the patterns that won), run resolve -> schedule -> render -> gen_posts -> qc, then schedule.
3. Ask him about reposting the bell-ringing video (it beat everything ~10x).

## Scheduling status (Nov 30, 2026): JANUARY COMPLETE
- All 102 January posts are scheduled in Metricool (Jan 1-31: 12 PM, 3 PM, 5:30 PM daily + 7 PM books Wed/Sat). Every id in `to_schedule.json` is in `sched_log.tsv` (102 rows, 102 unique uuids).
- Verified with getScheduledPosts (Jan 10-13, 20-21, 30-31): all Pending on Instagram, TikTok, YouTube and Threads, no duplicates.
- Next: February/March (see above) once January's numbers are in.

## Saved for February/March 2027 (added Nov 30, 2026): Nobody Wore a Cape
New song (released Nov 30, 2026). Three finished Shorts, QC passed (hook from frame 1, -14 LUFS, synced lyrics, ~5 tags with #fyp). Use them in Feb/Mar and rank them against the January numbers. Also cut quick-hook (`Q`) and story (`N`) versions with plan.py (lyrics/timings in `songs/nobody_wore_a_cape/`).
- `shorts/Cape_Who_Showed_Up.mp4` (29 s, team verse), strongest because it asks people to share. Caption: "Who showed up for you? Send this to them. Full song on my channel. #fyp #Shorts #CancerSurvivor #FaithMusic #NobodyWoreACape"
- `shorts/Cape_Real_Heroes.mp4` (19 s, chorus). Caption: "Real heroes don't fly. They wear scrubs and bring coffee at 3 a.m. 💛 Full song on my channel. #fyp #Shorts #CancerSurvivor #Stage4Survivor #NobodyWoreACape"
- `shorts/Cape_Origin.mp4` (25 s, opening verse). Caption: "Every hero has an origin story. Mine started in a padded chair. Full song on my channel. #fyp #NewMusic #CancerSurvivor #LifeAfterCancer #NobodyWoreACape"
- Cover for videoThumbnailUrl: `pipeline/out/Nobody_Wore_a_Cape_Cover.png` (raw GitHub URL).
