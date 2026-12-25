"""Kaburkan label botol di rak latar (kiri bawah) – khas video backpack.
Guna: .venv-style1/bin/python -I <skrip> raw.mp4 raw_blur.mp4 check.jpg
Poligon kawasan botol setiap 0.5 s (skala 322x453 = 540x760 px kiri bawah frame), diselang guna jarak bertanda;
piksel beg (kebiruan) dikecualikan supaya produk kekal tajam."""
import sys, subprocess, cv2, numpy as np
RAW, OUT, CHK = sys.argv[1:4]
B = 453
def s(top, a, b): return [(0, top), (a, top), (b, B), (0, B)]
K = [s(320,265,265), s(325,240,240), s(335,220,220), s(335,195,195), s(330,195,195), s(315,180,180), s(290,170,175), s(280,150,150),
 s(265,140,140), s(265,160,160), s(260,170,170), s(270,160,165), s(305,120,125), s(365,110,115), None, s(375,80,80),
 s(285,130,130), [(0,190),(95,190),(95,270),(185,270),(185,330),(0,420)],
 [(0,125),(150,125),(170,190),(225,200),(225,300),(0,400)], [(0,115),(205,115),(215,310),(0,420)],
 [(0,95),(150,95),(185,200),(180,280),(0,420)], [(0,100),(65,100),(95,180),(100,250),(60,270),(0,370)],
 [(0,50),(90,50),(120,130),(155,190),(150,250),(0,350)], [(0,75),(50,75),(60,150),(110,200),(110,250),(0,330)],
 [(0,80),(30,80),(45,180),(85,240),(85,280),(0,350)], [(0,35),(110,35),(130,130),(150,180),(150,220),(0,330)],
 [(0,85),(55,85),(60,190),(90,240),(85,290),(0,330)], None, None, None, None, None,
 [(0,75),(60,75),(130,170),(115,250),(0,320)], [(0,50),(75,50),(140,130),(140,215),(0,320)],
 [(0,85),(100,85),(165,160),(165,270),(0,370)], [(0,195),(80,195),(130,290),(125,370),(0,440)],
 s(330,50,90), s(365,60,85), s(345,80,115), s(340,130,145),
 s(315,155,180), s(290,170,180), s(305,180,195), s(305,250,260), s(300,270,285), s(285,270,275), s(285,215,225), s(280,215,215),
 [(0,265),(165,265),(180,330),(180,B),(0,B)], s(260,165,170), s(255,150,170), s(240,165,175), s(250,175,175), s(265,165,178), s(280,170,165), s(280,175,180),
 s(295,185,190), s(285,215,230), s(285,235,245), s(290,235,245), s(305,240,250), s(315,215,230), s(305,220,230),
 [(0,290),(90,295),(180,380),(190,B),(0,B)], [(0,295),(60,295),(130,345),(200,380),(205,B),(0,B)]]
T = {i/2: p for i, p in enumerate(K)}
for q in (11.5, 13.0, 17.0, 17.5): del T[q]     # kamera laju: kunci tepat di bawah
T[10.5] = [(0,60),(117,60),(150,162),(150,298),(140,317),(0,346)]
T.update({10.40: [(0,94),(117,94),(165,162),(194,298),(175,317),(0,346)], 11.47: [(0,45),(78,45),(120,103),(125,200),(100,240),(0,278)],
 12.80: [(0,16),(87,16),(120,123),(150,142),(140,240),(0,298)], 13.07: [(0,26),(87,26),(125,103),(135,210),(0,269)],
 13.33: [(0,30),(40,30),(50,230),(0,250)], 17.07: [(0,55),(97,55),(175,200),(175,317),(0,385)],
 17.33: [(0,45),(107,75),(165,152),(165,298),(0,375)], 17.60: [(0,115),(100,145),(155,220),(155,385),(0,438)]})
