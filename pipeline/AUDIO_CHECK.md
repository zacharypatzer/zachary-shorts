# Audio check (Dec 9, 2026)

Zachary asked for every song to be checked for whine/hum/static and cleaned. Audio files are NOT in this repo (public). Originals: Drive "Zachary Song Backup" (ids in CATALOG.md). Cleaned copies were sent to him in chat Dec 9-10, 2026 as "<Title> - Cleaned.mp3". Any cleaned copy can be rebuilt in a minute:

```
python3 scripts/audio_check/scan.py orig.mp3 scan.json
python3 scripts/audio_check/fix.py orig.mp3 scan.json cleaned.mp3   # notch whine + level
python3 scripts/audio_check/verify.py <slug>   # expects orig/ fixed/ log/ folders
```

## What was found
- A steady Suno whine at 12,801 Hz in 53 of 58 songs (sometimes also 11,999 / 14,400 / 15,332 / 15,601 / 10,266 Hz). Fixed with a narrow notch (cut 13-18 dB at the tone). Rest of the spectrum unchanged (<0.1 dB below 10 kHz).
- No clipping in any song. Clicks flagged by the detector were drum hits (checked on spectrograms), not crackle. 48 Hz 'hum' readings were the normal bass hump, not a hum. Lines above 16 kHz are the MP3 encoder edge, left alone.
- Level: masters were about -15.5 LUFS; cleaned copies set to about -14 LUFS (YouTube/Spotify level) with plain gain only, true peak at or under -1.2 dBTP, no compression. We Die Before We Quit (original) was -12.7 LUFS / 0.0 dBTP, brought to -14 / -1.3.
- Patient: Drive MP3 is 24 s longer than the lyric video (video was cut after the last 'patient'); the cleaned copy keeps the full MP3.

## Per song (whine strength before = how far the tone stuck out, dB)

