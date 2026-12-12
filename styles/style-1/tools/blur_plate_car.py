"""Style 1 – kaburkan plate kereta di LATAR bila kamera banyak bergerak / zoom (orang pusing-pusing, kereta
kadang besar, kadang kecil, kadang separuh di tepi frame). Rujukan: projects/toilet_v2.py (kereta biru
di belakang pagar, 0–42 s).

Kenapa: blur_plate.py (templat huruf plate) tersasar ke muka/langit bila plate kecil; blur_plate_small.py
skala sempit (0.85–1.16) + kotak kabur tetap 40×22. Tool ni:
  1. Templat BELAKANG KERETA (--car) + templat SEKITAR PLATE (--plate-tpl, kecil, tahan separuh tertutup)
     dicari pada seluruh frame (separuh resolusi), skala 0.4–1.9. Padanan diterima hanya jika skor ≥ --min
     DAN ada piksel warna kereta (--hue) di sekitar plate (elak jeans / baju).
  2. Sandaran warna: frame tanpa padanan → blob warna kereta (terang, tepu) di atas --max-y dan di sebelah
     --side → kaburkan kotak dari atas blob (plate biasanya di atas bumper berwarna).
Kotak kabur ikut skala. Audio disalin. Guna <out.mp4> sebagai RAW untuk build.py & cover.py.

Guna (dari root repo, venv .venv-style1 ada opencv):
  .venv-style1/bin/python -I styles/style-1/tools/blur_plate_car.py <raw.mp4> <out.mp4> \
      --ref 34.0 --car 745,795,170,110 --plate 788,851,58,22 [--plate-tpl 752,828,130,64] \
      [--min 0.75] [--hue 98,114] [--max-y 1060] [--side right] [--check check.jpg]

  --ref T            saat (video ASAL) di mana kereta + plate jelas
  --car x,y,w,h      kotak belakang kereta (lampu + plate + bumper) pada frame --ref (piksel penuh 1080×1920)
  --plate x,y,w,h    kotak HURUF plate pada frame --ref
  --plate-tpl        templat kecil sekitar plate (default: plate ×2.2 lebar, ×2.9 tinggi)
  --min              skor padanan minimum (0.75; skor 0.55–0.65 biasanya padanan palsu)
  --hue a,b          julat hue OpenCV warna kereta (biru 98–114; merah → guna 0,8 / putih → --no-color)
  --no-color         matikan semakan warna + sandaran warna (kereta putih/kelabu/hitam)
  --max-y / --side   sandaran warna hanya blob di atas max-y dan di separuh kanan/kiri/any frame
  --check out.jpg    helaian setiap 0.5 s (kotak merah = templat, ungu = sandaran warna) – LIHAT,
                     kemudian crop frame berisiko (kereta di tepi frame, pan laju) dan pastikan plate kabur.
"""
import argparse, json, subprocess
import cv2, numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("raw"); ap.add_argument("out")
ap.add_argument("--ref", type=float, required=True)
ap.add_argument("--car", required=True)
ap.add_argument("--plate", required=True)
ap.add_argument("--plate-tpl")
ap.add_argument("--min", type=float, default=0.75)
ap.add_argument("--hue", default="98,114")
ap.add_argument("--no-color", action="store_true")
ap.add_argument("--max-y", type=int, default=1060)
ap.add_argument("--side", choices=["right", "left", "any"], default="right")
ap.add_argument("--check")
a = ap.parse_args()

pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                                "-of", "json", a.raw], capture_output=True, text=True).stdout)
n_, d_ = pr["streams"][0]["r_frame_rate"].split("/"); FPS = float(n_) / float(d_)
f0 = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a.ref), "-i", a.raw, "-frames:v", "1", "-f", "image2pipe",
                     "-vcodec", "png", "-"], capture_output=True).stdout
ref = cv2.imdecode(np.frombuffer(f0, np.uint8), cv2.IMREAD_COLOR); H, W = ref.shape[:2]
cx, cy, cw, ch = map(int, a.car.split(",")); px, py, pw, ph = map(int, a.plate.split(","))
if a.plate_tpl:
    tx, ty, tw, th = map(int, a.plate_tpl.split(","))
else:
    tw, th = int(pw * 2.2), int(ph * 2.9); tx, ty = px + pw // 2 - tw // 2, py + ph // 2 - th // 2
h0, h1 = map(int, a.hue.split(","))
G = lambda x, y, w, h: (cv2.resize(cv2.cvtColor(ref[y:y + h, x:x + w], cv2.COLOR_BGR2GRAY), None, fx=0.5, fy=0.5), x, y)
TPLS = [G(cx, cy, cw, ch), G(tx, ty, tw, th)]
SCALES = [0.4 * 1.1 ** k for k in range(17)]  # 0.4 .. ~1.9


