"""Style 4 – kaburkan label jenama pada botol/bekas HIJAU di latar (sabun pinggan dsb.) ikut WARNA, tanpa jejak.

Sesuai bila kamera banyak bergerak / zoom dan blur_label.py susah menjejak. Topeng = cecair/plastik hijau pekat + sekitarnya;
kulit (tangan di depan) dan penutup botol tak dikaburkan. Hanya 2/3 atas frame. Untuk video 1080x1920 (output 30 fps), audio disalin.
Jangan guna kalau PRODUK sendiri hijau. Warna lain -> tools/blur_label.py.

Guna (dari root repo): .venv-style1/bin/python styles/style-4/tools/blur_green.py <raw.mp4> <raw_b.mp4>
Guna raw_b.mp4 sebagai RAW untuk build + cover. LIHAT frame (3 fps) – pastikan label tak terbaca. Contoh: projects/paip_sinki_berkembar.py.
"""
import cv2,numpy as np,subprocess,sys
if len(sys.argv)!=3: sys.exit(__doc__)
R,O=sys.argv[1:3];W,H=1080,1920
p=subprocess.Popen(["ffmpeg","-v","error","-i",R,"-fps_mode","cfr","-r","30","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
q=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",R,"-map","0:v","-map","1:a?","-c:v","libx264","-crf","14","-preset","veryfast","-g","15","-pix_fmt","yuv420p","-c:a","copy",O],stdin=subprocess.PIPE)
E=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
while len(b:=p.stdout.read(W*H*3))==W*H*3:
    f=np.frombuffer(b,np.uint8).reshape(H,W,3); s=cv2.resize(f,(270,480),interpolation=cv2.INTER_AREA); h=cv2.cvtColor(s,cv2.COLOR_BGR2HSV)
    g=cv2.inRange(h,(40,165,30),(85,255,255)); g[330:]=0; g=cv2.morphologyEx(g,cv2.MORPH_OPEN,E(3))
    n,l,st,ce=cv2.connectedComponentsWithStats(g); m=np.zeros_like(g)
    for k in range(1,n):
        # penutup botol (hijau, tiada tulisan) = komponen dengan hijau lain di bawahnya -> biar
        cap=sum(st[j,4] for j in range(1,n) if 12<ce[j][1]-ce[k][1]<140 and abs(ce[j][0]-ce[k][0])<30)>.8*st[k,4]
        x,y,w,h_,ar=st[k]; strip=w>2.2*h_   # jalur lebar nipis = tepi tub; label di bawahnya
        if ar<=45 or cap or (ar<100 and not strip and w>.9*h_): continue   # serpihan kecil / penutup botol
        m[l==k]=255
        if strip: m[y:min(330,y+int(w*.9)),x:x+w]=255
    if m.any():
        m=cv2.dilate(cv2.morphologyEx(cv2.copyMakeBorder(m,20,20,20,20,cv2.BORDER_CONSTANT),cv2.MORPH_CLOSE,E(17))[20:-20,20:-20],E(9))
        # penuhkan setiap bekas (hull) + ruang tepi supaya huruf putih/gelap/oren pada label turut tertutup
        for c in cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[0]: cv2.fillConvexPoly(m,cv2.convexHull(c),255)
        m=cv2.dilate(m,E(7))
        sk=cv2.inRange(h,(0,60,20),(14,190,215)); sk=cv2.morphologyEx(sk,cv2.MORPH_OPEN,E(7)); m[sk>0]=0
        a=cv2.GaussianBlur(cv2.resize(m,(W,H)).astype(np.float32)/255,(0,0),5)[...,None]
        # purata berwajaran dalam topeng sahaja -> warna paip/tangan tak meleleh masuk
        sm=(m>0).astype(np.float32); num=cv2.GaussianBlur(s.astype(np.float32)*sm[...,None],(0,0),9); den=cv2.GaussianBlur(sm,(0,0),9)[...,None]+1e-3
        bl=cv2.resize(num/den,(W,H)); f=np.clip(bl*a+f*(1-a),0,255).astype(np.uint8)
    q.stdin.write(f.tobytes())
q.stdin.close();q.wait()
