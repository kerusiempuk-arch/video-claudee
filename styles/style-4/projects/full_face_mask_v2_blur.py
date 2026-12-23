import cv2,numpy as np,subprocess,sys
raw,out=sys.argv[1:3]; W,H=1080,1920; F=45000/1499
rd=subprocess.run(["ffmpeg","-v","error","-i",raw,"-vf","scale=1080:1920","-fps_mode","passthrough","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE).stdout
fr=np.frombuffer(rd,np.uint8).reshape(-1,H,W,3); N=len(fr); print(N)
# nama, ref t, pusat plate, templat (x,y,w,h), dari, hingga, kotak kabur
T=[("silver0",1.3,(90,1096),(95,1000,85,130),0,1.95,(110,50)),
   ("silver",25.0,(452,569),(440,460,85,140),24.5,25.83,(100,46)),
   ("blue",25.0,(690,511),(625,430,75,140),24.77,25.55,(100,46)),
   ("silver2",29.4,(65,896),(42,805,74,115),29.15,29.75,(90,46)),
   ]
pos={}
for n,t,(px,py),(x,y,w,h),a,b,box in T:
  r=round(t*F); g=lambda i:cv2.copyMakeBorder(cv2.cvtColor(fr[i],cv2.COLOR_BGR2GRAY),150,150,150,150,cv2.BORDER_REPLICATE)
  tm=g(r)[y+150:y+150+h,x+150:x+150+w]; p={r:(x,y,1.)}
  for d in(1,-1):
    i=r;cx,cy=x,y;v=(0,0)
    while a*F<=i+d<=b*F and 0<=i+d<N:
      i+=d; m=55; gx,gy=int(cx+v[0]),int(cy+v[1]); im=g(i)
      x0=max(0,gx+150-m);y0=max(0,gy+150-m); s=im[y0:gy+150+h+m,x0:gx+150+w+m]
      if s.shape[0]<h or s.shape[1]<w: break
      q=cv2.matchTemplate(s,tm,cv2.TM_CCOEFF_NORMED);_,sc,_,l=cv2.minMaxLoc(q)
      if sc>.5: nx,ny=l[0]+x0-150,l[1]+y0-150
      else: nx,ny=gx,gy
      v=(nx-cx,ny-cy) if sc>.5 else v; cx,cy=nx,ny; p[i]=(cx,cy,sc)
  pos[n]={i:(q[0]+px-x,q[1]+py-y,q[2],box) for i,q in p.items()}
  print(n,[(i,int(q[0]),int(q[1]),round(q[2],2)) for i,q in sorted(pos[n].items())][::2])
a=pos["silver"][774][:2]
pos["man"]={i:(np.interp(i,[774,780,787],[a[0],221,150]),np.interp(i,[774,780,787],[a[1],645,665]),1,(84,46)) for i in range(775,788)}
wr=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","45000/1499","-i","-","-i",raw,"-map","0:v","-map","1:a","-c:v","libx264","-crf","14","-preset","fast","-pix_fmt","yuv420p","-c:a","copy",out],stdin=subprocess.PIPE)
tiles=[]
for i in range(N):
  f=fr[i].copy(); o=fr[i].copy(); hit=0
  for n,p in pos.items():
    if i in p:
      cx,cy,sc,(bw,bh)=p[i];x0,x1=max(0,int(cx-bw/2)),min(W,int(cx+bw/2));y0,y1=int(cy-bh/2),int(cy+bh/2)
      if x1-x0<6: continue
      roi=f[y0:y1,x0:x1]; k=cv2.resize(cv2.resize(roi,(max(1,(x1-x0)//14),max(1,bh//14)),interpolation=cv2.INTER_AREA),(x1-x0,y1-y0),interpolation=cv2.INTER_LINEAR)
      f[y0:y1,x0:x1]=k; o[y0:y1,x0:x1]=k; hit=1
  if (hit or i>=round(28.9*F)) and i%2==0 and i>40:
    y=900 if i<200 else 380 if i<800 else 800
    c=o[y:y+320,0:900]; c=c[60:320,0:780]; c=cv2.resize(c,(546,182)); cv2.putText(c,f"{i/F:.2f}",(330,20),0,.6,(0,0,255),2); tiles.append(c)
  wr.stdin.write(f.tobytes())
wr.stdin.close();wr.wait()
while len(tiles)%4: tiles.append(tiles[0]*0)
cv2.imwrite(sys.argv[3],np.vstack([np.hstack(tiles[k:k+4]) for k in range(0,len(tiles),4)]))
