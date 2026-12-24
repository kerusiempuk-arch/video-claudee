"""Padam logo jenama lain pada seluar (massage_gun_merah sahaja) – isi dengan warna seluar.
Guna: .venv-style1/bin/python -I padam_logo.py raw_m.mp4 raw_b.mp4"""
import sys, subprocess, numpy as np, cv2
SRC, OUT = sys.argv[1:3]; W, H = 1080, 1920
K = lambda oy, rows: [(t, 380 + x * 2.4, oy + y * 2.4) for t, x, y in rows]
RANGES = [  # (masa, pusat x, pusat y) logo
    K(1050, [(5.4,121,30),(5.6,116,28),(5.8,121,34),(6.0,138,32),(6.2,156,36),(6.4,170,45),(6.6,175,59),(6.8,172,80),
             (7.0,166,100),(7.2,164,116),(7.4,161,130),(7.6,159,145),(7.8,173,160),(7.95,190,175)]),
    K(1500, [(24.7,266,45),(24.8,262,50),(24.97,255,55),(25.13,237,68),(25.3,213,90),(25.47,196,112),(25.63,189,130),(25.8,183,142),(25.97,175,148),
             (26.13,165,155),(26.3,166,157),(26.47,182,155),(26.63,196,162),(26.8,204,163),(26.97,212,165),(27.13,216,160),(27.3,223,150),
             (27.47,217,133),(27.63,223,135),(27.8,222,137),(27.97,222,150),(28.13,223,162),(28.3,225,173),(28.45,226,180)])]
def center(t):
    for r in RANGES:
        if r[0][0] <= t <= r[-1][0]:
            a = np.array(r); return np.interp(t, a[:,0], a[:,1]), np.interp(t, a[:,0], a[:,2])
fps = subprocess.check_output([*"ffprobe -v error -select_streams v:0 -show_entries stream=avg_frame_rate -of csv=p=0".split(), SRC], text=True).strip().strip(",")
F = eval(fps)
def frames():
    rd = subprocess.Popen(["ffmpeg","-v","error","-i",SRC,"-fps_mode","cfr","-r",fps,"-f","rawvideo","-pix_fmt","bgr24","-"], stdout=subprocess.PIPE)
    while len(b := rd.stdout.read(W*H*3)) == W*H*3: yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
R = 85
def roi_of(f, c):
    cx, cy = map(int, c); x0, x1, y0, y1 = max(0,cx-R), min(W,cx+R), max(0,cy-R), min(H,cy+R)
    roi = f[y0:y1, x0:x1]; grey = roi[:,:,0].astype(int) - roi[:,:,2] < 22   # bukan warna baju (biru)
    return roi, grey, x0, y0
# lulus 1: cari logo sebenar = gumpalan putih yang dikelilingi kain gelap, dekat kedudukan anggaran
found = []
for i, f in enumerate(frames()):
    c = center(i / F)
    if not c: continue
    roi, grey, x0, y0 = roi_of(f, c); mn = roi.min(2)
    m = cv2.morphologyEx(((mn > 125) & grey).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    n, lab, st, ce = cv2.connectedComponentsWithStats(m, connectivity=8); best = None
    for k in range(1, n):
        x, y, w, h, area = st[k]; d = np.hypot(ce[k][0]+x0-c[0], ce[k][1]+y0-c[1])
        if area < 60 or w > 62 or h > 72 or d > 58: continue
        blob = (lab == k).astype(np.uint8); ring = (cv2.dilate(blob, np.ones((13, 13), np.uint8)) - blob) > 0
        dark = (roi.max(2)[ring] < 95).mean(); score = dark - d / 200 + min(area, 600) / 3000
        if dark > .6 and (best is None or score > best[0]): best = (score, x+w/2+x0, y+h/2+y0, w, h)
    if best: found.append((i, *best[1:]))
P = np.array(found, float); print("logo dikesan", len(P))
def where(i):
    """kedudukan + saiz logo: dikesan / interpolasi (jurang ≤ 0.35 s); hujung julat = anggaran tangan"""
    j = np.argmin(abs(P[:,0] - i))
    lo, hi = P[P[:,0] <= i], P[P[:,0] >= i]
    if len(lo) and len(hi) and hi[0,0] - lo[-1,0] < .35 * F:
        return [np.interp(i, P[:,0], P[:,k]) for k in range(1, 5)]
    return [*center(i / F), 36, 44]
wr = subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",fps,"-i","-","-i",SRC,"-map","0:v","-map","1:a",
    "-c:v","libx264","-crf","14","-preset","veryfast","-pix_fmt","yuv420p","-c:a","copy",OUT], stdin=subprocess.PIPE)
for i, f in enumerate(frames()):
    if center(i / F):
        f = f.copy(); cx, cy, w, h = where(i)
        roi, grey, x0, y0 = roi_of(f, (cx, cy)); yy, xx = np.mgrid[y0:y0+roi.shape[0], x0:x0+roi.shape[1]]
        mask = ((abs(xx-cx) < w/2+7) & (abs(yy-cy) < h/2+7) & (roi.min(2) > 88) & grey).astype(np.uint8)
        mask = cv2.dilate(mask, np.ones((9, 9), np.uint8)) & (grey | (roi.min(2) < 120))
        if mask.any(): roi[:] = cv2.inpaint(roi, mask.astype(np.uint8), 4, cv2.INPAINT_TELEA)
    wr.stdin.write(f.tobytes())
wr.stdin.close(); wr.wait()
