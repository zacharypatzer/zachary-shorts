# Zachary's New-Song Checklist (fine-tooth comb)

Every lesson from every past rating, fix and rewrite, in one place.
A new song is NOT ready until every box below passes. Fix problems first; don't just list them.

Step 1 is automatic: `python3 scripts/lyric_check.py draft.txt "Title" songs --style style.txt --exclude exclude.txt`
Everything it prints under **FIX** must be fixed. Then walk the manual boxes below.

---

## A. The stranger test (most important)
Read it as someone who has never heard of Zachary.
- [ ] Would a stranger who never had cancer still feel it's about *them*? (I'm Fine, That's Up, Lion's Heart score highest with strangers.)
- [ ] Does any line need backstory to make sense? (Say Thank You For Me needs the Facebook story; "ain't me singin'" confuses strangers.) If yes, explain it inside the song or cut it.
- [ ] Is it about the listener, not just Zachary? Point the song at them by the end.
- [ ] Could someone retell the story in two sentences after one listen?

## B. Intro and hook
- [ ] The first line makes you NEED the next one: a mystery, a jolt or a question. A scene description is not a hook.
- [ ] Something musical or the hook lands in the first 3-5 seconds. No long slow a cappella or spoken build unless it's a quiet song by design.
- [ ] The ending pays off the intro (Take a Number's ticket #99, I'm Fine's "how you doin'?").

## C. One idea, one image
- [ ] One central image carries the whole song (death in the lobby, paper lanterns, the full glass).
- [ ] Only one big idea. "Too many ideas at once" is the #1 reason songs scored low (Island Time, Make Your Time Count, Quiet Fire).
- [ ] No verse that's just a list of people/things unless each item builds (Pour One More verse 2 problem).
- [ ] No verse that wanders off topic or feels like it came from another song (Live Now, Die Later's "bones as heavy as lead" part).
- [ ] No filler verse (I Live On Through You's iced-coffee verse).

## D. Chorus
- [ ] One big line anyone can say back, memorable enough to take away alone.
- [ ] The chorus moves the song by itself, even without the verses.
- [ ] End words actually rhyme. Loose chorus rhymes (believin'/seein'/livin'/singin') were what held What I'm Livin' at 8.
- [ ] No vague lines ("it truly has me believin' that it really is what I'm seein'"). Every chorus line says something concrete.
- [ ] The hook isn't repeated so much it washes the rest of the song out (the "still here" problem).

## E. Every line
- [ ] Every line is a complete thought. No unfinished lines ("the ones we didn't get to say").
- [ ] Every rhyme lands. No forced rhymes or rhyming a word with itself ("ends/ends").
- [ ] No clunky phrasing or words stuffed in to fit ("grievance-free state of achievement").
- [ ] Show, don't explain. Don't name the feeling; show what it does ("the flat tire got real small real quick").
- [ ] No clichés (the checker has a list; also watch for anything that "sounds familiar").
- [ ] No preachy advice lists or calls-to-action that read like a sermon (Footprints of Gold, Light One's last section).
- [ ] No borrowed sayings or famous quotes (10%/90%, "empty your cup", 6-and-9).
- [ ] Nothing that's merely "fine". Check intro, every verse, bridge AND outro. Outros got missed before (I'm Fine, Say Thank You For Me).
- [ ] Read every line OUT LOUD the way it'll be sung. A great true story can still have a line that sounds off: too long, too graphic, or accidentally funny (Embrace Every Scar's "bicep... rolled up in my armpit like a window shade" got praised for the story but sounds off sung). Rate the line, not just the story.
- [ ] Lines sound like how people actually talk ("pour a double out for me", "maybe even two").

## F. Message safety
- [ ] No promises (his rule). Use "hopin'", not "I will/I promise". Also no "promise me" asks.
- [ ] Nothing implies people who died were weak ("only the strong survive", "the weak pass the blame"). Holding on or letting go both take strength.
- [ ] Story logic holds: nothing contradicts the payoff; facts are true (whales can't fly; don't guess why he rang the bell three times).
- [ ] No Spanish lines.
- [ ] No father's passing, no buggy/braces/gear details unless he asks (they throw off the vibe).

## G. Fresh for his catalog
- [ ] Zero recycled 4-word phrases (checker).
- [ ] No overused catalog themes: promising his family he wouldn't quit; walking/miles/steps (A Mile An Hour owns it); screen door / zoo visits; smiling to hide pain (5 songs already); ringing the bell (only if new angle).
- [ ] New genre, not the style of the song he just made.
- [ ] Still sounds like him: plain, rhyming real talk; dropped g's; his own words where possible ("Doorframe" was rejected as not him).

## H. Built for Suno
- [ ] Style box includes `clear enunciation`; Exclude box includes `static`.
- [ ] Style matches the message (quiet song starts small; party song starts big). Add `slow spoken intro` only when the intro must not be rushed.
- [ ] Musical cues written into section tags so Suno builds (e.g. `[Final Chorus - full band, key change]`).
- [ ] Section tags stay short; long descriptive tags act like a second Style box.
- [ ] Lines in each section have similar syllable counts (checker `!` flags) so Suno doesn't cram or stretch.
- [ ] Few mid-line commas; Suno pauses at each one and goes choppy.
- [ ] No words Suno's filter blocks (skank, brand names, delete/block/algorithm) and no lines close to famous song titles ("a man my size don't cry").
- [ ] Hard words spaced if Suno may slur them ("dis-play-in'").
- [ ] Under 5,000 characters; title sung 10+ times.

## I. After Suno (before anything goes out)
- [ ] Compare Suno's vocal to the lyrics: changed, dropped or mushed lines get fixed by a new take or noted for him.
- [ ] Words on screen and DistroKid lyrics match what Suno ACTUALLY sang, word for word, not the written draft. Where the transcript and the draft differ (e.g. "papa" vs "mama"), go with what Suno sang. If unsure, ask him to check by ear BEFORE rendering, never after.
- [ ] The intro of the take hooks (make-or-break). Generate 2-3 takes; keep the one with the best intro and the one that still moves you with vocals down.
- [ ] Cover title font and color are different from every song still in the lineup. Fonts from songs taken down (replaced or removed) are free to reuse, with a new color.
- [ ] (Added Dec 15, 2026) Title color checked against the WHOLE lineup (the website song grid), not just recent covers, so the cards don't blend together. Avoid the crowded shades: orange/red, white/silver, gold/cream. If a color is already used, pick a clearly different one.
- [ ] (Added Dec 16, 2026) Lyric video palette (the PAL entry in scripts/prep_song.py: glow + particle colors) checked against the recent PAL entries, not just picked warm. By Dec 2026 every new video had drifted to orange/amber glow with amber particles ("burnt ember"). Match the song's own cover colors, keep particle speed at 0.6+ so the beat pulse shows, and render 2 stills (`render.py lyrics_final.json --stills T1 T2`) to look before the full render.
- [ ] Full pre-release check: audio level, lyric video sync, thumbnail (readable at phone size, bold high-contrast font, different from recent ones), title/tags/description, Facebook post (template, under 400 chars), Metricool post.
- [ ] Sounds like Zachary, not AI (his rule, Dec 12, 2026): every post, caption and description gets checked for AI-sounding words and clichés ("journey," "testament," fancy wording) and rewritten short, plain and real, like him talking.
- [ ] No repeat lines (his rule, Dec 12, 2026): don't reuse the same caption line or payoff across posts ("Send this to someone who needs it.", "That was 4 years ago. Still here.", "Stage 4 Hodgkin's. 3 bells rung."). Write a fresh one each time.

## I1. Automatic quality checks (his rule, Dec 10, 2026; run all, fix what they flag)
- [ ] Clean audio: `scripts/audio_check/scan.py` → `fix.py` → `verify.py` before anything is built (Suno whine at 12.8 kHz).
- [ ] What Suno actually sang: `python3 scripts/qc_extra/sung_check.py songs/<slug>` after pipeline_one.sh. Listen at each flagged time; fix the on-screen/DistroKid words to what was sung, or rerun that part in Suno. (ASR also misses words on its own, so a flag means "listen here".)
- [ ] Phone-speaker test: `python3 scripts/qc_extra/phone_test.py song.mp3 songs/<slug>`. THIN (under -9 dB; catalog is -2.6 to -9.1) or BURIED vocals = tell him and suggest a Suno take with more vocal presence.
- [ ] Final file test: `python3 scripts/qc_extra/final_check.py video.mp4 [--short] [--audio song.mp3]` on EVERY finished lyric video and Short, after the last render step. Must print PASS (no black/frozen picture, no audio dropout, about -14 LUFS, peak -1 dBTP or lower, under 30 MiB, audio and video same length).

## I2. Backup and versions (his rule, Dec 7, 2026; every new video)
- [ ] The finished full lyric video MP4 is pushed to GitHub `full/` the SAME DAY it's made (not just sent in chat, not Drive). Confirm it with `git ls-tree origin/main full/` before saying it's saved, and tell him "it's in GitHub" in the reply.
- [ ] Its row/note is added to `pipeline/full_videos/STATUS.md` (where it lives, schedule date, Metricool id) and `sched_log.tsv` when scheduled.
- [ ] Another version of the same title? Keep the YouTube version's title unchanged; label the other one "(Early Take)", "(Early Take A/B)" or "(YEAR Version)" in its title, cover/thumbnail badge, description first line and file name, so files never overwrite each other.
- [ ] Before posting ANY version, compare its audio with every other version of that song (and the one on YouTube). Same audio = don't post; same title but different song = needs its own label.
- [ ] If a needed video only exists in his Drive (private, over the 10 MB connector limit), ask him to attach it in chat once, then push it to GitHub.

## I3. Website card (his rule, Dec 17, 2026; every new song)
- [ ] The song has its card in the SONGS list in `docs/index.html` (release date set). The link bot only adds the YouTube video id later; it does NOT add the card or the filter buttons.
- [ ] Add its entry to the TAGS map in `docs/index.html`: feeling (hd Hard Days, kg Keep Going, lu Lift Me Up, ms Missing Someone, su For the Ones Who Show Up) and style (cf Country & Folk, rk Rock, bl Ballads, sg Soul & Gospel, bu Blues, rg Reggae, ol Oldies, hh Hip-Hop), e.g. `"Song Title": "hd kg|rk"`. Style comes from the Suno Style box; if unsure, ask him. Without it the song only shows under All.

## J. Rating
- [ ] Give an honest rating three ways: lyrics, stranger view, and what the Suno take adds.
- [ ] Name the weakest remaining line. Ready only when nothing weak is left.
