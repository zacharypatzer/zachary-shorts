"""Edit lyrics_final.json: replace/shift lines. usage in python: see calls below."""
import json
def W(words, times, end):
    out=[]
    for i,(w,s) in enumerate(zip(words,times)):
        e = times[i+1] if i+1 < len(times) else end
        out.append({'w': w, 's': round(s,2), 'e': round(e,2)})
    return {'words': out}
def line_text(x): return ' '.join(w['w'] for w in x['words']) if 'words' in x else None
def shift(x, start):
    d = start - x['words'][0]['s']
    for w in x['words']: w['s'] = round(w['s']+d,2); w['e'] = round(w['e']+d,2)
