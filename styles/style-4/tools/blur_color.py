"""Style 4 – kaburkan KOTAK/OBJEK BERJENAMA BERWARNA TERANG di latar ikut warna (kamera bergerak), SEBELUM build.py.

Tiada jejakan: dalam setiap frame, tompok warna itu di dalam --area dikaburkan (tulisan di dalam tompok sekali).
Sesuai bila blur_label.py tersasar kerana kamera laju. Warna produk mesti lain, atau --area mesti mengelak produk/tangan.
Audio disalin. Video 1080x1920; FPS malar (sediakan dengan prep_bright.sh dahulu). Guna <out> sebagai RAW untuk build + cover.

Guna (dari root repo):
  .venv-style1/bin/python -I styles/style-4/tools/blur_color.py <raw.mp4> <out.mp4> \\
      --range 21.4,25.6 [--range ...] --area 0,1000,420,1920 [--hue 172,13] [--sat 165] [--val 70]

  --range  masa ASAL (saat) objek kelihatan        --area  x0,y0,x1,y1 (di luar kotak ini tak disentuh)
  --hue    julat hue OpenCV 0–179 (172,13 = merah/oren; kalau mula > tamat, julat melintasi 0)
Selepas itu LIHAT ~5–6 frame/saat setiap julat: tulisan tak terbaca, produk + tangan tak terkena.
Contoh: projects/kerusi_lipat_supertribe.py.
"""
import argparse, subprocess, cv2, numpy as np
ap = argparse.ArgumentParser()
ap.add_argument("raw"); ap.add_argument("out")
ap.add_argument("--range", action="append", required=True); ap.add_argument("--area", required=True)
ap.add_argument("--hue", default="172,13"); ap.add_argument("--sat", type=int, default=165); ap.add_argument("--val", type=int, default=70)
a = ap.parse_args()
W, H = 1080, 1920
R = [tuple(map(float, r.split(","))) for r in a.range]
x0, y0, x1, y1 = map(int, a.area.split(",")); h0, h1 = map(int, a.hue.split(","))
rate = subprocess.check_output("ffprobe -v error -select_streams v:0 -show_entries stream=avg_frame_rate -of csv=p=0".split() + [a.raw], text=True).strip().strip(",")
n, d = map(int, rate.split("/")); fps = n / d
r = subprocess.Popen(["ffmpeg", "-v", "error", "-i", a.raw, "-fps_mode", "cfr", "-r", rate, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
w = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", rate, "-i", "-", "-i", a.raw,
                      "-map", "0:v", "-map", "1:a?", "-c:a", "copy", "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-g", "15",
                      "-pix_fmt", "yuv420p", a.out], stdin=subprocess.PIPE)
i = 0
while len(b := r.stdout.read(W * H * 3)) == W * H * 3:
    t = i / fps; i += 1
    if any(p <= t <= q for p, q in R):
        f = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy(); roi = f[y0:y1, x0:x1]
        hue, sat, val = cv2.split(cv2.cvtColor(roi, cv2.COLOR_BGR2HSV))
        hit = (hue >= h0) & (hue <= h1) if h0 <= h1 else (hue >= h0) | (hue <= h1)
        m = (hit & (sat > a.sat) & (val > a.val)).astype(np.uint8)
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9)))                     # buang bintik kecil
        m = cv2.morphologyEx(cv2.copyMakeBorder(m, 90, 90, 90, 90, cv2.BORDER_REPLICATE), cv2.MORPH_CLOSE, np.ones((75, 75)))[90:-90, 90:-90]  # tutup tulisan
        m = cv2.GaussianBlur(cv2.dilate(m, np.ones((13, 13))).astype(np.float32), (0, 0), 5)[..., None]
        f[y0:y1, x0:x1] = (roi * (1 - m) + cv2.GaussianBlur(roi, (0, 0), 38) * m).astype(np.uint8); b = f.tobytes()
    w.stdin.write(b)
w.stdin.close()
raise SystemExit(w.wait() or r.wait())
