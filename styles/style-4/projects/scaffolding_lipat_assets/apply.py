import cv2,numpy as np,pickle,subprocess
src=open("lid.py").read().split("if __name__")[0]; exec(src)
D=pickle.load(open("lid.pkl","rb")); C=pickle.load(open("det.pkl","rb")); N=len(D)
def rule(t):
    if t<14.2: return "B"
    if t<17: return "A"
    if t<25: return "B"
    if t<29: return "AB"
    if t<33: return "B"
    if t<34.7: return "AB"
    if t<35.8: return "B2"
    if t<36.2: return "AB"
    if t<38.3: return "B2"
    if t<43.3 and t>42: return "B2"
    return "AB"
tr={"A":{}, "B":{}}
for i in range(N):
    t=i/30
    if 38.3<t<42.05: continue
    L=sorted([d for d in D[i] if d[0]>.68 and d[2]>1200 and 170<d[3]<420 and not (29.15<t<33.1 and d[2]<1700)],key=lambda d:-d[0])[:2]; L.sort(key=lambda d:d[1]); r=rule(t)
    if not L: continue
    if r in "AB" and len(r)==1: tr[r][i]=max(L)[1:]
    elif r=="B2": tr["B"][i]=(L[-1] if t<36.3 else max(L))[1:]
    elif len(L)==2 and L[1][1]-L[0][1]>300: tr["A"][i],tr["B"][i]=L[0][1:],L[1][1:]
    else:
        d=max(L); isB = d[1]>620 or t<25.15
        tr["B" if isB else "A"][i]=d[1:]
# ratio B relatif A
R=[(i,(tr["B"][i][0]-tr["A"][i][0])/tr["A"][i][2],(tr["B"][i][1]-tr["A"][i][1])/tr["A"][i][2],tr["B"][i][2]/tr["A"][i][2]) for i in tr["A"] if i in tr["B"]]
R=np.array(R); print("pairs",len(R)); ri=lambda i:[np.interp(i,R[:,0],R[:,k]) for k in(1,2,3)]
for i in range(N):
    if 24.8<i/30<29.3 or 33.2<i/30<38.3 or i/30>42:
        a,b=tr["A"].get(i),tr["B"].get(i); x,y,s=ri(i)
        if a and not b: tr["B"][i]=(a[0]+x*a[2],a[1]+y*a[2],s*a[2],s*a[3])
        if b and not a: w=b[2]/s; tr["A"][i]=(b[0]-x*w,b[1]-y*w,w,b[3]/s)
def fill(d,gap=12):
    k=sorted(d); o=dict(d)
    for p,q in zip(k,k[1:]):
        if 1<q-p<=gap:
            for i in range(p+1,q): o[i]=tuple(np.array(d[p])+(np.array(d[q])-np.array(d[p]))*(i-p)/(q-p))
    return o
box=[[] for _ in range(N)]
for n in "AB":
    for i,(x,y,w,h) in fill(tr[n]).items(): t=i/30; e=130 if n=='B' and (25.6<t<29.25 or 33.7<t<35) else 0; box[i].append((x-.04*w-e,y+h-.12*w,x+1.04*w,y+h+.86*w))
MA=[(38.4,150,1760,430,2000),(38.467,213,1670,477,1915),(38.633,354,1400,622,1655),(38.8,469,1130,733,1373),(38.967,554,870,840,1120),(39.133,695,610,917,870),(39.3,725,340,1023,660),(39.467,797,170,1080,535),(39.633,915,60,1080,430),(39.8,920,0,1080,300),(40.8,925,0,1080,250),(40.967,965,40,1080,535),(41.133,950,340,1080,750),(41.3,885,555,1080,920),(41.467,737,850,1080,1130),(41.633,530,1140,885,1390),(41.8,235,1556,555,1815),(41.917,0,1780,330,2100),(42.0,0,1800,300,2100)]
MB=[(38.2,520,1700,700,1960),(38.3,575,1650,690,1919),(38.467,830,1470,925,1727),(38.633,965,1270,1066,1500),(38.8,1020,1000,1080,1230)]
MC=[(41.7,1040,1250,1080,1500),(41.8,875,1437,1080,1695),(41.967,490,1800,797,1990),(42.1,400,1870,720,2000)]
MD=[(13.42,440,1800,640,2000),(13.6,410,1800,620,2000),(13.8,415,1805,610,2000),(13.917,450,1805,620,2000),(14.12,580,1770,720,2000),(14.25,640,1690,800,1990),(14.45,700,1660,870,1990)]
for M,m in((MD,25),(MA,35),(MB,35),(MC,35)):
    M=np.array(M); M[:,0]+=0 if m==25 else .083
    for i in range(int(M[0,0]*30),int(M[-1,0]*30)+1):
        b=[np.interp(i/30,M[:,0],M[:,k]) for k in(1,2,3,4)]; box[i].append((b[0]-m,b[1]-m,b[2]+m,b[3]+m))