def pixelate(fr, xa, ya, xb, yb, k=6):
    xa, ya, xb, yb = max(int(xa), 0), max(int(ya), 0), min(int(xb), W), min(int(yb), H)
    if xb - xa > 2 and yb - ya > 2:
        roi = fr[ya:yb, xa:xb]; sm = cv2.resize(roi, (max(1, (xb - xa) // k), max(1, (yb - ya) // k)))
        fr[ya:yb, xa:xb] = cv2.GaussianBlur(cv2.resize(sm, (xb - xa, yb - ya), interpolation=cv2.INTER_NEAREST), (9, 9), 0)
        return (xa, ya, xb, yb)


dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", a.raw, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                        "-i", "-", "-i", a.raw, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "16", "-preset", "fast",
                        "-pix_fmt", "yuv420p", "-c:a", "copy", a.out], stdin=subprocess.PIPE)
n = 0; last = None; lastn = -99; log = []; hits = fbs = 0
while True:
    b = dec.stdout.read(W * H * 3)
    if len(b) < W * H * 3:
        break
    fr = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy(); t = n / FPS
    g = cv2.resize(cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY), None, fx=0.5, fy=0.5)
    hsv = cv2.cvtColor(fr, cv2.COLOR_BGR2HSV)
    col = None if a.no_color else cv2.inRange(hsv, (h0, 120, 70), (h1, 255, 255))
    best = None
    for tpl, ox, oy in TPLS:
        for s in SCALES:
            tp = cv2.resize(tpl, None, fx=s, fy=s)
            if tp.shape[0] >= g.shape[0] or tp.shape[1] >= g.shape[1] or tp.shape[1] < 10:
                continue
            r = cv2.matchTemplate(g, tp, cv2.TM_CCOEFF_NORMED); _, mv, _, ml = cv2.minMaxLoc(r)
            qx, qy = ml[0] * 2 + (px - ox) * s, ml[1] * 2 + (py - oy) * s
            if col is not None:
                bb = col[int(max(qy - ph * s, 0)):int(qy + ph * s * 3), int(max(qx - pw * s, 0)):int(qx + pw * s * 2)]
                if bb.size == 0 or (bb > 0).mean() < 0.12:
                    continue
            if best is None or mv > best[0]:
                best = (mv, qx, qy, s)
    mv, qx, qy, s = best or (0, 0, 0, 1)
    pos = None
    if mv >= a.min:
        pos = (qx, qy, s); last = pos; lastn = n
    elif last and n - lastn < 3:
        pos = last
    fb = None
    if pos:
        hits += 1; qx, qy, s = pos
        xa, ya = qx - pw * s * 0.25, qy - ph * s * 0.4
        pixelate(fr, xa, ya, xa + pw * s * 1.5, ya + ph * s * 1.8)
    elif col is not None:  # sandaran: blob warna kereta (terang + tepu, bukan jeans) di atas max-y
        m = cv2.inRange(hsv, (h0 + 1, 150, 120), (h1 - 2, 255, 255)); m[a.max_y:] = 0
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
        k, _, st, _ = cv2.connectedComponentsWithStats(m)
        for i in range(1, k):
            x, y, w, h, ar = st[i]
            side_ok = a.side == "any" or (a.side == "right" and x + w > W * 0.55) or (a.side == "left" and x < W * 0.45)
            if 150 <= ar <= 30000 and 0.8 <= w / max(h, 1) <= 4.0 and ar / (w * h) > 0.35 and side_ok:
                fb = pixelate(fr, x - .5 * w, y - 1.6 * h, x + 1.3 * w, y + 1.1 * h, 8) or fb
        fbs += fb is not None
    if a.check and abs(t * 2 - round(t * 2)) < 0.5 / FPS:
        c = cv2.resize(fr, (270, 480)); cv2.putText(c, f"{t:.1f} {mv:.2f}", (4, 18), 0, 0.55, (0, 0, 255), 2)
        if pos:
            cv2.rectangle(c, (int(qx / 4) - 8, int(qy / 4) - 8), (int(qx / 4) + 20, int(qy / 4) + 12), (0, 0, 255), 1)
        if fb:
            cv2.rectangle(c, (fb[0] // 4 - 3, fb[1] // 4 - 3), (fb[2] // 4 + 3, fb[3] // 4 + 3), (255, 0, 255), 1)
        log.append(c)
    enc.stdin.write(fr.tobytes()); n += 1
enc.stdin.close(); enc.wait()
print(f"# {hits} frame templat, {fbs} frame sandaran warna / {n} frame")
if a.check and log:
    rows = [np.hstack(log[i:i + 12] + [np.zeros_like(log[0])] * (12 - len(log[i:i + 12]))) for i in range(0, len(log), 12)]
    cv2.imwrite(a.check, np.vstack(rows)); print("-> semak", a.check)
print("->", a.out)
