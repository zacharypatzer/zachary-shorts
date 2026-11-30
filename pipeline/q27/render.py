#!/usr/bin/env python3
"""Render the January 2027 Shorts in q27/cuts.json (skips finished ones), normalize audio, grab the cover frame.
usage: render.py [ID ...]   (default: all, newer songs first; older songs wait for their 4x cover)"""
import sys, json, os, subprocess, colorsys, time
from PIL import Image, ImageColor
P = '/home/claude/zachary-shorts/pipeline'
OUT = '/home/claude/zachary-shorts/shorts/q27'
TMP = '/home/claude/q27/raw'
os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True); os.makedirs(f'{P}/q27/cfg', exist_ok=True)
PUNCH = sorted({'stage', 'four', 'death', 'chemo', 'cancer', 'bell', 'alive', 'fight', 'scar', 'scars', 'strong', 'yes', 'never',
                'quit', 'love', 'gold', 'fire', 'lion', 'percent', 'sunrise', 'paperwork', 'rebuild', 'nod', 'pray', 'fine', 'up', 'live'})
TWO_LINE = {'count_the_arms_you_hold', 'pray_for_somebody_else', 'givin_time_more_life', 'hold_it_lightly',
            'accidental_motivation', 'nobody_watches_a_draw'}


def vivid(h):
    r, g, b = [c / 255 for c in ImageColor.getrgb(h)]
    hh, s, v = colorsys.hsv_to_rgb(*colorsys.rgb_to_hsv(r, g, b)) and colorsys.rgb_to_hsv(r, g, b)
    if s < 0.5: s, v = 0.78, 1.0
    r, g, b = colorsys.hsv_to_rgb(hh, s, max(v, 0.9))
    return '#%02x%02x%02x' % (int(r * 255), int(g * 255), int(b * 255))


cuts = json.load(open(f'{P}/q27/cuts.json'))
want = set(sys.argv[1:])
cuts = [c for c in cuts if not want or c['id'] in want]
cuts.sort(key=lambda c: c['src'] != 'full')
for c in cuts:
    name = f"Q27_{c['id']}_{c['slug']}"
    out, cov = f'{OUT}/{name}.mp4', f'{OUT}/{name}_cover.jpg'
    if os.path.exists(out) and os.path.exists(cov): continue
    while not os.path.exists(c['cover']): time.sleep(15)
    time.sleep(1)
    sz = Image.open(c['cover']).size[1]
    if c['slug'] == 'we_die_before_we_quit':
        extra = dict(crop_cx=966, crop_cy=966, crop_h=1932, hide_top=470)
    elif c['src'] != 'full':
        extra = dict(crop_cx=sz / 2, crop_cy=sz / 2, crop_h=sz, hide_top=int(sz * 0.245))
        if c['slug'] == 'remember_me_when_im_gone': extra.update(hide_top=int(sz * 0.29), hide_mode='blur')
    else:
        extra = dict(crop_cx=sz / 2, crop_cy=sz / 2, crop_h=sz, hide_top=int(sz * 0.29))
        if c['slug'] in TWO_LINE: extra.update(hide_top=int(sz * 0.40), hide_mode='blur')
    raw = f'{TMP}/{name}.mp4'
    cfg = dict(lyrics=f"{P}/songs/{c['slug']}/lyrics_final.json", cover=c['cover'], song_start=c['s0'], song_end=c['s1'],
               audio_src=c['audio'], audio_off=c['audio_off'], accent=vivid(c['accent']), hook=c['hook'], payoff=c['payoff'],
               punch_words=PUNCH, out=raw, **extra)
    cp = f"{P}/q27/cfg/{name}.json"; json.dump(cfg, open(cp, 'w'), indent=1)
    subprocess.run(['python3', f'{P}/scripts/make_quick_hook.py', cp], check=True, stdout=subprocess.DEVNULL)
    subprocess.run(['bash', f'{P}/scripts/norm_short.sh', raw, out], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '0.4', '-i', out, '-frames:v', '1', '-q:v', '2', cov], check=True)
    print('done', c['id'], name, flush=True)
print('ALL DONE')
