#!/usr/bin/env python3
"""Run BEFORE building a new Short, so nothing gets repeated. Exit 1 = stop and change something.
  new_short_check.py --song SLUG --start S --end E --hook "..." --idea "..."      (a song)
  new_short_check.py --book 1 --chapter 5 --hook "..." --idea "..."                (a book)
  new_short_check.py --audit      every Short in s27/LEDGER.tsv still has its script, config, video and cover, and none overlap"""
import sys, re, os, json, glob
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); a = sys.argv[1:]; g = lambda k, d=None: a[a.index(k) + 1] if k in a else d
L = [dict(zip(h, r)) for h, *rs in [[l.rstrip('\n').split('\t') for l in open(P + '/s27/LEDGER.tsv')]] for r in rs if len(r) > 1]
STOP = set('a an the and or but of to in on at is are was were be been i you he she it my me your his her that this with for so what who when how do did if not no'.split())
tok = lambda s: {w for w in re.sub(r"[^a-z0-9 ]", '', s.lower().replace('’', "'").replace("'", '')).split() if w not in STOP}
def like(x, y): x, y = tok(x), tok(y); return len(x & y) / max(1, min(len(x), len(y))) if min(len(x), len(y)) > 1 else float(x == y and bool(x))
span = lambda r: tuple(float(v) for v in r['section'].split('-')) if '-' in r['section'] else None
bad, warn = [], []
if '--audit' in a:
    for r in L:
        for f in (P + '/' + r['config'], P + '/scripts/' + r['script'].split()[-1], P + '/../shorts/s27/' + r['video'], P + '/../shorts/s27/' + r['video'][:-4] + '_cover.jpg'):
            if not os.path.exists(f): bad.append(f"{r['id']}: missing {os.path.relpath(f, P)}")
    for i, r in enumerate(L):
        for q in L[i + 1:]:
            if r['source'] == q['source'] and (r['section'] == q['section'] or (span(r) and span(q) and min(span(r)[1], span(q)[1]) - max(span(r)[0], span(q)[0]) > 2)): bad.append(f"{r['id']} and {q['id']} use the same part of {r['source']}")
            if r['goes_out'] == q['goes_out'] and r['goes_out'][:2] == '20': bad.append(f"{r['id']} and {q['id']} are both set for {r['goes_out']}")
    print(len(L), 'Shorts in the ledger')
else:
    song, book, hook, idea = g('--song'), g('--book'), g('--hook', ''), g('--idea', ''); src = song or f'book{book}'
    if not hook or not idea: bad.append('give both --hook and --idea')
    if song:
        s, e = float(g('--start')), float(g('--end'))
        if not os.path.exists(f'{P}/songs/{song}/lyrics_final.json'): bad.append(f'no timed lyrics for {song} (see CATALOG.md)')
        if song in open(P + '/DO_NOT_SHARE.md').read() or song in ('raise_one_for_jim', 'd_light_the_way', 'thatd_be_easy', 'd_cancer_fighter', 'we_die_v2'): bad.append(f'{song} is on the do-not-share / never-post list')
        if e - s > 20: bad.append(f'{e - s:.1f}s is too long (aim 12-16 s, 20 at most)')
        for r in L:
            if r['source'] == song and span(r) and min(e, span(r)[1]) - max(s, span(r)[0]) > 2: bad.append(f"that part of {song} is already in {r['id']} ({r['section']})")
    else:
        for r in L:
            if r['source'] == src and r['section'] == 'ch' + str(g('--chapter')): warn.append(f"Book {book} chapter {g('--chapter')} already used in {r['id']}: use a different moment and different lines")
    for r in L:
        if like(hook, r['hook']) >= .6: bad.append(f"hook is too close to {r['id']}: {r['hook']}")
        v = like(idea, r['picture_idea'])
        if v >= .5: bad.append(f"picture idea is too close to {r['id']}: {r['picture_idea']}")
        elif v >= .34: warn.append(f"picture idea is a bit like {r['id']}: {r['picture_idea']}")
    for f in glob.glob(P + '/q*/cfg/*.json') + glob.glob(P + '/q27/books/BK*.json'):
        try: c = json.load(open(f)); old = ' '.join(c['hook']) if 'hook' in c else ' '.join(c['beats'][0])
        except Exception: continue
        if like(hook, old) >= .8: warn.append(f'hook is like an old Short ({os.path.basename(f)}): {old}')
for w in dict.fromkeys(warn): print('CHECK:', w)
for b in dict.fromkeys(bad): print('STOP:', b)
print('NOT OK' if bad else 'OK'); sys.exit(1 if bad else 0)
