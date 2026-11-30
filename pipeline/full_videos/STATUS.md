# Full lyric videos to YouTube (started Nov 30, 2026)

Zachary asked (Nov 30, 2026) to post every song's full lyric video to YouTube through Metricool,
one a day at 7:00 PM PT, then build 2027 Shorts and other posts from them all.

**How to pick this up in any chat:** say "continue the full lyric video uploads". Then:
1. Attach this repo with push access, clone it, and run `bash pipeline/restore.sh`.
2. Read this file. The table shows what's done. Take the next song marked `todo`.
3. Download the song's MP3 from Drive (ids in `pipeline/CATALOG.md`; new ones listed below). Save it as `songs/<slug>/src.mp3`.
4. Build the video: put the cover at `songs/<slug>/cover.png`, then run `prep_song.py` → `render_song.sh` → `qc.py`. The loop in `scripts/build13.sh` does this.
5. Check the words and timing: run `scripts/verify_sung.py <slug>`. Fix any line flagged CHECK with a windowed ASR (`scripts/wsasr.py`).
6. Copy the MP4 to `full/` in this repo and push it.
7. Run `scripts/yt_full_meta.py <slug> <Video.mp4> <thumb path in repo> <YYYY-MM-DD>`, then send `/home/claude/sched/<slug>.json` with Metricool createScheduledPost (blogId 7494992).
8. Update the table and push (`scripts/backup_full.sh "msg" <slug>`).

Hosting: MP4s are in `full/` (public, Metricool pulls from raw.githubusercontent.com). Audio-only MP3s still never go in this repo.
YouTube post: type `video` (not short), category MUSIC, madeForKids false, isAiGeneratedContent true, thumbnail = `pipeline/out/<Title>_Thumbnail.jpg`,
description = `yt_desc.txt` with the lyrics (`distrokid.txt`) filled in under LYRICS.

## Phase 1: the 17 he listed (one per day, 7 PM PT)

| Date | Song | Slug | Replaces (he takes the old one down himself) | Status |
|---|---|---|---|---|
| Nov 30 | People Rebuild | things_break_people_rebuild | Live Now, Die Later | scheduled 7 PM PT (Metricool id 448089140) |
| Dec 1 | The Sunrise Kind | the_sunrise_kind | Make Your Time Count | scheduled 7 PM PT (Metricool id 448098575) |
| Dec 2 | Lost It in the Paperwork | count_the_arms_you_hold | Island Time | scheduled 7 PM PT (Metricool id 448107030) |
| Dec 3 | Pray for Somebody Else | pray_for_somebody_else | Footprints of Gold | scheduled 7 PM PT (Metricool id 448117057) |
| Dec 4 | Put It Together | put_it_together | Only The Strong Survive | scheduled 7 PM PT (Metricool id 448127692) |
| Dec 5 | Giving Time More Life | givin_time_more_life | Dying to Live | scheduled 7 PM PT (Metricool id 448137276) |
| Dec 6 | If We Can, We Do | if_we_can_we_do | I Live On Through You | scheduled 7 PM PT (Metricool id 448145087) |
| Dec 7 | Good for It | im_good_for_it | My Word Won't Die | scheduled 7 PM PT (Metricool id 448154174) |
| Dec 8 | Just a Nod | just_a_nod | Embrace Every Scar | scheduled 7 PM PT (Metricool id 448162725) |
| Dec 9 | Who You Stay For | who_you_stay_for | We Die Before We Quit | scheduled 7 PM PT (Metricool id 448171367) |
| Dec 10 | Rearrange | rearrange | (none on record) | scheduled 7 PM PT (Metricool id 448179032) |
| Dec 11 | Nobody Watches a Draw | nobody_watches_a_draw | (none on record) | scheduled 7 PM PT (Metricool id 448188383) |
| Dec 12 | Two Percent | two_percent | (none on record) | scheduled 7 PM PT (Metricool id 448197425) |
| Dec 13 | Plot Twist | plot_twist | (none on record) | scheduled 7 PM PT (Metricool id 448211237) |
| Dec 14 | Tough On Me | tough_on_me | (none on record) | timings done; WAITING on cover from Zachary |
| Dec 15 | Monsters Out of Shadows | d_monsters_out_of_shadows | (Drive song) | scheduled 7 PM PT (Metricool id 448205292) |
| Dec 16 | The Audacity | the_audacity | (one-off, under 3 min; he asked for it) | scheduled 7 PM PT (Metricool id 448216210) |

