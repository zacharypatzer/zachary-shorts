#!/usr/bin/env python3
"""Gentle repair: notch steady whine/hum lines found by scan.py, then set level
toward -14 LUFS with plain gain only (true peak kept at or under -1 dBTP).
Usage: fix.py orig.mp3 scan.json out.mp3"""
import sys, json, subprocess, re

def measure(path, pre=''):
    af = (pre + ',' if pre else '') + 'ebur128=peak=true'
    err = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', af, '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    tail = err[err.rfind('Summary'):]
    I = float(re.search(r'I:\s+(-?[\d.]+) LUFS', tail).group(1))
    tp = float(re.search(r'Peak:\s+(-?[\d.]+) dBFS', tail).group(1))
    return I, tp

def build(scan):
    flt = []; notes = []
    for t in scan['tones']:
        # checked Dec 9: 48 Hz 'hum' = bass hump, 3-4 kHz lines = broad musical content
        if t['kind'] != 'whine' or not 5000 <= t['hz'] <= 16000: continue  # above 16k = MP3 encoder edge
        depth = min(24, round(t['median_db'] + 10))
        q = 60 if t['kind'] == 'whine' else 20
        flt.append(f"equalizer=f={t['hz']}:t=q:w={q}:g=-{depth}")
        notes.append(f"{t['kind']} {t['hz']} Hz -{depth} dB")
    return ','.join(flt), notes

if __name__ == '__main__':
    src, sj, out = sys.argv[1:4]
    scan = json.load(open(sj))
    chain, notes = build(scan)
    I, tp = measure(src, chain)
    gain = round(min(-14.0 - I, -1.4 - tp), 2)  # MP3 encode adds ~0.3 dB overshoot
    if abs(gain) >= 0.1:
        chain = (chain + ',' if chain else '') + f'volume={gain}dB'
        notes.append(f'level {gain:+.1f} dB')
    if not chain:
        print(json.dumps({'changed': False})); sys.exit()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', chain, '-ar', '44100',
                    '-c:a', 'libmp3lame', '-b:a', '320k', '-map_metadata', '0', out], check=True)
    print(json.dumps({'changed': True, 'chain': chain, 'notes': notes}))
