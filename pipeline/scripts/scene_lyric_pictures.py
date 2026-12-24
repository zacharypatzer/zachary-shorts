"""Lyric-picture Short (Dec 24, 2026): his photo opens and closes, one picture per pair of lyric lines between.
Built for Presents to Open, song 213.91-259.81 s. Copy it for a new song: change S (scenes), A0/DUR (cut), HOOK, MC and the lyrics path.
Usage: scene_lyric_pictures.py test  (makes /tmp/sheet.jpg)  |  scene_lyric_pictures.py OUT.mp4"""
import cv2,numpy as np,json,math,subprocess,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
cv2.setNumThreads(2)
import os
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'; R=ROOT+'pipeline/'; U=R+'assets/plates/'
W,H,FPS=1080,1920,30; A0=213.91; DUR=45.9; N=int(DUR*FPS); rng=np.random.default_rng(7)
def load(n): 
    im=cv2.cvtColor(np.array(Image.open(U+n+'.webp').convert('RGB')),cv2.COLOR_RGB2BGR)
    return cv2.resize(im,(1152,2048),interpolation=cv2.INTER_CUBIC) if im.shape[:2]!=(2048,1152) else im
def mask(poly,f=21,hole=None):
    m=np.zeros((2048,1152),np.uint8); cv2.fillPoly(m,[np.array(poly)],255)
    if hole: cv2.fillPoly(m,[np.array(hole)],0)
    return cv2.GaussianBlur(m,(0,0),f/2)
# start, name, zoom from/to, focus from/to (image px), window mask, glow spots(x,y,r,strength), flicker
S=[
 dict(t=0,     im='xmas_santa_portrait',z=(1.0,1.10),c=((576,1024),(576,1040)),big=1),
 dict(t=7.05,  im='xmas_small_tree',z=(1.02,1.16),c=((576,1024),(540,1160)),win=mask([(0,495),(158,495),(158,1030),(0,1035)],14),tw=1),
 dict(t=14.85, im='xmas_presents',z=(1.14,1.02),c=((560,1160),(576,1024)),win=mask([(850,430),(1140,400),(1100,880),(915,850),(905,700),(850,640)],16),tw=1),
 dict(t=21.90, im='xmas_gift_box',z=(1.02,1.18),c=((576,1024),(560,1180)),glow=[(640,1230,300,.42)],motes=1),
 dict(t=29.10, im='xmas_candle',z=(1.02,1.16),c=((576,1024),(520,1190)),win=mask([(300,720),(560,640),(850,520),(1152,410),(1152,1560),(490,1410),(480,1330),(310,1320)],22),glow=[(383,1390,330,.38)],fl=1),
 dict(t=36.30, im='xmas_santa_portrait',z=(1.04,1.42),c=((576,1030),(576,1085)),big=1),
]
E=DUR; XF=.7
for i,s in enumerate(S):
    s['end']=S[i+1]['t'] if i+1<len(S) else E
    s['img']=load(s['im'])
    if s['im']=='xmas_small_tree': s['img']=cv2.LUT(s['img'],np.uint8([255*(v/255)**.84 for v in range(256)]))
    if s.get('tw'):
        g=s['img'].astype(np.int16); w=((g[:,:,2]>190)&(g[:,:,2]-g[:,:,0]>60)).astype(np.uint8)*255
        n,l,st,cen=cv2.connectedComponentsWithStats(cv2.dilate(w,np.ones((9,9))))
        s['bulbs']=[(cen[k][0],cen[k][1],min(60,18+st[k][2]*.9),rng.uniform(0,6.28),rng.uniform(1.2,2.4)) for k in range(1,n) if st[k][4]>60][:60]
