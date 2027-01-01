import cv2, numpy as np, subprocess, json, sys
R='../raw.mp4'; W,H=1080,1920
def load():
    p=subprocess.Popen(["ffmpeg","-nostdin","-v","error","-i",R,"-vf","scale=1080:1920","-r","30","-f","rawvideo","-pix_fmt","gray","-"],stdout=subprocess.PIPE)
    o=[]
    while True:
        b=p.stdout.read(W*H)
        if len(b)<W*H: break
        o.append(np.frombuffer(b,np.uint8).reshape(H,W))
    return o
G=load(); print(len(G))
# nama, t seed, a, b, quad, kembang kawasan ciri, unjuran
S=json.load(open('seeds.json'))
lk=dict(winSize=(31,31),maxLevel=4,criteria=(3,30,0.01))
def area(q,g):
    c=q.mean(0); 
    d=q-c; n=np.linalg.norm(d,axis=1,keepdims=True); e=c+d*(1+g/n)
    m=np.zeros((H,W),np.uint8); cv2.fillConvexPoly(m,e.astype(np.int32),255); return m
res={}
for s in S:
    f0=round(s['t']*30); q0=np.float32(s['q']); out={f0:q0}
    for st in (1,-1):
        q=q0.copy(); f=f0
        while s['a']*30<=f+st<=min(s['b']*30,len(G)-1):
            m=area(q,s['g']); p=cv2.goodFeaturesToTrack(G[f],400,0.005,6,mask=m)
            n,ok,_=cv2.calcOpticalFlowPyrLK(G[f],G[f+st],p,None,**lk)
            bk,ok2,_=cv2.calcOpticalFlowPyrLK(G[f+st],G[f],n,None,**lk)
            g=(ok.ravel()==1)&(ok2.ravel()==1)&(np.linalg.norm((bk-p).reshape(-1,2),axis=1)<1.5)
            M=None
            if g.sum()>=8: M,inl=cv2.estimateAffine2D(p[g],n[g],ransacReprojThreshold=3)
            if M is None: print('putus',s['n'],f/30); break
            q=cv2.transform(q[None],M)[0].astype(np.float32); f+=st; out[f]=q.copy()
    res.setdefault(s['n'],{}).update({str(k):v.tolist() for k,v in out.items()})
json.dump(res,open('tracks.json','w'))
