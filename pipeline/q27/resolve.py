#!/usr/bin/env python3
"""Find each planned cut in the timed lyrics, check the quality rules that can be checked by code, write q27/cuts.json."""
import json, os, sys, re
sys.path.insert(0, os.path.dirname(__file__))
from plan import N, T, Q, PAYOFF, LEN

P = '/home/claude/zachary-shorts/pipeline'
R = '/home/claude/zachary-shorts'
jobs = {}
for l in open(f'{P}/shorts/round2/jobs.txt'):
    if l.strip():
        s, a, b, f, acc, h1, h2 = l.rstrip('\n').split('\t')
        jobs[(s, f[:2])] = (float(a), float(b), f, acc)

FULL = {  # slug -> (title for files/captions, full video, cover, accent)
 'two_percent': ('Two Percent', 'Two_Percent', '#ff5a3c'),
 'the_sunrise_kind': ('The Sunrise Kind', 'The_Sunrise_Kind', '#ffb347'),
 'count_the_arms_you_hold': ('Lost It in the Paperwork', 'Lost_It_in_the_Paperwork', '#ff4d4d'),
 'things_break_people_rebuild': ('People Rebuild', 'People_Rebuild', '#ffd23f'),
 'just_a_nod': ('Just a Nod', 'Just_a_Nod', '#4fc3ff'),
 'pray_for_somebody_else': ('Pray for Somebody Else', 'Pray_for_Somebody_Else', '#ffcf6b'),
 'who_you_stay_for': ('Who You Stay For', 'Who_You_Stay_For', '#ff9f6b'),
 'if_we_can_we_do': ('If We Can, We Do', 'If_We_Can_We_Do', '#7ee081'),
 'im_good_for_it': ('Good for It', 'Good_for_It', '#ffb84d'),
 'put_it_together': ('Put It Together', 'Put_It_Together', '#ff7a3d'),
 'givin_time_more_life': ('Giving Time More Life', 'Giving_Time_More_Life', '#ff5fa2'),
 'tough_on_me': ('Tough On Me', 'Tough_On_Me', '#ffb347'),
 'say_it_like_a_kid_would': ('Say It Like a Kid Would', 'Say_It_Like_a_Kid_Would', '#7fd4ff'),
 'i_see_you': ('I See You', 'I_See_You', '#8fa8ff'),
 'how_you_come_back': ('How You Come Back', 'How_You_Come_Back', '#ffcc33'),
 'hold_it_lightly': ('Hold It Lightly, Love It Hard', 'Hold_It_Lightly_Love_It_Hard', '#ff8fb1'),
 'thats_up': ("That's Up", 'Thats_Up', '#ffd23f'),
 'accidental_motivation': ('Accidental Motivation', 'Accidental_Motivation', '#58d6ff'),
 'rearrange': ('Rearrange', 'Rearrange', '#c38bff'),
 'nobody_watches_a_draw': ('Nobody Watches a Draw', 'Nobody_Watches_a_Draw', '#ff4d4d'),
 'plot_twist': ('Plot Twist', 'Plot_Twist', '#ffc94d'),
 'im_fine': ("I'm Fine", 'Im_Fine', '#7fd4ff'),
 'what_im_livin': ("What I'm Livin'", 'What_Im_Livin', '#ffb347'),
 'say_thank_you_for_me': ('Say Thank You For Me', 'Say_Thank_You_For_Me', '#ffd23f'),
 'glad_youre_here': ("Glad You're Here", 'Glad_Youre_Here', '#ffb347'),
}
EXTRA_AUDIO = {'say_it_like_a_kid_would': f'{R}/shorts/say_it_like_a_kid_would_full.mp4', 'say_thank_you_for_me': f'{R}/shorts/say_thank_you_for_me_full.mp4',
               'glad_youre_here': f'{R}/shorts/glad_youre_here_full_lyric_video.mp4',
               **{s: f'/home/claude/q27/audio/{s}.m4a' for s in ['i_see_you', 'how_you_come_back', 'hold_it_lightly', 'thats_up', 'accidental_motivation', 'im_fine', 'what_im_livin']}}
