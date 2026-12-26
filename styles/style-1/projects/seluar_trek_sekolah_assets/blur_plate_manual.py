# Kaburkan plate (kedudukan manual) untuk seluar_trek_sekolah: work/v1/raw.mp4 -> work/v1/raw_noplate.mp4 (jalan dari root repo)
import subprocess,numpy as np,cv2
R=[ # (bw,bh,[(t,cx,cy)...]) 
 (84,34,[(16.45,655,332),(16.6,662,331),(16.7,674,333),(16.8,682,333),(16.95,690,345)]),
 (64,36,[(18.25,362,552),(18.4,383,549),(18.5,384,547),(18.6,381,545),(18.8,370,543)]),
 (84,36,[(22.45,565,490),(22.55,552,482),(22.7,506,475),(22.85,480,473),(23.0,488,445),(23.15,498,433),(23.2,506,430),(23.28,518,425),(23.36,532,420),(23.42,545,418)]),
 (84,36,[(23.72,585,398),(23.82,600,389),(23.9,611,383),(23.94,619,380),(24.02,618,386),(24.14,597,397),(24.2,580,416),(24.24,560,430),(24.32,530,450)]),
 (64,36,[(25.53,82,596),(25.6,80,590),(25.7,79,579),(25.8,75,567),(25.9,69,561),(26.0,57,558),(26.1,42,558),(26.3,15,562)]),
 (56,36,[(31.2,60,600),(31.55,62,592),(32.1,66,584)]),
]
W,H=1080,1920
p=subprocess.Popen(['ffmpeg','-v','error','-i','work/v1/raw.mp4','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
o=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','60','-i','-','-i','work/v1/raw.mp4','-map','0:v','-map','1:a','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p','-c:a','copy','work/v1/raw_noplate.mp4'],stdin=subprocess.PIPE)
i=0
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3:break
    t=i/60; i+=1; f=None
    for bw,bh,a in R:
        ts=[q[0] for q in a]
        if ts[0]<=t<=ts[-1]:
            if f is None:f=np.frombuffer(b,np.uint8).reshape(H,W,3).copy()
            cx=np.interp(t,ts,[q[1] for q in a]);cy=np.interp(t,ts,[q[2] for q in a])
            x0,x1=max(0,int(cx-bw/2)),int(cx+bw/2);y0,y1=int(cy-bh/2),int(cy+bh/2)
            if x1-x0<8:continue
            r=f[y0:y1,x0:x1]; k=cv2.resize(cv2.resize(r,(4,2),interpolation=cv2.INTER_AREA),(x1-x0,y1-y0),interpolation=cv2.INTER_LINEAR)
            c=r.astype(int); skin=((c[...,2]>c[...,1]+12)&(c[...,1]>c[...,0]+3)&(c[...,2]>95)).astype(np.uint8)
            skin=cv2.morphologyEx(skin,cv2.MORPH_OPEN,np.ones((7,7),np.uint8))
            m=np.zeros(r.shape[:2],np.float32);m[3:-3,3:-3]=1;m=cv2.GaussianBlur(m,(7,7),0)*cv2.GaussianBlur((1-skin).astype(np.float32),(3,3),0)
            f[y0:y1,x0:x1]=(r*(1-m[...,None])+k*m[...,None]).astype(np.uint8)
    o.stdin.write(b if f is None else f.tobytes())
o.stdin.close();o.wait();print(i)
