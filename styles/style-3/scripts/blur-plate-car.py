"""Style 3 – kaburkan plat kereta KECIL di latar (kereta/kamera bergerak), SEBELUM build.py. Perlu opencv-python-headless + numpy (venv).

  python -I styles/style-3/scripts/blur-plate-car.py <raw.mp4> <rawb.mp4> [--plate T,x,y,w,h,t0,t1 ...] [--search x0,y0,x1,y1] \
         [--blue t0,t1 ...] [--blue-top 750] [--fixed t0,t1,x,y,w,h ...] [--log fail.log]

  --plate   padanan templat setiap frame: kotak HURUF plat (piksel 1080×1920) pada saat T, julat t0–t1 (masa ASAL).
            Hentikan t1 sebaik skor < ~0.65 (lihat --log) – selepas tu templat tersalah padan.
  --search  hadkan kawasan carian templat (elak tersalah padan pada produk/baju).
  --blue    kereta BIRU: ikut warna biru dalam julat masa ni sahaja; --blue-top = abaikan atas y ni.
  --fixed   kotak tetap untuk beberapa frame bila plat separuh terlindung badan (templat dah tak padan).
Semak: crop kawasan plat setiap 0.15 s + frame terakhir sebelum SRC_END. Guna <rawb.mp4> untuk build.py & make_cover.py.
Contoh: projects/payung3.py.
"""
import argparse, json, subprocess
import cv2, numpy as np

nums = lambda s: [float(v) for v in s.split(",")]
ap = argparse.ArgumentParser()
ap.add_argument("raw"); ap.add_argument("out")
ap.add_argument("--plate", type=nums, action="append", default=[])
ap.add_argument("--search", type=nums, default=[0, 0, 1080, 1920])
ap.add_argument("--blue", type=nums, action="append", default=[])
ap.add_argument("--blue-top", type=int, default=750)
ap.add_argument("--fixed", type=nums, action="append", default=[])
ap.add_argument("--log")
a = ap.parse_args()
PX, PY = 40, 25   # konteks sekeliling plat untuk padanan


def grab(t):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", a.raw, "-frames:v", "1", "-f", "image2pipe",
                        "-vcodec", "png", "-"], capture_output=True).stdout
    return cv2.imdecode(np.frombuffer(b, np.uint8), cv2.IMREAD_COLOR)


def smear(fr, x0, y0, x1, y1, div, sigma):
    H, W = fr.shape[:2]
    x0, y0, x1, y1 = int(max(0, x0)), int(max(0, y0)), int(min(W, x1)), int(min(H, y1))
    roi = fr[y0:y1, x0:x1]
    if roi.size:
        h, w = roi.shape[:2]
        small = cv2.resize(roi, (max(1, w // div), max(1, h // div)))
        fr[y0:y1, x0:x1] = cv2.GaussianBlur(cv2.resize(small, (w, h)), (0, 0), sigma)


specs = []
for v in a.plate:
    T, (x, y, w, h), (t0, t1) = v[0], map(int, v[1:5]), (v[5:7] if len(v) >= 7 else (0, 1e9))
    g = cv2.cvtColor(grab(T), cv2.COLOR_BGR2GRAY)
    ox, oy = max(0, x - PX), max(0, y - PY)
    specs.append(dict(tpl=g[oy:y + h + PY, ox:x + w + PX], cx=x - ox + w / 2, cy=y - oy + h / 2, w=w, h=h, t0=t0, t1=t1, last=None))
r = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                               "-of", "json", a.raw], capture_output=True, text=True).stdout)
n, d = r["streams"][0]["r_frame_rate"].split("/"); FPS = float(n) / float(d)
H, W = grab(0).shape[:2]
SX0, SY0, SX1, SY1 = map(int, a.search)
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", a.raw, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                        "-i", "-", "-i", a.raw, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "16", "-preset", "fast",
                        "-pix_fmt", "yuv420p", "-c:a", "copy", a.out], stdin=subprocess.PIPE)
log, i = [], 0
while True:
    buf = dec.stdout.read(W * H * 3)
    if len(buf) < W * H * 3:
        break
    fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3).copy(); t = i / FPS; i += 1
    for k, s in enumerate(specs):
        if not s["t0"] <= t <= s["t1"]:
            continue
        g = cv2.cvtColor(fr[SY0:SY1, SX0:SX1], cv2.COLOR_BGR2GRAY)
        best = (-1, None, 1)
        for sc in (0.75, 0.85, 1.0, 1.15, 1.3):
            _, mv, _, ml = cv2.minMaxLoc(cv2.matchTemplate(g, cv2.resize(s["tpl"], None, fx=sc, fy=sc), cv2.TM_CCOEFF_NORMED))
            if mv > best[0]:
                best = (mv, ml, sc)
        mv, ml, sc = best
        if mv > 0.6:
            s["last"] = (SX0 + ml[0] + s["cx"] * sc, SY0 + ml[1] + s["cy"] * sc, sc)
        elif mv <= 0.3:
            s["last"] = None
        if s["last"]:
            cx, cy, sc = s["last"]; bw, bh = s["w"] * sc * 2.4 + 16, s["h"] * sc * 3 + 12
            smear(fr, cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2, 8, 4)
        log.append(f"{t:.2f} plat{k} skor={mv:.2f} pos={s['last'] and tuple(map(int, s['last'][:2]))}")
    for t0, t1, x, y, w, h in a.fixed:
        if t0 <= t <= t1:
            smear(fr, x, y, x + w, y + h, 11, 4)
    if any(p <= t <= q for p, q in a.blue):
        m = cv2.inRange(cv2.cvtColor(fr, cv2.COLOR_BGR2HSV), (100, 120, 60), (118, 255, 255))
        m[:a.blue_top] = 0
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
        nl, _, st, _ = cv2.connectedComponentsWithStats(m)
        for x, y, w, h, area in st[1:nl]:
            if area >= 600 and w >= 30:
                smear(fr, x - 10, y - max(40, h * 0.6), x + w + 10, y + h * 0.75, 10, 5)
                log.append(f"{t:.2f} biru {x},{y},{w},{h}")
    enc.stdin.write(fr.tobytes())
enc.stdin.close(); enc.wait()
if a.log:
    open(a.log, "w").write("\n".join(log) + "\n")
print("->", a.out, i, "frame")
