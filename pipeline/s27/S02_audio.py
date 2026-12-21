"""Remember Me When I'm Gone, '12 more seconds' Short. ONE uncut stretch of the song (28.98-44.86): no joins.
rm.mp3 = the Drive MP3 (id in CATALOG.md). Only a whine notch and fades at the two ends."""
import numpy as np,scipy.io.wavfile as wf,scipy.signal as ss,subprocess
subprocess.run('ffmpeg -v error -y -t 60 -i rm.mp3 -ar 48000 -ac 2 rms.wav',shell=True,check=True)
sr,x=wf.read('rms.wav');x=x.astype(float)/32768;A,E=28.98,44.86;y=x[int(A*sr):int(E*sr)].copy()
for f0 in(12801,11999): b,a=ss.iirnotch(f0,60,sr);y=ss.filtfilt(b,a,y,axis=0)
fi=int(.02*sr);fo=int(.5*sr);y[:fi]*=np.linspace(0,1,fi)[:,None];y[-fo:]*=(np.linspace(1,0,fo)**1.5)[:,None]
wf.write('rm.wav',sr,(np.clip(y,-1,1)*32767).astype(np.int16));print('dur',len(y)/sr)
print([int(round(20*np.log10(y[int(i*.5*sr):int((i+1)*.5*sr)].std()+1e-6))) for i in range(int(len(y)/sr*2))])
