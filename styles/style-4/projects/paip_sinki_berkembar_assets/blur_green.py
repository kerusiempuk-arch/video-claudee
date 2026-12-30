# Kabur label botol/tub hijau di latar (tanpa jejak): topeng = cecair hijau pekat + sekitarnya, tolak kulit
import cv2,numpy as np,subprocess,sys
R,O=sys.argv[1:3];W,H=1080,1920
p=subprocess.Popen(["ffmpeg","-v","error","-i",R,"-fps_mode","cfr","-r","30","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
q=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",R,"-map","0:v","-map","1:a","-c:v","libx264","-crf","14","-preset","veryfast","-g","15","-pix_fmt","yuv420p","-c:a","copy",O],stdin=subprocess.PIPE)
E=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
while len(b:=p.stdout.read(W*H*3))==W*H*3:
    f=np.frombuffer(b,np.uint8).reshape(H,W,3); s=cv2.resize(f,(270,480),interpolation=cv2.INTER_AREA); h=cv2.cvtColor(s,cv2.COLOR_BGR2HSV)
    g=cv2.inRange(h,(40,165,30),(85,255,255)); g[330:]=0; g=cv2.morphologyEx(g,cv2.MORPH_OPEN,E(3))
    n,l,st,ce=cv2.connectedComponentsWithStats(g); m=np.zeros_like(g)
    for k in range(1,n):
        # penutup botol (hijau, tiada tulisan) = komponen kecil di atas komponen yang jauh lebih besar -> biar
        cap=any(st[j,4]>2.5*st[k,4] and 15<ce[j][1]-ce[k][1]<90 and abs(ce[j][0]-ce[k][0])<30 for j in range(1,n))
        if st[k,4]>45 and not cap: m[l==k]=255
    if m.any():
        m=cv2.dilate(cv2.morphologyEx(cv2.copyMakeBorder(m,20,20,20,20,cv2.BORDER_CONSTANT),cv2.MORPH_CLOSE,E(17))[20:-20,20:-20],E(9))
        sk=cv2.inRange(h,(0,60,20),(14,190,215)); sk=cv2.morphologyEx(sk,cv2.MORPH_OPEN,E(7)); m[sk>0]=0
        a=cv2.GaussianBlur(cv2.resize(m,(W,H)).astype(np.float32)/255,(0,0),5)[...,None]
        # purata berwajaran dalam topeng sahaja -> warna paip/tangan tak meleleh masuk
        sm=(m>0).astype(np.float32); num=cv2.GaussianBlur(s.astype(np.float32)*sm[...,None],(0,0),9); den=cv2.GaussianBlur(sm,(0,0),9)[...,None]+1e-3
        bl=cv2.resize(num/den,(W,H)); f=np.clip(bl*a+f*(1-a),0,255).astype(np.uint8)
    q.stdin.write(f.tobytes())
q.stdin.close();q.wait()
