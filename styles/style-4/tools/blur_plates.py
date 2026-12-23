"""Style 4 – kaburkan SATU ATAU LEBIH plat kereta di latar serentak (kereta diam, kamera bergerak), SEBELUM build.py.

Jejak latar (ORB + similarity RANSAC) dari satu frame rujukan → semua kotak plat ikut gerakan, zoom dan senget kamera,
walaupun plat kecil. Audio disalin. Guna <out.mp4> sebagai RAW untuk build.py & cover.py.

Guna (dari root repo, venv .venv-style1 ada opencv):
  .venv-style1/bin/python -I styles/style-4/tools/blur_plates.py <raw.mp4> <out.mp4> --ref 24.5 \
      --bg 40,60,600,390 --box 459,339,64,30 --box 226,367,42,30 [--track-h 760] [--check check.png]

  --ref T          saat (ASAL) semua plat + latar nampak jelas
  --bg x,y,w,h     kawasan LATAR pada frame --ref untuk dijejak (garaj/kereta; tanpa orang atau produk), piksel 1080×1920
  --box x,y,w,h    kotak plat pada frame --ref (ulang --box untuk setiap plat)
  --track-h        jejak hanya bahagian atas frame setinggi ini (lalai 760; besarkan kalau kereta lebih bawah)
  --check out.png  helaian 2 frame/saat – LIHAT dan pastikan semua plat kabur
"frame gagal" mesti 0 atau sedikit (diisi dengan interpolasi); banyak → pilih --ref / --bg lain.
Contoh: projects/portable_toilet_baldi.py (kereta biru + perak).
"""
import argparse, json, os, subprocess, sys
import cv2, numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("raw"); ap.add_argument("out")
ap.add_argument("--ref", type=float, required=True)
ap.add_argument("--bg", required=True)
ap.add_argument("--box", action="append", required=True)
ap.add_argument("--track-h", type=int, default=760)
ap.add_argument("--check")
a = ap.parse_args()
box4 = lambda s: tuple(map(int, s.split(",")))
B, (gx, gy, gw, gh), TH = [box4(b) for b in a.box], box4(a.bg), a.track_h

FPS = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                          "stream=avg_frame_rate", "-of", "json", a.raw]))["streams"][0]["avg_frame_rate"]
png = subprocess.check_output(["ffmpeg", "-v", "error", "-ss", str(a.ref), "-i", a.raw, "-frames:v", "1",
                               "-f", "image2pipe", "-vcodec", "png", "-"])
ref = cv2.imdecode(np.frombuffer(png, np.uint8), cv2.IMREAD_GRAYSCALE)
H, W = ref.shape
TH = min(TH, H)


def pipe(vf, fmt):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-i", a.raw, *vf, "-fps_mode", "passthrough", "-pix_fmt", fmt,
                             "-f", "rawvideo", "-"], stdout=subprocess.PIPE, bufsize=1 << 24)


# 1. jejak latar setiap frame
mask = np.zeros_like(ref); mask[gy:gy + gh, gx:gx + gw] = 255
kr, dr = cv2.ORB_create(1500, fastThreshold=8).detectAndCompute(ref, mask)
if dr is None or len(kr) < 30:
    sys.exit("GAGAL: terlalu sedikit ciri dalam --bg; pilih kawasan / --ref lain")
orb, bf = cv2.ORB_create(2500, fastThreshold=8), cv2.BFMatcher(cv2.NORM_HAMMING)
M, p = [], pipe(["-vf", f"crop={W}:{TH}:0:0"], "gray")
while len(buf := p.stdout.read(W * TH)) == W * TH:
    k, d = orb.detectAndCompute(np.frombuffer(buf, np.uint8).reshape(TH, W), None)
    m, n = None, 0
    if d is not None:
        g = [x[0] for x in bf.knnMatch(dr, d, k=2) if len(x) == 2 and x[0].distance < .8 * x[1].distance]
        if len(g) >= 10:
            m, inl = cv2.estimateAffinePartial2D(np.float32([kr[x.queryIdx].pt for x in g]),
                                                 np.float32([k[x.trainIdx].pt for x in g]), ransacReprojThreshold=4)
            n = int(inl.sum()) if inl is not None else 0
    M.append(m.ravel() if m is not None and n >= 14 and .6 < np.hypot(m[0, 0], m[1, 0]) < 1.6 else None)
ok = [i for i, x in enumerate(M) if x is not None]
bad = [i for i, x in enumerate(M) if x is None]
print(f"# {len(M)} frame, gagal {len(bad)} {bad[:20]}")
if not ok:
    sys.exit("GAGAL: latar tak dapat dijejak")
A = np.array([M[i] for i in ok])
T = np.stack([np.interp(range(len(M)), ok, A[:, j]) for j in range(6)], 1)
T = np.stack([[np.median(T[max(0, i - 2):i + 3, j]) for i in range(len(T))] for j in range(6)], 1)

# 2. kaburkan
r = pipe([], "bgr24")
w = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", FPS,
                      "-i", "-", "-i", a.raw, "-map", "0:v", "-map", "1:a?", "-c:a", "copy", "-c:v", "libx264",
                      "-preset", "veryfast", "-crf", "15", "-pix_fmt", "yuv420p", a.out], stdin=subprocess.PIPE)
for t in T:
    f = np.frombuffer(r.stdout.read(W * H * 3), np.uint8).reshape(H, W, 3).copy()
    m = t.reshape(2, 3); s = np.hypot(m[0, 0], m[1, 0])
    for x, y, bw, bh in B:
        c = m @ np.array([x + bw / 2, y + bh / 2, 1]); hw, hh = bw * s / 2 + 4, bh * s / 2 + 4
        x0, x1 = int(max(0, c[0] - hw)), int(min(W, c[0] + hw))
        y0, y1 = int(max(0, c[1] - hh)), int(min(H, c[1] + hh))
        if x1 - x0 < 3 or y1 - y0 < 3:
            continue
        small = cv2.resize(f[y0:y1, x0:x1], (4, 2), interpolation=cv2.INTER_AREA)
        f[y0:y1, x0:x1] = cv2.GaussianBlur(cv2.resize(small, (x1 - x0, y1 - y0)), (0, 0), 3)
    w.stdin.write(f.tobytes())
w.stdin.close()
if w.wait():
    sys.exit("GAGAL: ffmpeg tak dapat tulis " + a.out)
if a.check:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.out, "-vf", f"fps=2,crop={W}:{TH}:0:0,scale=300:-1,tile=9x10",
                    "-frames:v", "1", a.check], check=True)
print("->", a.out)
