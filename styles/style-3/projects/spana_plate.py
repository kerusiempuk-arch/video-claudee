# Skrip kabur plat untuk video spana (kunci-bingkai + jejak templat). Guna: python3 -I styles/style-3/projects/spana_plate.py work/v1/raw.mp4 work/v1/blur.mp4
"""Blur plate: keyframed centres before ref, template tracking from ref onward.
usage: kf_plate.py raw out"""
import sys, subprocess
import cv2, numpy as np
raw, out = sys.argv[1], sys.argv[2]
KF = [(3.3,80,1580),(3.5,75,1560),(3.75,60,1465),(4.0,50,1470),(4.25,70,1445),(4.6,70,1445),(6.3,70,1560),(6.5,70,1570),
      (6.75,55,1590),(7.0,45,1585),(7.25,40,1580),(7.5,35,1600),(7.75,20,1590),(8.1,10,1590),(8.5,0,1600),(9.5,0,1610),
      (9.75,10,1610),(10.0,25,1605),(10.25,5,1610),(10.5,5,1600),(10.75,15,1595),(11.0,20,1585),(11.25,90,1560),
      (11.5,100,1505),(11.75,125,1490),(12.0,147,1477)]
HIDE = (4.7, 6.2)
BW, BH = 210, 160
REF, X, Y, w, h, TEND = 12.0, 90, 1440, 115, 75, 15.3
W, H = 1080, 1920
rd = subprocess.Popen(["ffmpeg","-v","error","-i",raw,"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
wr = subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",raw,
     "-map","0:v","-map","1:a","-c:v","libx264","-crf","14","-preset","fast","-pix_fmt","yuv420p","-c:a","copy",out],stdin=subprocess.PIPE)
def blur(f, cx, cy, bw=BW, bh=BH):
    px,py=int(max(0,cx-bw/2)),int(max(0,cy-bh/2)); qx,qy=int(min(W,cx+bw/2)),int(min(H,cy+bh/2))
    if qx>px+4 and qy>py+4:
        roi=f[py:qy,px:qx]
        sm=cv2.resize(cv2.resize(roi,(max(1,(qx-px)//14),max(1,(qy-py)//14))),(qx-px,qy-py),interpolation=cv2.INTER_NEAREST)
        f[py:qy,px:qx]=cv2.GaussianBlur(sm,(31,31),0)
i=0; tmpl=None; cx,cy=X,Y
while True:
    b=rd.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    f=np.frombuffer(b,np.uint8).reshape(H,W,3).copy(); t=i/30
    if t >= REF - 1e-6 and tmpl is None:
        tmpl=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)[Y:Y+h,X:X+w]
    if HIDE[0] <= t <= HIDE[1]: pass
    elif KF[0][0] <= t < REF:
        ts=[k[0] for k in KF]; cxk=np.interp(t,ts,[k[1] for k in KF]); cyk=np.interp(t,ts,[k[2] for k in KF])
        blur(f,cxk,cyk)
    elif REF <= t <= TEND:
        G=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY); S=70
        sx0,sy0=max(0,cx-S),max(0,cy-S); sx1,sy1=min(W,cx+w+S),min(H,cy+h+S)
        r=cv2.matchTemplate(G[sy0:sy1,sx0:sx1],tmpl,cv2.TM_CCOEFF_NORMED); _,mv,_,ml=cv2.minMaxLoc(r)
        if mv>0.45: cx,cy=sx0+ml[0],sy0+ml[1]
        blur(f,cx+w/2-20,cy+h/2,BW+40,BH)
    wr.stdin.write(f.tobytes()); i+=1
wr.stdin.close(); wr.wait(); print("->",out)
