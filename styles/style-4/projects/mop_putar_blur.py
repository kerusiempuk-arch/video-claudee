# kabur label baldi cat: jejak botol merah di sebelah baldi (warna), topeng kaki/tangan supaya kekal tajam
import cv2,numpy as np,subprocess
RAW,OUT="work/v1/raw.mp4","work/v1/raw_b.mp4"; W,H=1080,1920; R="45000/1499"; F=45000/1499
p=subprocess.Popen(["ffmpeg","-v","error","-i",RAW,"-fps_mode","cfr","-r",R,"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
q=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",R,"-i","-","-i",RAW,"-map","0:v","-map","1:a","-c:v","libx264","-crf","14","-preset","veryfast","-pix_fmt","yuv420p","-c:a","copy",OUT],stdin=subprocess.PIPE)
KEEP=[(33.4,34.4),(10.8,12.9),(13.3,14.95),(15.3,17.4),(20.1,22.4),(23.0,25.5),(26.0,27.9),(28.95,30.2),(35.8,42)]
tiles=[];i=-1;miss=[];pv=None;last=-9
while len(b:=p.stdout.read(W*H*3))==W*H*3:
    i+=1;t=i/F
    if not any(a<=t<=c for a,c in KEEP): q.stdin.write(b);continue
    f=np.frombuffer(b,np.uint8).reshape(H,W,3).copy()
    s=cv2.resize(f,(W//2,H//2),interpolation=cv2.INTER_AREA);h=cv2.cvtColor(s,cv2.COLOR_BGR2HSV)
    m=(((h[...,0]>170)|(h[...,0]<7))&(h[...,1]>85)&(h[...,2]>70)).astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7)))
    n,_,st,_=cv2.connectedComponentsWithStats(m)
    c=[(a,x,y,w,hh) for x,y,w,hh,a in st[1:] if a>350 and hh>1.4*w and 8<w<48 and 40<hh<125 and x>270 and y>60 and a>.55*w*hh]
    if c and pv and t-pv[0]<.3:
        c=[z for z in c if abs(z[1]+z[3]-pv[1])<60 and abs(z[2]-pv[2])<60]
    if not c and pv and t-last<.4: c=[pz]
    if c: 
        if c!=[globals().get('pz')]: last=t
        pz=max(c)
    if not c: miss.append(round(t,2)); q.stdin.write(b);tiles.append((t,None));continue
    z=max(c); pv=(t,z[1]+z[3],z[2]); a,x,y,w,hh=[2*v for v in z]; x=x+w-56; u=1
    x0,x1,y0,y1=int(max(0,x-(140 if 28.9<t<30.4 else 205))),int(min(W,x+8*u)),int(y+0*u),int(min(H,y+165*u))
    P=60;X0,X1,Y0,Y1=max(0,x0-P),min(W,x1+P),max(0,y0-P),min(H,y1+P)
    r=f[Y0:Y1,X0:X1].astype(np.float32);v=cv2.cvtColor(f[Y0:Y1,X0:X1],cv2.COLOR_BGR2HSV)
    dark=(v[...,2]<125).astype(np.uint8); leg=cv2.morphologyEx(dark,cv2.MORPH_OPEN,np.ones((23,23)))
    red=(((v[...,0]>170)|(v[...,0]<7))&(v[...,1]>85)&(v[...,2]>70)).astype(np.uint8); red=cv2.morphologyEx(red,cv2.MORPH_OPEN,np.ones((11,11)))
    ob=cv2.dilate(leg|red,np.ones((7,7))); wt=(1-ob).astype(np.float32)
    k=26*u; den=cv2.GaussianBlur(wt,(0,0),k)+1e-3; bl=cv2.GaussianBlur(r*wt[...,None],(0,0),k)/den[...,None]
    M=np.zeros(wt.shape,np.float32);M[y0-Y0:y1-Y0,x0-X0:x1-X0]=1;M=cv2.GaussianBlur(M,(0,0),5)*cv2.GaussianBlur(wt,(0,0),1.5)
    f[Y0:Y1,X0:X1]=np.clip(bl*M[...,None]+r*(1-M[...,None]),0,255).astype(np.uint8)
    q.stdin.write(f.tobytes())
    if i%7==0:
        cy=min(max(y+80,300),H-300); cx=min(max(x-90,300),W-300); tiles.append((t,cv2.resize(f[cy-300:cy+300,cx-300:cx+300],(230,230))))
q.stdin.close();q.wait();print("miss",miss)
T=[cv2.putText(g,f"{t:.2f}",(4,20),0,.6,(0,0,255),2) for t,g in tiles if g is not None]
while len(T)%11:T.append(np.zeros((230,230,3),np.uint8))
cv2.imwrite("work/v1/pailchk.jpg",np.vstack([np.hstack(T[k:k+11]) for k in range(0,len(T),11)]))
