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
| Dec 14 | Tough On Me | tough_on_me | (none on record) | scheduled 7 PM PT (Metricool id 448435548) |
| Dec 15 | Monsters Out of Shadows | d_monsters_out_of_shadows | (Drive song) | scheduled 7 PM PT (Metricool id 448205292) |
| Dec 5 (moved from Dec 16, his ask) | The Audacity | the_audacity | (one-off, under 3 min; he asked for it) | scheduled 8:30 PM PT (Metricool id 456025134). Dec 16 7 PM slot now open |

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
Scheduled (7 PM PT, all ids in `sched_log.tsv`, every one checked in Metricool as Pending on Nov 30):
Dec 17 Living 2 Die or Dying 2 Live, Dec 18 Time Is the Currency, Dec 19 Keep On Breathing, Dec 20 Cancer Fighter, Dec 21 Cancer Fighters Blueprint,
Dec 22 Quality Over Quantity, Dec 23 Words Unspoken Remain Thoughts, Dec 24 Empty Out the Cup, Dec 25 The Man Behind the Scenes (went out, then pulled by him the same day: DO_NOT_SHARE.md, don't repost), Dec 26 Stranger's Anchor,
Dec 27 Beacon of Hope, Dec 28 The Patzer Pro-Files, Dec 29 Just Remember My Name, Dec 30 Bloodline Endures, Jan 1 Bleeding the Same,
Jan 3 The Ink Is Setting, Jan 4 Intertwined Motivational Minds, Jan 5 Maze Made the Man, Jan 6 True Strength Isn't Loud, Jan 7 Lone Wolf Rising, Jan 8 A New God Rises.

SKIPPED (his call, Nov 30): Even If We Fall (same words as Bloodline Endures) and Bleeding the Same Red (same words as Bleeding the Same).
Videos stay in `full/` and payloads in `sched/` in case he changes his mind. Dec 31 and Jan 2 are open at 7 PM.

Also note: Cancer Fighter (Dec 20) is an earlier take of We Die Before We Quit.

Next after Jan 8 (his call, Nov 30: do BOTH, spaced out): early takes (`o_*`, 18; MP3 ids in `drive_versions/early_takes.tsv`)
and the removed/replaced songs (ids in CATALOG.md). Spacing rule: keep each one at least 30 days from any other video of the same song
already on YouTube or in the queue, and never two versions of one song in the same week. Still one a day, 7 PM PT, starting Jan 9.
Never: Raise One for Jim, Light the Way, under-3-minute takes, exact-duplicate takes.
To schedule one: createScheduledPost with blogId 7494992, date = publicationDate + "-08:00", info = `full_videos/sched/<slug>.json`. Then add its id to `sched_log.tsv`.
Drive-song texts come from `scripts/gen_drive_texts.py` (hook = first two sung lines).
Tough On Me: done and scheduled Dec 14 (cover he sent Nov 30 is out/Tough_On_Me_Cover.jpg).

Extra (Dec 5, 2026, his ask): It's Your Birthday posted as a YouTube Short at 8 PM PT (Metricool id 456024759). Website lists it under Quick Listens.

## Website step (every song, from Dec 5, 2026 — his rule)
Every song added to ZacharyPatzer.com (docs/ in this repo) must:
1. Have a card in the same style as the rest: run `scripts/thumbs.py` (core songs) or `scripts/site_thumbs.py <slug>` (Drive songs / songs without a face cover), then save a 480x270 copy as `docs/s/<slug>.jpg`. Full-size copies: `out/site/`.
2. Be listed in `SONGS` in docs/index.html: full songs (3 min+) use group "more" with their release date; songs under 3 min use group "quick".
3. Open its exact YouTube video: once published, add its video id (Metricool providers.publicUrl) to the `VID` map. Automatic since Dec 5, 2026 (his OK): GitHub Action `.github/workflows/site-links.yml` runs 8:20 PM, 9:20 PM, 8:20 AM PT and only edits the VID map. Check its commits ("site-links bot") for anything odd whenever working on the site; to stop it, delete that file. Manual fallback: "add the new song links to the website".
No "New" badge (his call).

## Early takes (Dec 6, 2026): 10 scheduled, 7 PM PT, YouTube only (ids in `sched_log.tsv`)
Labels: title "(Early Take)" / "(Early Take A/B/C)", "EARLY TAKE" badge on cover and thumbnail (`scripts/take_cover.py`, `scripts/take_thumb.py`),
description opens "EARLY TAKE: this is where ... started" (`scripts/gen_early_texts.py`), #EarlyTake.
| Date | Song |
|---|---|
| Jan 9 | Floor of Shadows (Early Take) |
| Jan 10 | Shout Yes (Early Take) |
| Jan 11 | Embrace Every Scar (Early Take) |
| Jan 13 | Footprints of Gold (Early Take) |
| Jan 15 | Live Now, Die Later (Early Take A) |
| Jan 16 | I Live On Through You (Early Take A) |
| Jan 17 | Only The Strong Survive (Early Take B) |
| Jan 18 | Remember Me When I'm Gone (Early Take B) |
| Mar 20 | Live Now, Die Later (Early Take C) |
| Mar 21 | Only The Strong Survive (Early Take C) |
Open 7 PM slots: Jan 12, Jan 14, Jan 19 onward (except Mar 20-21).

NOT posted (kept in backup, never post):
- Same audio as a video already on YouTube (checked by audio-envelope cross-correlation > 0.8, his Dec 6 warning that some redone songs kept the same title):
  Beautiful Anyway early take, Take a Number early take, We Die Before We Quit early take, I Live On Through You B, Live Now Die Later B.
- Same audio as another early take: Only The Strong Survive A (= part of B), Remember Me When I'm Gone A (= part of B).
- Even If We Stumble early take: his call (lyrics read romantic/sexual out of context).
The 5 posts that were scheduled before the audio check were switched to drafts in Metricool (never publish).
RULE for any future version post: compare its audio against every other version of the song (and the one on YouTube) before scheduling.

Removed/replaced songs (Island Time, Live Now Die Later, etc.): he said Dec 6 they are STILL UP on YouTube (and the 9 removed ones too, as far as we know). Do not repost them.
I'm a Witness has no square cover in the repo (only the thumbnail) if it's ever needed.

Dec 6, 2026 (his ask): Critic Eyes posts Dec 6 7 PM (id 456928295); If We Can, We Do moved from Dec 6 to Jan 12 7 PM (id 456928031).
Dec 6, 2026 (his ask): Patient posts Dec 7 7 PM (id 457021974); Good for It moved from Dec 7 to Jan 14 7 PM (id 457022143). Open 7 PM slots now: Jan 19 onward (except Mar 20-21); Dec 16 held for Presents to Open.
Patient Shorts (12 PM, TikTok/YouTube/Instagram/Threads): A Dec 8 (457022597), B Dec 10 (457022615), C Dec 12 (457022635); they replaced old drafts in those slots.

Dec 6, 2026 website check: every 7 PM full video in Metricool through Jan 8 has a site card. Added Critic Eyes (link s_z3X8i4U98) and Patient (Dec 7, auto-link);
If We Can, We Do moved to Jan 12 and Good for It to Jan 14 on the site. All 37 live card links checked against YouTube (titles match).
Auto-link action notes: GitHub runs its schedule hours late (Dec 6 runs landed 6:31 AM and 2:47 PM PT), so a new song can show a YouTube search link for a few hours.
Fixed same night (his ask: fix January+ now): 10 Early Take cards added (o_* slugs, badged thumbnails, dates Jan 9-18 + Mar 20-21; card title = "Song (Early Take X)").
Auto-link now matches "(Remastered)" AND "(Early Take X)" titles, reads the long-videos-only feed (UULF..., Shorts excluded, so ~15 days of buffer) plus the all-uploads feed,
runs 6 times a day (7:20, 7:50, 8:20, 9:20, 11:20 PM, 8:20 AM PT), checks out only docs/ + .github/ (9 s instead of 4 min), and pulls before pushing. Tested with a real run Dec 6.
RULE for any new full video: add its card the same day it's scheduled (title must match the YouTube title minus "(Remastered)"; early takes keep "(Early Take X)").
Still open: Dec 16 7 PM (held for Presents to Open) and Jan 19+ slots — add cards when those get scheduled.

Dec 6, 2026: Presents to Open (Christmas song) posts Dec 16 7 PM (Metricool id 457193402), filling the held slot. Package in pipeline/songs/presents_to_open/,
cover pipeline/out/Presents_to_Open_Cover.jpg (scripts/cover_christmas.py), thumbnail pipeline/out/Presents_to_Open_Thumbnail.jpg, website card added (Dec 16).
Sung differences from the written draft (video + DistroKid follow what was sung): "snorin' ho, ho, ho", "Hadn't checked the list", "feel merry to finally see".
Next Christmas song: I Ain't a Rapper (cover ready, pipeline/out/I_Aint_a_Rapper_Cover.jpg) once he runs it in Suno.

Dec 7, 2026 (his ask): Presents to Open moved from Dec 16 to Dec 8 7 PM (id 458337880); Just a Nod moved from Dec 8 to Jan 2 7 PM (id 458337900).
Nobody Wore a Cape full video (vertical, 28 MB, the one he had from the Nov 30 chat) added to full/ and scheduled Dec 16 7 PM (id 458370980; Marvel movie week, his pick). Metricool accepted video + thumbnail.
RULE (Dec 7, 2026): every finished full lyric video goes into full/ in this repo the same day it's made (not Drive; Drive files can't be shared/pulled by Claude). Before scheduling, check the MP4 is in full/.
Open 7 PM slots: Dec 31, Jan 19 onward (except Mar 20-21). Website: add cards for Presents (now Dec 8), Just a Nod (now Jan 2), Nobody Wore a Cape (Dec 16).

