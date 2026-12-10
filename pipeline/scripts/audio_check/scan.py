#!/usr/bin/env python3
"""Scan a song for whine/hum, static/crackle, clipping and loudness.
Usage: scan.py in.mp3 [out.json]"""
import sys, json, subprocess, re
import numpy as np
from scipy import signal

def decode(path, sr=44100):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2), sr

def loudness(path):
    err = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    tail = err[err.rfind('Summary'):]
    I = float(re.search(r'I:\s+(-?[\d.]+) LUFS', tail).group(1))
    LRA = float(re.search(r'LRA:\s+(-?[\d.]+) LU', tail).group(1))
    tp = re.search(r'Peak:\s+(-?[\d.inf]+) dBFS', tail).group(1)
    return I, LRA, float(tp)

def fmt(t):
    return f"{int(t//60)}:{int(t%60):02d}"

def spans(mask, times, min_len, gap=2.0):
    out = []; start = None; last = None
    for on, t in zip(mask, times):
        if on:
            if start is None: start = t
            last = t
        elif start is not None and t - last > gap:
            if last - start >= min_len: out.append((start, last))
            start = None
    if start is not None and last - start >= min_len: out.append((start, last))
    return out

def scan(path):
    x, sr = decode(path)
    mono = x.mean(1)
    dur = len(mono) / sr
    res = {'file': path, 'duration': round(dur, 1)}
    I, LRA, tp = loudness(path)
    res.update(lufs=I, lra=LRA, true_peak=tp)
    # clipping: runs of >=3 samples at >= 0.999 full scale
    a = np.abs(x).max(1) >= 0.999
    d = np.diff(np.r_[0, a.astype(int), 0]); st = np.where(d == 1)[0]; en = np.where(d == -1)[0]
    res['clip_runs'] = int(((en - st) >= 3).sum())

    # spectrogram
    n = 8192; hop = 4096
    f, t, Z = signal.stft(mono, sr, nperseg=n, noverlap=n - hop, window='hann', boundary=None)
    P = 20 * np.log10(np.abs(Z) + 1e-9)
    # smooth across frequency (median over ~ 300 Hz)
    from scipy.ndimage import median_filter
    S = median_filter(P, size=(31, 1), mode='nearest')  # ~160 Hz neighbourhood
    ex = P - S
    frame_rms = 20 * np.log10(np.sqrt((np.abs(Z) ** 2).mean(0)) + 1e-9)
    loud = frame_rms > np.percentile(frame_rms, 5) - 1  # skip silence

    tones = []
    # whine: fixed narrow line 3-18 kHz (above 18.5k is just the MP3 cutoff edge)
    # hum: fixed line 40-140 Hz that never moves (bass notes move)
    for lo, hi, kind, fth, mth in [(3000, 18000, 'whine', 0.25, 3.0), (40, 140, 'hum', 0.6, 6.0)]:
        idx = np.where((f >= lo) & (f <= hi))[0]
        pers = ((ex[idx] > 6) & loud).mean(1)
        med = np.array([np.median(ex[i][loud]) for i in idx])
        for j in np.argsort(pers)[::-1][:8]:
            if pers[j] < fth: break
            if med[j] < mth: continue
            b = idx[j]
            if any(abs(f[b] - tt['hz']) < 40 for tt in tones): continue
            strong = (ex[b] > 10) & loud
            sp = spans(strong, t, 3.0)
            tones.append({'kind': kind, 'hz': round(float(f[b])), 'fraction': round(float(pers[j]), 2),
                          'median_db': round(float(med[j]), 1), 'strong_frac': round(float(strong.mean()), 2),
                          'where': [f"{fmt(s)}-{fmt(e)}" for s, e in sp][:8]})
    res['tones'] = tones

    # static/hiss: high band (8-16k) level in quietest musical frames vs song median, plus flatness
    hb = (f >= 8000) & (f <= 16000)
    hf = 10 * np.log10((np.abs(Z[hb]) ** 2).mean(0) + 1e-12)
    flat = np.exp(np.log(np.abs(Z[hb]) + 1e-9).mean(0)) / (np.abs(Z[hb]).mean(0) + 1e-9)
    # frames where overall level is low but HF noise is flat & present
    quiet = loud & (frame_rms < np.percentile(frame_rms[loud], 20))
    res['quiet_hf_flatness'] = round(float(np.median(flat[quiet])) if quiet.any() else 0, 2)
    res['quiet_hf_rel_db'] = round(float(np.median(hf[quiet] - frame_rms[quiet])) if quiet.any() else 0, 1)
    # crackle: clicks = isolated spikes in high-passed signal
    b, a2 = signal.butter(4, 6000 / (sr / 2), 'high')
    hp = signal.filtfilt(b, a2, mono)
    win = int(0.05 * sr)
    env = np.sqrt(signal.convolve(hp ** 2, np.ones(win) / win, mode='same'))
    spikes = np.abs(hp) > 8 * (env + 1e-6)
    sidx = np.where(spikes)[0]
    if len(sidx):
        groups = np.split(sidx, np.where(np.diff(sidx) > sr * 0.02)[0] + 1)
        ctimes = [g[0] / sr for g in groups]
    else:
        ctimes = []
    res['clicks'] = len(ctimes)
    cs = spans(np.histogram(ctimes, bins=np.arange(0, dur + 1, 1))[0] >= 3, np.arange(0, dur, 1), 2.0, gap=1.5) if ctimes else []
    res['crackle_where'] = [f"{fmt(s)}-{fmt(e)}" for s, e in cs][:6]

    # tonal balance: harsh (2-5k) and mud (200-400) vs 50-10k average
    spec = (np.abs(Z[:, loud]) ** 2).mean(1)
    def band(lo, hi): m = (f >= lo) & (f < hi); return 10 * np.log10(spec[m].mean() + 1e-12)
    res['harsh_db'] = round(band(2000, 5000) - band(500, 2000), 1)
    res['mud_db'] = round(band(200, 400) - band(500, 2000), 1)
    # stereo correlation
    res['stereo_corr'] = round(float(np.corrcoef(x[:, 0], x[:, 1])[0, 1]), 2)
    return res

if __name__ == '__main__':
    r = scan(sys.argv[1])
    s = json.dumps(r, indent=1, default=float)
    if len(sys.argv) > 2: open(sys.argv[2], 'w').write(s)
    print(s)
