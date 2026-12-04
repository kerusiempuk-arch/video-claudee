"""Style 1 – kaburkan plate KECIL (~20 px, kereta jauh di latar) yang blur_plate.py tak dapat jejak.

blur_plate.py guna templat huruf plate; bila plate cuma ~20 px templat tu terlalu kecil dan padanan
tersasar (kotak lari ke muka / baju). Tool ni guna templat yang lebih besar – BAHAGIAN DEPAN KERETA
(lampu + gril + plate) – dan cari HANYA dalam kawasan --region, dalam tempoh --from..--to sahaja.
Rujukan: projects/seluar_trek.py (kereta putih kanan belakang masa CTA, 44–48.3 s).

Guna (dari root repo, venv .venv-style1 ada opencv):
  .venv-style1/bin/python -I styles/style-1/tools/blur_plate_small.py <raw.mp4> <out.mp4> \
      --ref 45.8 --car 930,890,110,70 --plate 1008,927 --from 44.0 --to 48.3 \
      [--region 600,700,1080,1200] [--min-score 0.55] [--check check.jpg]

  --ref T            saat (video ASAL) di mana kereta + plate jelas
  --car x,y,w,h      kotak templat bahagian depan kereta pada frame --ref (piksel penuh 1080×1920)
  --plate x,y        sudut kiri-atas huruf plate pada frame --ref
  --from / --to      tempoh yang diproses (di luar tempoh ni frame disalin terus)
  --region x0,y0,x1,y1  kawasan carian (default: seluruh frame) – kecilkan supaya tak tersasar
  --check out.jpg    helaian semakan setiap 0.25 s (crop kawasan, skor, Y = dikaburkan) – LIHAT
Frame tanpa padanan ≥ min-score guna kedudukan terakhir sehingga 8 frame. Audio disalin.
Boleh dijalankan atas output blur_plate.py (plate lain) – guna output akhir sebagai RAW untuk build.py & cover.py.
"""
import argparse, json, subprocess
import cv2, numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("raw"); ap.add_argument("out")
ap.add_argument("--ref", type=float, required=True)
ap.add_argument("--car", required=True)
ap.add_argument("--plate", required=True)
ap.add_argument("--from", dest="t0", type=float, required=True)
ap.add_argument("--to", dest="t1", type=float, required=True)
ap.add_argument("--region")
ap.add_argument("--min-score", type=float, default=0.55)
ap.add_argument("--check")
a = ap.parse_args()

probe = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                   "stream=r_frame_rate", "-of", "json", a.raw], capture_output=True, text=True).stdout)
n_, d_ = probe["streams"][0]["r_frame_rate"].split("/")
FPS = float(n_) / float(d_)
f0 = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a.ref), "-i", a.raw, "-frames:v", "1", "-f", "image2pipe",
                     "-vcodec", "png", "-"], capture_output=True).stdout
ref = cv2.imdecode(np.frombuffer(f0, np.uint8), cv2.IMREAD_COLOR)
H, W = ref.shape[:2]
cx, cy, cw, ch = map(int, a.car.split(","))
px, py = map(int, a.plate.split(","))
tpl = ref[cy:cy + ch, cx:cx + cw].copy()
PX, PY = px - cx, py - cy
x0, y0, x1, y1 = map(int, a.region.split(",")) if a.region else (0, 0, W, H)

dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", a.raw, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                       stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                        "-r", str(FPS), "-i", "-", "-i", a.raw, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264",
                        "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "copy", a.out],
                       stdin=subprocess.PIPE)
n = 0; log = []; last = None; lastn = -99; hits = 0
while True:
    b = dec.stdout.read(W * H * 3)
    if len(b) < W * H * 3:
        break
    fr = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy(); t = n / FPS
    if a.t0 <= t <= a.t1:
        reg = fr[y0:y1, x0:x1]
        best = None
        for s in (0.85, 0.92, 1.0, 1.08, 1.16):
            tp = cv2.resize(tpl, None, fx=s, fy=s)
            if tp.shape[0] > reg.shape[0] or tp.shape[1] > reg.shape[1]:
                continue
            r = cv2.matchTemplate(reg, tp, cv2.TM_CCOEFF_NORMED); _, mv, _, ml = cv2.minMaxLoc(r)
            if best is None or mv > best[0]:
                best = (mv, ml, s)
        mv, ml, s = best
        pos = None
        if mv >= a.min_score:
            pos = (x0 + ml[0] + int(PX * s), y0 + ml[1] + int(PY * s), s); last = pos; lastn = n
        elif last and n - lastn < 8:
            pos = last
        if pos:
            hits += 1
            qx, qy, s = pos; bw, bh = int(40 * s), int(22 * s)          # plate ~20×7 px → kotak 40×22
            xa, ya = max(qx - int(10 * s), 0), max(qy - int(7 * s), 0); xb, yb = min(xa + bw, W), min(ya + bh, H)
            if xb > xa and yb > ya:
                roi = fr[ya:yb, xa:xb]
                sm = cv2.resize(roi, (max(1, (xb - xa) // 6), max(1, (yb - ya) // 6)))
                fr[ya:yb, xa:xb] = cv2.GaussianBlur(cv2.resize(sm, (xb - xa, yb - ya), interpolation=cv2.INTER_NEAREST), (7, 7), 0)
        if a.check and abs(t * 4 - round(t * 4)) < 2.0 / FPS:
            c = cv2.resize(fr[y0:y1, x0:x1], (300, int(300 * (y1 - y0) / (x1 - x0))))
            log.append(cv2.putText(c, f"{t:.2f} {mv:.2f} {'Y' if pos else '-'}", (5, 20), 0, 0.6, (0, 0, 255), 2))
    enc.stdin.write(fr.tobytes()); n += 1
enc.stdin.close(); enc.wait()
print(f"# {hits} frame dikaburkan ({a.t0}–{a.t1} s)")
if a.check and log:
    rows = [np.hstack(log[i:i + 6] + [np.zeros_like(log[0])] * (6 - len(log[i:i + 6]))) for i in range(0, len(log), 6)]
    cv2.imwrite(a.check, np.vstack(rows)); print("-> semak", a.check)
print("->", a.out)