Dec 7, 2026: video backup check. Every finished full lyric video is now saved somewhere:
- GitHub: full/ (54 + Nobody Wore a Cape), videos/ (core Nov songs + The Seventh Day, Glad You're Here), shorts/*_full.mp4 (Say It Like a Kid Would, Say Thank You For Me, Glad You're Here).
- Drive folder "Lyric Videos" (id 1vM0ChQnyB8X59E226k0lO7mpNmx4GRkD), saved by him Dec 7: the original October core videos (A Mile An Hour, Lion's Heart, Light One Let It Go,
  Remember Me When I'm Gone, Shout Yes, Living in the Echo, I Live On Through You, Embrace Every Scar, Dying to Live, Make Your Time Count, Island Time, Footprints of Gold,
  Only The Strong Survive, Live Now Die Later, We Die Before We Quit, My Word Won't Die, Floor of Shadows, A Seat at the Table, From Where I Stand, Quiet Fire, I'm a Witness,
  Beautiful Anyway, Take a Number, No Complaints) plus Unfinished, Even If We Stumble, Presents to Open ("12450.mp4"), Nobody Wore a Cape. Some saved 2-3 times (harmless).
  Drive files are private and over the connector's 10 MB limit, so Claude can't pull them; if one is needed, ask him to attach it in chat, then put it in GitHub.
