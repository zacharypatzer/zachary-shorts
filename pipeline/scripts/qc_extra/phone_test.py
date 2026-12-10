#!/usr/bin/env python3
"""Phone-speaker test: how the song holds up on a phone speaker.
Phone speakers drop almost everything under ~350 Hz and above ~10 kHz.
Usage: phone_test.py song.(mp3|wav) [songs/<slug>]   (slug folder optional: uses vocals.wav to check the voice isn't buried)
Flags: THIN (too much of the song lives in the bass the phone can't play),
       BURIED (vocals sit well under the music in a section, on the phone)."""
import sys, os, subprocess
import numpy as np
from scipy import signal

def load(p, sr=22050):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(sr), '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32), sr

def phone(x, sr):
    sos = signal.butter(6, [350, 10000], 'bandpass', fs=sr, output='sos')
    return signal.sosfilt(sos, x)

def db(v): return 10 * np.log10(v + 1e-12)

def main(song, folder=None):
    x, sr = load(song)
    full = np.mean(x ** 2); ph = np.mean(phone(x, sr) ** 2)
    kept = db(ph) - db(full)
    print(f"Energy left on a phone speaker: {kept:+.1f} dB")
    # catalog baseline (Dec 10, 2026, 58 songs): typical -3 to -7 dB
    verdict = 'OK'
    if kept < -9: verdict = 'THIN: most of the punch is bass the phone drops; vocals may feel small'
    print('Bass check:', verdict)
    voc = os.path.join(folder, 'vocals.wav') if folder else None
    if voc and os.path.exists(voc):
        v, _ = load(voc); n = min(len(v), len(x)); v = v[:n]; m = x[:n] - v
        pv, pm = phone(v, sr), phone(m, sr)
        win = 5 * sr; bad = []
        for i in range(0, n - win, win):
            ev, em = np.mean(pv[i:i + win] ** 2), np.mean(pm[i:i + win] ** 2)
            if ev < 1e-6: continue  # no singing here
            r = db(ev) - db(em)
            if r < -8: bad.append(i // sr)
        if bad:
            spans = []; s = bad[0]; prev = bad[0]
            for t in bad[1:] + [None]:
                if t is None or t - prev > 5:
                    spans.append(f"{s // 60}:{s % 60:02d}-{(prev + 5) // 60}:{(prev + 5) % 60:02d}")
                    if t is not None: s = t
                if t is not None: prev = t
            print('BURIED vocals on phone at:', ', '.join(spans))
        else:
            print('Vocals: clear over the music on a phone')
    else:
        print('Vocals: not checked (no vocals.wav yet - run pipeline_one.sh first)')

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
