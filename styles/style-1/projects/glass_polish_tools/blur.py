import cv2,numpy as np,json,glob,subprocess
R="work/baru/"; d={}
for f in glob.glob(R+"pr_*.json"): d.update({int(k):v for k,v in json.load(open(f)).items()})
pts=[float(x.strip(",")) for x in subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries","frame=pts_time","-of","csv=p=0",R+"raw.mp4"],capture_output=True,text=True).stdout.split() if x.strip(",")]
print(len(pts),pts[0],pts[1000]-1000/30,pts[-1])
o=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","30","-i","-","-i",R+"raw.mp4","-map","0:v","-map","1:a","-c:v","libx264","-crf","14","-preset","veryfast","-pix_fmt","yuv420p","-c:a","copy",R+"raw_noplate.mp4"],stdin=subprocess.PIPE)
c=cv2.VideoCapture(R+"raw.mp4"); n=0
for i in range(len(pts)):
    ok,f=c.read()
    if not ok: break
    if f.shape[1]>f.shape[0]: f=cv2.rotate(f,cv2.ROTATE_90_CLOCKWISE)
    if i in d:
        q=np.float32(d[i][:8]).reshape(4,2); m0=q.mean(0); q=m0+(q-m0)*1.04
        x0,y0=np.maximum(q.min(0).astype(int)-12,0); x1,y1=np.minimum(q.max(0).astype(int)+12,[1080,1920])
        if x1-x0>4 and y1-y0>4:
            r=f[y0:y1,x0:x1]; h,w=r.shape[:2]; m=np.zeros((h,w),np.float32)
            cv2.fillPoly(m,[np.int32(q-[x0,y0])],1.0)
            hs=cv2.cvtColor(cv2.medianBlur(r,9),cv2.COLOR_BGR2HSV)
            sk=((hs[...,0]<18)&(hs[...,1]>75)&(hs[...,2]>70)).astype(np.uint8); sk=cv2.morphologyEx(sk,cv2.MORPH_OPEN,np.ones((25,25),np.uint8))
            m=cv2.GaussianBlur(m*(1-sk),(0,0),3)[...,None]
            # latar plate dibina drpd piksel dalam poligon sahaja
            sm=cv2.GaussianBlur(cv2.resize(cv2.resize(r,(max(1,w//60),max(1,h//45)),interpolation=cv2.INTER_AREA),(w,h),interpolation=cv2.INTER_LINEAR),(0,0),14)
            f[y0:y1,x0:x1]=(r*(1-m)+sm*m).astype(np.uint8)
    nx=pts[i+1] if i+1<len(pts) else pts[i]+1/30
    while n/30<nx-pts[0]-1e-3: o.stdin.write(f.tobytes()); n+=1
o.stdin.close(); o.wait(); print("frame out",n)