Dec 7, 2026 (his ask): Patient full video redone before its 7 PM post — ends right after "a patient... patient..." (332 s; last two outro lines cut), lyrics re-checked against the vocals (Since I heard it / teaching / comes at you straight / lay my head / nourishment / plate up to you, etc.); Metricool post 457021974 updated to the new MP4 + lyrics (new id 458750747; "taught me in a sense / I heard it" per Zachary).

Dec 8, 2026 (his ask): Bloodline Endures (Dec 30), Bleeding the Same (Jan 1), True Strength Isn't Loud (Jan 6), Lone Wolf Rising (Jan 7) and A New God Rises (Jan 8)
are on the DO NOT SHARE list (`pipeline/DO_NOT_SHARE.md`). Their Metricool posts are drafts now and their website cards are gone. Open 7 PM slots now: Dec 30, Dec 31, Jan 1, Jan 6, Jan 7, Jan 8, Jan 19 onward (except Mar 20-21).
RULE: check DO_NOT_SHARE.md before scheduling anything.
Dec 8, 2026 (his ask, later): Beacon of Hope (Dec 27), The Patzer Pro-Files (Dec 28) and Maze Made the Man (Jan 5) also on DO NOT SHARE (drafts, cards removed). Open 7 PM slots now: Dec 27, 28, 30, 31, Jan 1, 5, 6, 7, 8, Jan 19 onward (except Mar 20-21).

