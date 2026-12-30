import cv2,numpy as np,subprocess,sys
W,H=1080,1920; RAW,OUT=sys.argv[1:3]
RX,RY=700,(780,1520)
def frames():
    p=subprocess.Popen(["ffmpeg","-v","error","-i",RAW,"-fps_mode","cfr","-r","30","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
    while len(b:=p.stdout.read(W*H*3))==W*H*3: yield np.frombuffer(b,np.uint8).reshape(H,W,3)
OK=[]
K=cv2.getStructuringElement(cv2.MORPH_RECT,(15,15))
def bh(f):
    g=cv2.GaussianBlur(cv2.cvtColor(f[RY[0]:RY[1],:RX],cv2.COLOR_BGR2GRAY),(0,0),1.2)
    b=cv2.morphologyEx(g,cv2.MORPH_BLACKHAT,K).astype(np.float32)
    g2=cv2.cvtColor(f[RY[0]:RY[1],:RX],cv2.COLOR_BGR2GRAY).astype(np.float32)
    k=(76,30); m=cv2.blur(g2,k); sd=np.sqrt(np.maximum(cv2.blur(g2*g2,k)-m*m,0))
    sat=cv2.blur(cv2.cvtColor(f[RY[0]:RY[1],:RX],cv2.COLOR_BGR2LAB).astype(np.float32),k)
    ok=(m<112)&(sd<13)&(abs(sat[...,1]-128)<7)&(sat[...,2]-128>-3)   # pintu peti: gelap, rata, neutral (bukan baju kelabu-ungu)
    OK.append(ok)
    return np.minimum(b,25)*(g<150)
B=[bh(f) for f in frames()]
t0=B[900]; bx,by=125,1155-RY[0]   # ELBA @30.0: x 125-192, y 1155-1177
T=[cv2.resize(t0[by:by+24,bx:bx+70],None,fx=s,fy=s) for s in (.75,.88,1,1.15,1.3)]
cand=[]
for b,ok in zip(B,OK):
    m=None
    for t in T:
        r=cv2.matchTemplate(b,t,cv2.TM_CCOEFF_NORMED); h,w=t.shape
        z=np.full(b.shape,-1,np.float32); z[h//2:h//2+r.shape[0],w//2:w//2+r.shape[1]]=r
        m=z if m is None else np.maximum(m,z)
    m=np.where(ok,m,np.maximum(m-.6,-.9)); c=[]
    for _ in range(12):
        _,v,_,l=cv2.minMaxLoc(m); c.append((l[0],l[1],v)); cv2.circle(m,l,14,-1,-1)
    cand.append(np.array(c,float))
cost=1-cand[0][:,2]; back=[]
for a,b in zip(cand,cand[1:]):
    d=np.hypot(a[:,None,0]-b[None,:,0],a[:,None,1]-b[None,:,1])
    m=cost[:,None]+np.minimum(d/40,3)**1.3; j=m.argmin(0); back.append(j); cost=m.min(0)+1-b[:,2]
k=cost.argmin(); path=[k]
for j in back[::-1]: k=j[k]; path.append(k)
path=path[::-1]; P=np.array([cand[i][k] for i,k in enumerate(path)])
np.save("work/new1/logo.npy",P); print("skor min/median",P[:,2].min(),np.median(P[:,2]),"lompat maks",np.abs(np.diff(P[:,:2],axis=0)).max())
low=P[:,2]<.35; print("rendah @",[round(i/30,2) for i in np.where(low)[0]][:60],low.sum())
q=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",RAW,"-map","0:v","-map","1:a?","-c:v","libx264","-crf","13","-preset","veryfast","-pix_fmt","yuv420p","-c:a","copy",OUT],stdin=subprocess.PIPE)
tl=[]
for i,f in enumerate(frames()):
    f=f.copy(); x,y=int(P[i,0]),int(P[i,1]+RY[0]); w,h=62,26
    x0,x1,y0,y1=max(0,x-w),x+w,y-h,y+h
    o=f[y-60:y+60,max(0,x-110):x+110].copy() if i%8==0 else None
    r=f[y0:y1,x0:x1].astype(np.float32); hh,ww=r.shape[:2]
    # isi: median rendah per lajur dari jalur atas/bawah kotak (pintu peti licin) – tangan/tepi peti kekal di luar topeng
    big=cv2.GaussianBlur(cv2.morphologyEx(f[y0-20:y1+20,max(0,x0-20):x1+20],cv2.MORPH_CLOSE,np.ones((17,17))),(0,0),4)
    b=big[20:20+hh,x0-max(0,x0-20):][:,:ww].astype(np.float32)
    M=np.zeros((2*h,2*w),np.float32); M[9:-9,9:-9]=1; M=cv2.GaussianBlur(M,(0,0),4)[:,2*w-ww:,None]
    dark=(r.mean(2,keepdims=True)<150); M=M*dark
    f[y0:y1,x0:x1]=(b*M+r*(1-M)).astype(np.uint8)
    if o is not None:
        n=f[y-60:y+60,max(0,x-110):x+110]
        t=np.zeros((120,440,3),np.uint8); t[:,:o.shape[1]]=o; t[:,220:220+n.shape[1]]=n
        t=np.clip(t*1.6+15,0,255).astype(np.uint8); tl.append(cv2.putText(t,f"{i/30:.2f}",(3,16),0,.5,(0,0,255),1))
    q.stdin.write(f.tobytes())
q.stdin.close();q.wait()
while len(tl)%7: tl.append(tl[0]*0)
R=[np.hstack(tl[k:k+7]) for k in range(0,len(tl),7)]
cv2.imwrite("work/new1/lc.jpg",cv2.resize(np.vstack(R),None,fx=.65,fy=.65))
