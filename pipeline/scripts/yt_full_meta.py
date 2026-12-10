#!/usr/bin/env python3
"""Build the Metricool payload for a FULL lyric video on YouTube (not a Short).

usage: yt_full_meta.py SLUG VIDEO_FILE THUMB_PATH_IN_REPO DATE(YYYY-MM-DD)  -> prints JSON info for createScheduledPost
Description = songs/<slug>/yt_desc.txt with the LYRICS line filled from distrokid.txt (exactly as sung).
"""
import sys, json, re, os
slug, vid, thumb, day = sys.argv[1:5]
D = f'/home/claude/songs/{slug}'
title = open(f'{D}/yt_title.txt').read().strip()
tags = [t.strip() for t in open(f'{D}/yt_tags.txt').read().replace('\n', ',').split(',') if t.strip()]
tags = list(dict.fromkeys(tags))
# YouTube: tags total under 500 chars
while len(','.join(tags)) > 480:
    tags.pop()
dk = open(f'{D}/distrokid.txt').read().strip()
desc = open(f'{D}/yt_desc.txt').read()
desc = desc.replace('Listen to the full Zachary Patzer playlist: [PLAYLIST LINK]', 'Listen to the full Zachary Patzer playlist on my channel.')
if re.search(r'^LYRICS\s*\n\s*(#|$)', desc, re.M):
    desc = re.sub(r'^LYRICS\s*$', 'LYRICS\n' + dk.replace('\\', '\\\\') + '\n', desc, count=1, flags=re.M)
desc = desc.strip()
if len(desc) >= 5000:  # YouTube limit: show repeated stanzas once, then "(Chorus)"
    head, _, rest = desc.partition('LYRICS\n')
    blocks = rest.split('\n\n'); seen = set(); out = []
    for b in blocks:
        k = b.strip()
        if k in seen and len(k.split('\n')) > 2 and not k.startswith('#'):
            out.append('(Chorus)')
        else:
            seen.add(k); out.append(b)
    desc = head + 'LYRICS\n' + '\n\n'.join(out)
if len(desc) >= 5000:  # still too long: keep the start of the lyrics, point to the video for the rest
    head, _, rest = desc.partition('LYRICS\n'); tags_line = rest.strip().split('\n')[-1]
    blocks = rest.strip().split('\n\n')[:-1]
    note = '(The rest of the lyrics are on screen in the video.)'
    while blocks and len(head + 'LYRICS\n' + '\n\n'.join(blocks) + '\n\n' + note + '\n\n' + tags_line) >= 4950:
        blocks.pop()
    if not blocks:  # one long block: keep whole lines instead
        lines = rest.strip().split('\n\n')[0].split('\n'); keep = []
        for l in lines:
            if len(head + 'LYRICS\n' + '\n'.join(keep + [l]) + '\n\n' + note + '\n\n' + tags_line) >= 4950: break
            keep.append(l)
        blocks = ['\n'.join(keep)]
    desc = head + 'LYRICS\n' + '\n\n'.join(blocks) + '\n\n' + note + '\n\n' + tags_line
assert '[PLAYLIST' not in desc and '[LYRICS' not in desc, 'placeholder left'
assert len(desc) < 5000, len(desc)
assert len(title) <= 100, title
raw = 'https://raw.githubusercontent.com/zacharypatzer/zachary-shorts/main/'
info = {
    'autoPublish': True, 'draft': False, 'descendants': [], 'firstCommentText': '', 'hasNotReadNotes': False,
    'text': desc,
    'media': [raw + 'full/' + vid],
    'videoThumbnailUrl': raw + thumb,
    'mediaAltText': [], 'providers': [{'network': 'youtube'}],
    'publicationDate': {'dateTime': f'{day}T19:00:00', 'timezone': 'America/Los_Angeles'},
    'shortener': False, 'smartLinkData': {'ids': []},
    'youtubeData': {'title': title, 'type': 'video', 'privacy': 'public', 'tags': tags, 'category': 'MUSIC',
                    'madeForKids': False, 'isAiGeneratedContent': True},
}
os.makedirs('/home/claude/sched', exist_ok=True)
json.dump(info, open(f'/home/claude/sched/{slug}.json', 'w'), indent=1)
print(f'{slug}: title {len(title)} / desc {len(desc)} / tags {len(",".join(tags))} chars')
