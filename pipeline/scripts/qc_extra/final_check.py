#!/usr/bin/env python3
"""Check the FINISHED video file itself, after the last render step.
Usage: final_check.py video.mp4 [--short] [--audio source.mp3]
Checks: video+audio streams present, size/format, audio and video lengths match,
no black stretch or frozen picture mid-video, no dropout (silence) mid-song,
loudness about -14 LUFS, true peak at or under -1 dBTP, file under 30 MiB.
Prints PASS or the list of problems."""
import sys, json, subprocess, re, os

def run(args):
    return subprocess.run(args, capture_output=True, text=True)

def main():
    a = sys.argv[1:]; mp4 = a[0]; short = '--short' in a
    src = a[a.index('--audio') + 1] if '--audio' in a else None
    probs = []
    info = json.loads(run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', mp4]).stdout)
    vs = [s for s in info['streams'] if s['codec_type'] == 'video']
    au = [s for s in info['streams'] if s['codec_type'] == 'audio']
    if not vs: probs.append('no video stream')
    if not au: probs.append('no audio stream')
    dur = float(info['format']['duration'])
    size = os.path.getsize(mp4) / 2 ** 20
    if size >= 30: probs.append(f'file is {size:.1f} MiB (limit 30)')
    if vs:
        w, h = vs[0]['width'], vs[0]['height']
        if (w, h) not in ((1080, 1920), (1920, 1080), (1280, 720)): probs.append(f'odd size {w}x{h}')
        vd = float(vs[0].get('duration', dur))
        ad = float(au[0].get('duration', dur)) if au else vd
        if abs(vd - ad) > 0.5: probs.append(f'video {vd:.1f}s vs audio {ad:.1f}s')
    if short and not 8 <= dur <= 60: probs.append(f'Short is {dur:.1f}s (keep under 60)')
    if src:
        sd = float(run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src]).stdout)
        if dur < sd - 30 and not short: probs.append(f'video {dur:.0f}s is much shorter than the song {sd:.0f}s (cut on purpose?)')
    # black stretches and frozen picture, ignoring the first/last 1 s (fades)
    err = run(['ffmpeg', '-hide_banner', '-nostats', '-i', mp4, '-vf',
               'blackdetect=d=0.7:pix_th=0.06,freezedetect=n=0.001:d=12', '-an', '-f', 'null', '-']).stderr
    for s, e in re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', err):
        if float(s) > 1 and float(e) < dur - 1: probs.append(f'black screen {float(s):.1f}-{float(e):.1f}s')
    for s in re.findall(r'freeze_start: ([\d.]+)', err):
        if 1 < float(s) < dur - 13: probs.append(f'picture frozen 12s+ from {float(s):.1f}s')
    # audio: dropouts, loudness, peak
    err = run(['ffmpeg', '-hide_banner', '-nostats', '-i', mp4, '-vn', '-af',
               'silencedetect=n=-55dB:d=1.5,ebur128=peak=true', '-f', 'null', '-']).stderr
    for s in re.findall(r'silence_start: ([\d.]+)', err):
        if 3 < float(s) < dur - 5: probs.append(f'audio drops out at {float(s):.1f}s')
    tail = err[err.rfind('Summary'):]
    m = re.search(r'I:\s+(-?[\d.]+) LUFS', tail); p = re.search(r'Peak:\s+(-?[\d.]+) dBFS', tail)
    if m and not -15.5 <= float(m.group(1)) <= -13.0: probs.append(f'loudness {m.group(1)} LUFS (want about -14)')
    if p and float(p.group(1)) > -0.9: probs.append(f'true peak {p.group(1)} dBTP (want -1 or lower)')
    print(f"{os.path.basename(mp4)}: {dur:.1f}s, {size:.1f} MiB, "
          f"{m.group(1) if m else '?'} LUFS, peak {p.group(1) if p else '?'}")
    print('PASS' if not probs else 'PROBLEMS:\n  - ' + '\n  - '.join(probs))
    return 1 if probs else 0

if __name__ == '__main__':
    sys.exit(main())