# kesan warna oren sebagai jaring tambahan
for i in range(N):
    for x,y,w,h in C[i][0]:
        if y>1450 and h<130: box[i].append((x-25,y-20,x+w+25,y+h*1.6+20))
# logo seluar
lg={i:C[i][1][1:] for i in range(N) if C[i][1][0]>.7 and 19.9<i/30<26.15 and C[i][1][1]>640}
lb=[[] for _ in range(N)]
for i,(x,y,w,h) in fill(lg,20).items(): lb[i]=[(x-22,y-18,x+w+22,y+h+18)]
for i in range(int(18.6*30),int(20.1*30)):
    if i not in lg: lb[i]=[(980,1640+max(0,(20.1-i/30))*70,1160,1940)]
for i in range(4,22): lb[i]=[(950,1820,1160,1960)]
for i in range(int(26*30),int(26.5*30)): lb[i].append((980,1330,1160,1500))
for i in range(int(26.5*30),int(26.9*30)): lb[i].append((1000,1390,1160,1560))
for t0,t1,b in [(4.9,5.6,(1010,1790,1160,1940)),(12.7,13.5,(1000,1670,1160,1830)),(13.6,14.15,(985,1680,1160,1840))]:
    for i in range(int(t0*30),int(t1*30)): lb[i].append(b)
def blur(f,b,s):
    x0,y0,x1,y1=[int(v) for v in b]; X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
    if X1-X0<8 or Y1-Y0<8: return
    r=f[Y0:Y1,X0:X1]; h,w=r.shape[:2]; k=8
    g=cv2.resize(cv2.GaussianBlur(cv2.resize(r,(max(1,w//k),max(1,h//k)),interpolation=cv2.INTER_AREA),(0,0),s/k,borderType=cv2.BORDER_REPLICATE),(w,h),interpolation=cv2.INTER_LINEAR)
    M=np.zeros((y1-y0,x1-x0),np.float32); M[10:-10,10:-10]=1; M=cv2.GaussianBlur(M,(0,0),7)[Y0-y0:Y1-y0,X0-x0:X1-x0,None]
    f[Y0:Y1,X0:X1]=(g*M+r*(1-M)).astype(np.uint8)
q=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -i raw.mp4 -map 0:v -map 1:a -vf scale=out_color_matrix=bt709:out_range=tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:v libx264 -crf 14 -preset veryfast -g 15 -pix_fmt yuv420p -c:a copy raw_blur.mp4".split(),stdin=subprocess.PIPE)
tl=[]
for i,f in enumerate(frames()):
    f=f.copy()
    for b in box[i]: blur(f,b,26)
    for b in lb[i]: blur(f,b,18)
    q.stdin.write(f.tobytes())
    if i%6==0:
        g=f if 38.5<i/30<42 else f[1200:]
        g=cv2.resize(g,None,fx=.28,fy=.28) if len(g)<1000 else cv2.resize(g,(302,202))
        tl.append(cv2.putText(cv2.resize(g,(302,202)),f"{i/30:.1f}",(4,24),0,.8,(0,255,255),2))
q.stdin.close();q.wait()
for p in range(0,len(tl),78):
    c=tl[p:p+78]
    while len(c)%6: c.append(c[0]*0)
    cv2.imwrite(f"chk{p//78}.jpg",np.vstack([np.hstack(c[k:k+6]) for k in range(0,len(c),6)]))
