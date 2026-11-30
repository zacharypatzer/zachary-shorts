#!/usr/bin/env python3
"""Check a lyric video's words + timing against what was actually sung (ASR of vocals and mix).

usage: verify_sung.py SLUG [SLUG ...]
Per line: share of on-screen words heard by ASR inside that line's time window, and the median
timing offset between on-screen word times and the ASR's times for the same words.
Lines under 50% heard are listed as CHECK (often just ASR missing sung words under heavy music).
"""
import sys, json, re, statistics
from difflib import SequenceMatcher

def norm(w):
    w = w.lower().replace("’", "'")
    w = re.sub(r"in'$", "ing", w)
    return re.sub(r"[^a-z0-9]", "", w)

def close(a, b):
    return a == b or (len(a) > 3 and SequenceMatcher(None, a, b).ratio() >= 0.75)

for slug in sys.argv[1:]:
    D = f'/home/claude/songs/{slug}'
    lines = json.load(open(f'{D}/lyrics_final.json'))
    asr = []
    for src in ('voc', 'mix'):
        try:
            asr += [(norm(x['w']), x['s']) for x in json.load(open(f'{D}/words_{src}.json'))]
        except FileNotFoundError:
            pass
    tot = hit = 0; offs = []; bad = []; prev_e = -1; order_err = 0
    for ln in lines:
        ws = [w for w in ln.get('words', []) if norm(w['w'])]
        if not ws:
            continue
        s0, e0 = ws[0]['s'], ws[-1]['e']
        if s0 < prev_e - 0.05:
            order_err += 1
        prev_e = e0
        win = [(w, t) for w, t in asr if s0 - 1.0 <= t <= e0 + 1.0]
        h = 0
        for w in ws:
            n = norm(w['w'])
            m = [t for a, t in win if close(n, a)]
            if m:
                h += 1
                offs.append(min((t - w['s'] for t in m), key=abs))
        tot += len(ws); hit += h
        if h / len(ws) < 0.5:
            bad.append(f"  CHECK {s0:7.2f}  {h}/{len(ws)}  " + ' '.join(w['w'] for w in ws))
    med = statistics.median([abs(o) for o in offs]) if offs else 99
    p90 = sorted(abs(o) for o in offs)[int(len(offs) * 0.9)] if offs else 99
    print(f"{slug}: words heard {hit}/{tot} = {100*hit/max(tot,1):.0f}%  | timing median {med:.2f}s p90 {p90:.2f}s | out-of-order lines {order_err} | low lines {len(bad)}")
    for b in bad:
        print(b)
