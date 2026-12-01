"""Style 2 – kaburkan plate nombor kenderaan (KECIL, di latar) dalam video mentah, ikut gerakan kamera, SEBELUM build.py.

Guna (dari root repo; perlu opencv: .venv-style1/bin/python atau pip install opencv-python-headless numpy):
  python -I styles/style-2/scripts/blur-plate.py <raw.mp4> <out.mp4> --ref 28.0 --box 69,961,27,11 --from 26.85 \
        [--to 99] [--patch 0,450,256,962] [--pad 80,46]

  --ref T --box x,y,w,h   frame (saat, video ASAL) di mana plate jelas + kotak HURUF plate (piksel penuh 1080×1920).
  --from / --to           julat masa (ASAL) plate kelihatan – semak crop setiap 0.1 s di hujung julat
                          (sebelum --from, kotak kabur boleh jatuh atas lengan/pagar).
  --patch x0,y0,x1,y1     kawasan LATAR (tiada orang/produk) untuk ukur gerakan kamera (phaseCorrelate) – lalai kiri atas bahu.
  --pad W,H               saiz kotak kabur di sekeliling pusat plate (lalai 80×46).
Templat (styles/style-1/tools/blur_plate.py) tersilap kesan bila plate terlalu kecil (~27 px) – guna skrip ni.
Semak hasil: crop kawasan plate setiap 0.2 s dari --from hingga habis. Lepas tu guna <out.mp4> sebagai RAW untuk build.py & make_cover.py.
Contoh: projects/detergent_diy.py.
"""
import argparse, json, subprocess
import cv2, numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("raw"); ap.add_argument("out")
ap.add_argument("--ref", type=float, required=True)
ap.add_argument("--box", required=True)
ap.add_argument("--from", dest="t0", type=float, default=0.0)
ap.add_argument("--to", dest="t1", type=float, default=1e9)
ap.add_argument("--patch", default="0,450,256,962")
ap.add_argument("--pad", default="80,46")
a = ap.parse_args()

bx, by, bw_, bh_ = map(int, a.box.split(","))
X0, Y0, X1, Y1 = map(int, a.patch.split(","))
BW, BH = map(int, a.pad.split(","))
r = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                               "-of", "json", a.raw], capture_output=True, text=True).stdout)
n, d = r["streams"][0]["r_frame_rate"].split("/"); FPS = float(n) / float(d)
f0 = subprocess.run(["ffmpeg", "-v", "error", "-i", a.raw, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                    capture_output=True).stdout
H, W = cv2.imdecode(np.frombuffer(f0, np.uint8), cv2.IMREAD_COLOR).shape[:2]   # selepas auto-rotate


def grab(t):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", a.raw, "-frames:v", "1", "-f", "rawvideo",
                        "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    return np.frombuffer(b, np.uint8).reshape(H, W, 3)


def patch(f): return cv2.cvtColor(f[Y0:Y1, X0:X1], cv2.COLOR_BGR2GRAY).astype(np.float32)


PX, PY = bx + bw_ / 2, by + bh_ / 2
win = cv2.createHanningWindow((X1 - X0, Y1 - Y0), cv2.CV_32F)
ref = patch(grab(a.ref))
rd = subprocess.Popen(["ffmpeg", "-v", "error", "-i", a.raw, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                       "-i", "-", "-i", a.raw, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "14", "-preset", "fast",
                       "-pix_fmt", "yuv420p", "-c:a", "copy", a.out], stdin=subprocess.PIPE)
i, log = 0, []
while True:
    b = rd.stdout.read(W * H * 3)
    if len(b) < W * H * 3:
        break
    f = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy(); t = i / FPS
    if a.t0 <= t <= a.t1:
        (dx, dy), resp = cv2.phaseCorrelate(ref, patch(f), win)
        cx, cy = PX + dx, PY + dy
        px, py = int(max(0, cx - BW / 2)), int(max(0, cy - BH / 2))
        qx, qy = int(min(W, cx + BW / 2)), int(min(H, cy + BH / 2))
        if qx > px + 4 and qy > py + 4:
            roi = f[py:qy, px:qx]
            sm = cv2.resize(cv2.resize(roi, (max(1, (qx - px) // 10), max(1, (qy - py) // 10))), (qx - px, qy - py),
                            interpolation=cv2.INTER_NEAREST)
            f[py:qy, px:qx] = cv2.GaussianBlur(sm, (15, 15), 0)
        if i % 6 == 0:
            log.append(f"{t:.1f}:{dx:+.0f},{dy:+.0f}/{resp:.2f}")
    wr.stdin.write(f.tobytes()); i += 1
wr.stdin.close(); wr.wait()
print("# anjakan kamera (t:dx,dy/respons):", " ".join(log))
print("->", a.out)
