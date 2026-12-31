"""Style 4 – kaburkan label jenama pada BALDI (atau logo kecil) yang dicari semula dalam SETIAP frame, SEBELUM build.py.

Beza dengan blur_label.py (jejak dari satu frame rujukan, tersasar bila kamera banyak bergerak): alat ini cari penutup
baldi (templat, beberapa skala) di seluruh frame, jadi baldi boleh keluar masuk frame. Badan baldi di bawah penutup dikabur.
Audio disalin. Warna kekal bt709. Untuk video 1080x1920.

Guna (dari root repo):
  .venv-style1/bin/python -I styles/style-4/tools/blur_bucket.py raw.mp4 raw_blur.mp4 chk.jpg \\
      --lid 23.0:212,1519,269,178 [--lid 34.0:253,1398,306,210] [--logo 23.0:858,1550,84,72:18.6,26.2] \\
      [--key "38.3:213,1670,477,1915;38.6:354,1400,622,1655"] [--skip 29.2,33.1] [--min 0.7]

  --lid   T:x,y,w,h        penutup + rim putih baldi pada saat T (ASAL). Satu untuk setiap rupa baldi
  --logo  T:x,y,w,h:A,B    logo kecil (cth. pada seluar), dicari antara saat A–B sahaja
  --key   t:x0,y0,x1,y1;…  kotak kabur MANUAL (dua bucu) antara saat pertama & akhir, untuk penutup yang tiada dalam frame,
                           di tepi skrin, terlindung kaki, atau kamera laju (ulang --key untuk objek lain)
  --skip  A,B              abaikan kesan --lid antara saat A–B (salah kesan pada tangan/baju)
  chk     LIHAT: 5 frame/saat (bahagian bawah; frame dalam julat --key penuh). Label masih nampak → tambah --key.
Contoh kes sukar: projects/scaffolding_lipat.py.
"""
import argparse, subprocess
from concurrent.futures import ThreadPoolExecutor
import cv2, numpy as np
cv2.setNumThreads(1)
ap = argparse.ArgumentParser()
for n in ("raw", "out", "check"): ap.add_argument(n)
ap.add_argument("--lid", action="append", default=[])
ap.add_argument("--logo", action="append", default=[])
ap.add_argument("--key", action="append", default=[])
ap.add_argument("--skip", action="append", default=[])
ap.add_argument("--min", type=float, default=0.70)
a = ap.parse_args()
if not (a.lid or a.logo or a.key): ap.error("perlu sekurang-kurangnya satu --lid, --logo atau --key")
W, H, FPS = 1080, 1920, 30
nums = lambda s: [float(v) for v in s.split(",")]

