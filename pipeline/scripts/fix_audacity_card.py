import numpy as np, cv2, sys
from PIL import Image, ImageFilter
P='/home/claude/zachary-shorts/pipeline'
W,H=1280,720
old=cv2.imread(f'{P}/out/site/The_Audacity_Thumbnail.jpg').astype(np.float32)
cov=cv2.imread(f'{P}/out/The_Audacity_Cover.jpg')
strip=cov[470:1080]                      # table scene, no title text
sm=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
# background like thumbs.py
bg=cv2.GaussianBlur(cv2.resize(strip,(W,H),interpolation=cv2.INTER_LANCZOS4).astype(np.float32),(0,0),2.2)*0.78
# face panel: calm, dark, blurred scene behind him (like the other cards), feathered matte
C=1668
sc=cv2.resize(strip,(C,C)); sc=cv2.GaussianBlur(sc,(0,0),18).astype(np.float32)*0.42
face=cv2.imread(f'{P}/assets/face_src.jpg'); mt=cv2.imread(f'{P}/assets/face_matte.png',0)
fs=int(sys.argv[1]) if len(sys.argv)>1 else 1150; f=cv2.resize(face,(fs,fs),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
m=cv2.GaussianBlur(cv2.resize(mt,(fs,fs),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)/255,(0,0),2.5)[...,None]
x0f=(C-fs)//2
# head top sits just under the top edge, like the other cards (face may run off the bottom)
top=int(sys.argv[2]) if len(sys.argv)>2 else 8      # px from top of the 720 card
y0f=min(C-fs, int(C*0.275+top*(C-C*0.275)/H) - int(0.044*fs))
fy1=min(fs, C-y0f); fx0=max(0,-x0f); fx1=fs-fx0; X0=max(0,x0f)
sc[y0f:y0f+fy1,X0:X0+fx1-fx0]=sc[y0f:y0f+fy1,X0:X0+fx1-fx0]*(1-m[:fy1,fx0:fx1])+f[:fy1,fx0:fx1]*m[:fy1,fx0:fx1]
crop=sc[int(C*0.275):C,int(C*0.14):int(C*0.86)]
pw=int(crop.shape[1]*H/crop.shape[0]); fp=cv2.resize(crop,(pw,H),interpolation=cv2.INTER_AREA)
img=bg.copy(); x0=W-pw+30; x1=min(W,x0+pw)
a=(sm(np.arange(pw,dtype=np.float32)/230.0)[None,:,None]*np.ones((H,1,1),np.float32))[:,:x1-x0]
img[:,x0:x1]=img[:,x0:x1]*(1-a)+fp[:,:x1-x0]*a
img*= (1-0.62*sm((780-xx)/640))[...,None]
img*= (1-0.38*sm(((xx-W/2)/(W*0.72))**2+((yy-H/2)/(H*0.78))**2))[...,None]
# keep the existing title side, blend into the new face side
t=sm((xx-600)/140.0)[...,None]
out=old*(1-t)+img*t
out=np.clip(out,0,255).astype(np.uint8)
cv2.imwrite(sys.argv[3] if len(sys.argv)>3 else '/tmp/aud_full.jpg',out,[cv2.IMWRITE_JPEG_QUALITY,92])
print(x0,pw)
