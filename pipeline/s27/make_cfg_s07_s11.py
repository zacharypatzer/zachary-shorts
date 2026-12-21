"""Writes the S07-S11 configs: word times come straight from the song's timed lyrics. python3 s27/make_cfg_s07_s11.py"""
import json, os, re
P = os.path.dirname(os.path.abspath(__file__)); W_ = '#ffffff'; O = '/home/claude/s27'; PILL = 'STAGE 4 SURVIVOR  ·  4 YEARS CLEAR'
def mk(name, slug, A, B, wav, acc, title, hook, cards, skip, tag_at, **kw):
    ws = [(w['w'], round(w['s'] - A, 2)) for l in json.load(open(f'{P}/../songs/{slug}/lyrics_final.json')) if l.get('words') for w in l['words'] if A - .1 <= w['s'] < B][skip:]
    out = [{'at': 0, 'rows': [{'c': W_ if i < 1 and len(hook) > 1 else acc, 'max': z, 'w': [[s, 0]]} for i, (z, s) in enumerate(hook)]}]; n = 0; norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
    for c in cards:
        rows = []; first = None
        for i, (z, s) in enumerate(c['r']):
            r = []
            for q in s.split():
                w, t = ws[n]; n += 1; assert norm(w)[:3] == norm(q)[:3], (name, w, q); r.append([q, t]); first = t if first is None else first
            rows.append({'c': W_ if i == 0 and len(c['r']) > 1 and not c.get('from') else (W_ if c.get('from') else acc), 'max': z, 'w': r})
        o = {'at': round(max(first - .08, 1.6), 2), 'rows': rows}; o.update({k: v for k, v in c.items() if k != 'r'}); out.append(o)
    json.dump(dict(dur=round(B - A - .02, 2), audio=f'{O}/{wav}.wav', out=f'{O}/raw/{name[:3]}.mp4', accent=acc, tags=[[0, PILL], [tag_at, f'{title}  ·  FULL SONG ON MY CHANNEL']], cards=out, **kw), open(f'{P}/{name}.json', 'w'), indent=1, ensure_ascii=False)
mk('S07_sunrise_texts', 'the_sunrise_kind', 75.9, 90.15, 'sk', '#ffc46b', 'THE SUNRISE KIND', [(96, 'Who checked on you'), (140, 'WHEN IT'), (170, 'GOT BAD?')],
   [dict(r=[(100, 'Your phone'), (170, 'LIT UP:')]), {'r': [(130, '“You need'), (130, 'somethin’'), (150, 'to eat?”')], 'from': 1}, dict(r=[(100, 'Every few days,'), (150, 'THERE IT'), (150, 'WAS AGAIN')]), {'r': [(124, '“Just checkin’ in,'), (124, 'you doin’ okay'), (130, 'my friend?”')], 'from': 1}], 8, 11.6, rise=[[4.7, .42], [10.6, .58]])
mk('S08_floor_elevator', 'floor_of_shadows', 14.75, 29.7, 'fs', '#ffd84a', 'FLOOR OF SHADOWS', [(96, 'What’s waiting'), (150, 'ON THE'), (170, '4TH FLOOR?')],
   [dict(r=[(100, 'But it’s still a'), (150, 'MOUNTAIN'), (170, 'CLIMB')]), dict(r=[(100, 'And a current runs'), (150, 'RIGHT'), (160, 'THROUGH ME')]), dict(r=[(100, 'Every'), (150, 'SINGLE'), (172, 'TIME')])], 5, 12.4, floors=[0, 3.3, 6.6, 9.8], open=11.0, zap=8.2)
mk('S09_paperwork_calendar', 'count_the_arms_you_hold', 36.25, 50.2, 'pw', '#8fe07a', 'LOST IT IN THE PAPERWORK', [(96, 'They circled a date.'), (140, 'WHERE’D I'), (170, 'PUT IT?')],
   [dict(r=[(100, 'A red little circle that'), (150, 'DECIDED'), (170, 'IT ALL')]), dict(r=[(100, 'So I'), (150, 'TOOK IT'), (170, 'DOWN,')]), dict(r=[(100, 'slipped it in'), (140, 'WITH THE'), (170, 'BILLS')]), dict(r=[(100, 'Underneath the'), (160, 'JUNK MAIL,')]), dict(r=[(100, 'it’s'), (150, 'LOST THERE'), (170, 'STILL.')])], 9, 11.7, circle=[3.6, 4.9], down=7.35, mail=[[9.0, 900], [9.6, 1000], [10.5, 880], [11.1, 1010], [11.7, 900]])
mk('S10_people_rebuild_paint', 'things_break_people_rebuild', 79.95, 95.95, 'pr', '#ffc65c', 'PEOPLE REBUILD', [(96, 'Who else eats'), (150, 'SUPPER AT'), (170, 'THE SINK?')],
   [dict(r=[(100, 'For most of'), (170, 'A YEAR'), (170, 'OR TWO')]), dict(r=[(100, 'Then you find ’em'), (150, 'PAINTIN’'), (150, 'EVERY WALL')]), dict(r=[(100, 'A color'), (150, 'THEY GET'), (170, 'TO CHOOSE.')])], 7, 12.4, days=[.6, 8.4], gone=[1.15, 2.75], paint=[9.1, 13.6], two=14.0)
mk('S11_strong_shell', 'only_the_strong_survive', 330.7, 345.1, 'os', '#ff9d7a', 'ONLY THE STRONG SURVIVE', [(96, 'Who knows you’re'), (170, 'NOT REALLY'), (190, 'FINE?')],
   [dict(r=[(100, 'behind a'), (190, 'SMILE')]), dict(r=[(100, 'you’ve'), (150, 'LEARNED'), (170, 'TO WEAR')]), dict(r=[(100, 'Let somebody'), (150, 'SEE THE'), (170, 'CRACKS,')]), dict(r=[(100, 'let somebody'), (150, 'MEET YOU'), (190, 'THERE.')])], 7, 11.6, crack=[[0, 60], [2, 200], [7, 420], [9.2, 620], [10, 1400]], fall=[9.5, 12.2])
