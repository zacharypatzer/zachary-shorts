#!/usr/bin/env python3
"""What Suno actually sang vs the lyrics (checklist I, automatic).
Uses the ASR words from pipeline_one.sh (words_voc.json + words_mix.json).
Usage: sung_check.py songs/<slug>   -> prints lines that look changed, dropped or slurred, with times.
ASR misses words on its own, so a flagged line is a "listen here", not proof."""
import sys, json, re, difflib, os

ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()

def num(n):
    n = int(n)
    if n < 20: return [ONES[n]]
    if n < 100: return [TENS[n // 10]] + ([ONES[n % 10]] if n % 10 else [])
    if n < 1000: return [ONES[n // 100], 'hundred'] + (num(n % 100) if n % 100 else [])
    return [str(n)]

def norm(text):
    out = []
    for w in re.findall(r"[A-Za-z0-9']+", text.lower().replace('-', ' ')):
        w = w.strip("'")
        if not w: continue
        if w.isdigit(): out += num(w); continue
        if w.endswith("in'") or (w.endswith('in') and len(w) > 4): w = w.rstrip("'")
        if w.endswith('ing'): w = w[:-1]  # singing ~ singin
        out.append(w)
    return out

def load_lines(d):
    lines = []
    for raw in open(os.path.join(d, 'lyrics.txt')):
        s = raw.strip()
        if not s or s.startswith('#') or s.startswith('~') or s.startswith('['): continue
        s = re.sub(r'@[\d.]+', '', s).strip()
        lines.append(s)
    return lines

def line_times(d, n):
    try:
        al = [b for b in json.load(open(os.path.join(d, 'aligned.json'))) if 'words' in b]
        return [(b['words'][0]['s'] if b['words'] else None) for b in al][:n]
    except Exception:
        return [None] * n

def main(d):
    lines = load_lines(d)
    lw = [norm(l) for l in lines]
    flat = [(i, w) for i, ws in enumerate(lw) for w in ws]
    best = None
    for src in ('words_voc.json', 'words_mix.json'):
        p = os.path.join(d, src)
        if not os.path.exists(p): continue
        asr = [w for x in json.load(open(p)) for w in norm(x['w'])]
        sm = difflib.SequenceMatcher(None, [w for _, w in flat], asr, autojunk=False)
        hit = [0] * len(lines)
        for a, b, size in sm.get_matching_blocks():
            for k in range(a, a + size): hit[flat[k][0]] += 1
        score = sum(hit)
        if best is None or score > best[0]: best = (score, hit, src)
    if best is None:
        print('No ASR words found - run pipeline_one.sh first'); return 1
    _, hit, src = best
    times = line_times(d, len(lines))
    flagged = []
    for i, l in enumerate(lines):
        n = len(lw[i])
        if n == 0: continue
        r = hit[i] / n
        if r < 0.5 and n >= 3:
            t = times[i] if i < len(times) else None
            ts = f"{int(t // 60)}:{int(t % 60):02d}" if t is not None else '?:??'
            flagged.append((ts, round(r * 100), l))
    total = sum(len(x) for x in lw)
    print(f"Matched {sum(hit)}/{total} words ({round(100 * sum(hit) / max(total, 1))}%) using {src}")
    if flagged:
        print('LISTEN AT (line may be changed, dropped or slurred):')
        seen = {}
        for ts, r, l in flagged: seen.setdefault(l, []).append(ts)
        for l, tss in seen.items(): print(f"  {', '.join(tss)}  {l}")
    else:
        print('No suspect lines.')
    return 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
