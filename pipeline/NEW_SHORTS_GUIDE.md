# How to make Zachary's new-style Shorts (started Dec 21, 2026)

Read this before making, changing or scheduling ANY Short. It replaces the old quick-hook, story and book-scene styles.
**Zachary's standard: every one stays at 9+ (honest score), original, no duplicates, no production problems.**

## Where everything is
| What | Where |
|---|---|
| Every new Short made: song part, hook, picture idea, spot, files | `pipeline/s27/LEDGER.tsv` (add a row for each new one, same day) |
| What's scheduled, with Metricool uuids | `pipeline/s27/sched_log.tsv` |
| Why the style is the way it is, his notes, ideas already used | `pipeline/s27/README.md` |
| Finished videos and covers | `shorts/s27/` |
| Settings for each Short (words, timing, colours) | `pipeline/s27/*.json` |
| Scene scripts | `pipeline/scripts/scene_*.py`, `make_story_scene.py` (start new ones from `scene_kit.py`; config maker example `s27/make_cfg_s07_s11.py`) |
| Song word timings | `pipeline/songs/<slug>/lyrics_final.json` |
| Song MP3s | his private Drive, ids in `pipeline/CATALOG.md` (never put MP3s in this repo, it is public) |
| Book text (EPUB) | his private "Real Life Series Files" page (zachary-real-life-series skill). Never put book text files in this repo |

## Posting plan (his decision, from Jan 1, 2027)
- 2 Shorts a day for two different audiences: **9 AM and 3 PM Pacific**. Networks: Instagram, TikTok, YouTube, Threads. Never Facebook.
- Mon / Wed / Fri: song at 9, **book at 3** (one book each per week). Tue / Thu / Sat / Sun: two songs.
- 1 PM full song (YouTube only; was 7 PM until Dec 22, 2026) through Jan 12, then only when he decides to add a new one. Nothing goes to YouTube after 3 PM Pacific.
- Old-style Shorts hold a spot until a new one replaces it. Then the old post goes to draft, never deleted.
- Don't put two heavy grief ones back to back. Same song no sooner than 7 days apart.

## Steps
1. **Set up:** clone the whole repo, `bash pipeline/restore.sh`, `mkdir -p /home/claude/s27/raw` (the configs read audio from and write to there).
2. **Pick the moment.** Read the song's timed lyrics or the book chapter. Look for one true moment with a question in it. 12-16 s (20 at most).
   - Song: ONE uncut stretch, starting right on a sung word and ending on a finished line. Never join two parts.
   - Book: real lines only, word for word. Music under it = an instrumental stretch with no singing.
3. **Write 6-8 hooks, score them, keep the best.** 8 words or fewer. A question or an unfinished moment. It must not give away the ending.
4. **One new picture idea, taken from that song or chapter.** It should act out the words (a lamp comes on at "kitchen light").
5. **Run the duplicate check:** `python3 pipeline/scripts/new_short_check.py --song SLUG --start S --end E --hook "..." --idea "..."` (books: `--book N --chapter N`). It must say OK.
6. **Audio:** download the MP3 from Drive, then `python3 pipeline/scripts/story_audio.py SONG.mp3 START END /home/claude/s27/NAME.wav`. It cuts one stretch and removes the whine. The first 0.25 s steps should already be near full volume.
7. **Build the scene.** `scene_cover.split()` gives the cover art without him plus his cut-out, so things can move between them. `story_text.words()` draws the words and `story_text.run()` makes the video (`--stills 0 3 6` first, look at them, then render). Books end with `story_book.end()`.
8. **Check** (all must pass):
   - `bash pipeline/scripts/norm_short.sh raw.mp4 final.mp4`
   - `python3 pipeline/scripts/qc_extra/final_check.py final.mp4 --short` says PASS
   - `python3 pipeline/scripts/qc_extra/smooth_check.py final.mp4`: only planned changes stand out
   - look at stills across the whole video, then go through the list below
