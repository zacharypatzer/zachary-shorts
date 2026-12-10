#!/usr/bin/env python3
"""Put the 93 January cuts on days (12 PM story N, 3 PM quick hook Q, 5:30 PM T), check spacing rules, write q27/days.json."""
import json, datetime
P = '/home/claude/zachary-shorts/pipeline/q27'
cuts = {c['id']: c for c in json.load(open(f'{P}/cuts.json'))}
N = [f'N{i:02d}' for i in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 26, 27, 28, 29, 30] + list(range(12, 26)) + [31]]
T = [f'T{i:02d}' for i in list(range(1, 15)) + [19, 20, 15, 16, 17, 18] + list(range(21, 32))]
T = [f'T{i:02d}' for i in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 19, 20, 15, 16, 17, 18, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31]]
assert len(N) == 31 and len(set(N)) == 31 and len(T) == 31 and len(set(T)) == 31
days = [datetime.date(2027, 1, 1) + datetime.timedelta(d) for d in range(31)]
song = lambda cid: cuts[cid]['slug']
pool = [f'Q{i:02d}' for i in range(1, 32)]
Qs = []
for d in range(31):
    near = {song(x) for x in (N[max(0, d - 2):d + 3] + T[max(0, d - 2):d + 3])}
    pick = next((q for q in pool if song(q) not in near), None) or next(q for q in pool if song(q) not in {song(N[d]), song(T[d])})
    pool.remove(pick); Qs.append(pick)

rows, probs = [], []
for d, day in enumerate(days):
    for slot, cid, hm in (('12 PM', N[d], '12:00'), ('3 PM', Qs[d], '15:00'), ('5:30 PM', T[d], '17:30')):
        rows.append(dict(date=str(day), time=hm, slot=slot, id=cid, slug=song(cid)))
    if len({song(N[d]), song(Qs[d]), song(T[d])}) < 3: probs.append(f'{day}: same song twice in one day')
for name, lst in (('12 PM', N), ('3 PM', Qs), ('5:30 PM', T)):
    for i in range(31):
        for j in range(i + 1, min(31, i + 7)):
            if song(lst[i]) == song(lst[j]): probs.append(f'{name}: {song(lst[i])} on {days[i]} and {days[j]} (<7 days)')
json.dump(rows, open(f'{P}/days.json', 'w'), indent=1)
for r in rows: print(r['date'], f"{r['slot']:7}", r['id'], cuts[r['id']]['title'], '|', ' '.join(cuts[r['id']]['hook']))
print('\nPROBLEMS' if probs else '\nschedule checks passed', *probs, sep='\n')