New Drive MP3 ids found Nov 30: Two Percent `1Rb-FEbbOsMHeArKsnuidqXA-di8hgK3t`, Plot Twist `1SE_kI5lHvAzTwTNlKIiK99oRAT1wpuvK`,
Tough On Me `1rq6E_BtU4yB5r3-suP9sOFbfZIb9maRK`, The Audacity `1LHESX_QS1s1C1e3bveDU3lswEZDtPGnY`.
Finished lyric videos he already has in Drive: The Audacity `1i5HTLV_Gg2YSGzPiLq58LQF-2w7aCQX9`, Nobody Watches a Draw `1gc-642XmUh7bIuTldVO6-nHfT3WO0IBV`, Rearrange `1z9zQb6Y4Fh6S81sLMx-EP1KHMzGjA9Bo`.
Drive-take / early-take lyric videos also sit in Drive folder id `1ZqK7h2Cv1vwz3PwsKMReAlKCGU6ak2o1`.

Timing fixes made Nov 30 (checked against the vocals): Just a Nod outro ("Two strangers, one look" was 2 s early, "(Hey, nice ride)" 3 s early);
Giving Time More Life outro ("more life" moved to where it's sung). Plot Twist cover was recovered from his finished video (Cinzel title) and upscaled.
The Audacity: the ASR hears little of this style, so its lines are pinned to the vocal positions; the three "Girl, bye!" at the end (143 / 148 / 152 s) are best guesses.

## Phase 2: the rest of the catalog (he chose "everything", Nov 30, 2026)
After Dec 16, same slot, one a day into 2027: the 23 Drive songs (`d_*`), then the 18 early takes (`o_*`, cover gets the take badge),
then the removed and replaced songs. Never: Light the Way (Drive take), Raise One for Jim, the under-3-minute takes, duplicate takes.
Caution noted in an Oct 30, 2026 chat: early takes of songs already on YouTube can split views or get flagged as reused content. Check with him before the `o_*` and removed-song posts.

## Phase 2 progress (Nov 30, 2026)
Scheduled so far (7 PM PT, ids in `sched_log.tsv`): Dec 17 Living 2 Die or Dying 2 Live, Dec 18 Time Is the Currency, Dec 19 Keep On Breathing, Dec 20 Cancer Fighter, Dec 21 Cancer Fighters Blueprint.
Built, checked and pushed (all 23 Drive videos are in `full/`) but NOT yet scheduled: 18 Drive songs, dated Dec 22, 2026 to Jan 8, 2027 in this order:
Quality Over Quantity, Words Unspoken Remain Thoughts, Empty Out the Cup, The Man Behind the Scenes, Stranger's Anchor,
Beacon of Hope, The Patzer Pro-Files, Just Remember My Name, Bloodline Endures, Even If We Fall, Bleeding the Same, Bleeding the Same Red,
The Ink Is Setting, Intertwined Motivational Minds, Maze Made the Man, True Strength Isn't Loud, Lone Wolf Rising, A New God Rises.
Their ready-to-send Metricool payloads are `full_videos/sched/<slug>.json` (date already inside). To schedule one: createScheduledPost with blogId 7494992,
date = publicationDate + "-08:00", info = that JSON. Then add its id to `sched_log.tsv`. Check `stage_rest.log` for any FAILED.
Drive-song texts come from `scripts/gen_drive_texts.py` (hook = first two sung lines).
After Jan 8: early takes (`o_*`, 18; MP3 ids in `drive_versions/early_takes.tsv`), then the removed/replaced songs (ids in CATALOG.md). Ask him first about the reused-content risk.
Tough On Me: lyrics and timing done (`songs/tough_on_me`), texts written; needs his cover image, then render and schedule into the open Dec 14 slot (or the next open date).