9. **Score it honestly.** Under 9: fix it or drop it. It does not go out. Something in the picture must change in the first 3 seconds.
   Zachary said yes (Dec 21, 2026) to scheduling Shorts that pass every check and score 9+ without him watching first. Still send him every video, and tell him you can't hear the audio.
10. **Save:** copy the video to `shorts/s27/`, make `_cover.jpg` from the first half second, add the config, the ledger row, and the idea to the list in `s27/README.md`. Push with `safe_push.sh`.
11. **Schedule** in Metricool with the raw GitHub links (same fields as the posts already there), check it shows PENDING, put the old post in that spot to draft, and update `s27/sched_log.tsv`.
12. `python3 pipeline/scripts/new_short_check.py --audit` must say OK.

## Look: no cartoon or crayon art (Zachary's note, Dec 21, 2026)
He said the fake-looking art and crayon work make the book Shorts feel cheap, so people won't take the books seriously.
- **Books (approved Dec 21: "Much better. In that style plus can be unique for each"):** `scripts/scene_page.py`. A close-up of a printed page in real light, the exact book text, one slow glide, then the real cover on a table. No drawings, cartoons or app-style screens.
- **Each book Short gets its own light.** Used so far: wind chime shadow (`light: chime`, wood table), phone glow then morning (`phone`, bed linen), leaf shadows outdoors (`leaves`, stone). Also used for B04-B13: water ripples (`water`), window blinds (`blinds`), brake lights and headlights (`traffic`), bird shadows at sunrise (`birds`), a playground swing (`swing`), a swaying kitchen lamp (`pendant`), clouds clearing (`clouds`), ceiling fan (`fan`), rain on a window (`rain`), picket fence (`fence`). Make a NEW one for February: candle, porch light, fireplace, tree at dusk, passing train, snow, string lights. Copy `s27/make_cfg_b04_b13.py`: it pulls the text word for word from the book files, so nothing can be misquoted.
- Pick lines that sit close together in the book and tell a tiny story. Check every sentence on the page word for word against the book file.
- **Songs:** same standard. Real materials and light (wall, paper, sun, metal) instead of flat drawings: the best example is `scripts/scene_glasses.py` (People Rebuild), a real 3D render from `scripts/render3d/` with light that changes frame by frame.
- **The picture must SHOW what the hook says.** Zachary called the painted-wall version the weakest: the hook was about supper at the sink and the picture was just a wall. If the picture doesn't tell the story with the words covered up, pick a stronger moment in the song instead of polishing.
- Scenes change through black, never with words ghosting over the cover.
- The first versions of B01, B02, B03 and the three early S10 versions (paint, wall, 3D glasses) are still in `shorts/s27/` but are retired. Also retired: the drawn versions of S02, S03, S04, S05, S07, S11, S08 and S09. Don't schedule them.

