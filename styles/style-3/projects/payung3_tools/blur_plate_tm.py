"""Blur small background plates by per-frame template matching.
usage: blur_plate_tm.py raw out.mp4 log.txt T,x,y,w,h[,t0,t1] ...
Plat kereta biru: ikut warna biru, hanya dalam BLUE (masa ASAL) dan bawah y 750.
Plat perak: dicari dalam x 0-700, y 850-1200 sahaja (elak tersalah padan pada payung)."""
BLUE = [(1.5, 7.2), (42.5, 48.8)]
import sys, subprocess, json, cv2, numpy as np
raw, out, logp = sys.argv[1:4]
specs = []
def grab(t):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", raw, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
    return cv2.imdecode(np.frombuffer(b, np.uint8), cv2.IMREAD_COLOR)
for s in sys.argv[4:]:
    v = [float(x) for x in s.split(",")]
    T, x, y, w, h = v[:5]; t0, t1 = (v[5], v[6]) if len(v) > 5 else (0, 1e9)
    f = grab(T); x, y, w, h = int(x), int(y), int(w), int(h)
    px, py = 40, 25   # context around plate for matching
    tpl = cv2.cvtColor(f[y-py:y+h+py, x-px:x+w+px], cv2.COLOR_BGR2GRAY)
    specs.append(dict(tpl=tpl, px=px, py=py, w=w, h=h, t0=t0, t1=t1))
r = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate", "-of", "json", raw], capture_output=True, text=True).stdout)
n, d = r["streams"][0]["r_frame_rate"].split("/"); FPS = float(n) / float(d)
f0 = grab(0); H, W = f0.shape[:2]
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", raw, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-i", raw, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "copy", out], stdin=subprocess.PIPE)
log = open(logp, "w"); i = 0; last = [None] * len(specs)
while True:
    buf = dec.stdout.read(W * H * 3)
    if len(buf) < W * H * 3: break
    fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3).copy(); t = i / FPS
    g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY)
    for k, s in enumerate(specs):
        if not (s["t0"] <= t <= s["t1"]): continue
        best = (-1, None, 1)
        for sc in (0.75, 0.85, 1.0, 1.15, 1.3):
            tp = cv2.resize(s["tpl"], None, fx=sc, fy=sc)
            m = cv2.matchTemplate(g[850:1200, :700], tp, cv2.TM_CCOEFF_NORMED); _, mv, _, ml = cv2.minMaxLoc(m)
            if mv > best[0]: best = (mv, (ml[0], ml[1] + 850), sc)
        mv, ml, sc = best
        if mv > 0.6:
            cx = ml[0] + (s["px"] + s["w"] / 2) * sc; cy = ml[1] + (s["py"] + s["h"] / 2) * sc
            last[k] = (cx, cy, sc)
        elif last[k] is not None and mv > 0.3:
            pass  # keep last position
        else:
            last[k] = None
        if last[k] is not None:
            cx, cy, sc = last[k]; bw, bh = s["w"] * sc * 2.4 + 16, s["h"] * sc * 3 + 12
            x0, y0 = int(max(0, cx - bw / 2)), int(max(0, cy - bh / 2)); x1, y1 = int(min(W, cx + bw / 2)), int(min(H, cy + bh / 2))
            roi = fr[y0:y1, x0:x1]
            if roi.size:
                small = cv2.resize(roi, (max(1, roi.shape[1] // 8), max(1, roi.shape[0] // 8)))
                fr[y0:y1, x0:x1] = cv2.GaussianBlur(cv2.resize(small, (roi.shape[1], roi.shape[0])), (0, 0), 4)
        log.write(f"{t:.2f} spec{k} score={mv:.2f} pos={last[k] and (int(last[k][0]), int(last[k][1]))}\n")
    if 2.30 <= t <= 2.53:   # plat perak separuh terlindung baju – templat tak padan lagi, kotak tetap
        roi = fr[942:1000, 456:502]
        fr[942:1000, 456:502] = cv2.GaussianBlur(cv2.resize(cv2.resize(roi, (4, 5)), (46, 58)), (0, 0), 4)
    if not any(p <= t <= q for p, q in BLUE):
        enc.stdin.write(fr.tobytes()); i += 1; continue
    hsv = cv2.cvtColor(fr, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, (100, 120, 60), (118, 255, 255))
    mask[:750] = 0
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    nlab, lab, st, _ = cv2.connectedComponentsWithStats(mask)
    for j in range(1, nlab):
        x, y, w, h, a = st[j]
        if a < 600 or w < 30: continue
        x0, x1 = max(0, x - 10), min(W, x + w + 10); y0, y1 = max(0, int(y - max(40, h * 0.6))), min(H, int(y + h * 0.75))
        roi = fr[y0:y1, x0:x1]
        small = cv2.resize(roi, (max(1, roi.shape[1] // 10), max(1, roi.shape[0] // 10)))
        fr[y0:y1, x0:x1] = cv2.GaussianBlur(cv2.resize(small, (roi.shape[1], roi.shape[0])), (0, 0), 5)
        log.write(f"{t:.2f} blue {x},{y},{w},{h}\n")
    enc.stdin.write(fr.tobytes()); i += 1
enc.stdin.close(); enc.wait(); log.close(); print("->", out, i, "frames")
