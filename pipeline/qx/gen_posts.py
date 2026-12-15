#!/usr/bin/env python3
"""Build the Metricool payloads for the January 2027 Shorts (q27/days.json + cuts.json) -> q27/posts.json."""
import json, re
P = '/home/claude/zachary-shorts/pipeline/qx'
RAW = 'https://raw.githubusercontent.com/zacharypatzer/zachary-shorts/main/shorts/qx/'
cuts = {c['id']: c for c in json.load(open(f'{P}/cuts.json'))}
days = json.load(open(f'{P}/days.json'))
KEEP_CAPS = {'I', "I'm", "I'd", 'God', 'Dad', 'Mama', 'Stage', "Hodgkin's", 'EVIL', 'LIVE', 'A.M.', 'A.M.?', 'Lord'}


def natural(l1, big):
    """small line + BIG LINE -> one sentence in normal case."""
    words = []
    for w in big.split():
        core = re.sub(r'^[\W]+|[\W]+$', '', w)
        if core.upper() in ('I', "I'M", "I'D", 'A.M', 'A.M.', '2%', '2'): words.append(w.replace("I'M", "I'm").replace("I'D", "I'd").replace('A.M.', 'a.m.'))
        else: words.append(w.lower())
    big2 = ' '.join(words)
    if l1.rstrip().endswith(('.', '?', ':', '!')) or l1.rstrip().endswith('"'):
        big2 = re.sub(r'^(["\']?)([a-z])', lambda m: m.group(1) + m.group(2).upper(), big2)
    s = f'{l1} {big2}'.replace(' evil ', ' EVIL ')
    if s[-1] not in '.?!"': s += '.'
    s = s.replace('" Too much.', '" too much.')
    return s


def payoff_text(pay):
    a, b = pay
    b2 = b.lower()
    b2 = b2[0].upper() + b2[1:]
    b2 = b2.replace("i'm", "I'm").replace('"fine."', '"fine."')
    if not a.rstrip().endswith(('.', '?', '!')):
        return f'{a} {b.lower()}'.replace(' "i miss you"?', ' "I miss you"?').replace(" who's \"fine.\"", ' who\'s "fine."')
    return f'{a} {b2}'


def tag(title):
    return ''.join(w[:1].upper() + w[1:] for w in re.sub(r"[^A-Za-z0-9 ]", '', title.replace("'", '')).split())


out = []
for r in days:
    c = cuts[r['id']]
    name = f"QX_{c['id']}_{c['slug']}"
    hook = natural(*c['hook'])
    pay = payoff_text(c['payoff'])
    text = (f"{hook} {pay}\n\n{c['title']} by Zachary Patzer. Full song on my channel.\n\n"
            f"#fyp #Shorts #CancerSurvivor #Stage4Survivor #{tag(c['title'])}")
    info = {
        'autoPublish': True, 'draft': False, 'descendants': [], 'firstCommentText': '', 'hasNotReadNotes': False, 'shortener': False,
        'smartLinkData': {'ids': []}, 'media': [RAW + name + '.mp4'], 'mediaAltText': [], 'videoThumbnailUrl': RAW + name + '_cover.jpg',
        'providers': [{'network': 'youtube'}, {'network': 'tiktok'}, {'network': 'instagram'}, {'network': 'threads'}],
        'publicationDate': {'dateTime': f"{r['date']}T{r['time']}:00", 'timezone': 'America/Los_Angeles'},
        'text': text,
        'instagramData': {'type': 'REEL', 'showReelOnFeed': True, 'isAiGenerated': True},
        'youtubeData': {'title': (hook[:88] + ' #Shorts'), 'type': 'short', 'privacy': 'public',
                        'tags': [c['title'], f"{c['title']} Zachary Patzer", 'Zachary Patzer', 'cancer survivor', 'stage 4 survivor',
                                 'Hodgkin lymphoma survivor', 'life after cancer', 'inspirational music', 'shorts'],
                        'category': 'MUSIC', 'madeForKids': False, 'isAiGeneratedContent': True},
        'tiktokData': {'privacyOption': 'PUBLIC_TO_EVERYONE', 'title': hook[:150], 'photoCoverIndex': 0, 'isAigc': True},
        'threadsData': {},
    }
    out.append({'date': f"{r['date']}T{r['time']}:00-08:00", 'slot': r['slot'], 'id': c['id'], 'file': name + '.mp4', 'hook': hook, 'info': info})
json.dump(out, open(f'{P}/posts.json', 'w'), indent=1)
for o in out: print(o['date'][:16], o['id'], '|', o['info']['text'].split('\n')[0])
