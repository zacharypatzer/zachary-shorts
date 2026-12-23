# START HERE: everything Zachary is working on (updated Dec 21, 2026)

One page to find every project, where its files are, and the words to say to pick it up.
Nothing is ever deleted. Projects that are passed on or on hold stay listed here.

## The goal
Leave a legacy and reach people going through what he went through ("you're not alone").
Songs (Suno) + lyric videos on YouTube @zacharypatzer, Shorts on Instagram/TikTok/YouTube/Threads (Metricool),
and the three Real Life Series books on Amazon. Most of his audience is women 50+. Instagram brings the most views.

## How to open any of this in a new chat
1. Say "Use my zachary-music-production skill" (books: "zachary-real-life-series skill").
2. Claude attaches GitHub `zacharypatzer/zachary-shorts` with push access, clones it, runs `bash pipeline/restore.sh`.
3. Claude reads this file, then the file listed for the project below.

**Making Shorts? Read `pipeline/NEW_SHORTS_GUIDE.md` first** (new 2027 style, 9+ only, duplicate check). It overrides older Shorts rules anywhere else, including the old quick-hook style.

## Where things live
| What | Where |
|---|---|
| Every song: lyrics, timings, artwork, MP3 Drive ids, how to rebuild its video | `pipeline/CATALOG.md` |
| Song ratings (all 75) | `pipeline/RATINGS.md` |
| New-song weak-spot checklist (+ `scripts/lyric_check.py`) | `pipeline/SONG_CHECKLIST.md` |
| Full step-by-step pipeline | `pipeline/README.md` |
| Song MP3s (never in this repo, it's public) | Private Google Drive folder "Zachary Song Backup" (id `1Wr4SVfgp8hZKFQTFkZcAn-t3Cy9R6JkH`) |
| Drive-take / early-take lyric videos | Drive folders "Lyric Videos" (`1vM0ChQnyB8X59E226k0lO7mpNmx4GRkD`) and `1ZqK7h2Cv1vwz3PwsKMReAlKCGU6ak2o1` |
| Finished full lyric videos (MP4) | `full/` in this repo |
| New-style 2027 Shorts (current) | `shorts/s27/`; how-to `pipeline/NEW_SHORTS_GUIDE.md`; what's used `pipeline/s27/LEDGER.tsv`; schedule `pipeline/s27/sched_log.tsv` |
| Older Shorts (MP4) | `shorts/` (first 2027 set, being replaced: `shorts/q27/`, books: `shorts/q27/books/`, `shorts/books/`) |
| Covers, thumbnails, Facebook verticals | `pipeline/out/`, square covers `pipeline/qh/covers/` |
| Weekly stats data | `pipeline/stats/` (README.md = the tracker he reads; old Google Doc frozen Nov 30, 2026) |
| Metricool | blogId 7494992, America/Los_Angeles. Networks: YouTube, TikTok, Instagram, Threads (no Facebook, his choice) |

## Projects and status

### Scheduled and running
| Project | Status | File | Say this to continue |
|---|---|---|---|
| **2027 Shorts, new style** | Running. From Jan 1: 2 a day at 9 AM + 3 PM (books Mon/Wed/Fri 3 PM). ALL of January (62 posts, Jan 1-31) is new style, checked in Metricool Dec 21, 2026. Nothing scheduled from Feb 1 on. | `pipeline/NEW_SHORTS_GUIDE.md`, `pipeline/s27/README.md` "What's left" | "keep building the new Shorts" |
| Old 2027 January set (102 posts) | Being replaced one by one; replaced posts become drafts, never deleted | `pipeline/q27/README.md`, ids `q27/sched_log.tsv` | (don't build more of these) |
| Full lyric videos to YouTube, 1 PM Pacific (was 7 PM until Dec 22, 2026) | Scheduled through Jan 12, 2027. After that, only when Zachary decides to add a new song. Don't refill the slot. | `pipeline/full_videos/STATUS.md`, `full_videos/sched_log.tsv` (Metricool is right if they differ) | "add a full song" |
| Dec 2026 boost Shorts (Facebook limited till March) | DONE Dec 2: 40 extra quick-hook Shorts scheduled + checked Pending, 11 AM daily Dec 3-31 and 6:30 PM Dec 21-31, YouTube/TikTok/Instagram/Threads | `pipeline/qx/README.md`, ids `qx/sched_log.tsv` | "check the December boost numbers" |
| Dec 2026 Shorts (3 PM, 5:30 PM, 12 PM story, 10 AM carousels) | Running through Dec 31 | `pipeline/qh/`, `pipeline/carousels/` | (runs on its own) |
| Book commercials | Thursdays 10:45 AM: Dec 3, 10, 17, 24, plus Dec 31 "Moving" (animated, People Rebuild instrumental; script pipeline/books_moving/render.py) | `shorts/books/RLS_Commercial_*` | (runs on its own) |
| Weekly stats report | Scheduled task, Mondays 8:37 AM PT; writes `pipeline/stats/` (Resonance Tracker) | `pipeline/stats/README.md` | (runs on its own) |

### Next up
1. **Keep building new-style Shorts**: January is finished. February is next. Planning day is the 18th of each month (scheduled task, 11:13 AM PT): check the numbers and lean toward what won. Remake the 3 saved Nobody Wore a Cape Shorts in the new style.
2. **Full lyric videos after Jan 12**: nothing until he decides to add one (his call, Dec 21).
3. Ask him about reposting the bell-ringing video. It beat everything about 10x, but on Nov 30 he chose not to repost it, so only bring it up again if the numbers call for it.

### Open notes (from the stats check, Nov 30)
- 7 PM YouTube clash in December: book Shorts and full lyric videos both at 7 PM on Dec 2, 6, 9, 13, 30.
- Dec 5: Dying to Live is in both the 3 PM and 5:30 PM slots.

### Songs not finished yet (drafts)
Drafts stay out of this repo until a version works (his rule). They're saved in Claude's memory (song drafts files) and the chats below.
| Song | Status | Where the lyrics are |
|---|---|---|
| Nobody Wore a Cape (cinematic pop-rock, hero tribute, no names) | Final draft passed the checker, ready to run in Suno | Memory file "song-drafts-2"; chat "Avengers song lyrics idea" (Nov 30) |
| Pour One More (toast song) | On hold, wasn't working | `pipeline/songs/pour_one_more/` + memory "song-drafts" |
| Bless Your Heart slow sway duet | Set aside | Memory "bless-your-heart" |

### On hold / passed on (kept, never deleted)
| Item | Status | Where |
|---|---|---|
| We Die Before We Quit v2 (boxing rewrite) | On hold | `pipeline/songs/we_die_v2/hold/ON_HOLD.md` |
| When You're Older (fathers tribute) | Passed on: too close to Tough On Me | Chat "Father's Day tribute" (Nov 19); memory "song-drafts" |
| That'd Be Easy | Scrapped Nov 13 (too much violence) | `pipeline/songs/thatd_be_easy/` |
| Light the Way (Drive take) | Passed on: too close to "Redemption Song". Never publish | `pipeline/songs/d_light_the_way/PASSED_ON.md` |
| Plot Twist disco-funk version | Passed on, replaced by the rap version | Memory "song-drafts" |
| Even If We Fall, Bleeding the Same Red | Skipped: same words as other takes | `full/`, `full_videos/sched/` |
| Raise One for Jim | Private one-time song. Never post | `pipeline/songs/raise_one_for_jim/` |
| Bloodline Endures, Bleeding the Same, True Strength Isn't Loud, Lone Wolf Rising, A New God Rises, Beacon of Hope, The Patzer Pro-Files, Maze Made the Man | DO NOT SHARE for now (Dec 8, 2026). Drafts in Metricool, off the website | `pipeline/DO_NOT_SHARE.md` |

### Books (The Real Life Series, live on Amazon)
1. Real Life Happens. Real People Don't.
2. Things Break. People Rebuild.
3. Figuring Things Out. Walk With Me.

Book Shorts configs: `pipeline/books2/`, `pipeline/q27/books/`. Everything else: zachary-real-life-series skill.

## Rules that apply to everything
- Every post passes the quality checklist (in the skill) before scheduling. Every Facebook post uses his Facebook template.
- New songs: fix every weak spot before he runs them in Suno.
- Finished songs are final. Never touch his published lyric videos.
- No new paid services without his OK. Never say something is done until it's checked.
- Missed Metricool post: just reschedule it.
