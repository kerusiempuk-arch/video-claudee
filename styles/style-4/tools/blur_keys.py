"""Style 4 – kaburkan nama JENAMA LAIN di latar bila kamera banyak bergerak / objek separuh terlindung atau di tepi frame.

Kotak kunci (dari config projek) dijejak dengan optical flow ke depan + ke belakang, kemudian digabung – skala pun ikut.
Beza dengan blur_label.py (satu templat setiap --scene, saiz tetap): sesuai bila zoom/pan laju dan tangan/produk lalu di depan label.

Dalam config projek (masa ASAL, piksel 1080x1920; satu dict = satu babak berterusan, 2+ kunci):
  BLUR_KEYS = [{15.4: (x, y, w, h), 15.8: (x, y, w, h)}, ...]     # kotak ketat pada nama jenama; boleh terkeluar tepi frame
Guna (dari root repo; RAW mesti 30 fps → tools/prep_bright.sh raw.mp4 raw30.mp4 --no-bright):
  .venv-style1/bin/python -I styles/style-4/tools/blur_keys.py <raw30.mp4> <projects/nama.py> <raw_blur.mp4> <semak.jpg>
Kunci setiap 0.2–0.4 s semasa kamera laju, 1–2 s semasa tenang. LIHAT semak.jpg (10 frame/saat): nama masih nampak →
tambah / besarkan kunci pada masa itu. Guna raw_blur.mp4 sebagai RAW untuk build + cover. Contoh: projects/mop_putar.py.
"""
import cv2,numpy as np,subprocess,sys,runpy
RAW,PROJ,OUT,CHK=sys.argv[1:5];W,H,F=1080,1920,30
G=runpy.run_path(PROJ)["BLUR_KEYS"]
fps=subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=r_frame_rate","-of","csv=p=0",RAW],text=True).strip().strip(",")
if fps!="30/1": sys.exit(f"RAW mesti 30 fps (sekarang {fps}) – jalankan tools/prep_bright.sh dahulu")
def frames():
    p=subprocess.Popen(["ffmpeg","-v","error","-i",RAW,"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
    while len(b:=p.stdout.read(W*H*3))==W*H*3: yield np.frombuffer(b,np.uint8).reshape(H,W,3)
rng=[(round(min(g)*F),round(max(g)*F)) for g in G]
gray={i:cv2.cvtColor(f,cv2.COLOR_BGR2GRAY) for i,f in enumerate(frames()) if any(a<=i<=b for a,b in rng)}
def step(A,B,b):
    x,y,w,h=b;m=np.zeros_like(A);m[int(max(0,y-130)):int(max(0,y+h+130)),int(max(0,x-40)):int(x+w+40)]=255
    p=cv2.goodFeaturesToTrack(A,200,.01,7,mask=m)
    if p is None:return b
    q,s,_=cv2.calcOpticalFlowPyrLK(A,B,p,None,winSize=(41,41),maxLevel=4);s=s.ravel()==1
    if s.sum()<8:return b
    M,_=cv2.estimateAffinePartial2D(p[s],q[s],ransacReprojThreshold=3)
    if M is None:return b
    k=np.hypot(M[0,0],M[1,0])
    if not .9<k<1.1:return b
    c=M@np.array([x+w/2,y+h/2,1]);w*=k;h*=k
    return (c[0]-w/2,c[1]-h/2,w,h)
pos={}
for g in G:
    ks=sorted(g)
    for ta,tb in zip(ks,ks[1:]):
        a,b=round(ta*F),round(tb*F);f={a:g[ta]};r={b:g[tb]}
        for i in range(a,b):f[i+1]=step(gray[i],gray[i+1],f[i])
        for i in range(b,a,-1):r[i-1]=step(gray[i],gray[i-1],r[i])
        print(ta,tb,"ralat akhir",np.round(np.subtract(f[b],g[tb])).astype(int))
        for i in range(a,b+1):
            t=(i-a)/(b-a);pos[i]=np.array(f[i])*(1-t)+np.array(r[i])*t
q=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(F),"-i","-","-i",RAW,"-map","0:v","-map","1:a","-c:v","libx264","-crf","14","-preset","veryfast","-g","15","-pix_fmt","yuv420p","-c:a","copy",OUT],stdin=subprocess.PIPE)
tiles=[]
for i,f in enumerate(frames()):
    if i in pos:
        f=f.copy();x,y,w,h=pos[i];p=14
        x0,y0,x1,y1=[int(v) for v in(max(0,x-p-40),max(0,y-p-40),min(W,x+w+p+40),min(H,y+h+p+40))]
        if x1-x0>10 and y1-y0>10:
            r=f[y0:y1,x0:x1];M=np.zeros(r.shape[:2],np.float32)
            cv2.rectangle(M,(int(x-p/2-x0),int(y-p/2-y0)),(int(x+w+p/2-x0),int(y+h+p/2-y0)),1,-1)
            M=cv2.GaussianBlur(M,(0,0),6)[...,None]
            f[y0:y1,x0:x1]=(cv2.GaussianBlur(r,(0,0),16)*M+r*(1-M)).astype(np.uint8)
        if i%3==0:
            cx,cy=int(min(max(x+w/2,200),W-200)),int(min(max(y+h/2,150),H-150))
            t=cv2.resize(f[cy-150:cy+150,cx-200:cx+200],(200,150));cv2.putText(t,f"{i/F:.1f}",(3,22),0,.7,(0,0,255),2);tiles.append(t)
    q.stdin.write(f.tobytes())
q.stdin.close();q.wait()
while len(tiles)%12:tiles.append(np.zeros((150,200,3),np.uint8))
cv2.imwrite(CHK,np.vstack([np.hstack(tiles[k:k+12]) for k in range(0,len(tiles),12)]))
