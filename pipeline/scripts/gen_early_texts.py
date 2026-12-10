#!/usr/bin/env python3
"""YouTube texts for early takes (o_*): yt_title.txt, yt_tags.txt, yt_desc.txt, distrokid.txt (as sung).
usage: gen_early_texts.py SLUG [SLUG ...]"""
import sys, re, json
for slug in sys.argv[1:]:
    D = f'/home/claude/songs/{slug}'
    title = json.load(open(f'{D}/cfg.json'))['title']           # e.g. "Floor of Shadows (Early Take B)"
    base = re.sub(r'\s*\(Early Take.*\)$', '', title)
    L = [l for l in open(f'{D}/lyrics.txt').read().split('\n') if not l.startswith('#')]
    L = [re.sub(r'^@[\d.]+ ', '', l) for l in L if l.strip() != '~']
    L = [(x[:1].upper() + x[1:]) for l in L for x in l.split(" / ")]
    dk = re.sub(r'\n{3,}', '\n\n', '\n'.join(re.sub(r'[.,!?:;]+$', '', l).rstrip() for l in L).strip()) + '\n'
    open(f'{D}/distrokid.txt', 'w').write(dk)
    lines = [l for l in dk.split('\n') if l.strip()]
    hook = ' / '.join(lines[:2])
    tag = '#' + re.sub(r'[^A-Za-z0-9]', '', base)
    open(f'{D}/yt_title.txt', 'w').write(f'{title} by Zachary Patzer - Official Lyric Video\n')
    tags = [base, f'{base} early take', f'{base} Zachary Patzer', 'early take', 'original version', 'how a song grows',
            'Zachary Patzer', 'Zachary Patzer lyric video', 'inspirational song', 'resilience', 'cancer survivor',
            'stage 4 survivor', 'Hodgkin lymphoma survivor', 'life after cancer', 'spiritual resilience', 'lyric video']
    open(f'{D}/yt_tags.txt', 'w').write(', '.join(tags) + '\n')
    open(f'{D}/yt_desc.txt', 'w').write(f"""{title} by Zachary Patzer - Official Lyric Video

"{hook}"

EARLY TAKE: this is where "{base}" started, before it became the version on my channel. I'm sharing the early takes so you can hear how a song grows from the first try to the final one. I'm a stage 4 Hodgkin's survivor who rang the bell three times, and I write from decades of notes about life, hoping something here helps you through what you're facing. You're not alone.

Listen to the full Zachary Patzer playlist on my channel.

LYRICS

{tag} #EarlyTake #ZacharyPatzer #LyricVideo
""")
    print(slug, title, len(dk))
