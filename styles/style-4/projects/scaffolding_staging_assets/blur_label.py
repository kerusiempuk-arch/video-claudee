"""Kaburkan label JOTUN (petak oren + tulisan di bawahnya) pada tong cat, SEBELUM build.py.
Guna: .venv-style1/bin/python -I <fail ini> <raw.mp4> <out.mp4> <check.jpg> [--check-only]
Petak oren dikesan ikut warna setiap frame (tiada hanyut), beberapa tong serentak; celah <= 0.4 s disambung.
"""
import subprocess, sys
import cv2, numpy as np
RAW, OUT, CHECK = sys.argv[1:4]
W, H, FPS = 1080, 1920, 30


def frames(w, h):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", RAW, "-vf", f"scale={w}:{h}:flags=area", "-f", "rawvideo",
                          "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    while len(b := p.stdout.read(w * h * 3)) == w * h * 3:
        yield np.frombuffer(b, np.uint8).reshape(h, w, 3)


def detect(f):
    """f = 360x640 → [(x0, y0, x1, y1)] petak oren, skala penuh."""
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
    m = cv2.inRange(hsv, (7, 185, 110), (24, 255, 255))
    m[:200] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 13), np.uint8))
    n, _, st, _ = cv2.connectedComponentsWithStats(m)
    return [tuple(int(v) * 3 for v in (x, y, x + w, y + h)) for x, y, w, h, a in st[1:] if a >= 22 and h >= 4]


small = list(frames(360, 640))
N = len(small)
det = [detect(f) for f in small]
# jejak: padankan kotak antara frame, sambung celah pendek
tracks = []
for i, bs in enumerate(det):
    for b in bs:
        c = np.array([(b[0] + b[2]) / 2, (b[1] + b[3]) / 2])
        best = None
        for t in tracks:
            j = max(t)
            if j < i and i - j <= 12:
                p = t[j]
                d = np.hypot(*(c - [(p[0] + p[2]) / 2, (p[1] + p[3]) / 2]))
                if d < 90 + 45 * (i - j) and (best is None or d < best[0]):
                    best = (d, t)
        if best:
            best[1][i] = b
        else:
            tracks.append({i: b})
tracks = [t for t in tracks if len(t) >= 2]
boxes = [[] for _ in range(N)]
for t in tracks:
    k = sorted(t)
    xs = np.arange(max(0, k[0] - 4), min(N, k[-1] + 5))       # 4 frame sebelum/selepas (masuk/keluar frame)
    arr = np.stack([np.interp(xs, k, [t[i][c] for i in k]) for c in range(4)], 1)
    for i, b in zip(xs, arr):
        near = arr[max(0, i - xs[0] - 2):i - xs[0] + 3]       # gabung ±2 frame → tak berkelip
        boxes[i].append((near[:, 0].min(), near[:, 1].min(), near[:, 2].max(), near[:, 3].max()))
    print(f"jejak {k[0]/FPS:.2f}-{k[-1]/FPS:.2f}s  {len(k)} frame  kotak {t[k[len(k)//2]]}")


def area(b, smin=0):
    x0, y0, x1, y1 = b
    w = max(x1 - x0, 1)
    h = y1 - y0
    s = max(w, 2.0 * h, smin)
    if smin and x1 - x0 < .8 * s: x1 = x0 + s      # serpihan label di celah jari → anggap label penuh
    if x0 <= 6: x0 = x1 - s
    if x1 >= W - 6: x1 = x0 + s
    return max(0, int(x0 - .14 * s)), max(0, int(y0 - .05 * s)), min(W, int(x1 + .16 * s)), min(H, int(y1 + .52 * s))


def skin(f):
    """topeng tangan (tompok kulit besar) – jangan kaburkan jari yang menunjuk lubang laras."""
    hsv = cv2.cvtColor(cv2.resize(f, (360, 640), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2HSV)
    m = cv2.inRange(hsv, (0, 85, 60), (14, 182, 235)) | cv2.inRange(hsv, (172, 85, 60), (180, 182, 235))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    m = np.isin(lab, [i for i in range(1, n) if st[i][4] > 1500]).astype(np.uint8)
    oren = cv2.dilate(cv2.inRange(hsv, (7, 185, 110), (24, 255, 255)), np.ones((5, 5), np.uint8))
    m[oren > 0] = 0
    return cv2.GaussianBlur(cv2.resize(m.astype(np.float32), (W, H)), (0, 0), 3)


def blur(f, b, hand=None, smin=0):
    x0, y0, x1, y1 = area(b, smin)
    w, h = x1 - x0, y1 - y0
    if w < 12 or h < 12:
        return
    r = f[y0:y1, x0:x1]
    k = max(14, w // 7)
    sm = cv2.resize(r, (max(1, w // k), max(1, h // k)), interpolation=cv2.INTER_AREA)
    soft = cv2.GaussianBlur(cv2.resize(sm, (w, h), interpolation=cv2.INTER_LINEAR), (0, 0), k / 2)
    m = np.zeros((h + 40, w + 40), np.float32)
    # tepi lembut, kecuali di sempadan frame
    a0, a1 = (0 if x0 == 0 else 28), (w + 40 if x1 == W else w + 12)
    c0, c1 = (0 if y0 == 0 else 28), (h + 40 if y1 == H else h + 12)
    m[c0:c1, a0:a1] = 1
    m = cv2.GaussianBlur(m, (0, 0), 5)[20:-20, 20:-20, None]
    if hand is not None:
        m = m * (1 - hand[y0:y1, x0:x1, None])
    f[y0:y1, x0:x1] = (soft * m + r * (1 - m)).astype(np.uint8)


tiles = []
q = None
if "--check-only" not in sys.argv:
    q = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-i", RAW, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "14", "-preset", "veryfast",
                          "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                          "-vf", "scale=out_color_matrix=bt709", "-c:a", "copy", OUT], stdin=subprocess.PIPE)
    src = frames(W, H)
else:
    src = (cv2.resize(f, (W, H)) if i % 12 == 0 else f for i, f in enumerate(small))
for i, f in enumerate(src):
    if q or i % 12 == 0:
        f = f.copy()
        hand = skin(f) if 20.0 < i / FPS < 25.3 else None      # hanya shot dekat kaki perancah
        for b in boxes[i]:
            blur(f, b, hand, 250 if 22.3 < i / FPS < 24.0 else 0)
    if q:
        q.stdin.write(f.tobytes())
    if i % 12 == 0:
        g = cv2.resize(f, (150, 267), interpolation=cv2.INTER_AREA)
        cv2.putText(g, f"{i/FPS:.1f}", (4, 18), 0, .55, (0, 255, 255), 2)
        tiles.append(g)
if q:
    q.stdin.close(); q.wait()
while len(tiles) % 12:
    tiles.append(np.zeros_like(tiles[0]))
cv2.imwrite(CHECK, np.vstack([np.hstack(tiles[k:k + 12]) for k in range(0, len(tiles), 12)]))
