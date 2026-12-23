"""Style 4 – kaburkan LABEL JENAMA LAIN pada objek di latar (baldi cat, botol, kotak) ikut gerakan, SEBELUM build.py.

Templat = bahagian objek yang sentiasa nampak (cth. penutup baldi); kotak kabur = label, dijejak bersama templat.
Beza dengan blur_plates.py (jejak latar, objek diam): alat ini jejak objek itu sendiri, walaupun label separuh keluar frame.
Audio disalin. Guna <out.mp4> sebagai RAW untuk build.py & cover.py. Untuk video 1080x1920.

Guna (dari root repo):
  .venv-style1/bin/python -I styles/style-4/tools/blur_label.py <raw.mp4> <out.mp4> <check.jpg> \\
      --scene DARI,HINGGA,RUJUK:tx,ty,tw,th:bx,by,bw,bh [--scene ...] [--fix DARI,HINGGA:bx,by,bw,bh]

  --scene  masa ASAL (saat) label kelihatan + frame rujukan : kotak templat : kotak kabur (piksel penuh pada frame RUJUK)
  --fix    kotak tetap untuk beberapa frame semasa kamera zoom/lompat (skala berubah, jejakan tersasar)
  check    LIHAT: ~8 frame/saat, setiap frame dalam 0.3 s sekitar --fix. Pastikan nama tak terbaca di hujung julat juga.
Contoh arahan penuh: projects/scaffolding.py.
"""
import argparse,cv2,numpy as np,subprocess
ap=argparse.ArgumentParser(); ap.add_argument("raw"); ap.add_argument("out"); ap.add_argument("check")
ap.add_argument("--scene",action="append",required=True); ap.add_argument("--fix",action="append",default=[])
a=ap.parse_args(); RAW,OUT,CHK=a.raw,a.out,a.check; W,H=1080,1920
nums=lambda t,f: tuple(map(f,t.split(",")))
FPS=eval(subprocess.run([*"ffprobe -v error -select_streams v:0 -show_entries stream=avg_frame_rate -of csv=p=0".split(),RAW],capture_output=True,text=True).stdout.strip().strip(','))
print("fps",FPS)
def frames():
    p=subprocess.Popen(["ffmpeg","-v","error","-i",RAW,"-fps_mode","cfr","-r",str(FPS),"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
    while len(b:=p.stdout.read(W*H*3))==W*H*3: yield np.frombuffer(b,np.uint8).reshape(H,W,3)
S=[(*nums(x,float),nums(y,int),nums(z,int)) for x,y,z in (v.split(":") for v in a.scene)]
FIX=[(*nums(x,float),nums(y,int)) for x,y in (v.split(":") for v in a.fix)]
def g(f): return cv2.copyMakeBorder(cv2.cvtColor(cv2.resize(f,(W//2,H//2)),cv2.COLOR_BGR2GRAY),0,200,200,200,cv2.BORDER_REPLICATE)
buf={}; 
for i,f in enumerate(frames()):
    t=i/FPS
    for k,s in enumerate(S):
        if s[0]<=t<=s[1]: buf.setdefault(k,{})[i]=g(f)
pos={}
for k,s in enumerate(S):
    x,y,w,h=[v//2 for v in s[3]]; r=round(s[2]*FPS); T0=buf[k][r][y:y+h,x+200:x+w+200]
    # jejak dari ref ke depan & belakang; cari dekat kedudukan terakhir
    for d in(1,-1):
        px,py=x+200,y;i=r
        while i in buf[k]:
            G=buf[k][i];R=70;x0,y0=max(0,px-R),max(0,py-R);A=G[y0:py+h+R,x0:px+w+R]
            if A.shape[0]<h or A.shape[1]<w: break
            _,m,_,l=cv2.minMaxLoc(cv2.matchTemplate(A,T0,cv2.TM_CCOEFF_NORMED))
            px,py=x0+l[0],y0+l[1]
            pos[i]=((px-200)*2+s[4][0]-s[3][0],py*2+s[4][1]-s[3][1],s[4][2],s[4][3],m); i+=d
    ps=[(i,pos[i][4]) for i in buf[k] if i in pos]; print(k,len(ps),len(buf[k]),"min",min(ps,key=lambda q:q[1]),ps[0][0]/FPS)
for i in list(pos):
    for t0,t1,b in FIX:
        if t0<i/FPS<t1: pos[i]=(*b,1)
q=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",RAW,"-map","0:v","-map","1:a?","-c:v","libx264","-crf","14","-preset","veryfast","-pix_fmt","yuv420p","-c:a","copy",OUT],stdin=subprocess.PIPE)
tiles=[]
for i,f in enumerate(frames()):
    if i in pos:
        f=f.copy();x,y,w,h,m=pos[i];x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
        if x1-x0>20 and y1-y0>20:
            r=f[y0:y1,x0:x1]
            Y0,Y1,X0,X1=max(0,y0-20),min(H,y1),max(0,x0-20),min(W,x1+20)
            big=cv2.GaussianBlur(f[Y0:Y1,X0:X1],(0,0),38)
            b=big[y0-Y0:y0-Y0+y1-y0,x0-X0:x0-X0+x1-x0]
            M=np.zeros((h+0,w),np.float32); M[22:-22,22:-22]=1; M=cv2.GaussianBlur(M,(0,0),8)[y0-y:y1-y,x0-x:x1-x,None]
            f[y0:y1,x0:x1]=(b*M+r*(1-M)).astype(np.uint8)
    if i in pos and (i%round(FPS/8)==0 or any(t0-.3<i/FPS<t1+.3 for t0,t1,_ in FIX)): tiles.append(cv2.putText(cv2.resize(f[1100:],(270,205)),f"{i/FPS:.2f}",(5,25),0,.8,(0,0,255),2))
    q.stdin.write(f.tobytes())
q.stdin.close();q.wait()
while len(tiles)%7: tiles.append(np.zeros_like(tiles[0]))
cv2.imwrite(CHK,np.vstack([np.hstack(tiles[k:k+7]) for k in range(0,len(tiles),7)]))
