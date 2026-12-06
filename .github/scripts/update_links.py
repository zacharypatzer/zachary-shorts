#!/usr/bin/env python3
"""Add YouTube video ids for newly published songs to the website (docs/index.html VID map).

Reads the channel's public RSS feed (latest 15 uploads), matches titles like
"Song (Remastered) by Zachary Patzer - Official Lyric Video" to the SONGS list, and adds any missing id.
usage: update_links.py [feed.xml]   (no arg = download the live feed)
"""
import re, sys, json, urllib.request, xml.etree.ElementTree as ET

FEED = 'https://www.youtube.com/feeds/videos.xml?channel_id=UCntGSbAhKvFI6Va3lCJko6g'
PAGE = 'docs/index.html'
xml = open(sys.argv[1], 'rb').read() if len(sys.argv) > 1 else urllib.request.urlopen(FEED, timeout=30).read()
ns = {'a': 'http://www.w3.org/2005/Atom', 'yt': 'http://www.youtube.com/xml/schemas/2015'}
root = ET.fromstring(xml)
norm = lambda t: re.sub(r'[^a-z0-9]', '', t.lower().replace('’', "'"))

s = open(PAGE, encoding='utf-8').read()
m = re.search(r'const VID=(\{.*?\});', s)
vid = json.loads(m.group(1))
titles = re.findall(r'\["((?:[^"\\]|\\.)*)", "[a-z0-9_]+", (?:"[0-9-]+"|null), "\w+", \d+\]', s)
by_norm = {norm(t): t for t in titles}
have = {norm(k) for k in vid}

added = []
for e in root.findall('a:entry', ns):
    title = e.findtext('a:title', '', ns)
    vid_id = e.findtext('yt:videoId', '', ns)
    mm = re.match(r'^(.*?)\s*\(Remastered\)\s*by Zachary Patzer\s*-\s*Official Lyric Video\s*$', title)
    if not mm or not vid_id:
        continue
    k = norm(mm.group(1))
    if k in by_norm and k not in have:
        vid[by_norm[k]] = vid_id
        have.add(k)
        added.append(f'{by_norm[k]} -> {vid_id}')

if added:
    s = s[:m.start(1)] + json.dumps(vid, ensure_ascii=False, separators=(',', ':')) + s[m.end(1):]
    open(PAGE, 'w', encoding='utf-8').write(s)
print('\n'.join(added) if added else 'nothing new')
