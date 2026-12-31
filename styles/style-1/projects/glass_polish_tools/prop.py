import cv2,numpy as np,sys,json,glob
R="work/baru/"; A=sys.argv[1]; cv2.setNumThreads(1)
d={int(k):v for k,v in json.load(open(f"{R}tr_{A}.json")).items()}; ks=sorted(d)
try: man={int(round(float(k)*30)):v for k,v in json.load(open(R+"manual.json")).items()}
except: man={}
c=cv2.VideoCapture(R+"raw.mp4"); c.set(cv2.CAP_PROP_POS_FRAMES,ks[0]); G=[]
for k in ks:
    ok,f=c.read()
    if not ok: ks=ks[:len(G)]; break
    if f.shape[1]>f.shape[0]: f=cv2.rotate(f,cv2.ROTATE_90_CLOCKWISE)
    G.append(cv2.resize(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
st=[np.float32(man[k]) if k in man else (np.float32(d[k][1]) if d[k][0]>=12 else None) for k in ks]
def step(i,j,q):
    q=q*.5; m=np.zeros_like(G[i]); H,W=m.shape
    x0,y0=q.min(0);x1,y1=q.max(0)
    x0,x1=min(x0,W-140),max(x1,140); y0=min(y0,H-160)
    cv2.rectangle(m,(int(max(0,x0-90)),int(max(0,y0-110))),(int(min(W,x1+90)),int(min(H,y1+60))),255,-1)
    p=cv2.goodFeaturesToTrack(G[i],250,.01,6,mask=m)
    if p is None: return None
    n,s,_=cv2.calcOpticalFlowPyrLK(G[i],G[j],p,None,winSize=(25,25),maxLevel=4)
    b,s2,_=cv2.calcOpticalFlowPyrLK(G[j],G[i],n,None,winSize=(25,25),maxLevel=4)
    ok=(s.ravel()==1)&(np.linalg.norm((b-p).reshape(-1,2),axis=1)<1)
    if ok.sum()<8: return None
    M,_=cv2.estimateAffinePartial2D(p[ok],n[ok],ransacReprojThreshold=2)
    return None if M is None else cv2.transform(q[None],M)[0]*2
N=len(ks)
def run(o):
    r=[None]*N; age=[1e9]*N; pv=None
    for i in o:
        if st[i] is not None: r[i]=st[i]; age[i]=0
        elif pv is not None and r[pv] is not None:
            r[i]=step(pv,i,r[pv]); age[i]=age[pv]+1
        pv=i
    return r,age
f,af=run(range(N)); b,ab=run(range(N-1,-1,-1)); out={}; none=[]
for i,k in enumerate(ks):
    if f[i] is None and b[i] is None: none.append(k/30); continue
    if f[i] is None: q=b[i]
    elif b[i] is None: q=f[i]
    else:
        t=(ab[i]+1e-6)/(af[i]+ab[i]+2e-6); q=f[i]*t+b[i]*(1-t)
    out[k]=[round(float(v),1) for v in q.ravel()]+[min(af[i],ab[i])]
json.dump(out,open(f"{R}pr_{A}.json","w"))
print(A,"tiada:",[round(x,1) for x in none[::6]])