OLD_TITLE = {l.split('\t')[1]: l.rstrip('\n').split('\t')[3] for l in open(f'{P}/songs/list.tsv')}


def norm(s):
    return re.sub(r"[^a-z0-9 ]", '', s.lower().replace('’', "'"))


def find(lines, text, after=-1):
    n = 1
    if '@' in text:
        text, n = text.split('@'); n = int(n)
    k = 0
    for i, (t0, t1, s) in enumerate(lines):
        if i > after and norm(s).startswith(norm(text)):
            k += 1
            if k == n: return i
    raise SystemExit(f'not found: {text!r}')


def nwords(s):
    return len([w for w in re.split(r'\s+', s.strip()) if re.search(r'[A-Za-z0-9]', w)])


cuts, bad = [], []
for slot, lst in (('N', N), ('T', T), ('Q', Q)):
    for cid, slug, src, st, en, l1, big, pk in lst:
        L = [x for x in json.load(open(f'{P}/songs/{slug}/lyrics_final.json')) if 'words' in x]
        lines = [(x['words'][0]['s'], x['words'][-1]['e'], ' '.join(w['w'] for w in x['words'])) for x in L]
        if src == 'full':
            title, fb, acc = FULL[slug]
            audio, base = f'{R}/full/{fb}_Lyric_Video.mp4', 0.0
            if slug in EXTRA_AUDIO: audio = EXTRA_AUDIO[slug]
            cover = f'{P}/out/{fb}_Cover.png' if os.path.exists(f'{P}/out/{fb}_Cover.png') else f'{P}/out/{fb}_Cover.jpg'
            if slug == 'rearrange': cover = f'{P}/out/rearrange_cover.png'
            win = lines
        else:
            a, b, f, acc = jobs[(slug, src)]
            title = OLD_TITLE[slug]
            audio, base = f'{R}/shorts/{f}', a
            cover = f'{P}/songs/we_die_before_we_quit/cover_full.jpg' if slug == 'we_die_before_we_quit' else f'{P}/qh/covers4x/{slug}.png'
            win = [x for x in lines if x[0] >= a + 0.3 and x[1] <= b - 0.6]
        i = find(win, st); j = find(win, en, after=i - 1)
        s0, s1 = win[i][0] - 0.15, win[j][1] + 0.25
        if src != 'full':
            s0 = max(s0, jobs[(slug, src)][0] + 0.05); s1 = min(s1, jobs[(slug, src)][1] - 0.05)
        dur = round(s1 - s0, 2)
        lo, hi = LEN[slot]
        hook = f'{l1} {big}'
        pay = PAYOFF[pk] if isinstance(pk, str) else pk
        probs = []
        if not lo <= dur <= hi: probs.append(f'len {dur}s not in {lo}-{hi}')
        if nwords(hook) > 8: probs.append(f'hook {nwords(hook)} words')
        if nwords(big) > 5: probs.append(f'BIG {nwords(big)} words')
        if not os.path.exists(audio): probs.append('no audio ' + audio)
        if not os.path.exists(cover) and 'covers4x' not in cover: probs.append('no cover ' + cover)
        if probs: bad.append((cid, slug, probs))
        cuts.append(dict(id=cid, slot=slot, slug=slug, title=title, src=src, s0=round(s0, 3), s1=round(s1, 3), dur=dur,
                         audio=audio, audio_off=round(s0 - base, 3), cover=cover, accent=acc, hook=[l1, big], payoff=pay,
                         first=win[i][2], last=win[j][2]))
        print(f"{cid} {dur:5.1f}s {title[:22]:22} | {hook:45} | {win[i][2][:40]} ... {win[j][2][:30]}")
json.dump(cuts, open(f'{P}/q27/cuts.json', 'w'), indent=1)
print('\nPROBLEMS:' if bad else '\nall checks passed', len(cuts))
for b in bad: print(b)
