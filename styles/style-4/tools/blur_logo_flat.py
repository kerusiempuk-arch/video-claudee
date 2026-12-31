"""Style 4 – kaburkan LOGO KECIL pada permukaan LICIN & GELAP (cth. jenama pada pintu peti sejuk) sepanjang video, SEBELUM build.py.

Beza dengan blur_label.py: logo dicari automatik dalam SETIAP frame (tak perlu --scene), dan tangan/benda cerah yang lalu
di depan logo kekal tajam. Audio disalin. Guna <out.mp4> sebagai RAW untuk build.py & cover.py. Video 1080x1920, 30 fps.

Guna (dari root repo):
  .venv-style1/bin/python -I styles/style-4/tools/blur_logo_flat.py <raw.mp4> <out.mp4> <check.jpg> \\
      --ref MASA:x,y,w,h  --region x0,y0,x1,y1  [--span DARI,HINGGA ...]

  --ref     frame di mana logo paling jelas + kotak ketat logo (piksel penuh)
  --region  kawasan logo mungkin berada sepanjang video (lebih kecil = lebih cepat & tepat)
  --span    julat di mana jejakan tersasar (logo terlindung tangan): kedudukan diinterpolasi + dicari dekat situ sahaja.
            Jalankan sekali tanpa --span; "lompat @" yang dicetak + check.jpg menunjukkan julat yang perlu dibetulkan.
  check     LIHAT semua petak (asal | kabur): nama mesti hilang, tangan mesti tajam.
Contoh arahan penuh: projects/stand_peti.py.
"""
import argparse, subprocess
import cv2, numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("raw"); ap.add_argument("out"); ap.add_argument("check")
ap.add_argument("--ref", required=True); ap.add_argument("--region", required=True)
ap.add_argument("--span", action="append", default=[])
a = ap.parse_args()
W, H, FPS = 1080, 1920, 30
rt, rb = a.ref.split(":"); RI = round(float(rt) * FPS); bx, by, bw, bh_ = map(int, rb.split(","))
X0, Y0, X1, Y1 = map(int, a.region.split(","))
SP = [tuple(map(float, s.split(","))) for s in a.span]


def frames():
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", a.raw, "-fps_mode", "cfr", "-r", str(FPS), "-f", "rawvideo",
                          "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    while len(b := p.stdout.read(W * H * 3)) == W * H * 3:
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)


K = np.ones((15, 15), np.uint8)


def feat(f):
    """(peta tulisan gelap, topeng 'permukaan licin, gelap, neutral')."""
    c = f[Y0:Y1, X0:X1]
    g0 = cv2.cvtColor(c, cv2.COLOR_BGR2GRAY); g = cv2.GaussianBlur(g0, (0, 0), 1.2)
    b = np.minimum(cv2.morphologyEx(g, cv2.MORPH_BLACKHAT, K), 25) * (g < 150)
    g2 = g0.astype(np.float32); k = (bw + 6, bh_ + 6); m = cv2.blur(g2, k)
    sd = np.sqrt(np.maximum(cv2.blur(g2 * g2, k) - m * m, 0))
    lab = cv2.blur(cv2.cvtColor(c, cv2.COLOR_BGR2LAB).astype(np.float32), k)
    return b.astype(np.uint8), (m < 112) & (sd < 13) & (abs(lab[..., 1] - 128) < 7) & (lab[..., 2] > 125)


F = [feat(f) for f in frames()]
t0 = F[RI][0][by - Y0:by - Y0 + bh_, bx - X0:bx - X0 + bw]
T = [cv2.resize(t0, None, fx=s, fy=s) for s in (.75, .88, 1, 1.15, 1.3)]

