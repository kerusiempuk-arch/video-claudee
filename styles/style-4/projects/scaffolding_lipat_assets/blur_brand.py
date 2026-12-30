"""Kaburkan label jenama baldi (oren atas hitam) + logo seluar, kesan setiap frame."""
import cv2,numpy as np,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
cv2.setNumThreads(1)
W,H=1080,1920;FPS=30
def frames():
    p=subprocess.Popen("ffmpeg -v error -i raw.mp4 -fps_mode cfr -r 30 -f rawvideo -pix_fmt bgr24 -".split(),stdout=subprocess.PIPE)
    while len(b:=p.stdout.read(W*H*3))==W*H*3: yield np.frombuffer(b,np.uint8).reshape(H,W,3)
def grab(t):
    b=subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-i","raw.mp4","-frames:v","1","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout
    return np.frombuffer(b,np.uint8).reshape(H,W,3)
# templat logo seluar pada 23.0 s : (x,y) ~ Q.jpg -> (890..985, 1548..1615)
g=cv2.cvtColor(grab(23.0),cv2.COLOR_BGR2GRAY)
LX,LY,LW,LH=858,1550,84,72
T=cv2.resize(g[LY:LY+LH,LX:LX+LW],None,fx=.5,fy=.5); cv2.imwrite("tpl.png",g[LY-20:LY+LH+20,LX-20:LX+LW+20])
def det(f):
    out=[]
    s=cv2.resize(f[1150:],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); hsv=cv2.cvtColor(s,cv2.COLOR_BGR2HSV)
    o=cv2.inRange(hsv,(4,120,75),(20,255,255)); o=cv2.morphologyEx(o,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
    dark=(hsv[...,2]<75).astype(np.uint8)
    n,_,st,_=cv2.connectedComponentsWithStats(o)
    for x,y,w,h,a in st[1:]:
        if a<40 or w>130 or h>110 or a<.25*w*h: continue
        # mesti bersebelahan badan baldi hitam (kiri/kanan/bawah)
        X0,X1,Y1=max(0,x-45),min(s.shape[1],x+w+45),min(s.shape[0],y+h+30)
        if dark[y:Y1,X0:X1].mean()<.30: continue
        # rim putih di atas
        up=hsv[max(0,y-34):y,x:x+w]
        if up.size==0 or not ((up[...,2]>105)&(up[...,1]<90)).mean()>.25: continue
        out.append((x*2,y*2+1150,w*2,h*2))
    G=cv2.cvtColor(s,cv2.COLOR_BGR2GRAY); best=(0,)
    for k in (.7,.85,1,1.15,1.35):
        t=cv2.resize(T,None,fx=k,fy=k); r=cv2.matchTemplate(G,t,cv2.TM_CCOEFF_NORMED); _,m,_,l=cv2.minMaxLoc(r)
        if m>best[0]:
            x,y=l; h,w=t.shape
            if np.median(G[max(0,y-6):y+h+6,max(0,x-6):x+w+6])<60: best=(m,x*2,y*2+1150,w*2,h*2)
    return out,best
with ThreadPoolExecutor(4) as ex: D=list(ex.map(det,frames()))
import pickle; pickle.dump(D,open("det.pkl","wb"))
for i in range(0,len(D),15): print(f"{i/30:.1f}",[tuple(map(int,b)) for b in D[i][0]],"L",round(float(D[i][1][0]),2),D[i][1][1:3])
