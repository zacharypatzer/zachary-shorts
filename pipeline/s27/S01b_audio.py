import numpy as np,scipy.io.wavfile as wf,scipy.signal as ss,subprocess
subprocess.run('ffmpeg -v error -y -i /home/claude/zachary-shorts/shorts/R2_take_a_number.mp4 -ar 48000 -ac 2 r2s.wav',shell=True,check=True)
sr,x=wf.read('r2s.wav');x=x.astype(np.float64)/32768;off=91.9
m=x.mean(1);h=240
def env(a,b):
    s=m[int((a-off)*sr):int((b-off)*sr)]
    S=np.abs(ss.stft(s,sr,nperseg=1024,noverlap=1024-h)[2]);return np.maximum(np.diff(np.log1p(50*S),axis=1),0)[:, :].sum(0)
best=[]
for lag in np.arange(6.2,6.75,.005):
    a=env(99,110.5);b=env(99+lag,110.5+lag);n=min(len(a),len(b));best.append((np.corrcoef(a[:n],b[:n])[0,1],round(lag,3)))
best.sort(reverse=True);print(best[:6]);lag=best[0][1]
A,CUT,B=98.80,104.875,117.95+.0
i=lambda t:int(round((t-off)*sr))
n=int(.012*sr);w=np.linspace(0,1,n)[:,None]
p1=x[i(A):i(CUT)+n].copy();p2=x[i(CUT+lag):i(B)].copy()
j=p1[-n:]*np.cos(w*np.pi/2)+p2[:n]*np.sin(w*np.pi/2)
y=np.vstack([p1[:-n],j,p2[n:]])
for f0,q in((12800,60),(15000,60)):
    bb,aa=ss.iirnotch(f0,q,sr);y=ss.filtfilt(bb,aa,y,axis=0)
fi=int(.01*sr);fo=int(.12*sr);y[:fi]*=np.linspace(0,1,fi)[:,None];y[-fo:]*=np.linspace(1,0,fo)[:,None]
wf.write('v2.wav',sr,(np.clip(y,-1,1)*32767).astype(np.int16));print('dur',len(y)/sr,'lag',lag,'shift2',A+lag)