# 1. calon setiap frame, kemudian laluan paling licin (Viterbi)
cand = []
for b, ok in F:
    m = np.full(b.shape, -1, np.float32)
    for t in T:
        r = cv2.matchTemplate(b, t, cv2.TM_CCOEFF_NORMED); h, w = t.shape
        v = m[h // 2:h // 2 + r.shape[0], w // 2:w // 2 + r.shape[1]]; np.maximum(v, r, out=v)
    m = np.where(ok, m, np.maximum(m - .6, -.9)); c = []
    for _ in range(12):
        _, v, _, l = cv2.minMaxLoc(m); c.append((l[0], l[1], v)); cv2.circle(m, l, 14, -1, -1)
    cand.append(np.array(c, float))
cost, back = 1 - cand[0][:, 2], []
for p, q in zip(cand, cand[1:]):
    d = np.hypot(p[:, None, 0] - q[None, :, 0], p[:, None, 1] - q[None, :, 1])
    m = cost[:, None] + np.minimum(d / 40, 3) ** 1.3
    back.append(m.argmin(0)); cost = m.min(0) + 1 - q[:, 2]
k = cost.argmin(); path = [k]
for j in back[::-1]:
    k = j[k]; path.append(k)
P = np.array([cand[i][k] for i, k in enumerate(path[::-1])]); N = len(P)

# 2. julat tersasar: interpolasi + carian dekat
FIX = np.zeros(N, bool)
for s0, s1 in SP:
    i0, i1 = max(0, round(s0 * FPS) - 1), min(N - 1, round(s1 * FPS) + 1); off = np.zeros(2)
    for i in range(i0 + 1, i1):
        u = (i - i0) / (i1 - i0); base = P[i0, :2] * (1 - u) + P[i1, :2] * u; cx, cy = base + off; best = (0,)
        for t in T[1:4]:
            h, w = t.shape; x, y = int(max(0, cx - w / 2 - 22)), int(max(0, cy - h / 2 - 22))
            A = F[i][0][y:y + h + 44, x:x + w + 44]
            if A.shape[0] < h or A.shape[1] < w: continue
            _, v, _, l = cv2.minMaxLoc(cv2.matchTemplate(A, t, cv2.TM_CCOEFF_NORMED))
            if v > best[0]: best = (v, x + l[0] + w / 2, y + l[1] + h / 2)
        off = np.array(best[1:]) - base if best[0] > .55 else off * .9
        P[i] = (*(base + off), best[0]); FIX[i] = True
d = np.hypot(*np.diff(P[:, :2], axis=0).T)
print("lompat @", [round(i / FPS, 2) for i in np.where(d > 30)[0]], "(tersasar? → --span)")

# 3. kabur
out = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                        "-i", "-", "-i", a.raw, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "13", "-preset",
                        "veryfast", "-pix_fmt", "yuv420p", "-c:a", "copy", a.out], stdin=subprocess.PIPE)
tl = []
for i, f in enumerate(frames()):
    if i >= N: break
    f = f.copy(); x, y = int(P[i, 0] + X0), int(P[i, 1] + Y0)
    w, h = bw * 9 // 10 + (12 if FIX[i] else 0), bh_ + (10 if FIX[i] else 2)
    x0, x1, y0, y1 = max(0, x - w), min(W, x + w), max(0, y - h), min(H, y + h)
    vx, vy = slice(max(0, x - 110), x + 110), slice(max(0, y - 60), y + 60)
    o = f[vy, vx].copy() if i % 6 == 0 or (FIX[i] and i % 2 == 0) else None
    r = f[y0:y1, x0:x1].astype(np.float32); hh, ww = r.shape[:2]
    c0, c1 = max(0, y0 - 20), max(0, x0 - 20)
    big = cv2.GaussianBlur(cv2.morphologyEx(f[c0:y1 + 20, c1:x1 + 20], cv2.MORPH_CLOSE, np.ones((17, 17))), (0, 0), 4)
    b = big[y0 - c0:y0 - c0 + hh, x0 - c1:x0 - c1 + ww].astype(np.float32)
    M = np.zeros((2 * h, 2 * w), np.float32); M[9:-9, 9:-9] = 1
    M = cv2.GaussianBlur(M, (0, 0), 4)[y0 - (y - h):, x0 - (x - w):][:hh, :ww, None]
    lab = cv2.GaussianBlur(cv2.cvtColor(f[y0:y1, x0:x1], cv2.COLOR_BGR2LAB), (0, 0), 2)
    fg = ((lab[..., 1] > 132) | (lab[..., 2] < 124) | (lab[..., 0] > 135)).astype(np.uint8)   # kulit / benda cerah kekal tajam
    fg = cv2.dilate(cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((9, 9))), np.ones((7, 7))).astype(np.float32)
    M = M * (r.mean(2, keepdims=True) < 150) * (1 - cv2.GaussianBlur(fg, (0, 0), 2)[..., None])
    f[y0:y1, x0:x1] = (b * M + r * (1 - M)).astype(np.uint8)
    if o is not None:
        n = f[vy, vx]; t = np.zeros((120, 440, 3), np.uint8)
        t[:o.shape[0], :o.shape[1]] = o; t[:n.shape[0], 220:220 + n.shape[1]] = n
        tl.append(cv2.putText(np.clip(t * 1.6 + 15, 0, 255).astype(np.uint8), f"{i / FPS:.2f}", (3, 16), 0, .5, (0, 0, 255), 1))
    out.stdin.write(f.tobytes())
out.stdin.close(); out.wait()
while len(tl) % 7: tl.append(tl[0] * 0)
cv2.imwrite(a.check, cv2.resize(np.vstack([np.hstack(tl[k:k + 7]) for k in range(0, len(tl), 7)]), None, fx=.6, fy=.6))
