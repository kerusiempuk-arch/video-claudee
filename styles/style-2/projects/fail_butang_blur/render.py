import cv2,json,numpy as np,subprocess
T=json.load(open('tracks.json'));W,H=1080,1920
r=subprocess.Popen(["ffmpeg","-nostdin","-v","error","-i","../raw.mp4","-vf","scale=1080:1920","-r","30","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
w=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","30","-i","-","-i","../raw.mp4","-map","0:v","-map","1:a","-c:v","libx264","-preset","fast","-crf","13","-pix_fmt","yuv420p","-c:a","copy","../raw_blur.mp4"],stdin=subprocess.PIPE)
f=0
while True:
    b=r.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    im=np.frombuffer(b,np.uint8).reshape(H,W,3); k=str(f); qs=[(n,np.float32(T[n][k])) for n in("pink","label") if k in T[n]]
    if qs:
        m=np.zeros((H,W),np.uint8)
        for n,q in qs:
            a=np.zeros_like(m); cv2.fillPoly(a,[np.int32(q)],255)
            if n=="label": a=cv2.dilate(a,np.ones((19,19),np.uint8))
            else:
                h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); pk=((h[...,0]>145)&(h[...,1]>70)).astype(np.uint8)*255
                pk=cv2.morphologyEx(pk,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); a[pk>0]=0
            m|=a
        ys,xs=np.where(m); y0,y1,x0,x1=max(0,ys.min()-90),min(H,ys.max()+90),max(0,xs.min()-90),min(W,xs.max()+90)
        im=im.copy(); roi=im[y0:y1,x0:x1].astype(np.float32); mm=m[y0:y1,x0:x1].astype(np.float32)/255
        # kabur ternormal: warna luar kawasan (flap pink, baju) tak meresap masuk
        den=cv2.GaussianBlur(mm,(0,0),20)+1e-4
        bl=cv2.GaussianBlur(roi*mm[...,None],(0,0),20)/den[...,None]
        al=np.clip(cv2.GaussianBlur(mm,(0,0),3),0,1)[...,None]
        im[y0:y1,x0:x1]=np.clip(roi*(1-al)+bl*al,0,255).astype(np.uint8)
    w.stdin.write(im.tobytes()); f+=1
w.stdin.close(); w.wait(); print(f)
