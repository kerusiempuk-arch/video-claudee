"""Style 2 – kaburkan tulisan peribadi (nama, cop sekolah, label, dokumen) pada barang yang DIPEGANG & bergerak.
Jejak empat bucu kawasan (optical flow + affine) dari satu bingkai "benih", ke depan dan ke belakang. Kerja pada video MENTAH,
sebelum build.py. Perlu opencv-python-headless + numpy.

  python3 -I styles/style-2/scripts/blur-doc.py <raw.mp4> <seeds.json> --check <semak.jpg>   # lukis kotak sahaja, setiap 0.5 s
  python3 -I styles/style-2/scripts/blur-doc.py <raw.mp4> <seeds.json> --out <raw_blur.mp4>  # kaburkan
  python3 -I styles/style-2/scripts/blur-doc.py <raw_blur.mp4> --check <semak.jpg>           # semak hasil (tanpa kotak)

seeds.json = senarai (satu entri tiap kawasan + tiap julat masa ia nampak):
  {"n": "label", "t": 0.5, "a": 0, "b": 1.5, "g": 70, "pad": 9, "q": [[x,y] x4]}
  t = saat benih (paling jelas), a–b = julat kabur, q = 4 bucu (piksel 1080x1920, boleh lebih dari tepi bingkai),
  g = kembang kawasan ciri untuk jejak (lalai 50; kotak kecil 60–70), pad = kembang kabur (lalai 0),
  skip_hue = [dari, hingga] hue OpenCV yang TIDAK dikabur (cth flap pink [145, 180]) supaya butang/warna produk kekal jelas.
Tamatkan julat bila barang terpusing (tulisan tak nampak); mula entri baru bila ia nampak semula.
Contoh: projects/fail_butang_blur.json. Output guna sebagai RAW untuk build.py & make_cover.py.
"""
import argparse, json, subprocess
import cv2, numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("raw"); ap.add_argument("seeds", nargs="?")
ap.add_argument("--out"); ap.add_argument("--check"); ap.add_argument("--step", type=float, default=0.5)
ap.add_argument("--sigma", type=float, default=20)
a = ap.parse_args()
if not (a.out or a.check) or (a.out and not a.seeds):
    ap.error("beri --check, atau seeds.json + --out")
W, H = 1080, 1920
r = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                             "-of", "json", a.raw])
n, d = json.loads(r)["streams"][0]["r_frame_rate"].split("/"); RATE, FPS = f"{n}/{d}", float(n) / float(d)
S = json.load(open(a.seeds)) if a.seeds else []


def frames(fmt, ch):
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", a.raw, "-vf", f"scale={W}:{H}", "-r", RATE,
                          "-f", "rawvideo", "-pix_fmt", fmt, "-"], stdout=subprocess.PIPE)
    while len(b := p.stdout.read(W * H * ch)) == W * H * ch:
        yield np.frombuffer(b, np.uint8).reshape((H, W, 3) if ch == 3 else (H, W))


def track():
    G = list(frames("gray", 1)); out = []
    lk = dict(winSize=(31, 31), maxLevel=4, criteria=(3, 30, 0.01))
    for s in S:
        f0 = round(s["t"] * FPS); q0 = np.float32(s["q"]); T = {f0: q0}
        for st in (1, -1):
            q, f = q0.copy(), f0
            while s["a"] * FPS <= f + st <= min(s["b"] * FPS, len(G) - 1):
                c = q.mean(0); v = q - c
                e = c + v * (1 + s.get("g", 50) / np.linalg.norm(v, axis=1, keepdims=True))
                m = np.zeros((H, W), np.uint8); cv2.fillConvexPoly(m, e.astype(np.int32), 255)
                p = cv2.goodFeaturesToTrack(G[f], 400, 0.005, 6, mask=m); M = None
                if p is not None:
                    nx, k1, _ = cv2.calcOpticalFlowPyrLK(G[f], G[f + st], p, None, **lk)
                    bk, k2, _ = cv2.calcOpticalFlowPyrLK(G[f + st], G[f], nx, None, **lk)
                    ok = (k1.ravel() == 1) & (k2.ravel() == 1) & (np.linalg.norm((bk - p).reshape(-1, 2), axis=1) < 1.5)
                    if ok.sum() >= 8:
                        M, _ = cv2.estimateAffine2D(p[ok], nx[ok], ransacReprojThreshold=3)
                if M is None:
                    print(f"AMARAN: jejak '{s['n']}' putus pada {f / FPS:.2f} s – tambah benih baru"); break
                q = cv2.transform(q[None], M)[0].astype(np.float32); f += st; T[f] = q.copy()
        out.append((s, T))
    return out


def blur(im, now):
    m = np.zeros((H, W), np.uint8)
    for s, q in now:
        k = np.zeros_like(m); cv2.fillPoly(k, [np.int32(q)], 255)
        if s.get("pad"):
            k = cv2.dilate(k, np.ones((2 * s["pad"] + 1,) * 2, np.uint8))
        if s.get("skip_hue"):
            h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); lo, hi = s["skip_hue"]
            x = ((h[..., 0] > lo) & (h[..., 0] <= hi) & (h[..., 1] > 70)).astype(np.uint8)
            k[cv2.morphologyEx(x, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)) > 0] = 0
        m |= k
    ys, xs = np.where(m)
    if not len(ys):
        return im
    g = int(a.sigma * 4.5); y0, y1, x0, x1 = max(0, ys.min() - g), ys.max() + g, max(0, xs.min() - g), xs.max() + g
    im = im.copy(); roi = im[y0:y1, x0:x1].astype(np.float32); mm = m[y0:y1, x0:x1].astype(np.float32) / 255
    # kabur ternormal: warna luar kawasan (flap, baju) tak meresap masuk
    b = cv2.GaussianBlur(roi * mm[..., None], (0, 0), a.sigma) / (cv2.GaussianBlur(mm, (0, 0), a.sigma) + 1e-4)[..., None]
    al = np.clip(cv2.GaussianBlur(mm, (0, 0), 3), 0, 1)[..., None]
    im[y0:y1, x0:x1] = np.clip(roi * (1 - al) + b * al, 0, 255).astype(np.uint8)
    return im


tr = track() if S else []
w = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", RATE,
                      "-i", "-", "-i", a.raw, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-preset", "fast", "-crf", "13",
                      "-pix_fmt", "yuv420p", "-c:a", "copy", a.out], stdin=subprocess.PIPE) if a.out else None
cells, step = [], max(1, round(a.step * FPS))
for f, im in enumerate(frames("bgr24", 3)):
    now = [(s, T[f]) for s, T in tr if f in T]
    if w:
        im = blur(im, now) if now else im
        w.stdin.write(im.tobytes())
    if a.check and f % step == 0:
        c = im.copy()
        if not w:
            for s, q in now:
                cv2.polylines(c, [np.int32(q)], True, (0, 0, 255), 6)
        c = cv2.resize(c, (360, 640)); cv2.putText(c, f"{f / FPS:.2f}", (8, 34), 0, 1.1, (0, 0, 255), 3); cells.append(c)
if w:
    w.stdin.close()
    if w.wait():
        raise SystemExit("ffmpeg gagal")
    print("->", a.out)
if a.check:
    cells += [np.zeros_like(cells[0])] * (-len(cells) % 8)
    cv2.imwrite(a.check, np.vstack([np.hstack(cells[i:i + 8]) for i in range(0, len(cells), 8)])); print("->", a.check)