W, H, CW, CH, Y0 = 1080, 1920, 600, 880, 1040
def sdf(p):
    m = np.zeros((CH//2, CW//2), np.uint8)
    if p is None: return np.full(m.shape, -60, np.float32)
    q = np.array(p, float) * (540/322); q[:, 1] += 1160 - Y0
    q[q[:, 0] < 1, 0] = -40; q[q[:, 1] > CH - 3, 1] = CH + 60   # tepi frame dikira dalam kawasan
    pad = 40; m = np.zeros((CH//2 + 2*pad, CW//2 + 2*pad), np.uint8)
    cv2.fillPoly(m, [np.round(q/2 + pad).astype(np.int32)], 1)
    d = cv2.distanceTransform(m, cv2.DIST_L2, 5) - cv2.distanceTransform(1 - m, cv2.DIST_L2, 5)
    return d[pad:-pad, pad:-pad].astype(np.float32)
TS = sorted(T); S = [sdf(T[q]) for q in TS]
FPS = 30
r = subprocess.Popen(["ffmpeg","-v","error","-i",RAW,"-vf",f"fps={FPS},scale={W}:{H}","-f","rawvideo","-pix_fmt","bgr24","-"], stdout=subprocess.PIPE)
o = subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",RAW,
  "-map","0:v","-map","1:a","-c:v","libx264","-crf","14","-preset","veryfast","-pix_fmt","yuv420p","-c:a","copy",OUT], stdin=subprocess.PIPE)
tiles, i = [], 0
while len(b := r.stdout.read(W*H*3)) == W*H*3:
    f = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy(); t = i / FPS
    k = float(np.interp(t, TS, range(len(TS)))); a = int(k); c = min(a + 1, len(S) - 1); d = S[a]*(1 - k + a) + S[c]*(k - a)
    if d.max() > 0:
        roi = f[Y0:Y0+CH, :CW]; h = cv2.resize(roi, (CW//2, CH//2), interpolation=cv2.INTER_AREA).astype(np.float32)
        sm = cv2.GaussianBlur(h, (0, 0), 1.5)
        bag = ((sm[..., 0] - sm[..., 2] > 7) & (sm[..., 0] >= sm[..., 1] - 1) & (sm.max(2) > 45)).astype(np.uint8)
        bag = cv2.morphologyEx(bag, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
        n, l, st, _ = cv2.connectedComponentsWithStats(bag)          # tompok kecil (label putih) bukan beg
        bag = np.isin(l, [j for j in range(1, n) if st[j, 4] > 700]).astype(np.uint8)
        bag = cv2.dilate(bag, np.ones((3, 3), np.uint8))
        w = (1 - bag).astype(np.float32)
        den = cv2.GaussianBlur(w, (0, 0), 11)[..., None] + 1e-3
        bl = cv2.GaussianBlur(h * w[..., None], (0, 0), 11) / den
        m = np.clip((d + 8) / 10, 0, 1) * w; m = cv2.GaussianBlur(m, (0, 0), 1.2) * w
        M = cv2.resize(m, (CW, CH))[..., None]; BL = cv2.resize(bl, (CW, CH))
        roi[:] = (BL * M + roi * (1 - M)).clip(0, 255).astype(np.uint8)
    if i % (3 if 10.1 < t < 13.7 or 16.7 < t < 18 else 15) == 0: tiles.append(cv2.putText(cv2.resize(f[Y0:, :CW], (200, 293)), f"{t:.2f}", (4, 20), 0, .6, (0, 0, 255), 2))
    o.stdin.write(f.tobytes()); i += 1
o.stdin.close(); o.wait()
n = 14
while len(tiles) % n: tiles.append(np.zeros_like(tiles[0]))
R = [np.hstack(tiles[j:j+n]) for j in range(0, len(tiles), n)]
for q in range(0, len(R), 5): cv2.imwrite(CHK.replace(".jpg", f"{q//5}.jpg"), np.vstack(R[q:q+5]))