def frames():
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", a.raw, "-fps_mode", "cfr", "-r", str(FPS), "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    while len(b := p.stdout.read(W * H * 3)) == W * H * 3: yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
def small(f, q): return cv2.cvtColor(cv2.resize(f, (W // q, H // q), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
def template(t, box, q):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", a.raw, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    x, y, w, h = (int(v) // q for v in box)
    return small(np.frombuffer(b, np.uint8).reshape(H, W, 3), q)[y:y + h, x:x + w]
def search(g, T, q, scales, n):
    """n padanan terbaik (skor, x, y, w, h) dalam piksel penuh; frame ditambah tepi supaya objek separuh keluar masih dijumpai."""
    P = 60; s = cv2.copyMakeBorder(g, 0, P, P, P, cv2.BORDER_REPLICATE); c = []
    for k in scales:
        t = cv2.resize(T, None, fx=k, fy=k); h, w = t.shape
        r = cv2.matchTemplate(s, t, cv2.TM_CCOEFF_NORMED)
        for _ in range(n):
            _, m, _, l = cv2.minMaxLoc(r); c.append((m, (l[0] - P) * q, l[1] * q, w * q, h * q))
            r[max(0, l[1] - h // 2):l[1] + h // 2 + 1, max(0, l[0] - w // 2):l[0] + w // 2 + 1] = -1
    return c

LID = [(template(float(t), nums(b), 4)) for t, b in (v.split(":") for v in a.lid)]
LOGO = [(template(float(t), nums(b), 2), *nums(r)) for t, b, r in (v.split(":") for v in a.logo)]
SKIP = [nums(s) for s in a.skip]
KEYS = [np.array([[float(t), *nums(b)] for t, b in (k.split(":") for k in v.split(";"))]) for v in a.key]

def detect(arg):
    i, f = arg; t = i / FPS; lids, logos = [], []
    if LID and not any(A <= t <= B for A, B in SKIP):
        g = small(f, 4); c = sorted((d for T in LID for d in search(g, T, 4, (.8, .9, 1, 1.1, 1.22, 1.35), 2)), reverse=True)
        for d in c:
            if d[0] >= a.min and all(abs(d[1] - e[1]) > .5 * e[3] or abs(d[2] - e[2]) > .7 * e[4] for e in lids): lids.append(d)
    for T, A, B in LOGO:
        if A <= t <= B:
            d = max(search(small(f, 2), T, 2, (.7, .85, 1, 1.15, 1.35), 1)); logos.append(d[1:] if d[0] >= a.min else None)
        else: logos.append(None)
    return [d[1:] for d in lids], logos
def stream():
    with ThreadPoolExecutor(4) as ex:           # hantar sedikit demi sedikit (memori)
        buf = []
        for x in enumerate(frames()):
            buf.append(x)
            if len(buf) == 32: yield from ex.map(detect, buf); buf = []
        yield from ex.map(detect, buf)
D = list(stream()); N = len(D)
lerp = lambda p, q, k: tuple(np.array(p) + (np.array(q) - np.array(p)) * k)
box = [[] for _ in range(N)]

def body(l): x, y, w, h = l; return (x - .04 * w, y + h - .12 * w, x + 1.04 * w, y + h + .86 * w, 26)
for i in range(N):
    for l in D[i][0]: box[i].append(body(l))
    # jurang ≤ 12 frame: sambung ke penutup terdekat pada kesan berikutnya
    for l in D[i][0]:
        near = lambda j: min((m for m in D[j][0] if abs(m[0] - l[0]) < 60 * (j - i) + 60 and abs(m[1] - l[1]) < 60 * (j - i) + 60),
                             key=lambda m: abs(m[0] - l[0]) + abs(m[1] - l[1]), default=None)
        for j in range(i + 1, min(N, i + 13)):
            m = near(j)
            if m is not None:
                for k in range(i + 1, j): box[k].append(body(lerp(l, m, (k - i) / (j - i))))
                break
for n in range(len(LOGO)):
    d = {i: D[i][1][n] for i in range(N) if D[i][1][n]}; ks = sorted(d)
    for p, q in zip(ks, ks[1:]):
        if 1 < q - p <= 20:
            for i in range(p + 1, q): d[i] = lerp(d[p], d[q], (i - p) / (q - p))
    for i, (x, y, w, h) in d.items(): box[i].append((x - 22, y - 18, x + w + 22, y + h + 18, 18))
for K in KEYS:
    for i in range(max(0, round(K[0, 0] * FPS)), min(N, round(K[-1, 0] * FPS) + 1)):
        b = [np.interp(i / FPS, K[:, 0], K[:, c]) for c in (1, 2, 3, 4)]
        box[i].append((b[0] - 25, b[1] - 25, b[2] + 25, b[3] + 25, 26))

def blur(f, b):
    x0, y0, x1, y1, s = (int(v) for v in b); X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if X1 - X0 < 8 or Y1 - Y0 < 8: return
    if x1 >= W: x1 += 60                        # tepi skrin: kabur penuh sampai ke tepi
    if x0 <= 0: x0 -= 60
    if y1 >= H: y1 += 60
    if y0 <= 0: y0 -= 60
    r = f[Y0:Y1, X0:X1]; h, w = r.shape[:2]
    g = cv2.resize(cv2.GaussianBlur(cv2.resize(r, (max(1, w // 8), max(1, h // 8)), interpolation=cv2.INTER_AREA), (0, 0), s / 8, borderType=cv2.BORDER_REPLICATE), (w, h))
    M = np.zeros((y1 - y0, x1 - x0), np.float32); M[10:-10, 10:-10] = 1
    M = cv2.GaussianBlur(M, (0, 0), 7)[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0, None]
    f[Y0:Y1, X0:X1] = (g * M + r * (1 - M)).astype(np.uint8)

q = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", a.raw,
    "-map", "0:v", "-map", "1:a?", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
    "-color_range", "tv", "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-g", "15", "-pix_fmt", "yuv420p", "-c:a", "copy", a.out], stdin=subprocess.PIPE)
tiles = []
for i, f in enumerate(frames()):
    if i >= N: break
    f = f.copy()
    for b in box[i]: blur(f, b)
    q.stdin.write(f.tobytes())
    if i % 6 == 0:
        full = any(K[0, 0] <= i / FPS <= K[-1, 0] for K in KEYS)
        t = np.zeros((220, 300, 3), np.uint8); s = cv2.resize(f, (124, 220)) if full else cv2.resize(f[1128:], (300, 220)); t[:, :s.shape[1]] = s
        tiles.append(cv2.putText(t, f"{i / FPS:.1f}", (4, 24), 0, .8, (0, 255, 255), 2))
q.stdin.close(); q.wait()
while len(tiles) % 14: tiles.append(np.zeros_like(tiles[0]))
cv2.imwrite(a.check, np.vstack([np.hstack(tiles[k:k + 14]) for k in range(0, len(tiles), 14)]))
print("penutup dijumpai dalam", sum(bool(d[0]) for d in D), "/", N, "frame ->", a.out, "| semak", a.check)