def spr(r,col,p=2.2):
    n=int(r*2)|1; y,x=np.mgrid[:n,:n]; d=np.hypot(x-n//2,y-n//2)/(n/2)
    return (np.clip(1-d,0,1)**p)[...,None]*np.array(col,np.float32)
def add(im,sp,x,y,k):
    h,w=sp.shape[:2]; x=int(round(x-w/2)); y=int(round(y-h/2)); a,b=max(0,x),max(0,y); c,d=min(im.shape[1],x+w),min(im.shape[0],y+h)
    if c<=a or d<=b: return
    im[b:d,a:c]=cv2.add(im[b:d,a:c],np.clip(sp[b-y:d-y,a-x:c-x]*k,0,255).astype(np.uint8))
def flakes(n,rmin,rmax,vmin,vmax,W_,H_):
    f=[]
    for _ in range(n):
        u=rng.random(); f.append((rng.random()*W_,rng.random()*H_,rmin+(rmax-rmin)*u**2,vmin+(vmax-vmin)*u,rng.uniform(8,40),rng.uniform(0,6.28),rng.uniform(.3,.9),rng.uniform(.45,1)))
    return f
def snow(im,fl,t,W_,H_,eye=None):
    T=np.zeros_like(im) if eye else im
    for x,y,r,v,a,p,w,k in fl:
        X=(x+a*math.sin(p+w*t)+14*t)%(W_+80)-40; Y=(y+v*t)%(H_+80)-40
        if eye:
            d=((X-eye[0])/eye[2])**2+((Y-eye[1])/eye[3])**2
            if d<1: continue
            k=k*min(1,(d-1)/.8)
        if r<3.2: cv2.circle(T,(int(X*16),int(Y*16)),int(r*16),(int(245*k),int(240*k),int(235*k)),-1,cv2.LINE_AA,4)
        else: 
            q=round(r); C=SPC.setdefault(q,spr(q*2.2,(235,232,228),1.3)); add(im,C,X,Y,k*.62)
    if eye: im[:]=cv2.add(im,T)
SPC={}
near=flakes(85,1.4,9,110,330,W,H); far=flakes(520,1.0,3.1,60,130,1152,2048)
mot=[(rng.uniform(380,860),rng.uniform(0,6),rng.uniform(2.5,5.5),rng.uniform(5,11),rng.uniform(0,6.28)) for _ in range(34)]
MS=spr(12,(90,190,255),1.6); BS={}
ease=lambda u:u*u*(3-2*u)
def scene(s,t):
    a,b=max(0,s['t']-XF/2),min(DUR,s['end']+XF/2); u=(t-a)/(b-a); u=.5*u+.5*ease(u)
    if 'win' in s or 'glow' in s or 'tw' in s: im=s['img'].copy()
    else: im=s['img']
    if 'win' in s:
        L=np.zeros_like(im); snow(L,far,t,1152,2048); m=s['win']
        im=cv2.add(im,cv2.multiply(L,cv2.merge([m]*3),scale=1/255*.8))
    for x,y,r,ph,w in s.get('bulbs',[]):
        q=int(r); add(im,BS.setdefault(q,spr(q,(40,110,200))),x,y,.32+.3*math.sin(ph+w*t))
    for x,y,r,k in s.get('glow',[]):
        if s.get('fl'): k*=1+.22*math.sin(7.1*t)*math.sin(2.3*t)+.12*math.sin(11.3*t+1)
        else: k*=.55+.75*ease(min(1,max(0,u)))+.06*math.sin(2.2*t)
        q=('g',r); add(im,BS.setdefault(q,spr(r,(38,110,215),1.9)),x,y,k)
    if s.get('motes'):
        for x,p,d,r,ph in mot:
            v=((t+p)%d)/d; add(im,MS,x+30*math.sin(ph+t*.8),1215-520*v,math.sin(math.pi*v)*.9*r/11)
    z=s['z'][0]+(s['z'][1]-s['z'][0])*u; k=W/1152*z
    cx=s['c'][0][0]+(s['c'][1][0]-s['c'][0][0])*u; cy=s['c'][0][1]+(s['c'][1][1]-s['c'][0][1])*u
    tx=min(0,max(W-1152*k,W/2-cx*k)); ty=min(0,max(H-2048*k,H/2-cy*k))
    o=cv2.warpAffine(im,np.float32([[k,0,tx],[0,k,ty]]),(W,H),flags=cv2.INTER_LINEAR if k<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if s.get('big'): snow(o,near,t,W,H,(576*k+tx,1130*k+ty,290*k,150*k))
    return o
# text
def F(n,s,v=None):
    f=ImageFont.truetype(R+n,s)
    if v: f.set_variation_by_axes([v])
    return f
LF=F('fonts/Lora-Variable.ttf',82,700); HF=F('fonts/Lora-Variable.ttf',66,600); HB=F('fonts/gfonts/ofl/dmserifdisplay/DMSerifDisplay-Italic.ttf',138); MB=F('fonts/gfonts/ofl/dmserifdisplay/DMSerifDisplay-Italic.ttf',126)
WH=(255,250,240,255);DM=(255,250,240,135);GO=(255,205,96,255); TH=560;TY=130
def layer(items):  # (x,y,text,font,color)
    im=Image.new('RGBA',(W,TH),(0,0,0,0)); sh=Image.new('L',(W,TH),0); d=ImageDraw.Draw(im); q=ImageDraw.Draw(sh)
    for x,y,tx,f,c in items: d.text((x,y),tx,font=f,fill=c); q.text((x,y+4),tx,font=f,fill=255,stroke_width=5)
    sa=np.minimum(1,np.array(sh.filter(ImageFilter.GaussianBlur(13)),np.float32)/255*1.25)*.85
    a=np.array(im,np.float32); al=a[...,3]/255; rgb=a[...,2::-1]*al[...,None]
    return rgb,(1-(al+(1-al)*sa))[...,None]
def center(rows):
    it=[]; 
    for y,tx,f,c in rows: it.append(((W-f.getlength(tx))/2,y,tx,f,c))
    return it
HOOK=layer(center([(40,'Even someone like me can find',HF,WH),(115,'a reason',HB,GO),(250,'to smile.',HB,GO)]))
MC=layer(center([(130,'Merry Christmas',MB,GO)]))
lines=[]
for l in json.load(open(R+'songs/presents_to_open/lyrics_final.json')):
    w=l.get('words')
    if w and 217<w[0]['s']<255: lines.append([(x['w'],x['s']-A0,x['e']-A0) for x in w])
assert len(lines)==11,len(lines)
def split(ws):
    best=None
    for k in range(1,len(ws)):
        a=LF.getlength(' '.join(w[0] for w in ws[:k]));b=LF.getlength(' '.join(w[0] for w in ws[k:])); m=max(a,b)
        if best is None or m<best[0]: best=(m,k)
    assert best[0]<W-110,(best,ws); return best[1]
LS=[]
for ws in lines:
    k=split(ws); st=[]
    for act in range(-1,len(ws)):
        it=[]; i=0
        for r,row in enumerate((ws[:k],ws[k:])):
            x=(W-LF.getlength(' '.join(w[0] for w in row)))/2
            for w in row:
                it.append((x,125+r*112,w[0],LF,GO if i==act else WH if i<act else DM)); x+=LF.getlength(w[0]+' '); i+=1
        st.append(layer(it))
    LS.append(st)
def put(f,L,a):
    if a<=0: return
    rgb,inv=L; roi=f[TY:TY+TH].astype(np.float32); f[TY:TY+TH]=np.clip(roi*(1-a+a*inv)+rgb*a,0,255).astype(np.uint8)
fade=lambda t,a,b,i=.2,o=.2:min(1,max(0,(t-a)/i))*min(1,max(0,(b-t)/o))
def frame(n):
    t=n/FPS; f=None
    for i,s in enumerate(S):
        a=s['t']-XF/2 if i else -1; b=s['end']+XF/2
        if a<=t<b:
            g=scene(s,t); 
            f=g if f is None else cv2.addWeighted(f,1-ease((t-a)/XF),g,ease((t-a)/XF),0)
    if t<3.75: put(f,HOOK,min(1,(3.75-t)/.2))
    for j,ws in enumerate(lines):
        a=ws[0][1]-.12; b=lines[j+1][0][1]-.12 if j+1<len(lines) else 44.35
        if j+1<len(lines): b=min(b,ws[-1][2]+1)
        if a<=t<b:
            act=max([-1]+[i for i,w in enumerate(ws) if t>=w[1]-.03]); put(f,LS[j][act+1],fade(t,a,b,.12,.08))
    if t>=44.35: put(f,MC,min(1,(t-44.35)/.2))
    return f
if __name__=='__main__':
    if sys.argv[1]=='test':
        ts=[0,2,5.5,10,13.5,17,20,24,28,31,35,36.3,39,43,45.5]
        cv2.imwrite('/tmp/sheet.jpg',np.vstack([np.hstack([cv2.resize(frame(int(x*FPS)),(400,711),interpolation=cv2.INTER_AREA) for x in ts[r:r+5]]) for r in (0,5,10)]),[1,88])
    else:
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-ss',str(A0),'-t',str(DUR),'-i',ROOT+'full/Presents_to_Open_Lyric_Video.mp4','-map','0:v','-map','1:a','-af',f'volume=-1.1dB,afade=t=in:d=0.02,afade=t=out:st={DUR-.75}:d=0.7','-c:v','libx264','-preset','medium','-crf','19','-maxrate','14M','-bufsize','24M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
        for n in range(N): p.stdin.write(cv2.cvtColor(frame(n),cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close(); assert p.wait()==0
