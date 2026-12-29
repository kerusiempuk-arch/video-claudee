# Kaburkan 2 plat kereta latar (templat penuh + separuh, jarak pendek diinterpolasi)
# (Drive 1CpXJAvztkYOykCQd8lCwRPJswVIUiuNI) khas video stokin
import cv2,sys,subprocess,numpy as np
src,out,chk=sys.argv[1:4]
c=cv2.VideoCapture(src);F=[]
while True:
    ok,f=c.read()
    if not ok:break
    F.append(f[850:1300,:560].copy())
g=[cv2.cvtColor(f,cv2.COLOR_BGR2GRAY) for f in F]
def tpl(i,x,y,w,h):return g[i][y-850:y-850+h,x:x+w]
sets={"biru":(130,84,1108,64,32),"kelabu":(40,82,1108,64,34)}
pos={}
for n,(i,x,y,w,h) in sets.items():
    T=tpl(i,x,y,w,h);cv2.imwrite(f"{chk}_{n}.png",cv2.resize(F[i][y-860:y-840+h,x-10:x+w+10],None,fx=6,fy=6))
    parts=[(T,0,.62),(T[:,w//2-4:],w//2-4,.75),(T[:,:w//2+4],0,.75)]
    P={}
    for k,G in enumerate(g):
        if n=="kelabu" and k>90:break
        best=None
        for t,ox,th in parts:
            for s in (.9,1,1.1):
                q=cv2.matchTemplate(G,cv2.resize(t,None,fx=s,fy=s),cv2.TM_CCOEFF_NORMED);_,v,_,(a,b)=cv2.minMaxLoc(q)
                if v>th and (best is None or v-th>best[0]):best=(v-th,a-ox*s,b)
        if best:P[k]=best[1:]
    ks=sorted(P);Q=dict(P)
    for a,b in zip(ks,ks[1:]):
        if 1<b-a<=12 and abs(P[a][0]-P[b][0])<150:
            for k in range(a+1,b):
                r=(k-a)/(b-a);Q[k]=tuple(P[a][j]*(1-r)+P[b][j]*r for j in(0,1))
    if n=='biru':Q={k:v for k,v in Q.items() if k<=170 or 643<=k<=663 or 866<=k<=927}
    pos[n]=Q
    runs=[];
    for k in sorted(Q):
        if runs and k==runs[-1][1]+1:runs[-1][1]=k
        else:runs.append([k,k])
    print(n,runs)
# plat separuh di tepi kiri: (frame, lebar, pusat y) manual, diinterpolasi
MAN=[[(664,30,1057),(668,24,1053),(674,18,1045),(680,10,1036),(686,8,1030),(692,8,1027),(698,8,1020),(703,6,1015)],
     [(853,6,990),(856,8,992),(860,18,985),(865,26,980)],[(928,50,1068),(929,48,1070),(932,38,1076),(935,14,1085),(938,6,1092)]]
man={}
for A in MAN:
    a=np.array(A,float)
    for k in range(A[0][0],A[-1][0]+1):man[k]=(int(np.interp(k,a[:,0],a[:,1])),int(np.interp(k,a[:,0],a[:,2])))
w=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","60","-i","-","-i",src,"-map","0:v","-map","1:a","-c:v","libx264","-crf","14","-preset","veryfast","-pix_fmt","yuv420p","-c:a","copy",out],stdin=subprocess.PIPE)
c=cv2.VideoCapture(src);tiles=[]
for i in range(len(F)):
    ok,f=c.read()
    for n in pos:
        if i in pos[n]:
            x,y=pos[n][i];x0=int(max(0,x-4));x1=int(x+72);y0=int(850+y-3);y1=y0+40
            if x1>4:z=f[y0:y1,x0:x1];z[:]=cv2.blur(z,(41,17))
    if i in man:
        q,y=man[i];z=f[y-17:y+18,0:q+4];z[:]=cv2.blur(z,(31,17))
    w.stdin.write(f.tobytes())
    if (i<184 and i%5==0) or (590<=i<1115 and i%8==0):
        t=f[850:1250,:400].copy();cv2.putText(t,str(i),(5,30),0,1,(0,255,255),2);tiles.append(t)
w.stdin.close();w.wait()
for j in range(0,len(tiles),35):
    tt=tiles[j:j+35];tt+=[np.zeros_like(tiles[0])]*(-len(tt)%7)
    cv2.imwrite(f"{chk}{j//35}.jpg",np.vstack([np.hstack(tt[k:k+7]) for k in range(0,len(tt),7)]))