| Song | Whine before | Fixed | Level after (LUFS / dBTP) |
|---|---|---|---|
| A Mile An Hour | 12801 Hz +4.1 | whine 12801 Hz -14 dB, level +1.2 dB | -14.0 / -1.7 |
| A Seat at the Table | 12801 Hz +5.4 | whine 12801 Hz -15 dB, level +0.7 dB | -14.8 / -1.4 |
| Accidental Motivation | 12801 Hz +3.9 | whine 12801 Hz -14 dB, level +0.9 dB | -14.8 / -1.2 |
| Beautiful Anyway | 12801 Hz +3.5, 11999 Hz +3.5 | whine 12801 Hz -14 dB, whine 11999 Hz -14 dB, level +1.8 dB | -14.0 / -2.2 |
| Lost It in the Paperwork | 12801 Hz +4.3 | whine 12801 Hz -14 dB, level +0.5 dB | -15.3 / -1.3 |
| Critic Eyes | 12801 Hz +7.6 | whine 12801 Hz -18 dB, level +1.1 dB | -14.4 / -1.3 |
| Dying to Live | 12801 Hz +4.2 | whine 12801 Hz -14 dB, level +1.3 dB | -14.1 / -1.2 |
| Embrace Every Scar | 12801 Hz +3.4 | whine 12801 Hz -13 dB, level +0.9 dB | -14.6 / -1.5 |
| Even If We Stumble | 12801 Hz +4.2 | whine 12801 Hz -14 dB, level +0.6 dB | -15.2 / -1.5 |
| Floor of Shadows | 12801 Hz +5.4 | whine 12801 Hz -15 dB, level +0.8 dB | -14.8 / -1.3 |
| Footprints of Gold | 12801 Hz +5.1 | whine 12801 Hz -15 dB, level +1.5 dB | -14.0 / -1.6 |
| From Where I Stand | 12801 Hz +4.1 | whine 12801 Hz -14 dB, level +1.7 dB | -14.0 / -1.8 |
| Giving Time More Life | 12801 Hz +5.4 | whine 12801 Hz -15 dB, level +0.7 dB | -14.8 / -1.4 |
| Glad You're Here | 15332 Hz +4.2 | whine 15332 Hz -14 dB, level +1.2 dB | -14.4 / -1.3 |
| Hold It Lightly, Love It Hard | none | level +1.6 dB | -14.1 / -1.4 |
| How You Come Back | 12801 Hz +3.2 | whine 12801 Hz -13 dB, level +1.8 dB | -14.0 / -2.8 |
| I Live On Through You | 12801 Hz +4.9 | whine 12801 Hz -15 dB, level +1.6 dB | -14.0 / -1.7 |
| I See You | 12801 Hz +4.5 | whine 12801 Hz -14 dB, level +1.9 dB | -14.0 / -1.5 |
| If We Can, We Do | 12801 Hz +4.7 | whine 12801 Hz -15 dB, level +0.9 dB | -14.5 / -1.5 |
| I'm a Witness | 12801 Hz +5.3 | whine 12801 Hz -15 dB, level +1.6 dB | -14.0 / -1.5 |
| I'm Fine | 12801 Hz +4.2 | whine 12801 Hz -14 dB, level +0.3 dB | -15.1 / -1.5 |
| Good for It | 12801 Hz +5.8 | whine 12801 Hz -16 dB, level +1.2 dB | -14.5 / -1.4 |
| Island Time | 12801 Hz +5.2 | whine 12801 Hz -15 dB, level +1.0 dB | -14.4 / -1.5 |
| It's Your Birthday | 12801 Hz +6.3 | whine 12801 Hz -16 dB, level +1.3 dB | -14.4 / -1.4 |
| Just a Nod | 12801 Hz +4.0 | whine 12801 Hz -14 dB, level +1.7 dB | -14.0 / -1.6 |
| Light One, Let It Go | 12801 Hz +3.4 | whine 12801 Hz -13 dB, level +1.1 dB | -14.5 / -1.4 |
| Lion's Heart | 12801 Hz +6.2 | whine 12801 Hz -16 dB, level +1.6 dB | -14.0 / -1.5 |
| Live Now, Die Later | 12801 Hz +4.8 | whine 12801 Hz -15 dB, level +1.7 dB | -14.0 / -1.3 |
| Living in the Echo | 12801 Hz +5.5 | whine 12801 Hz -16 dB, level +1.7 dB | -14.0 / -1.8 |
| Make Your Time Count | 12801 Hz +5.6 | whine 12801 Hz -16 dB, level +1.0 dB | -14.5 / -1.5 |
| My Word Won't Die | 12801 Hz +5.5, 14400 Hz +3.3 | whine 12801 Hz -16 dB, whine 14400 Hz -13 dB, level +1.5 dB | -14.1 / -1.2 |
| No Complaints | 12801 Hz +6.5 | whine 12801 Hz -16 dB | -14.8 / -1.5 |
| Nobody Watches a Draw | 12801 Hz +5.8 | whine 12801 Hz -16 dB, level +0.9 dB | -14.9 / -1.4 |
| Nobody Wore a Cape | 12801 Hz +3.2 | whine 12801 Hz -13 dB, level +1.5 dB | -14.0 / -1.5 |
| Only The Strong Survive | 12801 Hz +4.6 | whine 12801 Hz -15 dB, level +1.4 dB | -13.9 / -1.6 |
| Patient | 12801 Hz +6.0 | whine 12801 Hz -16 dB, level +0.9 dB | -14.7 / -1.3 |
| Pray for Somebody Else | 12801 Hz +4.5 | whine 12801 Hz -14 dB, level +0.2 dB | -15.2 / -1.3 |
| Put It Together | 12801 Hz +6.2, 15601 Hz +4.2 | whine 12801 Hz -16 dB, whine 15601 Hz -14 dB, level +1.0 dB | -14.7 / -1.4 |
| Quiet Fire | 12801 Hz +3.6 | whine 12801 Hz -14 dB, level +1.6 dB | -14.0 / -1.5 |
| Rearrange | 12801 Hz +5.9 | whine 12801 Hz -16 dB, level +1.5 dB | -14.0 / -2.2 |
| Remember Me When I'm Gone | 12801 Hz +3.2, 11999 Hz +3.3 | whine 12801 Hz -13 dB, whine 11999 Hz -13 dB, level +1.4 dB | -14.0 / -1.8 |
| Say It Like a Kid Would | none | level +1.3 dB | -14.5 / -1.4 |
| Say Thank You For Me | 12801 Hz +5.8 | whine 12801 Hz -16 dB, level +1.6 dB | -14.0 / -1.4 |
| Shout Yes | 12801 Hz +5.0, 10266 Hz +3.1 | whine 12801 Hz -15 dB, whine 10266 Hz -13 dB, level +2.0 dB | -14.0 / -1.4 |
| Take a Number | 12801 Hz +5.4 | whine 12801 Hz -15 dB, level +1.7 dB | -14.0 / -1.4 |
| That'd Be Easy | 12801 Hz +6.4 | whine 12801 Hz -16 dB, level +1.0 dB | -14.5 / -1.4 |
| That's Up | 12801 Hz +4.0 | whine 12801 Hz -14 dB, level -0.1 dB | -14.7 / -1.6 |
| The Audacity | 12801 Hz +6.4, 15601 Hz +3.3 | whine 12801 Hz -16 dB, whine 15601 Hz -13 dB, level +0.5 dB | -15.0 / -1.4 |
| The Seventh Day | none | level +1.4 dB | -14.0 / -2.1 |
| The Sunrise Kind | 12801 Hz +5.2 | whine 12801 Hz -15 dB, level +1.2 dB | -14.0 / -1.4 |
| People Rebuild | 12801 Hz +4.9 | whine 12801 Hz -15 dB, level +1.5 dB | -14.0 / -1.9 |
| Tough On Me | 12801 Hz +4.4 | whine 12801 Hz -14 dB, level +1.2 dB | -14.2 / -1.4 |
| Two Percent | 12801 Hz +4.5 | whine 12801 Hz -14 dB, level +1.3 dB | -14.0 / -1.6 |
| Unfinished | none | level +1.1 dB | -14.4 / -1.4 |
| We Die Before We Quit (original) | none | level -1.4 dB | -14.1 / -1.3 |
| We Die Before We Quit (rewrite) | 12801 Hz +4.3 | whine 12801 Hz -14 dB, level +0.8 dB | -14.9 / -1.5 |
| What I'm Livin' | 12801 Hz +5.2 | whine 12801 Hz -15 dB, level +0.9 dB | -14.5 / -1.4 |
| Who You Stay For | 12801 Hz +4.0 | whine 12801 Hz -14 dB, level +1.3 dB | -14.1 / -1.4 |
