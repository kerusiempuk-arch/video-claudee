"""Kaburkan jenama "RUNNI" pada mesin putih di latar (video test_pen sahaja), ikut gerakan + zoom.
Guna: .venv-style1/bin/python -I <fail ini> raw30.mp4 raw_b.mp4 check.jpg   (raw30 = 1080x1920, cfr 30)"""
import sys, subprocess, cv2, numpy as np
RAW, OUT, CHK = sys.argv[1:4]; W, H, F = 1080, 1920, 30
RANGES = [(22.0, 28.8), (31.1, 39.4)]
# rujukan: masa, pusat tombol (x,y) & jejari pada skala 540
REFS = [(35.0, 458, 316, 29), (24.5, 228, 366, 24), (31.4, 326, 321, 21), (37.6, 401, 475, 32), (23.2, 217, 398, 22), (34.0, 453, 353, 29)]
def frames():
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", RAW, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    while len(b := p.stdout.read(W*H*3)) == W*H*3: yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
G = {}
for i, f in enumerate(frames()):
    if any(a <= i/F <= b for a, b in RANGES):
        G[i] = cv2.cvtColor(cv2.resize(f, (540, 960), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
T = []
for t, x, y, r in REFS:
    g = G[round(t*F)]; hw = int(1.15*r); y0, y1 = int(y-2.1*r), int(y+.3*r)
    for s in (.8, .9, 1, 1.1, 1.22):
        T.append((cv2.resize(g[y0:y1, x-hw:x+hw], None, fx=s, fy=s), hw*s, 2.1*r*s, r*s))
pos = {}
for i, g in G.items():
    g = cv2.copyMakeBorder(g, 0, 0, 0, 60, cv2.BORDER_REPLICATE)
    best = (0,)
    for tp, dx, dy, r in T:
        _, m, _, l = cv2.minMaxLoc(cv2.matchTemplate(g, tp, cv2.TM_CCOEFF_NORMED))
        if m > best[0]: best = (m, l[0]+dx, l[1]+dy, r)
    pos[i] = best
ok = {i: p[1:] for i, p in pos.items() if p[0] > .62}
bad = [round(i/F, 2) for i in pos if i not in ok]; print("lemah:", bad)
def at(i):
    if i in ok: return ok[i]
    a = max((k for k in ok if k < i), default=None); b = min((k for k in ok if k > i), default=None)
    a2 = a is not None and i-a < 15; b2 = b is not None and b-i < 15
    if a2 and b2: w = (i-a)/(b-a); return tuple(u*(1-w)+v*w for u, v in zip(ok[a], ok[b]))
    return ok[a] if a2 else ok[b] if b2 else None
q = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-i", RAW,
    "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "copy", OUT], stdin=subprocess.PIPE)
tiles = []
for i, f in enumerate(frames()):
    p = at(i) if i in pos else None
    if p:
        x, y, r = [v*2 for v in p]; cx, cy = x, y-1.45*r
        a0, a1, b0, b1 = int(max(0, cx-1.0*r)), int(min(W, cx+1.0*r)), int(max(0, cy-.42*r)), int(min(H, cy+.42*r))
        if a1-a0 > 8:
            f = f.copy(); roi = f[b0:b1, a0:a1]
            # isi huruf gelap dengan putih sekeliling (closing) lalu lembutkan
            k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31))
            fill = cv2.GaussianBlur(cv2.morphologyEx(roi, cv2.MORPH_CLOSE, k), (0, 0), 9)
            M = np.zeros(roi.shape[:2], np.float32); M[7:-7, 7:-7] = 1; M = cv2.GaussianBlur(M, (0, 0), 4)[..., None]
            f[b0:b1, a0:a1] = (fill*M + roi*(1-M)).astype(np.uint8)
    q.stdin.write(f.tobytes())
    if i in pos and i % 6 == 0:
        c = cv2.resize(f[300:1140], (324, 252)); cv2.putText(c, f"{i/F:.1f} {pos[i][0]:.2f}", (4, 24), 0, .8, (0, 0, 255), 2); tiles.append(c)
q.stdin.close(); q.wait()
while len(tiles) % 9: tiles.append(np.zeros_like(tiles[0]))
cv2.imwrite(CHK, np.vstack([np.hstack(tiles[k:k+9]) for k in range(0, len(tiles), 9)]))
