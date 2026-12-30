# Kabur nama "ColourLite" (baldi cat di latar) untuk mop_putar.py – kotak kunci + optical flow. Guna: .venv-style1/bin/python -I <fail ini> raw30.mp4 raw_blur.mp4 semak.jpg
import cv2,numpy as np,subprocess,sys
RAW,OUT,CHK=sys.argv[1:4];W,H,F=1080,1920,30
G=[ # kumpulan kotak kunci (masa ASAL: x,y,w,h) pada nama jenama
 {12.45:(990,-40,90,60),12.6:(980,-10,100,60),12.8:(980,20,100,80),13.0:(990,45,90,80),13.3:(990,95,90,70),13.6:(990,120,90,75)},
 {14.7:(990,130,90,75),15.0:(1000,195,80,75),15.2:(955,240,125,115),15.4:(915,370,190,100),15.5:(870,415,220,130),15.8:(735,915,200,95),16.2:(690,1042,158,80),16.6:(712,1138,150,70),17.0:(725,1238,150,70),17.1:(725,1258,150,70)},
 {18.03:(890,850,175,80),18.1:(895,820,175,72),18.3:(925,758,170,66),18.5:(930,735,150,80),18.7:(960,700,120,80)},
 {20.6:(1000,500,90,120),20.8:(990,590,100,80),21.2:(865,640,205,82),21.6:(820,668,215,72),22.0:(805,680,200,70),22.2:(792,755,190,70),22.4:(792,790,190,70)},
 {24.4:(905,1452,180,80),25.6:(905,1490,215,95),26.4:(915,1605,205,100),26.7:(930,1660,150,90)},
 {32.7:(1000,1580,110,110),33.2:(1000,1565,110,105),35.7:(990,1560,120,115),36.7:(980,1545,130,115),38.2:(1035,1535,60,80),38.5:(1035,1535,60,80)}]
def frames():
    p=subprocess.Popen(["ffmpeg","-v","error","-i",RAW,"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
    while len(b:=p.stdout.read(W*H*3))==W*H*3: yield np.frombuffer(b,np.uint8).reshape(H,W,3)
rng=[(round(min(g)*F),round(max(g)*F)) for g in G]
gray={i:cv2.cvtColor(f,cv2.COLOR_BGR2GRAY) for i,f in enumerate(frames()) if any(a<=i<=b for a,b in rng)}
def step(A,B,b):
    x,y,w,h=b;m=np.zeros_like(A);m[int(max(0,y-130)):int(max(0,y+h+130)),int(max(0,x-40)):int(x+w+40)]=255
    p=cv2.goodFeaturesToTrack(A,200,.01,7,mask=m)
    if p is None:return b
    q,s,_=cv2.calcOpticalFlowPyrLK(A,B,p,None,winSize=(41,41),maxLevel=4);s=s.ravel()==1
    if s.sum()<8:return b
    M,_=cv2.estimateAffinePartial2D(p[s],q[s],ransacReprojThreshold=3)
    if M is None:return b
    k=np.hypot(M[0,0],M[1,0])
    if not .9<k<1.1:return b
    c=M@np.array([x+w/2,y+h/2,1]);w*=k;h*=k
    return (c[0]-w/2,c[1]-h/2,w,h)
pos={}
for g in G:
    ks=sorted(g)
    for ta,tb in zip(ks,ks[1:]):
        a,b=round(ta*F),round(tb*F);f={a:g[ta]};r={b:g[tb]}
        for i in range(a,b):f[i+1]=step(gray[i],gray[i+1],f[i])
        for i in range(b,a,-1):r[i-1]=step(gray[i],gray[i-1],r[i])
        print(ta,tb,"ralat akhir",np.round(np.subtract(f[b],g[tb])).astype(int))
        for i in range(a,b+1):
            t=(i-a)/(b-a);pos[i]=np.array(f[i])*(1-t)+np.array(r[i])*t
q=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(F),"-i","-","-i",RAW,"-map","0:v","-map","1:a","-c:v","libx264","-crf","14","-preset","veryfast","-g","15","-pix_fmt","yuv420p","-c:a","copy",OUT],stdin=subprocess.PIPE)
tiles=[]
for i,f in enumerate(frames()):
    if i in pos:
        f=f.copy();x,y,w,h=pos[i];p=14
        x0,y0,x1,y1=[int(v) for v in(max(0,x-p-40),max(0,y-p-40),min(W,x+w+p+40),min(H,y+h+p+40))]
        if x1-x0>10 and y1-y0>10:
            r=f[y0:y1,x0:x1];M=np.zeros(r.shape[:2],np.float32)
            cv2.rectangle(M,(int(x-p/2-x0),int(y-p/2-y0)),(int(x+w+p/2-x0),int(y+h+p/2-y0)),1,-1)
            M=cv2.GaussianBlur(M,(0,0),6)[...,None]
            f[y0:y1,x0:x1]=(cv2.GaussianBlur(r,(0,0),16)*M+r*(1-M)).astype(np.uint8)
        if i%3==0:
            cx,cy=int(min(max(x+w/2,200),W-200)),int(min(max(y+h/2,150),H-150))
            t=cv2.resize(f[cy-150:cy+150,cx-200:cx+200],(200,150));cv2.putText(t,f"{i/F:.1f}",(3,22),0,.7,(0,0,255),2);tiles.append(t)
    q.stdin.write(f.tobytes())
q.stdin.close();q.wait()
while len(tiles)%12:tiles.append(np.zeros((150,200,3),np.uint8))
cv2.imwrite(CHK,np.vstack([np.hstack(tiles[k:k+12]) for k in range(0,len(tiles),12)]))
