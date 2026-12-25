# Kabur bungkusan jenama lain di rak (untuk projects/pelekat_serangga_dapur.py): raw.mp4 → raw_b.mp4 (RAW untuk build)
import cv2,numpy as np,subprocess
W,H=1080,1920;R="work/pelekat_serangga_dapur/raw.mp4";O="work/pelekat_serangga_dapur/raw_b.mp4"
K="""7.6 175 20 270;8 175 20 270;8.4 175 15 270;8.8 170 15 270;9.2 150 20 280;9.6 285 80 380;10 295 90 380;10.4 300 98 380;10.8 283 95 380;11.2 283 98 380;11.6 280 95 380;12 285 112 380;12.4 285 112 380
12.8 228 108 385;13 226 118 370;13.2 232 122 350;13.6 226 118 345;14 220 106 345;14.4 230 78 345;14.8 236 50 350;15.2 245 50 350;15.6 250 55 350;16 218 64 310;16.4 212 84 310;16.8 206 92 315;17.2 195 92 300;17.6 200 78 295;18 160 50 290;18.4 158 50 285;18.8 132 64 240;19.2 130 64 235;19.6 130 48 235
20 112 45 225;20.2 118 42 225;20.4 132 40 225;20.65 138 40 220;20.85 140 40 210;21.05 112 45 205;21.2 92 48 195;21.6 90 48 195;22 88 54 190;22.2 88 66 195;22.4 88 66 195;22.8 85 40 180""".replace("\n",";")
K=np.array([list(map(float,l.split())) for l in K.split(";")])
p=subprocess.Popen(["ffmpeg","-v","error","-i",R,"-fps_mode","cfr","-r","30","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
q=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","30","-i","-","-i",R,"-map","0:v","-map","1:a","-c:v","libx264","-crf","14","-preset","veryfast","-pix_fmt","yuv420p","-c:a","copy",O],stdin=subprocess.PIPE)
i=0;yy=np.arange(H)
while len(b:=p.stdout.read(W*H*3))==W*H*3:
    t=i/30;i+=1
    if K[0,0]<=t<=K[-1,0]:
        f=np.frombuffer(b,np.uint8).reshape(H,W,3).copy()
        T,X,B=[np.interp(t,K[:,0],K[:,j])*2 for j in(1,2,3)];T+=1200;B+=1200;X=int(X)
        y0,y1=max(0,int(T)),min(H,int(B));x1=X+16
        Z=f[max(0,y0-40):y1+0,0:x1+40]
        s=cv2.resize(Z,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA);s=cv2.GaussianBlur(s,(0,0),8)
        g=cv2.resize(s,(Z.shape[1],Z.shape[0]))[y0-max(0,y0-40):,:x1]
        m=np.minimum(1,np.minimum((np.arange(x1)[::-1]/16)[None],np.minimum((np.arange(y1-y0)/14)[:,None],((B-np.arange(y0,y1))/14)[:,None])))[...,None].clip(0,1)
        f[y0:y1,:x1]=(f[y0:y1,:x1]*(1-m)+g*m).astype(np.uint8);b=f.tobytes()
    q.stdin.write(b)
q.stdin.close();q.wait();print(i)
