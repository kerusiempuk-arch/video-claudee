import cv2,numpy as np,pickle
from concurrent.futures import ThreadPoolExecutor
exec(open("blur_brand.py").read().split("# templat")[0])
Q=4;P=40
sm=lambda f:cv2.cvtColor(cv2.resize(f,(W//Q,H//Q),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
b=grab(23.0);a_=grab(34.0)
TB=sm(b)[1519//Q:1697//Q,212//Q:481//Q]; TA=sm(a_)[1398//Q:1608//Q,253//Q:559//Q]
cv2.imwrite("tb.png",np.hstack([cv2.resize(TB,(300,200)),cv2.resize(TA,(300,200))]))
def det(f):
    s=cv2.copyMakeBorder(sm(f)[200:],0,60,60,60,cv2.BORDER_REPLICATE).astype(np.uint8); c=[]
    for T in (TA,TB):
        for k in (.8,.9,1,1.1,1.22,1.35):
            t=cv2.resize(T,None,fx=k,fy=k); r=cv2.matchTemplate(s,t,cv2.TM_CCOEFF_NORMED); h,w=t.shape
            for _ in range(2):
                _,m,_,l=cv2.minMaxLoc(r); c.append((m,(l[0]-60)*Q,(l[1]+200)*Q,w*Q,h*Q)); r[max(0,l[1]-h//2):l[1]+h//2,max(0,l[0]-w//2):l[0]+w//2]=-1
    c.sort(reverse=True); o=[]
    for d in c:
        if all(abs(d[1]-e[1])>150 for e in o): o.append(d)
        if len(o)==3: break
    return o
if __name__=="__main__":
    with ThreadPoolExecutor(4) as ex: D=list(ex.map(det,frames()))
    pickle.dump(D,open("lid.pkl","wb"))
    tiles=[]
    for i,f in enumerate(frames()):
        if i%12: continue
        g=f[1000:].copy()
        for m,x,y,w,h in D[i]:
            if m>.45: cv2.rectangle(g,(x,y-1000),(x+w,y-1000+h),(0,255,0) if m>.7 else (0,0,255),6); cv2.putText(g,f"{m:.2f}",(max(0,x),y-1010),0,2,(0,255,255),4)
        cv2.putText(g,f"{i/30:.1f}",(5,60),0,2,(255,255,0),4); tiles.append(cv2.resize(g,(200,170)))
    while len(tiles)%12: tiles.append(tiles[0]*0)
    cv2.imwrite("L.jpg",np.vstack([np.hstack(tiles[k:k+12]) for k in range(0,len(tiles),12)]))
