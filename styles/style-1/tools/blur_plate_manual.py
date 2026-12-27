"""Style 1 – kaburkan plate dengan LALUAN MANUAL (pusat plate dibaca sendiri, interpolasi antara titik).

Bila guna: plate kecil di latar yang sekejap nampak, sekejap terlindung di belakang tangan / badan, jadi tool jejak
templat (blur_plate*.py) hilang jejak atau kabur terkena tangan. Kulit di depan plate dikecualikan (topeng warna kulit).

Dalam config projek (masa video ASAL, piksel 1080x1920):
  PLATES = [(lebar, tinggi, [(t, cx, cy), (t, cx, cy), ...]), ...]
Satu entri setiap kemunculan; tamatkan entri bila plate terlindung penuh dan mula entri baru bila nampak semula.
Titik setiap ~0.1-0.15 s bila kamera bergerak. Kotak: lebih kurang 84x36 (plate ~45 px), 64x36 (~32 px).

Guna (dari root repo):
  .venv-style1/bin/python styles/style-1/tools/blur_plate_manual.py <raw.mp4> <raw_noplate.mp4> styles/style-1/projects/<nama>.py
Lepas itu SEMAK crop output setiap 0.04-0.1 s dalam setiap tempoh; masih boleh dibaca -> betulkan / tambah titik.
Guna output sebagai RAW untuk build.py dan cover.py. Rujukan: projects/seluar_trek_sekolah.py.
"""
import runpy, subprocess, sys
import cv2, numpy as np

raw, out, project = sys.argv[1:4]
PLATES = runpy.run_path(project)["PLATES"]
W, H = 1080, 1920
fps = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate", "-of",
                      "csv=p=0", raw], capture_output=True, text=True, check=True).stdout.split()[0].strip(",")
n_, d_ = fps.split("/")
FPS = float(n_) / float(d_)


def blur(f, cx, cy, bw, bh):
    x0, x1 = max(0, int(cx - bw / 2)), min(W, int(cx + bw / 2))
    y0, y1 = max(0, int(cy - bh / 2)), min(H, int(cy + bh / 2))
    if x1 - x0 < 8 or y1 - y0 < 8:
        return
    r = f[y0:y1, x0:x1]
    k = cv2.resize(cv2.resize(r, (4, 2), interpolation=cv2.INTER_AREA), (x1 - x0, y1 - y0), interpolation=cv2.INTER_LINEAR)
    c = r.astype(int)
    skin = ((c[..., 2] > c[..., 1] + 12) & (c[..., 1] > c[..., 0] + 3) & (c[..., 2] > 95)).astype(np.uint8)
    skin = cv2.morphologyEx(skin, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
    m = np.zeros(r.shape[:2], np.float32)
    m[3:-3, 3:-3] = 1
    m = cv2.GaussianBlur(m, (7, 7), 0) * cv2.GaussianBlur((1 - skin).astype(np.float32), (3, 3), 0)
    f[y0:y1, x0:x1] = (r * (1 - m[..., None]) + k * m[..., None]).astype(np.uint8)


src = subprocess.Popen(["ffmpeg", "-v", "error", "-i", raw, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
dst = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", fps,
                        "-i", "-", "-i", raw, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "14", "-preset",
                        "veryfast", "-pix_fmt", "yuv420p", "-c:a", "copy", out], stdin=subprocess.PIPE)
i = 0
while len(b := src.stdout.read(W * H * 3)) == W * H * 3:
    t, f = i / FPS, None
    i += 1
    for bw, bh, pts in PLATES:
        ts = [q[0] for q in pts]
        if ts[0] <= t <= ts[-1]:
            if f is None:
                f = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()
            blur(f, np.interp(t, ts, [q[1] for q in pts]), np.interp(t, ts, [q[2] for q in pts]), bw, bh)
    dst.stdin.write(b if f is None else f.tobytes())
dst.stdin.close()
if dst.wait() or src.wait():
    raise SystemExit("ffmpeg gagal")
print(f"{i} frame -> {out}")