Dec 13, 2026: Plot Twist went up with the old square-cover thumbnail. Swapped the next 15 old-style thumbnails (Tough On Me Dec 14 through Intertwined Motivational Minds Jan 4) to the series-style ones in out/site/ (badge, title left, face right) via Metricool update; their Metricool ids changed (new ids in sched_log.tsv, uuids unchanged). Plot Twist's new thumbnail: out/Plot_Twist_Thumbnail.jpg (he sets it in YouTube Studio). RULE: every full-video thumbnail must be the series style before scheduling.
Dec 14, 2026 (his ask): A Seat at the Table full video trimmed — ends right after "For as long as we are able" (4:46, soft fade; the "Blessings! (Oy!)" ending repeats cut, unsung preview lines erased; countdown + progress bar redrawn for the new length, ends at -0:01). Made from the original he attached; full/A_Seat_at_the_Table_Lyric_Video.mp4 REPLACES the old long Drive copy in "Lyric Videos" (connector can't edit Drive files). Not scheduled in Metricool.

Dec 15, 2026: What It Takes (5:15) and I Ain't a Rapper (3:52) full lyric videos built from his Suno MP3s (I Ain't a Rapper: 12,801 Hz whine notched first; What It Takes was clean). In full/; packages in pipeline/songs/what_it_takes/ and pipeline/songs/i_aint_a_rapper/. NOT scheduled in Metricool yet (waiting on his OK for dates).
Dec 15, 2026 (his ask): I Ain't a Rapper posts Dec 20 7 PM (id 470087581), What It Takes Dec 21 7 PM (id 470087639). Cancer Fighter moved Dec 20 -> Jan 19, 2027 7 PM (id 470086487); Cancer Fighters Blueprint moved Dec 21 -> Jan 20, 2027 7 PM (id 470086824). Next open 7 PM slot: Jan 21+ (check Metricool).
Dec 15, 2026: Straight From My Page (3:56, boom bap) full lyric video built from his Suno MP3 (12,801 Hz whine notched, level -14 LUFS). Lyrics checked against the vocals; Suno's echoes shown on screen ("word for word (word for word)", "Tell it, tell it"). In full/; package in pipeline/songs/straight_from_my_page/; cover/thumbnail in pipeline/out/ (title hot magenta: amber/gold is crowded in the lineup). Scheduled at his ask: posts Dec 15, 2026 7 PM (id 470482601). Monsters Out of Shadows moved Dec 15 -> Dec 23 (id 470482414); Words Unspoken Remain Thoughts moved Dec 23 -> Jan 1, 2027 (id 470482788; Jan 1 was open, Bleeding the Same is a DO NOT SHARE draft there).
Dec 16, 2026: Somebody Should Say It (5:40, 70s acoustic soul) full lyric video built from his Suno MP3 (12,801 Hz whine notched, -14 LUFS). Lyrics checked against the vocals (he ran the earlier draft: "went a mile", "There was a season", "So I'll say it once more"). First video on the new palette rule: dusk-blue glow, soft white particles (no more ember orange). In full/; package in pipeline/songs/somebody_should_say_it/; cover/thumbnail in pipeline/out/ (title Arvo Bold, white to dusk blue). Scheduled at his ask: Dec 27, 2026 7 PM, YouTube only (Metricool id 470764647; took the open Beacon of Hope slot). Website card added (docs/s/somebody_should_say_it.jpg).
Dec 16, 2026 (his ask): filled the open year-end 7 PM slots from January: Just a Nod Jan 2 -> Dec 28 (id 470770289), If We Can, We Do Jan 12 -> Dec 30 (id 470770314), Good for It Jan 14 -> Dec 31 (id 470770330). All verified Pending. Website dates updated. Open 7 PM slots now: Jan 2, Jan 5-8, Jan 12, Jan 14, Jan 21+ (except Mar 20-21) — check Metricool.
Dec 16, 2026 (his ask): two scheduled full videos rebuilt so on-screen words match the singing, from cleaned audio (12,801 Hz whine notched): Just Remember My Name ("dark strain" is sung, was shown as "dark terrain", 3 places) and Just a Nod (cut early at 3:49.5 with a 2 s fade after the last "That's all it took"; "(Hey, nice ride)" removed since it isn't sung; countdown ends at -0:01). Both final_check PASS. full/ files replaced; Metricool posts Dec 28 / Dec 29 updated to the new videos.

Dec 17, 2026 (his ask): swapped I Ain't a Rapper to Dec 17 7 PM and Living 2 Die or Dying 2 Live to Dec 20 7 PM (both verified Pending; website dates updated).

Dec 23, 2026 (his OK): CURRENT SCHEDULE, replaces every 7 PM note and open-slot list above. Full songs post at 1 PM Pacific, YouTube only, one a day Dec 24 to Jan 12, 2027 (each checked in Metricool: Pending, not a draft). Ids are the last lines of `sched_log.tsv`; "none" there means nothing posts that day. After Jan 12, only when he adds one. Cancer Fighter, Live Now Die Later (Early Take C) and Only The Strong Survive (Early Take C) are drafts in Metricool, so their website cards were removed. Website cards now appear at 1 PM on their date.

Dec 31, 2026 (his ask): Words Unspoken Remain Thoughts is on hold (DO_NOT_SHARE.md; Metricool draft id 496866899). Cancer Fighters Blueprint moved Jan 12 -> Jan 1, 2027 1 PM (id 496866928). Full songs now end Jan 11, 2027; nothing on Jan 12.

Dec 31, 2026 (his OK, ONE-TIME exception to "on-screen words match what Suno sang"): Shout Yes (Early Take) shows "A new guard is rising" at 3:45 where Suno sings "god". Audio untouched. Don't "fix" it back; the first version is in git history before this commit. full/ file replaced and the Jan 5, 2027 1 PM Metricool post uses the new video and description. final_check PASS.
