import cv2,numpy as np,subprocess,sys
RAW,OUT,CHK=sys.argv[1:4];W,H=1080,1920
R0=25.5;BOX=(-160,1650,430,1890)
BG=[(0,330,560,1400),(0,1400,420,1900),(760,380,920,560)]
def frames():
    p=subprocess.Popen(["ffmpeg","-v","error","-i",RAW,"-fps_mode","cfr","-r","30","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
    while len(b:=p.stdout.read(W*H*3))==W*H*3: yield np.frombuffer(b,np.uint8).reshape(H,W,3)
cl=cv2.createCLAHE(3,(8,8));sift=cv2.SIFT_create(2500,contrastThreshold=.02)
def bag(f):
    h=cv2.cvtColor(cv2.resize(f,(270,480)),cv2.COLOR_BGR2HSV)
    m=cv2.inRange(h,(3,55,55),(17,255,255));m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9)))
    n,l,s,_=cv2.connectedComponentsWithStats(m);o=np.zeros_like(m)
    for k in range(1,n):
        if s[k,4]>1500:o[l==k]=255
    return cv2.dilate(o,np.ones((5,5)))
def feat(f):
    g=cl.apply(cv2.cvtColor(cv2.resize(f,(540,960)),cv2.COLOR_BGR2GRAY))
    m=cv2.resize(255-bag(f),(540,960));return sift.detectAndCompute(g,m)
F=[];
for i,f in enumerate(frames()):F.append(feat(f) if i%2==0 else None)
N=len(F);bf=cv2.BFMatcher()
def reg(a,pts,des):
    k,d=a
    if d is None:return None
    M=[m for m,n in bf.knnMatch(d,des,k=2) if m.distance<.75*n.distance]
    if len(M)<8:return None
    A,inl=cv2.estimateAffinePartial2D(np.float32([pts[m.trainIdx] for m in M]),np.float32([k[m.queryIdx].pt for m in M]),ransacReprojThreshold=5)
    if A is None:return None
    s=np.hypot(A[0,0],A[1,0]);n=int(inl.sum())
    return (A,n) if n>=10 and .6<s<1.6 else None
inb=lambda p:any(x0/2<=p[0]<=x1/2 and y0/2<=p[1]<=y1/2 for x0,y0,x1,y1 in BG)
r=int(R0*30)//2*2
k,d=F[r];ix=[i for i,q in enumerate(k) if inb(q.pt)]
refs=[(np.float32([k[i].pt for i in ix]),d[ix])];pos={r:np.float32([[1,0,0],[0,1,0]])}
# rambat keluar: rujukan utama + rujukan baharu (dipetakan ke koordinat utama) bila padanan lemah
for dr in(2,-2):
    i=r+dr;loc=list(refs)
    while 0<=i<N:
        best=None
        for pts,des in loc[:1]+loc[-3:]:
            q=reg(F[i],pts,des)
            if q and(best is None or q[1]>best[1]):best=q
        if best:
            pos[i]=best[0]
            if (i-r)%16==0 and best[1]>=14:
                k,d=F[i];Ai=cv2.invertAffineTransform(best[0]);P=np.float32([q.pt for q in k]);Q=P@Ai[:,:2].T+Ai[:,2]
                # hanya latar: x rak (kiri)
                ok=(Q[:,0]<280)&(Q[:,1]>150)|((Q[:,0]>370)&(Q[:,0]<470)&(Q[:,1]<290)&(Q[:,1]>180))
                if ok.sum()>30:loc.append((Q[ok].astype(np.float32),d[ok]))
        i+=dr
miss=[i/30 for i in range(0,N,2) if i not in pos];print("gagal",len(miss),miss[:60])
ks=sorted(pos);P=np.array([pos[i].ravel() for i in ks]);
S=np.array([np.median(P[max(0,j-2):j+3],0) for j in range(len(P))]);A=np.stack([np.interp(range(N),ks,S[:,c]) for c in range(6)],1)
q=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",RAW,"-map","0:v","-map","1:a","-c:v","libx264","-crf","14","-preset","veryfast","-pix_fmt","yuv420p","-c:a","copy",OUT],stdin=subprocess.PIPE)
x0,y0,x1,y1=BOX;C=np.float32([[x0,y0],[x1,y0],[x1,y1],[x0,y1]]);T=[]
for i,f in enumerate(frames()):
    a=A[i].reshape(2,3).copy();a[:,2]*=2
    # kamera beralih selepas 29 s: botol label kuning keluar dari kotak asal → kotak lebih besar
    g=np.clip((i/30-28.8)/.6,0,1);C=np.float32([[x0,y0-50*g],[x1+190*g,y0-50*g],[x1+190*g,y1+60*g],[x0,y1+60*g]])
    c=C@a[:,:2].T+a[:,2];m=np.zeros((H//4,W//4),np.float32);cv2.fillPoly(m,[np.int32(c/4)],1)
    if m.sum()>20 and (m[:,8:]>0).any():
        b=cv2.GaussianBlur((bag(f)>0).astype(np.float32),(0,0),1.5)
        s=cv2.resize(f,(W//4,H//4),interpolation=cv2.INTER_AREA).astype(np.float32);w=(1-np.clip(b*1.6,0,1))+1e-3
        B=cv2.GaussianBlur(s*w[...,None],(0,0),6)/cv2.GaussianBlur(w,(0,0),6)[...,None]
        m=cv2.GaussianBlur(m,(0,0),3)*w
        ys=np.where(m>.01)[0];ya=int(ys.min())*4 if len(ys) else H-8
        M=cv2.resize(m,(W,H))[ya:,:,None];B=cv2.resize(B,(W,H))[ya:]
        f=f.copy();f[ya:]=(B*M+f[ya:]*(1-M)).clip(0,255).astype(np.uint8)
    if i%15==0 or i>900 and i%8==0:
        t=cv2.resize(f[1300:],(360,207));T.append(cv2.putText(t,f"{i/30:.1f}",(270,30),0,.8,(0,0,255),2))
    q.stdin.write(f.tobytes())
q.stdin.close();q.wait()
while len(T)%8:T.append(np.zeros_like(T[0]))
cv2.imwrite(CHK,np.vstack([np.hstack(T[k:k+8]) for k in range(0,len(T),8)]))
