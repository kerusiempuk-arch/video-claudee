# kaburkan plat 3 kereta (biru, perak, putih) ikut trk.json -> np.mp4
import cv2,numpy as np,subprocess
from pos import *
S=[(8.6,-15,762),(8.7,42,783),(8.8,97,802),(8.9,138,815),(9.0,177,828),(9.1,210,841)]+[s for s in S if s[0]>=9.2]
def cub(L):
  L=np.array(L);t=L[:,0]
  def g(x):
    i=int(np.clip(np.searchsorted(t,x)-1,0,len(t)-2));o=[]
    for c in (1,2):
      p=L[:,c];h=t[i+1]-t[i];u=(x-t[i])/h
      m0=(p[i+1]-p[i-1])/(t[i+1]-t[i-1]) if i>0 else (p[1]-p[0])/h
      m1=(p[i+2]-p[i])/(t[i+2]-t[i]) if i+2<len(t) else (p[i+1]-p[i])/h
      u=np.clip(u,0,1)
      o.append((2*u**3-3*u*u+1)*p[i]+(u**3-2*u*u+u)*h*m0+(-2*u**3+3*u*u)*p[i+1]+(u**3-u*u)*h*m1)
    return o
  return g
gb,gs=cub(B),cub(S)
def blur(f,cx,cy,w,h):
  x0,x1=max(0,int(cx-w/2)),min(1080,int(cx+w/2));y0,y1=max(0,int(cy-h/2)),min(1920,int(cy+h/2))
  if x1-x0<4 or y1-y0<4:return
  r=f[y0:y1,x0:x1].copy();hsv=cv2.cvtColor(r,cv2.COLOR_BGR2HSV);H,Sa,V=cv2.split(hsv)
  fg=((H>78)&(H<102)&(Sa>45)&(V>110))|((H<18)&(Sa>70)&(V>45))   # baju / kulit di depan plat dikekalkan
  fg=cv2.morphologyEx(fg.astype(np.uint8),cv2.MORPH_OPEN,np.ones((7,7),np.uint8))
  fg=cv2.dilate(fg,np.ones((3,3),np.uint8)).astype(np.float32)
  wt=(1-fg)[...,None]+1e-4;nx,ny=max(1,(x1-x0)//22),2
  num=cv2.resize(r*wt,(nx,ny),interpolation=cv2.INTER_AREA);den=cv2.resize(wt[...,0],(nx,ny),interpolation=cv2.INTER_AREA)
  sm=num.reshape(ny,nx,3)/den.reshape(ny,nx)[...,None]
  sm=cv2.GaussianBlur(cv2.resize(sm.astype(np.float32),(x1-x0,y1-y0)),(0,0),4)
  a=np.zeros(r.shape[:2],np.float32);l=0 if x0==0 else 4;q=a.shape[1] if x1==1080 else -4;a[4:-4,l:q]=1;a=cv2.GaussianBlur(a,(0,0),2)*(1-cv2.GaussianBlur(fg,(0,0),1))
  f[y0:y1,x0:x1]=(sm*a[...,None]+r*(1-a[...,None])).clip(0,255)
rd=subprocess.Popen('ffmpeg -v error -i raw.mp4 -fps_mode passthrough -f rawvideo -pix_fmt bgr24 -'.split(),stdout=subprocess.PIPE,bufsize=1<<24)
wr=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 60 -i - -i raw.mp4 -map 0:v -map 1:a -c:a copy -c:v libx264 -preset veryfast -crf 14 -pix_fmt yuv420p np.mp4'.split(),stdin=subprocess.PIPE)
i=0
while len(b:=rd.stdout.read(1080*1920*3))==1080*1920*3:
  t=i/60;i+=1
  if t>=8.6:
    f=np.frombuffer(b,np.uint8).reshape(1920,1080,3).copy()
    x,y=gs(t);blur(f,x,y,76,48)
    if 10.4<t<15.95:blur(f,x+977,y+float(np.interp(t,[11.0,11.1,11.2,11.3,11.4,12.4,12.7],[74,80,92,102,108,108,76])),110,64)
    if t>9.85:x,y=gb(t);blur(f,x,y,96,54)
    b=f.tobytes()
  if t<=26.8:hold=b
  else:b=hold   # tahan frame akhir (kamera jatuh ke tanah) supaya fade audio tak kena 'kuning ni'
  wr.stdin.write(b)
wr.stdin.close();wr.wait();print(i)
