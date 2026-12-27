"""Style 1 – kaburkan plate KECIL (kereta di latar) bila kamera bergerak: kedudukan plate ditanda sendiri
setiap ~0.2 s dan diinterpolasi antara tanda (tiada jejak templat, jadi tak tersasar). Boleh beberapa kereta serentak.
Proses frame demi frame (tak muat semua frame dalam RAM macam blur_plate_track.py).

Guna (dari root repo):
  .venv-style1/bin/python -I styles/style-1/tools/blur_plate_seeds.py <raw.mp4> <out.mp4> \
      --plate "42.1:835,1137 42.3:853,1097 42.5:881,1067" --plate "42.0:945,1131 42.3:988,1071" [--size 54x30]
  setiap --plate = satu kereta; T:x,y = saat (video ASAL) dan TENGAH plate (piksel 1080×1920).
  Kabur hanya dari tanda pertama hingga tanda terakhir setiap kereta. x boleh sedikit luar frame (plate keluar di tepi).
Cara baca kedudukan: crop frame raw setiap 0.2 s (ffmpeg -ss T -vf crop=…,scale=…), tukar balik ke piksel penuh.
Lepas itu SEMAK crop output pada saat DI ANTARA tanda. Guna output sebagai RAW untuk build.py dan cover.py.
Rujukan: projects/clog_remover.py (2 kereta di latar masa CTA).
"""
import argparse, subprocess
import numpy as np, cv2

ap = argparse.ArgumentParser()
ap.add_argument("raw"); ap.add_argument("out")
ap.add_argument("--plate", action="append", required=True, help='"T:x,y T:x,y …" satu kereta')
ap.add_argument("--size", default="54x30", help="lebar x tinggi kotak kabur (lebih kurang 2x saiz plate)")
a = ap.parse_args()
BW, BH = (int(v) // 2 for v in a.size.split("x"))
if BW < 12 or BH < 12:
    raise SystemExit("--size minimum 24x24")
plates = []
for p in a.plate:
    k = sorted((float(s.split(":")[0]), *map(float, s.split(":")[1].split(","))) for s in p.split())
    plates.append(tuple(zip(*k)))          # (masa…), (x…), (y…)

W, H = 1080, 1920
r_ = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                     "-of", "csv=p=0", a.raw], capture_output=True, text=True).stdout.split()[0].rstrip(",")
n_, d_ = r_.split("/"); FPS = float(n_) / float(d_)
rd = subprocess.Popen(["ffmpeg", "-v", "error", "-i", a.raw, "-an", "-r", r_, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                      stdout=subprocess.PIPE)
wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", r_,
                       "-i", "-", "-i", a.raw, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-preset", "veryfast",
                       "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "copy", a.out], stdin=subprocess.PIPE)
i = 0
while True:
    b = rd.stdout.read(W * H * 3)
    if len(b) < W * H * 3:
        break
    t = i / FPS; i += 1
    live = [p for p in plates if p[0][0] <= t <= p[0][-1]]
    if live:
        f = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()
        for T, X, Y in live:
            x, y = int(np.interp(t, T, X)), int(np.interp(t, T, Y))
            x0, x1, y0, y1 = max(0, x - BW), min(W, x + BW), max(0, y - BH), min(H, y + BH)
            w, h = x1 - x0, y1 - y0
            if w < 4 or h < 4:
                continue
            z = f[y0:y1, x0:x1]
            g = cv2.resize(cv2.resize(z, (4, 3), interpolation=cv2.INTER_AREA), (w, h))
            g = cv2.GaussianBlur(g, (0, 0), 5)
            m = np.zeros((h, w), np.float32)      # tepi lembut, kecuali di tepi frame
            cv2.rectangle(m, (5 if x0 > 0 else 0, 5 if y0 > 0 else 0),
                          (w - 6 if x1 < W else w - 1, h - 6 if y1 < H else h - 1), 1, -1)
            m = cv2.GaussianBlur(m, (0, 0), 2)[..., None]
            f[y0:y1, x0:x1] = (z * (1 - m) + g * m).astype(np.uint8)
        b = f.tobytes()
    wr.stdin.write(b)
wr.stdin.close()
if wr.wait() or rd.wait():
    raise SystemExit("ffmpeg gagal")
print(f"-> {a.out} ({i} frame, {len(plates)} plate)")
