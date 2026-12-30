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
P=np.load("work/new1/logo.npy"); BIG=np.zeros(len(P),bool)
SP=[(3.54,4.12),(4.38,4.88),(9.75,10.32),(13.10,13.36),(24.24,25.38),(28.0,29.48)]
for a0,b0 in SP:
    i0,i1=round(a0*30)-1,round(b0*30)+1
    for i in range(i0+1,i1):
        u=(i-i0)/(i1-i0); P[i,:2]=P[i0,:2]*(1-u)+P[i1,:2]*u; BIG[i]=True
fr={}
want=set(np.where(BIG)[0])|{900}
for i,f in enumerate(frames()):
    if i in want: fr[i]=bh(f)
t0=fr[900]; T=[cv2.resize(t0[375:399,125:195],None,fx=v,fy=v) for v in (.9,1,1.15)]
for a0,b0 in SP:      # cari dekat garis interpolasi sahaja, sambung dari frame sebelumnya
    off=np.zeros(2)
    for i in range(round(a0*30),round(b0*30)+1):
        bst=(0,)
        cx,cy=P[i,:2]+off
        for t in T:
            h,w=t.shape; x0,y0=int(max(0,cx-w/2-22)),int(max(0,cy-h/2-22)); A=fr[i][y0:y0+h+44,x0:x0+w+44]
            if A.shape[0]<h or A.shape[1]<w: continue
            _,v,_,l=cv2.minMaxLoc(cv2.matchTemplate(A,t,cv2.TM_CCOEFF_NORMED))
            if v>bst[0]: bst=(v,x0+l[0]+w/2,y0+l[1]+h/2)
        if bst[0]>.55: off=np.array(bst[1:])-P[i,:2]
        else: off=off*.9
        P[i,:2]+=off; P[i,2]=bst[0]
    print(a0,b0,P[round(a0*30):round(b0*30)+1:4].round(2).tolist())
q=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",RAW,"-map","0:v","-map","1:a?","-c:v","libx264","-crf","13","-preset","veryfast","-pix_fmt","yuv420p","-c:a","copy",OUT],stdin=subprocess.PIPE)
tl=[]
for i,f in enumerate(frames()):
    f=f.copy(); x,y=int(P[i,0]),int(P[i,1]+RY[0]); w,h=(74,34) if BIG[i] else (62,26)
    x0,x1,y0,y1=max(0,x-w),x+w,y-h,y+h
    o=f[y-60:y+60,max(0,x-110):x+110].copy() if i%6==0 or (BIG[i] and i%2==0) else None
    r=f[y0:y1,x0:x1].astype(np.float32); hh,ww=r.shape[:2]
    # isi: median rendah per lajur dari jalur atas/bawah kotak (pintu peti licin) – tangan/tepi peti kekal di luar topeng
    big=cv2.GaussianBlur(cv2.morphologyEx(f[y0-20:y1+20,max(0,x0-20):x1+20],cv2.MORPH_CLOSE,np.ones((17,17))),(0,0),4)
    b=big[20:20+hh,x0-max(0,x0-20):][:,:ww].astype(np.float32)
    M=np.zeros((2*h,2*w),np.float32); M[9:-9,9:-9]=1; M=cv2.GaussianBlur(M,(0,0),4)[:,2*w-ww:,None]
    dark=(r.mean(2,keepdims=True)<150); 
    lab=cv2.GaussianBlur(cv2.cvtColor(f[y0:y1,x0:x1],cv2.COLOR_BGR2LAB),(0,0),2)
    keepf=((lab[...,1]>132)|(lab[...,2]<124)|(lab[...,0]>135)).astype(np.uint8)   # kulit / kotak ungu / benda cerah kekal tajam
    keepf=cv2.dilate(cv2.morphologyEx(keepf,cv2.MORPH_OPEN,np.ones((9,9))),np.ones((7,7))).astype(np.float32)
    M=M*(1-cv2.GaussianBlur(keepf,(0,0),2)[...,None])
    f[y0:y1,x0:x1]=(b*M+r*(1-M)).astype(np.uint8)
    if o is not None:
        n=f[y-60:y+60,max(0,x-110):x+110]
        t=np.zeros((120,440,3),np.uint8); t[:,:o.shape[1]]=o; t[:,220:220+n.shape[1]]=n
        t=np.clip(t*1.6+15,0,255).astype(np.uint8); tl.append(cv2.putText(t,f"{i/30:.2f}",(3,16),0,.5,(0,0,255),1))
    q.stdin.write(f.tobytes())
q.stdin.close();q.wait()
while len(tl)%7: tl.append(tl[0]*0)
R=[np.hstack(tl[k:k+7]) for k in range(0,len(tl),7)]
cv2.imwrite("work/new1/lc.jpg",cv2.resize(np.vstack(R),None,fx=.6,fy=.6))
