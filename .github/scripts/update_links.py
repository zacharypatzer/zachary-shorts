#!/usr/bin/env python3
"""Add YouTube video ids for newly published songs to the website (docs/index.html VID map).

Reads the channel's public feeds and matches titles to the SONGS list:
  "Song (Remastered) by Zachary Patzer - Official Lyric Video"        -> card "Song"
  "Song (Early Take B) by Zachary Patzer - Official Lyric Video"      -> card "Song (Early Take B)"
Feeds: the long-videos-only feed (last 15 full videos, Shorts left out, so a late run can't miss one)
plus the all-uploads feed as a backup. Only ever ADDS missing ids; never changes or removes one.
usage: update_links.py [feed.xml ...]   (no args = download the live feeds)
"""
import re, sys, json, urllib.request, xml.etree.ElementTree as ET

CH = 'ntGSbAhKvFI6Va3lCJko6g'
FEEDS = [f'https://www.youtube.com/feeds/videos.xml?playlist_id=UULF{CH}',
         f'https://www.youtube.com/feeds/videos.xml?channel_id=UC{CH}']
PAGE = 'docs/index.html'
ns = {'a': 'http://www.w3.org/2005/Atom', 'yt': 'http://www.youtube.com/xml/schemas/2015'}
norm = lambda t: re.sub(r'[^a-z0-9]', '', t.lower().replace('’', "'"))
TITLE = re.compile(r'^(.*?)\s*\((Remastered|Early Take(?: [A-Z])?)\)\s*by Zachary Patzer\s*-\s*Official Lyric Video\s*$')

entries = []
srcs = [open(f, 'rb').read() for f in sys.argv[1:]] if len(sys.argv) > 1 else []
if not srcs:
    for u in FEEDS:
        try:
            srcs.append(urllib.request.urlopen(u, timeout=30).read())
            print('feed ok:', u)
        except Exception as e:
            print('feed failed (skipped):', u, e)
for x in srcs:
    for e in ET.fromstring(x).findall('a:entry', ns):
        entries.append((e.findtext('a:title', '', ns), e.findtext('yt:videoId', '', ns)))

s = open(PAGE, encoding='utf-8').read()
m = re.search(r'const VID=(\{.*?\});', s)
vid = json.loads(m.group(1))
titles = re.findall(r'\["((?:[^"\\]|\\.)*)", "[a-z0-9_]+", (?:"[0-9-]+"|null), "\w+", \d+\]', s)
by_norm = {norm(t): t for t in titles}
have = {norm(k) for k in vid}

added = []
for title, vid_id in entries:
    mm = TITLE.match(title)
    if not mm or not re.fullmatch(r'[A-Za-z0-9_-]{11}', vid_id or ''):
        continue
    name = mm.group(1) if mm.group(2) == 'Remastered' else f'{mm.group(1)} ({mm.group(2)})'
    k = norm(name)
    if k in by_norm and k not in have:
        vid[by_norm[k]] = vid_id
        have.add(k)
        added.append(f'{by_norm[k]} -> {vid_id}')

if added:
    s = s[:m.start(1)] + json.dumps(vid, ensure_ascii=False, separators=(',', ':')) + s[m.end(1):]
    open(PAGE, 'w', encoding='utf-8').write(s)
print('\n'.join(added) if added else 'nothing new')
