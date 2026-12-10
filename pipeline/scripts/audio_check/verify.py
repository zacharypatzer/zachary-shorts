import sys, json, glob, os
sys.path.insert(0, '/home/claude/scripts')
from scan import decode
import numpy as np
from scipy import signal

def spec(p):
    x, sr = decode(p); m = x.mean(1)
    f, P = signal.welch(m, sr, nperseg=8192)
    return f, 10 * np.log10(P + 1e-20), len(m) / sr

b = sys.argv[1]
f, A, da = spec(f'orig/{b}.mp3')
_, B, db = spec(f'fixed/{b}.mp3')
d = B - A
lg = json.load(open(f'log/{b}.json'))
gain = 0.0
for n in lg.get('notes', []):
    if n.startswith('level'): gain = float(n.split()[1])
notch = [int(n.split()[1]) for n in lg.get('notes', []) if n.startswith('whine')]
m = (f > 30) & (f < 16000)
for hz in notch: m &= np.abs(f - hz) > 400
dev = d[m] - gain
out = {'song': b, 'len_diff_s': round(db - da, 3), 'gain': gain,
       'max_dev_outside_notch_db': round(float(np.abs(dev).max()), 2), 'max_dev_hz': round(float(f[m][np.abs(dev).argmax()])), 'dev_below_10k': round(float(np.abs(dev[f[m] < 10000]).max()), 2),
       'notch_cut_db': {hz: round(float(d[np.argmin(abs(f - hz))] - gain), 1) for hz in notch}}
print(json.dumps(out))
