"""Take a Number, 'one question' Short. ONE uncut stretch of the song (98.80-117.93), taken from shorts/R2_take_a_number.mp4
(which starts at 91.9 s of the song). Only a whine notch and fades at the two ends."""
import numpy as np,scipy.io.wavfile as wf,scipy.signal as ss,subprocess
subprocess.run('ffmpeg -v error -y -i /home/claude/zachary-shorts/shorts/R2_take_a_number.mp4 -ar 48000 -ac 2 r2s.wav',shell=True,check=True)
sr,x=wf.read('r2s.wav');x=x.astype(float)/32768;A,E=98.80-91.9,117.93-91.9;y=x[int(A*sr):int(E*sr)].copy()
for f0 in(12800,15000): b,a=ss.iirnotch(f0,60,sr);y=ss.filtfilt(b,a,y,axis=0)
fi=int(.02*sr);fo=int(.3*sr);y[:fi]*=np.linspace(0,1,fi)[:,None];y[-fo:]*=np.linspace(1,0,fo)[:,None]
wf.write('v2.wav',sr,(np.clip(y,-1,1)*32767).astype(np.int16));print('dur',len(y)/sr,[int(round(20*np.log10(y[int(i*.25*sr):int((i+1)*.25*sr)].std()+1e-6))) for i in range(6)])
