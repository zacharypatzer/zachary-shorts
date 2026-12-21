import cv2,sys,numpy as np
c=cv2.VideoCapture(sys.argv[1]);p=None;d=[]
while 1:
    k,f=c.read()
    if not k:break
    g=cv2.resize(f[1250:],(270,168)).astype(float)
    if p is not None:d.append(abs(g-p).mean())
    p=g
d=np.array(d);print(sys.argv[1],'typical',d.mean().round(2),'biggest:',[(round((i+1)/30,2),d[i].round(1)) for i in d.argsort()[::-1][:5]])
