"""Remember Me When I'm Gone, '12 more seconds' Short. Joins 26.86-35.x ("...peace / I didn't leave you early / I just
finished up my race") to 201.2-207 ("And hear me say I love you / And I'm proud of who you are")."""
import numpy as np,scipy.io.wavfile as wf,scipy.signal as ss,subprocess,sys
subprocess.run('ffmpeg -v error -y -t 215 -i rm.mp3 -ar 48000 -ac 2 rms.wav',shell=True,check=True)
sr,x=wf.read('rms.wav');x=x.astype(float)/32768;m=x.mean(1)
def db(a,b): return round(20*np.log10(np.sqrt((x[int(a*sr):int(b*sr)]**2).mean())+1e-6),1)
def chroma(a,b):
    s=m[int(a*sr):int(b*sr)];S=np.abs(np.fft.rfft(s*np.hanning(len(s))));f=np.fft.rfftfreq(len(s),1/sr);c=np.zeros(12)
    k=(f>100)&(f<1500);np.add.at(c,np.round(12*np.log2(f[k]/440)).astype(int)%12,S[k]**2);return (c/c.max()).round(2)
if '--look' in sys.argv:
    print('A..G#');print('verse ',chroma(22,45));print('bridge',chroma(192,215));print('35.0  ',chroma(35,36));print('200.4 ',chroma(199.6,201.2));print('36-37',chroma(36,37));print('201.5',chroma(201.4,202.4))
    print('v',[(round(t,2),db(t,t+.1)) for t in np.arange(34.6,36.3,.1)]);print('b',[(round(t,2),db(t,t+.1)) for t in np.arange(200,201.7,.1)])
    print('end',[(round(t,2),db(t,t+.1)) for t in np.arange(206,208.2,.1)]);print('start',[(round(t,2),db(t,t+.05)) for t in np.arange(26.6,27.1,.05)])
    print('lv',db(29,35),db(201.3,206.5)); sys.exit()
A,C1,SH,E=26.84,35.78,201.46-35.96,207.05        # SH: song time jump, so "And" lands on the same beat
n=int(.18*sr);i=lambda t:int(round(t*sr));g=10**((db(29,35)-db(201.3,206.5))/20*.6)
p1=x[i(A):i(C1)+n//2].copy();p2=x[i(C1+SH)-n//2:i(E)].copy()*g
w=np.linspace(0,np.pi/2,n)[:,None];y=np.vstack([p1[:-n],p1[-n:]*np.cos(w)+p2[:n]*np.sin(w),p2[n:]])
for f0 in(12801,11999): b,a=ss.iirnotch(f0,60,sr);y=ss.filtfilt(b,a,y,axis=0)
fi=int(.03*sr);fo=int(.45*sr);y[:fi]*=np.linspace(0,1,fi)[:,None];y[-fo:]*=np.linspace(1,0,fo)[:,None]
wf.write('rm.wav',sr,(np.clip(y,-1,1)*32767).astype(np.int16));print('dur',len(y)/sr,'gain',g,'shift1',A,'shift2',A+SH)
