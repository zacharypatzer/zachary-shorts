#!/usr/bin/env python3
"""One uncut stretch of a song for a story Short: story_audio.py song.mp3 START END out.wav [notch Hz ...]  (no joins, ever)"""
import numpy as np,scipy.io.wavfile as wf,scipy.signal as ss,subprocess,sys,os
src,A,E,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]; F=[float(v) for v in sys.argv[5:]] or [12801.]
t=out+'.tmp.wav'; subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-t',str(E+1),'-ar','48000','-ac','2',t],check=True)
sr,x=wf.read(t);os.remove(t);x=x.astype(float)/32768;y=x[int(A*sr):int(E*sr)].copy()
for f0 in F: b,a=ss.iirnotch(f0,60,sr);y=ss.filtfilt(b,a,y,axis=0)
fi=int(.02*sr);fo=int(.35*sr);y[:fi]*=np.linspace(0,1,fi)[:,None];y[-fo:]*=np.linspace(1,0,fo)[:,None]
wf.write(out,sr,(np.clip(y,-1,1)*32767).astype(np.int16))
db=lambda z:int(round(20*np.log10(z.std()+1e-6))) if len(z) else None
print(out,'dur',round(len(y)/sr,2),'first 0.25s steps',[db(y[int(i*.25*sr):int((i+1)*.25*sr)]) for i in range(8)],'| 0.5 s before start',db(x[int((A-.5)*sr):int(A*sr)]))
