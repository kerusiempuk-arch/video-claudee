"""Style 1 – kaburkan plate dengan kedudukan MANUAL (seed) + jejak setempat, dalam tempoh tertentu sahaja.

Bila guna: kamera bergerak laju / malam / plate kecil-sederhana, dan blur_plate.py (templat seluruh video)
tersasar ke baju / muka / rumput. Tool ni:
  - hanya proses tempoh --range A:B yang diberi (di luar tempoh ni frame tak disentuh langsung);
  - setiap --seed T:x,y,w,h = kotak HURUF plate (piksel penuh 1080×1920) pada saat T yang kita tanda sendiri
    (crop frame raw dan baca kedudukan); dari situ plate dijejak ke depan & ke belakang hingga hujung tempohnya
    (matchTemplate dalam tetingkap ±90 px, templat dikemas kini bila padanan kuat);
  - beri BEBERAPA seed dalam satu tempoh bila kamera bergerak laju (cth. setiap 0.1 s) – setiap seed dikaburkan.
Seed ikut tempoh yang mengandungi masanya. Kotak kabur = huruf ×1.9 lebar, ×3.2 tinggi, pixelate + blur, tepi lembut.
Rujukan: projects/lampu_lens.py (kereta di latar, malam, kamera bergerak).

Guna (dari root repo, venv .venv-style1 ada opencv):
  .venv-style1/bin/python -I styles/style-1/tools/blur_plate_track.py <raw.mp4> <out.mp4> \
      --range 5.5:7.8 --seed 6.4:705,336,90,24 --seed 7.3:378,430,72,22 \
      --range 13.3:14.4 --seed 13.4:190,305,76,20 --seed 13.5:265,310,76,20 --seed 13.6:340,318,78,22
Lepas itu SEMAK: crop frame output setiap ~0.1–0.2 s dalam setiap tempoh (plate langsung tak boleh dibaca?);
kalau ada frame plate masih nampak → tambah seed pada saat itu dan jalankan semula.
Guna <out.mp4> sebagai RAW untuk build.py dan cover.py.
"""
import argparse, subprocess
import numpy as np, cv2

ap = argparse.ArgumentParser()
ap.add_argument("raw"); ap.add_argument("out")
ap.add_argument("--range", action="append", required=True, help="A:B saat (video ASAL)")
ap.add_argument("--seed", action="append", required=True, help="T:x,y,w,h kotak huruf plate pada saat T")
a = ap.parse_args()

ranges = [tuple(map(float, r.split(":"))) for r in a.range]
jobs = {r: [] for r in ranges}
for s in a.seed:
    t, box = s.split(":")
    t = float(t); box = tuple(int(v) for v in box.split(","))
    r = next((r for r in ranges if r[0] <= t <= r[1]), None)
    if r is None:
        raise SystemExit(f"seed {s} di luar semua --range")
    jobs[r].append((t, box))

W, H = 1080, 1920
fps_s = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                        "-of", "csv=p=0", a.raw], capture_output=True, text=True).stdout.strip().split()[0].rstrip(",")
n_, d_ = fps_s.split("/"); FPS = float(n_) / float(d_)
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", a.raw, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
frames = []
while True:
    b = p.stdout.read(W * H * 3)
    if len(b) < W * H * 3:
        break
    frames.append(np.frombuffer(b, np.uint8).reshape(H, W, 3))
N = len(frames)
gray = lambda f: cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
boxes = {}


def track(i0, box, i_end, step):
    x, y, w, h = box
    tpl = gray(frames[i0])[y:y + h, x:x + w].copy(); i = i0
    while True:
        boxes.setdefault(i, []).append((x, y, w, h))
        if i == i_end:
            break
        i += step; im = gray(frames[i]); R = 90
        x0, y0 = max(0, x - R), max(0, y - R); x1, y1 = min(W, x + w + R), min(H, y + h + R)
        _, mx, _, loc = cv2.minMaxLoc(cv2.matchTemplate(im[y0:y1, x0:x1], tpl, cv2.TM_CCOEFF_NORMED))
        if mx > 0.45:
            x, y = x0 + loc[0], y0 + loc[1]
            if mx > 0.7:
                tpl = im[y:y + h, x:x + w].copy()


for (ra, rb), seeds in jobs.items():
    ia, ib = int(ra * FPS), min(N - 1, int(rb * FPS))
    for t, box in seeds:
        i0 = min(N - 1, int(round(t * FPS)))
        track(i0, box, ib, 1); track(i0, box, ia, -1)

o = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", fps_s,
                      "-i", "-", "-i", a.raw, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "14", "-preset", "fast",
                      "-pix_fmt", "yuv420p", "-c:a", "copy", a.out], stdin=subprocess.PIPE)
for i, f in enumerate(frames):
    f = f.copy()
    for (x, y, w, h) in boxes.get(i, []):
        cx, cy = x + w / 2, y + h / 2; bw, bh = int(w * 1.9), int(h * 3.2)
        X0, Y0 = max(0, int(cx - bw / 2)), max(0, int(cy - bh / 2)); X1, Y1 = min(W, X0 + bw), min(H, Y0 + bh)
        roi = f[Y0:Y1, X0:X1]
        sm = cv2.resize(cv2.resize(roi, (max(1, (X1 - X0) // 10), max(1, (Y1 - Y0) // 10))), (X1 - X0, Y1 - Y0),
                        interpolation=cv2.INTER_NEAREST)
        sm = cv2.GaussianBlur(sm, (0, 0), 6)
        m = np.zeros((Y1 - Y0, X1 - X0), np.float32)
        cv2.rectangle(m, (6, 6), (X1 - X0 - 7, Y1 - Y0 - 7), 1, -1)
        m = cv2.GaussianBlur(m, (0, 0), 4)[..., None]
        f[Y0:Y1, X0:X1] = (roi * (1 - m) + sm * m).astype(np.uint8)
    o.stdin.write(f.tobytes())
o.stdin.close(); o.wait()
print(f"# {len(boxes)}/{N} frame dikaburkan -> {a.out}")
