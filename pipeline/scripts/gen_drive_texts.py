#!/usr/bin/env python3
"""YouTube texts for Drive-take songs (d_*): yt_title.txt, yt_tags.txt, yt_desc.txt, distrokid.txt (as sung).
usage: gen_drive_texts.py SLUG [SLUG ...]"""
import sys, re, json
for slug in sys.argv[1:]:
    D = f'/home/claude/songs/{slug}'
    title = json.load(open(f'{D}/cfg.json'))['title'] if __import__('os').path.exists(f'{D}/cfg.json') else None
    if not title:
        title = [l.split('\t')[3] for l in open('/home/claude/songs/list.tsv') if l.split('\t')[1] == slug][0].strip()
    L = [l for l in open(f'{D}/lyrics.txt').read().split('\n') if not l.startswith('#')]
    L = [re.sub(r'^@[\d.]+ ', '', l) for l in L if l.strip() != '~']
    dk = re.sub(r'\n{3,}', '\n\n', '\n'.join(re.sub(r'[.,!?:;]+$', '', l).rstrip() for l in L).strip()) + '\n'
    open(f'{D}/distrokid.txt', 'w').write(dk)
    lines = [l for l in dk.split('\n') if l.strip()]
    hook = ' / '.join(lines[:2])
    tag = '#' + re.sub(r'[^A-Za-z0-9]', '', title)
    open(f'{D}/yt_title.txt', 'w').write(f'{title} (Remastered) by Zachary Patzer - Official Lyric Video\n')
    tags = [title, f'{title} Zachary Patzer', 'Zachary Patzer', 'Zachary Patzer lyric video', 'unreleased song',
            'motivational song', 'inspirational song', 'resilience', 'never give up', 'faith and courage',
            'cancer survivor', 'stage 4 survivor', 'Hodgkin lymphoma survivor', 'life after cancer',
            'spiritual resilience', 'lyric video', 'new music']
    open(f'{D}/yt_tags.txt', 'w').write(', '.join(tags) + '\n')
    open(f'{D}/yt_desc.txt', 'w').write(f"""{title} (Remastered) by Zachary Patzer - Official Lyric Video

"{hook}"

One of my songs from the vault: an earlier original from my Drive, released in full so you can hear how the ideas grew. I'm a stage 4 Hodgkin's survivor who rang the bell three times, and I write from decades of notes about life, hoping something here helps you through what you're facing. You're not alone.

LYRICS

{tag} #ZacharyPatzer #LyricVideo
""")
    print(slug, title, len(dk))
