import cv2,numpy as np,sys,json
A,B=float(sys.argv[1]),float(sys.argv[2]); R="work/baru/"
cv2.setNumThreads(1)
S=.5; sift=cv2.SIFT_create(2500,contrastThreshold=.02); bf=cv2.BFMatcher()
refs=[]
Q={"24":[(411,1553),(964,1520),(968,1669),(427,1740)],"58":[(485,1598),(942,1514),(951,1669),(518,1827)],"75":[(184,1469),(815,1359),(857,1540),(213,1718)]}
def g(f): return cv2.resize(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),None,fx=S,fy=S,interpolation=cv2.INTER_AREA)
for k,q in Q.items():
    q=np.float32(q)*S; im=g(cv2.imread(f"{R}ref{k}.png")); m=np.zeros_like(im)
    x0,y0=q.min(0);x1,y1=q.max(0); cv2.rectangle(m,(int(x0-15),int(y0-75)),(int(x1+15),int(y1+12)),255,-1)   # plate + logo
    kp,d=sift.detectAndCompute(im,m); refs.append((np.float32([p.pt for p in kp]),d,q))
c=cv2.VideoCapture(R+"raw.mp4"); fps=30.0; c.set(cv2.CAP_PROP_POS_FRAMES,int(A*30)); i=int(A*30); out={}
while i<B*30:
    ok,f=c.read()
    if not ok: break
    if f.shape[1]>f.shape[0]: f=cv2.rotate(f,cv2.ROTATE_90_CLOCKWISE)
    kp,d=sift.detectAndCompute(g(f)[380:],None); best=(0,None)
    if d is not None and len(kp)>5:
        P=np.float32([p.pt for p in kp])+[0,380]
        for rp,rd,q in refs:
            mm=[a for a,b in bf.knnMatch(rd,d,k=2) if a.distance<.75*b.distance]
            if len(mm)<6: continue
            M,inl=cv2.estimateAffine2D(rp[[a.queryIdx for a in mm]],np.float32(P[[a.trainIdx for a in mm]]),ransacReprojThreshold=4)
            if M is None: continue
            n=int(inl.sum()); det=np.linalg.det(M[:,:2])
            if n>best[0] and .2<det<5: best=(n,(cv2.transform(q[None],M)[0]/S).round(1).tolist())
    out[i]=best; i+=1
json.dump(out,open(f"{R}tr_{sys.argv[1]}.json","w"))
print(sys.argv[1],len(out),"kuat",sum(v[0]>=12 for v in out.values()))
