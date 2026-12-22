"""Cards for S12-S17 from the timed lyrics (word times = song time minus the start of the cut)."""
import json, os
P = os.path.dirname(os.path.abspath(__file__)); R = '/home/claude/s27/'
def cfg(name, song, a, b, wav, acc, title, tag_at, hook, hold, groups, **k):
    ws = [w for l in json.load(open(f'{P}/../songs/{song}/lyrics_final.json')) if l.get('words') for w in l['words'] if a - .1 <= w['s'] < b]; i = 0
    cards = [{'at': 0, 'rows': [{'c': c, 'max': m, 'w': [[t, 0]]} for t, c, m in hook]}]
    for rows in groups:                    # rows: [text, colour, max size]; words are matched to the sung ones in order
        out, first = [], None
        for t, c, m in rows:
            r = []
            for w in t.split():
                s = round(max(0, ws[i]['s'] - a), 2); assert ''.join(ch for ch in w.lower() if ch.isalnum()) == ''.join(ch for ch in ws[i]['w'].lower() if ch.isalnum()), (w, ws[i]); i += 1; first = s if first is None else first; w.startswith('~') or r.append([w.upper() if m > 120 else w, max(s, .01)])     # ~word = sung in the background, not shown
            r and out.append({'c': c, 'max': m, 'w': r})
        if first >= hold: cards.append({'at': round(first - .08, 2), 'rows': out})
    c = {'dur': round(b - a, 2), 'audio': R + wav, 'out': R + f'raw/{name[:3]}ph.mp4', 'accent': acc, 'tags': [[0, 'STAGE 4 SURVIVOR  ·  4 YEARS CLEAR'], [tag_at, title + '  ·  FULL SONG ON MY CHANNEL']], 'cards': cards, **k}
    json.dump(c, open(f'{P}/{name}.json', 'w'), indent=1, ensure_ascii=False); print(name, c['dur'], [(q['at'], ' / '.join(' '.join(w[0] for w in r['w']) for r in q['rows'])) for q in cards])
W, Y, B, G, O, T = '#ffffff', '#ffd27a', '#8fd0ff', '#ffc46b', '#ff9d6b', '#7fe6d8'
cfg('S12_cape_photo', 'nobody_wore_a_cape', 47.2, 62.7, 'nc.wav', Y, 'NOBODY WORE A CAPE', 11.8, [('My heroes', W, 100), ('WORE', Y, 170), ('SNEAKERS.', Y, 180)], 2.4,
    [[('They came in scrubs and sneakers', W, 100)], [('With', W, 100), ('coffee', Y, 170), ('and tired eyes', W, 124)], [('They didn’t', W, 100), ('save the', Y, 150), ('world', Y, 180)], [('They just bought me', W, 96), ('one more', Y, 170), ('day', Y, 190)], [('I never', W, 100), ('fought', Y, 170), ('alone', Y, 180)], [('Nobody', W, 150), ('wore a', W, 124), ('cape', Y, 200)]], lights=[.35, 1.3, 2.5, 5.2], dawn=[7.2, 11.5], walkers=[[2.6, 1], [6.2, -1]])
cfg('S13_lantern_photo', 'light_one_let_it_go', 165.45, 181.55, 'lo.wav', G, 'LIGHT ONE, LET IT GO', 11.4, [('Keep your eyes on', W, 100), ('THAT ONE', G, 170), ('LIGHT.', G, 190)], 1.9,
    [[('Then one night I’m at the window', W, 90)], [('And I see', W, 100), ('a little', G, 150), ('glow', G, 190)], [('Coming back', G, 150), ('across the', W, 100), ('rooftops', G, 160)], [('From a', W, 100), ('stranger', G, 160), ('I don’t know', W, 124)], [('Then another,', W, 118), ('then a', W, 100), ('hundred', G, 180)], [('Till the whole sky', W, 104), ('caught the', G, 150), ('flame', G, 190)], [('Every light', G, 150), ('I ever', W, 100), ('sent you', G, 160)], [('You were', W, 100), ('sending', G, 160), ('back again', G, 150)]], more=[7.7, 8.7], sky=[9.4, 11.6])
cfg('S14_tailgate_photo', 'tough_on_me', 158.62, 172.42, 'tm.wav', O, 'TOUGH ON ME', 9.9, [('I thought my dad', W, 100), ('WAS MAD', O, 170), ('AT ME.', O, 180)], 3.0,
    [[('Now I know that look you had', W, 90)], [('When I’d', W, 100), ('back out', O, 160), ('of the drive', W, 124)], [('It wasn’t', W, 100), ('anger', O, 190), ('in your eyes', W, 124)], [('It was fear', O, 150), ('I wouldn’t make it', W, 104), ('home alive', O, 160)]], porch=.6, brake=[3.3, 6.6], dawn=[7.0, 12.6])
cfg('S15_fish_photo', 'no_complaints', 101.74, 115.14, 'co.wav', T, 'NO COMPLAINTS', 10.4, [('Stuck in bed?', W, 100), ('MEET MY', T, 170), ('CAREGIVERS.', T, 180)], 2.9,
    [[('Yeah, some days I’m stuck in bed,', W, 90)], [('staring at', W, 100), ('my 29-gallon', T, 150), ('tank', T, 190)], [('Them fish', T, 150), ('don’t know', W, 124), ('I’m hurting,', T, 150)], [('and I guess', W, 100), ('I got them', T, 150), ('to thank', T, 170)]], gather=[7.0, 9.4])
cfg('S16_phone_photo', 'two_percent', 69.3, 84.1, 'tp.wav', '#ff8a7a', 'TWO PERCENT', 10.8, [('What percent are you', W, 96), ('RUNNING ON', '#ff8a7a', 160), ('RIGHT NOW?', '#ff8a7a', 160)], 1.7,
    [[('Nobody sees the screen', W, 90)], [('when it’s sittin’', W, 104), ('near', '#ff8a7a', 170), ('empty', '#ff8a7a', 180)], [('But my phone', W, 104), ('still lights up', '#9be7a8', 150), ('a few times a week', W, 96)], [('Somebody', '#9be7a8', 150), ('checkin’ in,', '#9be7a8', 150)], [('just to', W, 100), ('hear me', '#9be7a8', 160), ('speak', '#9be7a8', 180)]], dim=[2.0, 3.6], call=5.45, answer=10.0, up=12.6)
cfg('S17_drawer_photo', 'put_it_together', 161.52, 176.3, 'pt.wav', Y, 'PUT IT TOGETHER', 11.3, [('What are you', W, 100), ('LEAVING IN', Y, 160), ('A DRAWER?', Y, 170)], 1.9,
    [[('Now a stranger writes from somewhere far away', W, 80)], [('Says a line', W, 104), ('got ’em through', Y, 150), ('the night', Y, 160), ('and into day', W, 110)], [('Words I almost left', W, 100), ('in an old phone', Y, 140), ('in a drawer', Y, 150)], [('Turned out that was', W, 96), ('what somebody', Y, 140), ('waited for', Y, 160)]], open=[-.3, 1.5], msg=3.6, wake=7.3, rise=11.3)