## Photo-real pictures (the best look so far, Dec 21, 2026)
Zachary said the 3D glasses version still looked a bit fake. Objects built in code are too clean, so start from a photo-quality picture and add only light, shadows, a slow camera push, and words.
- **How:** `scripts/scene_photo.py CFG.json` (example `s27/S10_people_rebuild_photo.json`, picture `assets/plates/glasses_table.jpg`). It needs the picture's horizon, table edge and phone-screen corners, measured in the picture's own pixels at width 1455.
- **Picture source:** best is a real photo he takes. Otherwise Canva `generate-image` (PORTRAIT_9_16; ask for "real documentary photograph", wear, dust, scratches, dark blurred top third for words, no people, no text, no logos). One picture per Short; his free Canva credits are limited.
- **Getting the picture:** Claude can make it in Canva, but the shell can't download from canva.com, and there's no allowed-websites setting in his phone app. Give him the Canva link; he downloads it and attaches it in chat.
- **Zachary approved this look Dec 21 ("Glasses one looks much better now").** Done this way: S02 to S05 and S07 to S49. Still made with his portrait: S01 hat shadow, S06 nod. Shared tools: `scripts/photo_kit.py`; newest and easiest to copy: `scene_photo_set3.py` (20 scenes, S30-S49) with cards from `s27/make_cfg_s30_s49.py`; other scenes: `scene_photo.py`, `scene_photo_elevator.py`, `_kitchen.py`, `_window.py`, `_mail.py`, `_mile.py`, `_match.py` (flame, smoke), `_porch.py` (sunrise, message bubble), `_mug.py` (cracks, light), `_phone.py` (a working phone screen and its light), `_hallway.py` (lights coming on), `_lantern.py` (lanterns behind wet glass), `_tailgate.py` (brake light, sunrise), `_fish.py` (fish cut from the photo that swim), `_drawer.py`, `_zoo.py` (focus pull through a screen), `_car.py`, `_dirt.py` (writing in dirt, turning view), `_gold.py`, `_dinner.py`, `_watch.py` (words on a dial); cards for S12 on come from `s27/make_cfg_s12_s17.py` and `s27/make_cfg_s18_s23.py` (copy the second one for the next set), which checks every word against the timed lyrics; `plate916()` and `smoke()` in `photo_kit.py` are for 1152x2048 Meta pictures; pictures: `pipeline/assets/plates/`.
- His Canva monthly picture limit is used up (Dec 21). He suggested Gemini or Meta instead: give him a copy-ready prompt box for each picture; he makes it in that app and attaches it here. Pictures already asked for, and which Short each one is for: s27/NEXT_PICTURES.md. Meta made the first one on the first try. Meta and Gemini each allow only a limited number of free pictures, so ask only for pictures that are really needed, one strong prompt each, best Short first; use one app until it runs out, then the other; never suggest paying. First one he sent this way (Dec 21, buggie on a sidewalk) came out great, 1152x2048, no logo seen. "Slight film grain" can add fake scratches and dust: ask for "no scratches, no dust marks" and clean them if they show up. Stills first. He's also open to 5-10 second clips.
- No fast flashing light: never more than 3 flashes a second (it can trigger seizures).
- Keep files under 30 MiB (film grain makes them big: `-crf 21.5 -maxrate 14M`).
- No AI people, AI video or b-roll. He rejected those.

## Second style: lyric pictures (Dec 24, 2026, being tested)
Zachary liked the Christmas Eve Short and said this version "could be awesome as well". His photo opens and closes it; between, one Meta/Gemini still per pair of lyric lines, soft fades, slow zooms, small movement (snow outside windows, lights, candle flicker). About 46 s, about 4 pictures. For songs where each line paints a picture. No viewer numbers yet. Here soft fades between pictures are fine. How: `scripts/scene_lyric_pictures.py`; pictures `assets/plates/xmas_*.webp`.

## Quality list (from his own notes)
- Starts right away: no quiet gap, no leftover word.
- No jumps: one uncut stretch of the song, one smooth camera move, no hard cuts.
- One thing to read at a time. The words on screen are the words being sung, or the book's own words.
- Something new about every 3 seconds, and each line makes you need the next one.
- His eyes are clear: no text or objects across them. Words sit up high.
- Makes sense with the sound off, and nobody could take it as a goodbye or him being sick again.
- If the words belong to someone else, his face isn't beside them, and the speakers are labelled.
- No picture idea repeated. The hat shadow belongs to Take a Number only.
- No b-roll, no AI video, no sound effects. His real portrait, his cover art, and drawn things.
- "STAGE 4 SURVIVOR · 4 YEARS CLEAR" tag on song Shorts; it changes to the song title near the end.
- Caption: short, plain, real, like him talking. Ends with an easy question. "Made with AI." About 5 hashtags, #fyp first. Never reuse a caption line.
- Only true things about his life (facts list in the books skill). Colours differ from the Shorts around it.

## Songs never to use
Everything in `pipeline/DO_NOT_SHARE.md`, plus Raise One for Jim, Light the Way, That'd Be Easy, Cancer Fighter. The checker stops these.
