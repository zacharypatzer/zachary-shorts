import numpy as np, cv2
r=np.random.default_rng(31); N=2048; n=lambda sx,sy,a: cv2.GaussianBlur(r.normal(0,1,(N,N)).astype(np.float32),(0,0),sigmaX=sx,sigmaY=sy,borderType=cv2.BORDER_REFLECT_101)*a
def u(a): return (a-a.mean())/a.std()
X,Y=np.meshgrid(np.arange(N,dtype=np.float32),np.arange(N,dtype=np.float32))
warp=u(n(140,60,1))*26+u(n(300,22,1))*9
base=u(cv2.remap(u(n(500,7,1)),X,(Y+warp)%N,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)); ring=.5+.5*np.sin((Y+warp*2.6)/17+base*1.3); fine=u(cv2.remap(u(n(70,1.0,1)),X,(Y+warp)%N,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)); pore=np.clip(u(cv2.remap(u(n(16,.8,1)),X,(Y+warp)%N,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP))-1.5,0,2)
v=.50+.075*base+.13*(ring-.5)+.045*fine-.16*pore; pl=np.floor(Y/512); v+=np.array([.03,-.05,.045,-.015])[pl.astype(int)%4]; seam=np.minimum(Y%512,512-Y%512); v*=1-.75*np.exp(-(seam/2.2)**2)
v=np.clip(v,.03,1)
c=np.stack([v**1.35*.62,v**1.75*.42,v**2.2*.27],-1).clip(.004,.9)   # linear RGB, warm oak
rough=.22+.05*u(n(30,30,1))+.12*np.clip(u(n(3,60,1))*0+pore,0,1)
np.concatenate([c,rough[...,None].clip(.08,.6)],-1).astype(np.float32).tofile('wood.bin')
