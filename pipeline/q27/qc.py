#!/usr/bin/env python3
"""Check every January 2027 Short + post against the 15-item quality list (the parts code can check). Writes q27/QC.md."""
import json, os, re, subprocess, collections, datetime
P = '/home/claude/zachary-shorts/pipeline/q27'
SH = '/home/claude/zachary-shorts/shorts/q27'
cuts = {c['id']: c for c in json.load(open(f'{P}/cuts.json'))}
posts = json.load(open(f'{P}/posts.json'))
LEN = {'12 PM': (10, 20), '3 PM': (10, 15.6), '5:30 PM': (12, 25)}
REMOVED_NEVER = {'raise_one_for_jim'}


def probe(f):
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
    r = subprocess.run(['ffmpeg', '-nostdin', '-hide_banner', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]); pk = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)[-1])
    v = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip()
    return d, I, pk, v


nw = lambda s: len([w for w in s.split() if re.search(r'[A-Za-z0-9]', w)])
rows, fails = [], []
last = collections.defaultdict(list)
for p in posts:
    c = cuts[p['id']]; f = f"{SH}/{p['file']}"; info = p['info']; probs = []
    if not os.path.exists(f) or not os.path.exists(f.replace('.mp4', '_cover.jpg')):
        probs.append('not rendered'); d = I = pk = 0; v = ''
    else:
        d, I, pk, v = probe(f)
        lo, hi = LEN[p['slot']]
        if not lo - 0.1 <= d <= hi + 0.1: probs.append(f'7 length {d:.1f}s')
        if not -15.0 <= I <= -13.0: probs.append(f'10 loudness {I}')
        if pk > -1.0: probs.append(f'10 peak {pk}')
        if v != '1080,1920': probs.append(f'size {v}')
        if os.path.getsize(f) > 30 * 2**20: probs.append('over 30 MiB')
    l1, big = c['hook']
    if nw(l1 + ' ' + big) > 8: probs.append('3 hook > 8 words')
    if nw(big) > 5: probs.append('4 heading > 5 words')
    first = info['text'].split('\n')[0]
    if first.lower().startswith('new song') or 'remastered' in first.lower(): probs.append('11 caption opener')
    if 'Full song on my channel' not in info['text']: probs.append('12 no CTA')
    tags = re.findall(r'#\w+', info['text'])
    if '#fyp' not in tags or not 4 <= len(tags) <= 6 or '#Shorts' not in tags: probs.append(f'13 hashtags {tags}')
    if c['slug'] in REMOVED_NEVER: probs.append('14 never-post song')
    day = datetime.date.fromisoformat(p['date'][:10])
    for prev in last[(c['slug'], p['slot'])]:
        if (day - prev).days < 7: probs.append('14 same song in slot within 7 days')
    last[(c['slug'], p['slot'])].append(day)
    need = info.get('videoThumbnailUrl') and info['instagramData'].get('type') == 'REEL' and info['instagramData'].get('isAiGenerated') \
        and info['tiktokData'].get('isAigc') and info['tiktokData'].get('title') and info['youtubeData'].get('type') == 'short' \
        and info['youtubeData'].get('category') == 'MUSIC' and info['youtubeData'].get('madeForKids') is False \
        and info['youtubeData'].get('isAiGeneratedContent') and 'threadsData' in info
    if not need: probs.append('15 Metricool fields')
    rows.append((p['date'][:16], p['slot'], p['id'], c['title'], f'{d:.1f}', f'{I:.1f}', ' '.join(c['hook']), 'PASS' if not probs else '; '.join(probs)))
    if probs: fails.append(rows[-1])
with open(f'{P}/QC.md', 'w') as o:
    o.write('# January 2027 Shorts: quality check\n\nAuto-checked: 3, 4, 7, 10, 11, 12, 13, 14, 15 (plus 1080x1920, under 30 MiB). '
            'Hook from frame 1 (1, 2), heading/safe zone (5, 6), synced lyrics (8) and loop (9) come from the quick-hook engine; spot-checked by eye.\n\n')
    o.write('| Date | Slot | Id | Song | Sec | LUFS | Hook | Result |\n|---|---|---|---|---|---|---|---|\n')
    for r in rows: o.write('| ' + ' | '.join(r) + ' |\n')
print(len(rows), 'checked,', len(fails), 'failing')
for r in fails: print(r)
